#!/usr/bin/env python3
# Copyright 2026 bong-water-water-bong
# SPDX-License-Identifier: Apache-2.0
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
"""Validate local links, IDs, media and release navigation after a Pages build."""
import json
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.capture = None
        self.data = {}
        self.nodes = []
        self.links = []
        self.videos = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "link" and data.get("rel") == "canonical":
            self.data["canonical"] = data["href"]
        if tag == "meta":
            self.data[data.get("name") or data.get("property")] = data.get("content")
        if tag == "title" or (tag == "script" and data.get("type") == "application/ld+json"):
            self.capture = tag
        if "id" in data:
            self.ids.add(data["id"])
        if tag == "video":
            self.videos.append(data)
        for key in ("href", "src", "poster"):
            if data.get(key):
                self.links.append(data[key])


    def handle_data(self, text):
        if self.capture == "title":
            self.data["title"] = text
        elif self.capture == "script":
            self.nodes.extend(json.loads(text).get("@graph", []))

    def handle_endtag(self, tag):
        if tag == self.capture:
            self.capture = None


def check(root):
    pages = {p.name: Page(p) for p in root.glob("*.html")}
    errors = []
    index = set()
    seen = {"title": {}, "description": {}}
    for name, page in pages.items():
        if "noindex" not in page.data.get("robots", ""):
            canonical = "https://1bit.gg/" + ("" if name == "index.html" else name)
            index.add(canonical)
            for key in ("canonical", "og:url"):
                if page.data.get(key) != canonical:
                    errors.append(f"{name} wrong {key}")
            for field, previous in seen.items():
                value = page.data.get(field)
                if not value or value in previous:
                    errors.append(f"{name} missing or duplicate {field} with {previous.get(value)}")
                previous[value] = name
            if not page.nodes:
                errors.append(f"{name} missing structured data")
        for ref in page.links:
            url = urlsplit(ref)
            if url.netloc or url.scheme:
                continue
            path = unquote(url.path).lstrip("/") or name
            if not (root / path).is_file():
                errors.append(f"{name} cannot find {path}")
            elif url.fragment and path in pages and unquote(url.fragment) not in pages[path].ids:
                errors.append(f"{name} cannot find {ref}")
    for path in ("downloads.html", "recordings.html", "docs.html"):
        if path not in pages or path not in pages["index.html"].links:
            errors.append(f"missing home link to {path}")
    if "recordings.html" in pages:
        videos = pages["recordings.html"].videos
        if len(videos) < 2 or any(not v.get("poster") or not v.get("src") or
                                  "controls" not in v or "autoplay" in v for v in videos):
            errors.append("expected two playable, user-controlled recordings with posters")
        media = [n for n in pages["recordings.html"].nodes if n.get("@type") == "VideoObject"]
        for field, attr in (("contentUrl", "src"), ("thumbnailUrl", "poster")):
            if {n[field] for n in media} != {"https://1bit.gg/" + v[attr] for v in videos}:
                errors.append(f"video metadata mismatch in {field}")
    windows = [n for n in pages["windows-gguf.html"].nodes if n.get("@type") == "SoftwareApplication"]
    if len(windows) != 1 or windows[0].get("operatingSystem") != "Windows x64":
        errors.append("expected one Windows application on the Windows guide")
    else:
        package = windows[0].get("downloadUrl", "")
        version = windows[0].get("softwareVersion", "")
        if (package not in pages["downloads.html"].links or
                not package.endswith(f"/{version}/1bit-windows-x64.zip")):
            errors.append("Windows software metadata disagrees with package list")
    locations = [x.text for x in ET.parse(root / "sitemap.xml").iterfind(".//{*}loc")]
    if sorted(locations) != sorted(index):
        errors.append(f"sitemap differs from indexable pages {index.symmetric_difference(locations)}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} pages and {sum(len(p.links) for p in pages.values())} link and media references")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "_site"))
