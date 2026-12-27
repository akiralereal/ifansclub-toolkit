# iFansClub Toolkit

## 选择软件

点击左栏的**软件名**，查看全部订阅和导入说明。只想拦截常见广告？直接复制右栏的链接。

在手机上长按链接，或在电脑上右键选择「复制链接地址」。如果已打开规则文本，复制地址栏中的网址即可。

| 软件与使用说明 | 通用去广告 |
| --- | --- |
| [Shadowrocket（小火箭）](#shadowrocket-模块) | [模块 · .module](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/adblock.module) |
| [Surge](#surge-模块-beta) | [模块 · .sgmodule](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/adblock.sgmodule) |
| [Loon](#loon-插件-beta) | [插件 · .plugin](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/adblock.plugin) |
| [Quantumult X](#quantumult-x-beta) | [分流](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/adblock.list) ＋ [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/adblock.conf)（分别添加） |
| [Mihomo（Clash Meta）](#mihomo-beta) | [规则集 · YAML](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/adblock.yaml) |
| [sing-box](#sing-box-beta) | [规则集 · JSON](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/adblock.json) |
| [AdGuard Home](#adguard-home-beta) | [DNS 黑名单 · TXT](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/adblock.txt) |

除 Shadowrocket 外，其余六款软件的订阅均为 Beta。

> **小火箭老用户**可以继续使用 `shadowrocket-toolkit` 的原订阅地址，无需重复添加。微博开屏规则已并入通用去广告，旧版独立微博模块可以删除。

## Shadowrocket 模块

在「配置」→「模块」中通过 URL 添加，启用后重新应用配置。以下模块可以同时使用。

| 模块订阅链接 | 功能 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/adblock.module) | 含高德地图、直播吧和微博开屏 |
| [YouTube](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/youtube.module) | 去广告、画中画和后台播放 |
| [Spotify](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/spotify.module) | 去除播放广告和部分播放限制 |
| [红果短剧](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/hongguo-loading-experimental.module) | 测试版，需开启 HTTPS 解密 |

<details>
<summary>展开原始地址，使用代码框右上角的复制按钮</summary>

**通用去广告**

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/adblock.module
```

**YouTube**

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/youtube.module
```

**Spotify**

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/spotify.module
```

**红果短剧**

```text
https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/shadowrocket/hongguo-loading-experimental.module
```

</details>

需要处理 HTTPS 响应时，开启 HTTPS 解密并信任本机生成的 Shadowrocket CA 证书。

- Spotify 频繁切歌时，请尝试直连或使用与账号同地区的节点。
- 红果只启用一个版本。重新应用配置后彻底退出并重开红果。若持续转圈、黑屏或无法续播，请停用该模块并重新应用配置。

[↑ 返回软件列表](#选择软件)

<a name="surge-和-loon-beta"></a>

## Surge 模块 (Beta)

在「模块」中通过 URL 添加并启用。按需开启重写、脚本和 HTTPS 解密（MitM），只信任本机生成的证书。

| 模块订阅链接 | 功能 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/adblock.sgmodule) | 含高德地图、直播吧和微博开屏 |
| [YouTube](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/youtube.sgmodule) | 去广告、画中画和后台播放 |
| [Spotify](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/spotify.sgmodule) | 去除播放广告和部分播放限制 |
| [红果短剧](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/surge/hongguo-loading-experimental.sgmodule) | 测试版，需开启 HTTPS 解密 |

已通过自动化校验，尚未完成实机验证。红果只启用一个版本，若启动或续播异常，请停用模块并重开 App。

[↑ 返回软件列表](#选择软件)

## Loon 插件 (Beta)

在「插件」中通过 URL 添加并启用。按需开启复写、脚本和 HTTPS 解密（MitM），只信任本机生成的证书。

| 插件订阅链接 | 功能 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/adblock.plugin) | 含高德地图、直播吧和微博开屏 |
| [YouTube](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/youtube.plugin) | 去广告、画中画和后台播放 |
| [Spotify](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/spotify.plugin) | 去除播放广告和部分播放限制 |
| [红果短剧](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/loon/hongguo-loading-experimental.plugin) | 测试版，需开启 HTTPS 解密 |

- Loon 使用精确域名匹配，不带 `extended-matching`。直接连接 IP 时拦截效果可能不同，尚未完成实机验证。
- 红果只启用一个版本，若启动或续播异常，请停用插件并重开 App。

[↑ 返回软件列表](#选择软件)

## Quantumult X (Beta)

**分流和重写要分开添加。** 同一行有两个链接时，两份都要启用才能使用完整功能。

1. 将分流链接添加到「分流」的远程资源（`filter_remote`）。文件已指定 `reject` 策略，无需强制覆盖。
2. 将重写链接添加到「重写」的远程资源（`rewrite_remote`）。

| 功能 | 分流链接 | 重写链接 |
| --- | --- | --- |
| 通用去广告（含微博开屏） | [分流](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/adblock.list) | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/adblock.conf) |
| YouTube | — | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/youtube.conf) |
| Spotify | — | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/spotify.conf) |
| 红果短剧 | [分流](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/hongguo-loading-experimental.list) | [重写](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/quantumultx/hongguo-loading-experimental.conf) |

- 纯域名分流无需解密。HTTPS 重写需开启 MitM 并信任本机生成的证书。请勿将单个资源文件作为完整配置导入。
- 当前使用精确域名匹配。YouTube 和红果各有两条仅限特定域名的 UDP 规则无法等价转换，已省略。使用 QUIC 时部分请求可能跳过重写。订阅不会关闭全局 UDP 或拦截整个视频域名。
- 红果只启用一个版本。以上资源已做自动化测试，尚未完成 Quantumult X 实机验证。

[↑ 返回软件列表](#选择软件)

<a name="mihomo-和-sing-box-beta"></a>

## Mihomo (Beta)

适用于 Clash Meta 内核。在现有配置的 `rule-providers` 中引用 YAML 规则集，选择 `classical`，再在 `rules` 中指定 `REJECT`。无需解密。

| 规则集链接（YAML） | 匹配范围 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/adblock.yaml) | 精确广告域名，含微博开屏 |
| [红果 · 保留部分 TCP](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/hongguo-loading-experimental.yaml) | 15 个精确域名，另 2 个仅匹配 UDP |
| [红果 · 纯域名版](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/hongguo-experimental.yaml) | 17 个精确域名，可能影响启动和续播 |
| [YouTube · 仅限 UDP](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/mihomo/youtube-udp.yaml) | 尝试让 QUIC 回落到 TCP，不能单独去除视频广告 |

<a name="mihomo-示例"></a>

<details>
<summary>展开 Mihomo 通用去广告配置示例（YAML）</summary>

每份规则集使用独立的名称和缓存路径。将拒绝规则放在可能提前匹配的直连、代理和 `MATCH` 规则之前。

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

</details>

**红果两个版本只选一个。** 这些规则也可能影响访问同一域名的其他应用。

YouTube 仅限制 `googlevideo.com` 及其子域名和 `youtubei.googleapis.com` 的 UDP。规则集不包含脚本或 URL 重写，无法提供后台播放或 Spotify 专项功能。

[↑ 返回软件列表](#选择软件)

## sing-box (Beta)

在现有配置的 `route.rule_set` 中引用 JSON 规则集，使用 `source` 格式，再在 `route.rules` 中指定 `reject`。无需解密。

| 规则集链接（JSON） | 匹配范围 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/adblock.json) | 精确广告域名，含微博开屏 |
| [红果 · 保留部分 TCP](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/hongguo-loading-experimental.json) | 15 个精确域名，另 2 个仅匹配 UDP |
| [红果 · 纯域名版](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/hongguo-experimental.json) | 17 个精确域名，可能影响启动和续播 |
| [YouTube · 仅限 UDP](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/singbox/youtube-udp.json) | 尝试让 QUIC 回落到 TCP，不能单独去除视频广告 |

<a name="sing-box-示例114"></a>

<details>
<summary>展开 sing-box 1.14+ 通用去广告配置示例（JSON）</summary>

保留已有的路由和出站设置。将拒绝规则放在其他可能命中的路由之前。若已有 HTTP 客户端，可在 `http_client` 中引用其标签。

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

</details>

**红果两个版本只选一个。** 这些规则也可能影响访问同一域名的其他应用。

YouTube 仅限制 `googlevideo.com` 及其子域名和 `youtubei.googleapis.com` 的 UDP。规则集不包含脚本或 URL 重写，无法提供后台播放或 Spotify 专项功能。

[↑ 返回软件列表](#选择软件)

## AdGuard Home (Beta)

在 AdGuard Home 的「过滤器」→「DNS 黑名单」中添加自定义列表，粘贴下面的订阅链接并启用。建议先添加通用列表，再按需选择一个红果版本。无需证书或 HTTPS 解密。

| DNS 黑名单链接 | 拦截范围 |
| --- | --- |
| [通用去广告](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/adblock.txt) | 精确广告域名，含微博开屏 |
| [红果 · 精简版](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/hongguo-loading-experimental.txt) | 拦截 15 个域名，建议先试此版 |
| [红果 · 扩展版](https://raw.githubusercontent.com/akiralereal/ifansclub-toolkit/main/dist/adguardhome/hongguo-experimental.txt) | 拦截 17 个域名，可能影响启动或续播 |

- 红果两个版本只选一个。扩展版额外拦截 `ads3-normal-lf.zijieapi.com` 和 `ads5-normal-lf.zijieapi.com`。
- 每行只匹配列出的域名，不自动包含其子域名。使用此 DNS 的其他设备和应用也可能受到影响。
- DNS 无法区分应用访问的 URL 路径或后续连接使用的传输协议。此处只收录无条件拒绝的精确域名，省略 UDP 限制、重写和脚本。YouTube 和 Spotify 没有独立的 DNS 列表。

[↑ 返回软件列表](#选择软件)

## 项目维护

<details>
<summary>规则源、构建与校验、脚本更新、旧订阅兼容</summary>

### 规则与脚本

七个平台共用 [profiles](profiles/) 和 [src](src/) 下的规则。修改后运行 `python3 tools/build.py`，各平台的订阅会生成在 [dist](dist/) 目录下。请勿直接编辑生成文件。

所有运行脚本均镜像在本仓并固定到不可变提交。第三方来源与许可证保存在 [third_party](third_party/)。

### 本地校验

需要 Python 3.9+、Node.js 22+ 和完整 Git 历史。

```sh
python3 tools/build.py --check
python3 tools/validate.py
python3 -m unittest discover -s tests -v
node --test tests/*.test.js
python3 tools/audit_scripts.py --local-only
```

本地审计核对脚本哈希、固定提交中的脚本内容，以及源码和发布模块的引用。省略 `--local-only` 可进一步联网核对远端镜像和上游来源。

### 更新运行脚本

1. 运行 JavaScript 测试并提交脚本。
2. 更新 `third_party/scripts.json` 中的提交和哈希，将 `src` 中的脚本引用指向该提交。保留上游原始哈希并记录本地修改。
3. 运行 `python3 tools/build.py --update-date 模块名` 重新生成受影响的订阅，完成上述校验后提交发布文件。

Quantumult X 的通知兼容脚本由 `python3 tools/qx_runtime.py` 从共享脚本生成。修改相关脚本后先重新生成，运行 JavaScript 测试并提交生成文件，再把 `tools/quantumultx.py` 中的 `RUNTIME_COMMIT` 指向该提交，重新构建并校验。审计会比对共享源码生成结果、发布文件和固定提交中的文件。

### 旧订阅兼容

主分支通过校验后，GitHub Actions 将 `dist/shadowrocket/*.module` 同步到 [旧仓库](https://github.com/akiralereal/shadowrocket-toolkit) 的 `main/dist/`，同时更新红果测试分支。已发布的文件名应保持不变。停用模块时保留原文件并说明停用情况。

</details>
