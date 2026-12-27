# iFansClub Toolkit

[Shadowrocket 模块](#shadowrocket-模块) · [Surge 和 Loon 测试版](#surge-和-loon-beta) · [Quantumult X 测试版](#quantumult-x-beta) · [Mihomo 和 sing-box 规则集](#mihomo-和-sing-box-beta) · [AdGuard Home](#adguard-home-beta)

## Shadowrocket 模块

已通过 `shadowrocket-toolkit` 订阅的用户可以继续使用原链接，无需重复添加。新用户请使用下方链接。

以下模块可以同时启用；点击链接框右上角的复制按钮，复制后在 Shadowrocket 中自行添加。

<div><strong>🔵 去广告</strong> · 通用广告拦截，含高德地图、直播吧、微博开屏</div>

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/adblock.module
```

<div><strong>🔴 YouTube</strong> · 去广告、画中画与后台播放</div>

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/youtube.module
```

<div><strong>🟢 Spotify</strong> · 去播放广告与播放限制（部分功能）；如频繁切歌，请让 Spotify 直连或使用与账号同地区的节点</div>

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/spotify.module
```

<div><strong>🟠 红果短剧（Beta）</strong> · 去广告，独立模块，需开启 HTTPS 解密</div>

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/hongguo-loading-experimental.module
```

只启用一份红果去广告模块，确认自己的 Shadowrocket CA 证书已完全信任，重新应用配置后彻底退出并重开红果。
Beta 阶段，广告拦截与自动续播仍需持续验证；如出现持续转圈、黑屏或无法续播，请关闭此模块，重新应用配置并重开红果。
规则也会影响其他 App 对相同广告域名的请求。

导入订阅后重新应用配置。需要处理 HTTPS 响应的功能必须开启 HTTPS 解密，并信任自己设备生成的 Shadowrocket CA 证书。

## Surge 和 Loon (Beta)

长按或右键复制下表中对应的链接，在 Surge 的「模块」或 Loon 的「插件」中通过 URL 添加。两端均为测试版，尚未完成实机验证。

| 功能 | Surge 模块 | Loon 插件 |
| --- | --- | --- |
| 通用去广告（含微博开屏） | [Surge 模块](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/adblock.sgmodule) | [Loon 插件](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/adblock.plugin) |
| YouTube | [Surge 模块](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/youtube.sgmodule) | [Loon 插件](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/youtube.plugin) |
| Spotify | [Surge 模块](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/spotify.sgmodule) | [Loon 插件](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/spotify.plugin) |
| 红果短剧 | [Surge 模块](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/hongguo-loading-experimental.sgmodule) | [Loon 插件](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/hongguo-loading-experimental.plugin) |

- 按需启用复写、脚本和 HTTPS 解密（MitM）。只信任自己在对应客户端生成的证书。
- 红果只启用一个版本。若启动时一直转圈、黑屏或无法续播，请停用并重开 App。
- Loon 使用精确域名规则，未带入 `extended-matching`。遇到直接连接 IP 的请求时，拦截效果可能不同。

## Quantumult X (Beta)

长按或右键复制下表中的链接。将分流链接添加到「分流」的远程资源，将重写链接添加到「重写」的远程资源。同一行有两个链接时，请分别添加并启用。分流文件已指定 `reject` 策略，无需强制覆盖策略。

| 功能 | 分流（filter_remote） | 重写（rewrite_remote） |
| --- | --- | --- |
| 通用去广告（含微博开屏） | [分流](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/adblock.list) | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/adblock.conf) |
| YouTube | — | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/youtube.conf) |
| Spotify | — | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/spotify.conf) |
| 红果短剧 | [分流](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/hongguo-loading-experimental.list) | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/hongguo-loading-experimental.conf) |

- 纯域名分流无需解密。HTTPS 重写需开启 MitM 并信任本机生成的证书。请勿将单个资源文件作为完整配置导入。
- 当前使用精确域名匹配。YouTube 和红果各有两条仅限特定域名的 UDP 规则无法等价转换，已省略。使用 QUIC 时部分请求可能跳过重写。订阅不会关闭全局 UDP 或拦截整个视频域名。
- 红果只启用一个版本。以上资源已做自动化测试，尚未完成 Quantumult X 实机验证。

## Mihomo 和 sing-box (Beta)

只想拦截常见广告域名时，添加「通用去广告」即可。下面的链接是路由规则集，需要在现有配置中引用并指定拒绝动作。无需 HTTPS 解密或证书。

| 规则集 | Mihomo（Clash Meta） | sing-box | 匹配范围 |
| --- | --- | --- | --- |
| 通用去广告 | [YAML](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/adblock.yaml) | [JSON](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/adblock.json) | 精确广告域名，含微博开屏 |
| 红果 · 纯域名版 | [YAML](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/hongguo-experimental.yaml) | [JSON](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/hongguo-experimental.json) | 17 个精确域名 |
| 红果 · 保留部分 TCP | [YAML](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/hongguo-loading-experimental.yaml) | [JSON](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/hongguo-loading-experimental.json) | 15 个精确域名，另 2 个广告接口域名仅匹配 UDP |
| YouTube · 仅限 UDP | [YAML](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/youtube-udp.yaml) | [JSON](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/youtube-udp.json) | 仅限制 `googlevideo.com` 及其子域名和 `youtubei.googleapis.com` 的 UDP |

- 红果两个版本只选一个。纯域名版可能影响启动和续播，出现问题时请停用。规则按目标域名匹配，也可能影响其他 App。
- YouTube 规则用于尝试让 QUIC 回落到 TCP，不能单独去除视频广告或启用后台播放。
- 只转换分流规则。URL 重写、脚本、模拟响应和 `extended-matching` 不会转为整域拦截。Spotify 没有适用的分流规则。

### Mihomo 示例

将提供者合并到 `rule-providers`，把拒绝规则放在可能提前匹配的直连、代理和 `MATCH` 规则之前。每个规则集使用独立的名称和缓存路径。

```yaml
rule-providers:
  ifans-adblock-beta:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/adblock.yaml
    path: ./ruleset/ifans-adblock-beta.yaml
    interval: 86400
rules:
  - RULE-SET,ifans-adblock-beta,REJECT
```

### sing-box 示例（1.14+）

合并下列配置片段，保留已有的路由和出站设置。将拒绝规则放在其他可能命中的路由之前。若已有 HTTP 客户端，可以在 `http_client` 中引用其标签。

```json
{
  "http_clients": [{"tag": "ifans-fetch"}],
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "ifans-adblock-beta",
        "format": "source",
        "url": "https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/adblock.json",
        "http_client": "ifans-fetch",
        "update_interval": "24h"
      }
    ],
    "rules": [
      {"rule_set": "ifans-adblock-beta", "action": "reject"}
    ]
  }
}
```

## AdGuard Home (Beta)

在 AdGuard Home 的「过滤器」→「DNS 黑名单」中添加自定义列表，粘贴下面的订阅链接并启用。建议先添加通用列表，再按需选择一个红果版本。无需证书或 HTTPS 解密。

| 订阅 | 拦截范围 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/adblock.txt) | 精确广告域名，含微博开屏 |
| [红果 · 精简版](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/hongguo-loading-experimental.txt) | 省略仅限制 UDP 的两个广告接口域名，建议先试此版 |
| [红果 · 扩展版](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/hongguo-experimental.txt) | 额外拦截 `ads3-normal-lf.zijieapi.com` 和 `ads5-normal-lf.zijieapi.com`，可能影响启动或续播 |

- 每行只匹配列出的域名，不自动包含其子域名。使用此 DNS 的其他设备和应用也可能受到影响。两个红果版本无需同时启用。
- DNS 无法区分应用访问的 URL 路径或后续连接使用的传输协议。此处只收录无条件拒绝的精确域名，省略 UDP 限制、重写和脚本。YouTube 和 Spotify 没有独立的 DNS 列表。

## 规则与脚本

七个目标共用 `profiles/` 和 `src/` 下的规则。修改后运行 `python3 tools/build.py`，生成的订阅分别位于 `dist/shadowrocket/`、`dist/surge/`、`dist/loon/`、`dist/quantumultx/`、`dist/mihomo/`、`dist/singbox/` 和 `dist/adguardhome/`。请勿直接编辑生成文件。

所有运行脚本均镜像在本仓并固定到不可变提交，不直接加载其他仓库的脚本。第三方来源与许可证保存在 `third_party`。

## 本地校验

需要 Python 3.9+、Node.js 22+ 和完整 Git 历史。

```sh
python3 tools/build.py --check
python3 tools/validate.py
python3 -m unittest discover -s tests -v
node --test tests/*.test.js
python3 tools/audit_scripts.py --local-only
```

本地审计核对脚本哈希、固定提交中的脚本内容，以及源码和发布模块的引用。省略 `--local-only` 可进一步联网核对远端镜像和上游来源。

更新运行脚本时，先运行 JavaScript 测试并提交脚本，再将 `third_party/scripts.json` 的提交和哈希、`src` 中的脚本引用更新到该提交；上游原始哈希保持不变，并记录本地修改。运行 `python3 tools/build.py --update-date 模块名` 重新生成受影响模块，完成上述校验后提交发布文件。

Quantumult X 的通知兼容脚本由 `python3 tools/qx_runtime.py` 从共享脚本生成。修改相关脚本后先重新生成，运行 JavaScript 测试并提交生成文件，再把 `tools/quantumultx.py` 中的 `RUNTIME_COMMIT` 指向该提交，重新构建并校验。审计会比对共享源码生成结果、发布文件和固定提交中的文件。

## 旧订阅兼容

主分支通过校验后，GitHub Actions 将 `dist/shadowrocket/*.module` 同步到 [旧仓库](https://github.com/akiralereal/shadowrocket-toolkit) 的 `main/dist/`，同时更新红果测试分支。已发布的文件名应保持不变。停用模块时保留原文件并说明停用情况。
