const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const runtime = path.join(root, 'dist', 'quantumultx', 'runtime');

function run(file, url, response, method = 'GET') {
  const results = [];
  const notifications = [];
  const script = fs.readFileSync(path.join(file.includes('/') ? root : runtime, file), 'utf8');
  const context = vm.createContext({
    $request: { url, headers: { 'User-Agent': 'iOS' }, method },
    $response: { statusCode: 200, headers: {}, ...response },
    $notify: (...args) => notifications.push(args),
    $task: {},
    $prefs: { valueForKey: () => null, setValueForKey: () => true },
    $done: value => results.push(value),
  });
  // Create the response buffer in the same realm as the script's ArrayBuffer.
  if (response.bodyBytes) {
    context.$response.bodyBytes = vm.runInContext('new Uint8Array($response.bodyBytes).buffer', context);
  }
  vm.runInContext(script, context, { timeout: 1000, filename: file });
  assert.equal(results.length, 1, file);
  return { result: results[0], notifications };
}

const qidian = 'https://magev6.if.qidian.com/argus/api/v4/client/getsplashscreen';
const tieba = 'https://tiebac.baidu.com/c/f/ad/getSplashAd';
const proto = 'https://tiebac.baidu.com/c/b/ad/adBid?cmd=1';
const spotify = 'https://spclient.wg.spotify.com/user-customization-service/v1/customize';

test('QX passes through non-200 and malformed responses exactly once', () => {
  for (const [file, url] of [['qidian.js', qidian], ['tieba-json.js', tieba],
                             ['tieba-proto.js', proto], ['spotify-proto.js', spotify]]) {
    for (const statusCode of [200, 503]) {
      const { result } = run(file, url, { statusCode, body: 'bad', bodyBytes: [255] }, 'POST');
      assert.deepEqual(Object.keys(result), []);
    }
  }
});

test('QX bridges notifications and retains JSON transformations', () => {
  const input = { Data: { List: ['ad'], Other: 7 } };
  const output = run('qidian.js', qidian, { body: JSON.stringify(input) });
  assert.equal(output.notifications.length, 1);
  assert.deepEqual(JSON.parse(output.result.body), { Data: { List: null, Other: 7 } });
  const { result } = run('tieba-json.js', tieba, { body: '{"error_code":0,"data":{}}' });
  assert.equal(JSON.parse(result.body).data, null);
});

test('QX passes through unknown protobuf fields in Tieba', () => {
  const bodyBytes = [0xa0, 0x06, 0x01];
  const { result } = run('tieba-proto.js', proto, { bodyBytes }, 'POST');
  assert.deepEqual([...new Uint8Array(result.bodyBytes)], bodyBytes);
});

test('QX uses native request and JSON response APIs', () => {
  const url = 'https://spclient.wg.spotify.com/artistview/v1/artist?platform=iphone';
  assert.equal(run('scripts/spotify-json.js', url, {}).result.url, url.replace('iphone', 'ipad'));
  const amap = 'https://m5.amap.com/ws/shield/search/new_hotword';
  const r = run('scripts/amap.js', amap, { body: '{"data":{"header_hotword":[1]}}' });
  assert.deepEqual(JSON.parse(r.result.body).data.header_hotword, []);
});

test('QX YouTube uses bodyBytes and $prefs without Surge globals', () => {
  const renderer = Buffer.from('5a0cf2f4d2f60104080150075803', 'hex');
  const bodyBytes = Buffer.concat([Buffer.from([0x12, renderer.length]), renderer]);
  const url = 'https://youtubei.googleapis.com/youtubei/v1/player';
  const { result } = run('scripts/youtube-response.js', url, { bodyBytes }, 'POST');
  assert.ok(Buffer.from(result.bodyBytes).includes(renderer));
});

test('QX returns a framed Baidu Map body as bytes', () => {
  // Two empty protobuf sections still require a valid RepHead and length prefix.
  const header = Buffer.from('1a081a06526573756c741a051a03416473', 'hex');
  const bodyBytes = Buffer.concat([Buffer.from([0, 0, 0, header.length]), header]);
  const url = 'https://newclient.map.baidu.com/client/phpui2/?qt=ads';
  const { result } = run('scripts/baidu-map.js', url, { bodyBytes });
  const output = Buffer.from(result.bodyBytes);
  assert.equal(output.readUInt32BE(), output.length - 4);
  assert.ok(output.includes('Result') && output.includes('Ads'));
});
