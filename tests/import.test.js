const assert = require('node:assert/strict');
const { readFileSync, existsSync } = require('node:fs');
const { join } = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const root = join(__dirname, '..');
const html = readFileSync(join(root, 'docs/index.html'), 'utf8');
const catalog = readFileSync(join(root, 'docs/catalog.js'), 'utf8');
const site = readFileSync(join(root, 'docs/site.js'), 'utf8');
const script = new vm.Script([catalog, site, 'openModule()'].join('\n'));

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
      const url = 'https://toolkit.ifansclub.com/' + path;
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
    'app=surge&module=adblock&module=youtube', 'app=karing&module=adblock', 'app=loon&module=adblock', 'app=shadowrocket&module=adblock&url=https://example.org']) {
    const { location, elements } = visit('?' + query);
    assert.equal(location.href, undefined);
    assert.equal(elements.open.href, undefined);
    assert.ok(elements.module.hidden);
  }
});

test('each README shortcut adds exactly the subscriptions listed alongside it', () => {
  const readme = readFileSync(join(root, 'README.md'), 'utf8');
  const refs = new Map([...readme.matchAll(/^\[([\w-]+)\]: (\S+)$/gm)].map(m => [m[1], m[2]]));
  const seen = new Set();
  for (const line of readme.split('\n')) {
    const match = line.match(/\[(?:一键)?导入\]\[([\w-]+)\]/);
    if (!match) continue;
    const key = match[1];
    const link = new URL(refs.get(key));
    seen.add(key);
    const manual = [...line.matchAll(/\]\((https:\/\/toolkit\.ifansclub\.com\/dist\/[^)]+)\)/g)].map(m => m[1]);
    if (key.startsWith('loon-')) {
      assert.equal(link.origin + link.pathname, 'https://www.nsloon.com/openloon/import');
      assert.deepEqual([link.searchParams.get('plugin')], manual);
    } else if (key.startsWith('quantumultx-')) {
      assert.equal(link.origin + link.pathname, 'https://quantumult.app/x/open-app/add-resource');
      const entries = JSON.parse(link.searchParams.get('remote-resource'));
      const expected = {};
      for (const url of manual) {
        expected[url.endsWith('.list') ? 'filter_remote' : 'rewrite_remote'] = [url];
      }
      for (const kind in entries) {
        entries[kind] = entries[kind].map(item => item.split(',')[0]);
      }
      assert.deepEqual(entries, expected);
    } else {
      assert.equal(link.origin + link.pathname, 'https://toolkit.ifansclub.com/');
      assert.deepEqual([visit(link.search).elements.url.value], manual);
    }
  }
  assert.deepEqual(seen, new Set(refs.keys()));
  assert.ok(seen.size >= 16);
});

function checkAppIcon(name) {
  const image = readFileSync(join(root, 'docs/icons', name + '.webp'));
  assert.equal(image.toString('ascii', 0, 4), 'RIFF', name);
  assert.equal(image.toString('ascii', 8, 12), 'WEBP', name);
}

test('the header, browser tab and home screen use local brand assets', () => {
  for (const file of ['mark.svg', 'favicon-32.png', 'apple-touch-icon.png']) {
    assert.ok(html.includes('href="' + file));
    assert.ok(existsSync(join(root, 'docs', file)));
  }
  assert.ok(html.includes('src="mark.svg'));
});

test('all eight clients match the README links and available files', () => {
  const { clients, subscription } = vm.runInNewContext(catalog + '\n({ clients, subscription })');
  const readme = readFileSync(join(root, 'README.md'), 'utf8');
  const expected = new Set(readme.match(/https:\/\/toolkit\.ifansclub\.com\/dist\/[\w./-]+/g));
  const refs = new Map([...readme.matchAll(/^\[([\w-]+)\]: (\S+)$/gm)].map(m => [m[1], m[2]]));
  const published = new Set();
  assert.equal(clients.size, 8);
  for (const [app, client] of clients) {
    checkAppIcon(app);
    assert.ok(readme.includes('](#' + client.anchor + ')'));
    for (const id of client.ids) {
      const item = subscription(app, id);
      if (item.icon === 'shield') assert.ok(html.includes('id="shield"'));
      else checkAppIcon(item.icon);
      for (const file of item.files) {
        const url = new URL(file.url);
        assert.equal(url.origin, 'https://toolkit.ifansclub.com');
        const path = url.pathname.slice(1);
        const target = app === 'karing' ? 'singbox' : app;
        assert.ok(path.startsWith('dist/' + target + '/' + id + '.'));
        assert.ok(existsSync(join(root, path)));
        published.add(file.url);
      }
      const key = app + '-' + id;
      const shortcut = refs.get(key);
      if (client.scheme) {
        assert.equal(visit(new URL(shortcut).search).location.href, item.href);
      } else {
        assert.equal(item.href, shortcut, key);
      }
      refs.delete(key);
    }
  }
  assert.equal(refs.size, 0);
  assert.deepEqual(published, expected);
  assert.equal(subscription('shadowrocket', 'weibo'), undefined);
  assert.equal(subscription('adguardhome', 'spotify'), undefined);
});

test('Karing offers the same four JSON rule sets and no proxy-profile imports', () => {
  const { clients, subscription } = vm.runInNewContext(catalog + '\n({ clients, subscription })');
  const karing = clients.get('karing');
  assert.equal(karing.anchor, 'karing-beta');
  assert.match(karing.help, /Rule Set/);
  assert.match(karing.help, /拦截/);
  assert.deepEqual(karing.items, clients.get('singbox').items);
  for (const id of ['adblock', 'hongguo-loading-experimental', 'hongguo-experimental', 'youtube-udp']) {
    const item = subscription('karing', id);
    assert.equal(item.href, undefined);
    assert.equal(item.files.length, 1);
    assert.equal(item.files[0].url, 'https://toolkit.ifansclub.com/dist/singbox/' + id + '.json');
  }
  assert.equal(subscription('karing', 'spotify'), undefined);
  assert.equal(subscription('karing', 'youtube'), undefined);
});
