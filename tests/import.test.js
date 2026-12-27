const assert = require('node:assert/strict');
const { readFileSync, existsSync } = require('node:fs');
const { join } = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const root = join(__dirname, '..');
const html = readFileSync(join(root, 'docs/index.html'), 'utf8');
const script = new vm.Script(html.match(/<script>([\s\S]*?)<\/script>/)[1]);

function visit(search, clipboard) {
  const location = { search };
  const elements = Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(m => [m[1], {}]));
  elements.module.hidden = true;
  const document = { getElementById: id => elements[id] };
  script.runInNewContext({ location, document, navigator: { clipboard }, URLSearchParams });
  return { location, elements };
}

test('the import page opens and copies the same published module', async () => {
  for (const [app, extension, scheme] of [
    ['shadowrocket', 'module', 'shadowrocket://install?module='],
    ['surge', 'sgmodule', 'surge:///install-module?url=']
  ]) {
    for (const id of ['adblock', 'youtube', 'spotify', 'hongguo-loading-experimental']) {
      const path = 'dist/' + app + '/' + id + '.' + extension;
      assert.ok(existsSync(join(root, path)));
      const url = 'https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/' + path;
      let copied;
      const { location, elements } = visit('?app=' + app + '&module=' + id, {
        writeText(value) { copied = value; }
      });
      assert.equal(location.href, scheme + encodeURIComponent(url));
      assert.equal(elements.open.href, location.href);
      assert.equal(elements.module.hidden, false);
      assert.equal(elements.url.value, url);
      await elements.copy.onclick();
      assert.equal(copied, url);
    }
  }
});

test('the import page selects the address when clipboard access is unavailable', async () => {
  const { elements } = visit('?app=surge&module=spotify');
  let selected = false;
  elements.url.focus = () => {};
  elements.url.select = () => { selected = true; };
  await elements.copy.onclick();
  assert.ok(selected);
});

test('invalid, duplicate and extra parameters cannot trigger an import', () => {
  for (const query of ['', 'app=surge', 'app=constructor&module=adblock', 'app=surge&module=../x',
    'app=surge&module=adblock&module=youtube', 'app=shadowrocket&module=adblock&url=https://example.org']) {
    const { location, elements } = visit('?' + query);
    assert.equal(location.href, undefined);
    assert.equal(elements.open.href, undefined);
    assert.ok(elements.module.hidden);
  }
});
