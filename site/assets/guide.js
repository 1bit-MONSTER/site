/*
Copyright 2026 bong-water-water-bong
SPDX-License-Identifier: Apache-2.0

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
*/
(() => {
  const field = document.querySelector('.doc-filter input');
  if (field) field.addEventListener('input', () => {
    const words = field.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const table of document.querySelectorAll('.docs-page .table')) {
      let shown = 0;
      for (const row of table.querySelectorAll('tbody tr')) {
        row.hidden = !words.every(word => row.textContent.toLowerCase().includes(word));
        if (!row.hidden) shown++;
      }
      count += shown;
      table.hidden = !shown;
      if (table.previousElementSibling?.matches('h2')) table.previousElementSibling.hidden = !shown;
    }
    document.querySelector('#matches').textContent = count ? count + ' guides found' : 'No matches. Try a device or model name.';
  });
  const copy = document.querySelector('#copy');
  if (!copy) return;
  const code = document.querySelector('#example');
  const guide = document.querySelector('#guide');
  const commands = {
    linux: [code.textContent, document.querySelector('#hint').textContent, 'serve.html', 'Server guide ↗'],
    windows: [String.raw`.\1bit.exe serve -m "C:\Models\model.gguf" --device cpu --ctx-size 4096 --port 8080`, 'Extract the RC2 ZIP and open PowerShell beside 1bit.exe. Change the model path.', 'windows-gguf.html', 'Windows setup ↗'],
    lemonade: ['./lemonade-onebit-v2026.53-rc2/lemond-onebit --help', 'Open a terminal in the extracted Linux RC2 package to see the service options.', 'lemonade.html', 'Lemonade guide ↗']
  };
  const buttons = document.querySelectorAll('[data-platform]');
  buttons.forEach(b => b.addEventListener('click', () => {
    buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    const [command, hint, href, label] = commands[b.dataset.platform];
    code.textContent = command;
    document.querySelector('#hint').textContent = hint;
    guide.href = href;
    guide.textContent = label;
    copy.textContent = 'Copy command';
  }));
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      copy.textContent = 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      copy.textContent = 'Selected · copy manually';
    }
  });
})();
