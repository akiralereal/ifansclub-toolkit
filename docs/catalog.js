// This list mirrors the public README, excluding retired and alternate legacy modules.
const repository = 'https://github.com/akiralereal/ifansclub-toolkit';
const base = 'https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/';
const loading = 'hongguo-loading-experimental';
const extended = 'hongguo-experimental';
const common = ['adblock', 'youtube', 'spotify', loading];
const routing = ['adblock', loading, extended, 'youtube-udp'];
const clients = new Map([
  ['shadowrocket', {
    name: 'Shadowrocket', extension: 'module', anchor: 'shadowrocket-模块', ids: common,
    scheme: 'shadowrocket://install?module=',
    help: '在「配置」→「模块」中通过 URL 添加，启用后重新应用配置。需要处理 HTTPS 响应时，请开启 HTTPS 解密，只信任本机生成的证书。老用户无需重复添加。'
  }],
  ['surge', {
    name: 'Surge', extension: 'sgmodule', anchor: 'surge-模块-beta', ids: common,
    scheme: 'surge:///install-module?url=',
    help: '在「模块」中通过 URL 添加并启用。按需开启重写、脚本和 HTTPS 解密（MitM），只信任本机生成的证书。'
  }],
  ['loon', {
    name: 'Loon', extension: 'plugin', anchor: 'loon-插件-beta', ids: common,
    help: '在「插件」中通过 URL 添加并启用。按需开启复写、脚本和 HTTPS 解密（MitM），只信任本机生成的证书。'
  }],
  ['quantumultx', {
    name: 'Quantumult X', anchor: 'quantumult-x-beta', ids: common,
    note: '一键导入会追加所需资源。手动添加时，请分别复制并启用同一项下的分流和重写。',
    help: '将分流链接添加到「分流」的远程资源，重写链接添加到「重写」的远程资源。HTTPS 重写需要开启 MitM 并信任本机生成的证书。'
  }],
  ['mihomo', {
    name: 'Mihomo', extension: 'yaml', anchor: 'mihomo-beta', ids: routing,
    note: '适用于 Clash Meta。复制 YAML 规则集链接，在现有配置中引用。红果两个版本只选一个。',
    help: '在 rule-providers 中新增独立的规则集，选择 classical，再在 rules 中指定 REJECT。拒绝规则应放在其他可能命中的规则之前。'
  }],
  ['singbox', {
    name: 'sing-box', extension: 'json', anchor: 'sing-box-beta', ids: routing,
    note: '复制 JSON 规则集链接，在现有配置中引用。红果两个版本只选一个。',
    help: '在 route.rule_set 中添加远程规则集，使用 source 格式，再在 route.rules 中指定 reject。请保留原有路由和出站设置。'
  }],
  ['adguardhome', {
    name: 'AdGuard Home', extension: 'txt', anchor: 'adguard-home-beta', ids: ['adblock', loading, extended],
    note: '在「过滤器」→「DNS 黑名单」中添加自定义列表。红果两个版本只选一个。',
    help: '粘贴订阅链接并启用，无需 HTTPS 解密。仅匹配列出的精确域名，使用同一个 DNS 的其他设备也可能受到影响。'
  }]
]);

function details(client, id) {
  const dns = client.extension === 'txt';
  if (id === 'adblock') return ['shield', '通用去广告', client.ids === common
    ? '拦截高德、直播吧、微博开屏等广告' : '拦截常见广告域名，含微博开屏'];
  if (id === 'youtube') return ['youtube', 'YouTube', '去除视频广告，支持画中画和后台播放'];
  if (id === 'spotify') return ['spotify', 'Spotify', '去除播放广告和部分播放限制'];
  if (id === 'youtube-udp') return ['youtube', 'YouTube · 仅限 UDP', '尝试让 QUIC 回落到 TCP，无法单独去广告'];
  if (id === extended) return ['hongguo', dns ? '红果 · 扩展版' : '红果 · 纯域名版', '拦截 17 个域名，可能影响启动或续播'];
  if (dns) return ['hongguo', '红果 · 精简版', '拦截 15 个域名，建议先试此版'];
  if (client.ids === routing) return ['hongguo', '红果 · 保留部分 TCP', '拦截 15 个域名，另 2 个仅匹配 UDP'];
  return ['hongguo', '红果短剧', '拦截开屏广告，需开启 HTTPS 解密'];
}

function subscription(app, id) {
  const client = clients.get(app);
  if (!client || !client.ids.includes(id)) return;
  const prefix = base + app + '/' + id + '.';
  const [icon, title, description] = details(client, id);
  const files = [];
  let href;
  if (app === 'quantumultx') {
    const tag = { adblock: 'AdBlock', youtube: 'YouTube', spotify: 'Spotify', [loading]: 'Hongguo' }[id];
    const resources = {};
    if (id === 'adblock' || id === loading) {
      files.push({ label: '分流', url: prefix + 'list' });
      resources.filter_remote = [prefix + 'list, tag=iFansClub ' + tag + ' Filter, enabled=true'];
    }
    files.push({ label: '重写', url: prefix + 'conf' });
    resources.rewrite_remote = [prefix + 'conf, tag=iFansClub ' + tag + ' Rewrite, enabled=true'];
    href = 'https://quantumult.app/x/open-app/add-resource?remote-resource='
      + encodeURIComponent(JSON.stringify(resources));
  } else {
    const url = prefix + client.extension;
    files.push({ label: '链接', url });
    if (client.scheme) href = client.scheme + encodeURIComponent(url);
    if (app === 'loon') href = 'https://www.nsloon.com/openloon/import?plugin=' + encodeURIComponent(url);
  }
  return { icon, title, description, files, href };
}
