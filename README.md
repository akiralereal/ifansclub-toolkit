# iFansClub Toolkit

[**打开订阅中心 ↗**](https://toolkit.ifansclub.com/) · [备用入口](https://akiralereal.github.io/ifansclub-toolkit/) · [常见问题](#常见问题) · 在手机上选择软件，一键导入或复制订阅链接。

<p align="center">
  <a href="https://toolkit.ifansclub.com/">
    <img src="https://akiralereal.github.io/ifansclub-toolkit/cover.png?v=8" width="560" alt="iFansClub Toolkit 订阅中心，支持 Karing 等八款软件 · 广告拦截、规则分流、请求重写、脚本增强和 DNS 过滤">
  </a>
</p>

新订阅通过 `toolkit.ifansclub.com` 分发。**已有订阅可继续使用，无需重复导入。** 如原地址经常返回 503，请在客户端把原订阅的 URL 替换为下表对应的新链接。

## 选择软件

点击**软件名**查看全部功能和设置步骤。只需要通用去广告时，直接在下表选择导入方式。

<!-- catalog:navigation -->

| 软件与使用说明 | 通用去广告 | 手动复制链接 |
| --- | --- | --- |
| [Shadowrocket（小火箭）](#shadowrocket-模块) | [一键导入][shadowrocket-adblock] | [模块 · .module](https://toolkit.ifansclub.com/dist/shadowrocket/adblock.module) |
| [Surge](#surge-模块-beta) | [一键导入][surge-adblock] | [模块 · .sgmodule](https://toolkit.ifansclub.com/dist/surge/adblock.sgmodule) |
| [Loon](#loon-插件-beta) | [一键导入][loon-adblock] | [插件 · .plugin](https://toolkit.ifansclub.com/dist/loon/adblock.plugin) |
| [Quantumult X](#quantumult-x-beta) | [一键导入][quantumultx-adblock] | [分流](https://toolkit.ifansclub.com/dist/quantumultx/adblock.list) ＋ [重写](https://toolkit.ifansclub.com/dist/quantumultx/adblock.conf)（分别添加） |
| [Mihomo（Clash Meta）](#mihomo-beta) | 手动添加 | [规则集 · YAML](https://toolkit.ifansclub.com/dist/mihomo/adblock.yaml) |
| [sing-box](#sing-box-beta) | 手动添加 | [规则集 · JSON](https://toolkit.ifansclub.com/dist/singbox/adblock.json) |
| [AdGuard Home](#adguard-home-beta) | 手动添加 | [DNS 黑名单 · TXT](https://toolkit.ifansclub.com/dist/adguardhome/adblock.txt) |
| [Karing](#karing-beta) | 手动添加 | [规则集 · JSON](https://toolkit.ifansclub.com/dist/singbox/adblock.json) |

<!-- /catalog:navigation -->

**一键导入**后请在对应 App 中确认并检查启用状态。小火箭和 Surge 会先打开本仓库的导入页。若未唤起 App，请用系统浏览器打开，或改用手动添加。

**手动复制**时，在手机上长按链接，或在电脑上右键选择「复制链接地址」。如果已打开规则文本，复制地址栏中的网址即可。

Mihomo 和 sing-box 提供独立规则集，需在现有配置中引用。Karing 通过自定义分流组添加远程 JSON。AdGuard Home 的 DNS 黑名单需在自己的管理后台添加。

除 Shadowrocket 外，其余七款软件的订阅均为 Beta。

> **小火箭老用户**可以继续使用 `shadowrocket-toolkit` 的原订阅地址，无需重复添加。微博开屏规则已并入通用去广告，旧版独立微博模块可以删除。

## Shadowrocket 模块

在「配置」→「模块」中通过 URL 添加，启用后重新应用配置。以下模块可以同时使用。

<!-- catalog:shadowrocket -->

| 功能 | 一键导入 | 手动复制链接 |
| --- | --- | --- |
| **通用去广告** · 通用广告拦截，含高德地图、直播吧、微博开屏<br>2026-12-28 | [导入][shadowrocket-adblock] | [模块链接](https://toolkit.ifansclub.com/dist/shadowrocket/adblock.module) |
| **YouTube** · 去广告、画中画与后台播放<br>2026-12-28 | [导入][shadowrocket-youtube] | [模块链接](https://toolkit.ifansclub.com/dist/shadowrocket/youtube.module) |
| **Spotify** · 去播放广告与播放限制（部分功能）<br>2026-12-28 | [导入][shadowrocket-spotify] | [模块链接](https://toolkit.ifansclub.com/dist/shadowrocket/spotify.module) |
| **红果短剧** · 红果短剧去广告（Beta），需开启 HTTPS 解密并信任证书；只启用一份红果去广告模块<br>2026-11-15 | [导入][shadowrocket-hongguo-loading-experimental] | [模块链接](https://toolkit.ifansclub.com/dist/shadowrocket/hongguo-loading-experimental.module) |

<details>
<summary>展开原始地址，使用代码框右上角的复制按钮</summary>

**通用去广告**

```text
https://toolkit.ifansclub.com/dist/shadowrocket/adblock.module
```

**YouTube**

```text
https://toolkit.ifansclub.com/dist/shadowrocket/youtube.module
```

**Spotify**

```text
https://toolkit.ifansclub.com/dist/shadowrocket/spotify.module
```

**红果短剧**

```text
https://toolkit.ifansclub.com/dist/shadowrocket/hongguo-loading-experimental.module
```

</details>

<!-- /catalog:shadowrocket -->

需要处理 HTTPS 响应时，开启 HTTPS 解密并信任本机生成的 Shadowrocket CA 证书。

- Spotify 频繁切歌时，请尝试直连或使用与账号同地区的节点。
- 红果只启用一个版本。重新应用配置后彻底退出并重开红果。若持续转圈、黑屏或无法续播，请停用该模块并重新应用配置。

[↑ 返回软件列表](#选择软件)

<a name="surge-和-loon-beta"></a>

## Surge 模块 (Beta)

在「模块」中通过 URL 添加并启用。按需开启重写、脚本和 HTTPS 解密（MitM），只信任本机生成的证书。

<!-- catalog:surge -->

| 功能 | 一键导入 | 手动复制链接 |
| --- | --- | --- |
| **通用去广告** · 通用广告拦截，含高德地图、直播吧、微博开屏<br>2026-12-28 | [导入][surge-adblock] | [模块链接](https://toolkit.ifansclub.com/dist/surge/adblock.sgmodule) |
| **YouTube** · 去广告、画中画与后台播放<br>2026-12-28 | [导入][surge-youtube] | [模块链接](https://toolkit.ifansclub.com/dist/surge/youtube.sgmodule) |
| **Spotify** · 去播放广告与播放限制（部分功能）<br>2026-12-28 | [导入][surge-spotify] | [模块链接](https://toolkit.ifansclub.com/dist/surge/spotify.sgmodule) |
| **红果短剧** · 红果短剧去广告（Beta），需开启 HTTPS 解密并信任证书；只启用一份红果去广告模块<br>2026-11-15 | [导入][surge-hongguo-loading-experimental] | [模块链接](https://toolkit.ifansclub.com/dist/surge/hongguo-loading-experimental.sgmodule) |

<!-- /catalog:surge -->

已通过自动化校验，尚未完成实机验证。红果只启用一个版本，若启动或续播异常，请停用模块并重开 App。

[↑ 返回软件列表](#选择软件)

## Loon 插件 (Beta)

在「插件」中通过 URL 添加并启用。按需开启复写、脚本和 HTTPS 解密（MitM），只信任本机生成的证书。

<!-- catalog:loon -->

| 功能 | 一键导入 | 手动复制链接 |
| --- | --- | --- |
| **通用去广告** · 通用广告拦截，含高德地图、直播吧、微博开屏<br>2026-12-28 | [导入][loon-adblock] | [插件链接](https://toolkit.ifansclub.com/dist/loon/adblock.plugin) |
| **YouTube** · 去广告、画中画与后台播放<br>2026-12-28 | [导入][loon-youtube] | [插件链接](https://toolkit.ifansclub.com/dist/loon/youtube.plugin) |
| **Spotify** · 去播放广告与播放限制（部分功能）<br>2026-12-28 | [导入][loon-spotify] | [插件链接](https://toolkit.ifansclub.com/dist/loon/spotify.plugin) |
| **红果短剧** · 红果短剧去广告（Beta），需开启 HTTPS 解密并信任证书；只启用一份红果去广告模块<br>2026-11-15 | [导入][loon-hongguo-loading-experimental] | [插件链接](https://toolkit.ifansclub.com/dist/loon/hongguo-loading-experimental.plugin) |

<!-- /catalog:loon -->

- Loon 使用精确域名匹配，不带 `extended-matching`。直接连接 IP 时拦截效果可能不同，尚未完成实机验证。
- 红果只启用一个版本，若启动或续播异常，请停用插件并重开 App。

[↑ 返回软件列表](#选择软件)

## Quantumult X (Beta)

一键导入会追加所选功能的远程资源，保留已有配置。每一行的手动链接列出了该功能会添加的全部资源。

<!-- catalog:quantumultx -->

| 功能 | 一键导入 | 手动复制链接 |
| --- | --- | --- |
| **通用去广告** · 通用广告拦截，含高德地图、直播吧、微博开屏<br>2026-12-28 | [导入][quantumultx-adblock] | [分流](https://toolkit.ifansclub.com/dist/quantumultx/adblock.list) ＋ [重写](https://toolkit.ifansclub.com/dist/quantumultx/adblock.conf) |
| **YouTube** · 去广告、画中画与后台播放<br>2026-12-28 | [导入][quantumultx-youtube] | [重写](https://toolkit.ifansclub.com/dist/quantumultx/youtube.conf) |
| **Spotify** · 去播放广告与播放限制（部分功能）<br>2026-12-28 | [导入][quantumultx-spotify] | [重写](https://toolkit.ifansclub.com/dist/quantumultx/spotify.conf) |
| **红果短剧** · 红果短剧去广告（Beta），需开启 HTTPS 解密并信任证书；只启用一份红果去广告模块<br>2026-11-15 | [导入][quantumultx-hongguo-loading-experimental] | [分流](https://toolkit.ifansclub.com/dist/quantumultx/hongguo-loading-experimental.list) ＋ [重写](https://toolkit.ifansclub.com/dist/quantumultx/hongguo-loading-experimental.conf) |

<!-- /catalog:quantumultx -->

**手动添加**时，同一行有两个链接的请分别添加并启用。

1. 将分流链接添加到「分流」的远程资源（`filter_remote`）。文件已指定 `reject` 策略，无需强制覆盖。
2. 将重写链接添加到「重写」的远程资源（`rewrite_remote`）。

- 纯域名分流无需解密。HTTPS 重写需开启 MitM 并信任本机生成的证书。请勿将单个资源文件作为完整配置导入。
- 当前使用精确域名匹配。仅限特定域名的 UDP 规则无法等价转换，已省略。使用 QUIC 时部分请求可能跳过重写。订阅不会关闭全局 UDP 或拦截整个视频域名。
- 红果只启用一个版本。以上资源已做自动化测试，尚未完成 Quantumult X 实机验证。

[↑ 返回软件列表](#选择软件)

<a name="mihomo-和-sing-box-beta"></a>

## Mihomo (Beta)

适用于 Clash Meta 内核。在现有配置的 `rule-providers` 中引用 YAML 规则集，选择 `classical`，再在 `rules` 中指定 `REJECT`。无需解密。

<!-- catalog:mihomo -->

| 规则集 · YAML | 匹配范围 | 更新日期 |
| --- | --- | --- |
| [通用去广告](https://toolkit.ifansclub.com/dist/mihomo/adblock.yaml) | 260 个精确域名，含微博开屏 | 2026-12-28 |
| [红果 · 保留部分 TCP](https://toolkit.ifansclub.com/dist/mihomo/hongguo-loading-experimental.yaml) | 15 个精确域名，2 条仅匹配 UDP | 2026-11-15 |
| [红果 · 纯域名版](https://toolkit.ifansclub.com/dist/mihomo/hongguo-experimental.yaml) | 17 个精确域名，可能影响启动或续播 | 2026-11-15 |
| [YouTube · 仅限 UDP](https://toolkit.ifansclub.com/dist/mihomo/youtube-udp.yaml) | 2 条仅匹配 UDP，尝试让 QUIC 回落到 TCP，不能单独去除视频广告 | 2026-12-28 |

<!-- /catalog:mihomo -->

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
    url: https://toolkit.ifansclub.com/dist/mihomo/adblock.yaml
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

<!-- catalog:singbox -->

| 规则集 · JSON | 匹配范围 | 更新日期 |
| --- | --- | --- |
| [通用去广告](https://toolkit.ifansclub.com/dist/singbox/adblock.json) | 260 个精确域名，含微博开屏 | 2026-12-28 |
| [红果 · 保留部分 TCP](https://toolkit.ifansclub.com/dist/singbox/hongguo-loading-experimental.json) | 15 个精确域名，2 条仅匹配 UDP | 2026-11-15 |
| [红果 · 纯域名版](https://toolkit.ifansclub.com/dist/singbox/hongguo-experimental.json) | 17 个精确域名，可能影响启动或续播 | 2026-11-15 |
| [YouTube · 仅限 UDP](https://toolkit.ifansclub.com/dist/singbox/youtube-udp.json) | 2 条仅匹配 UDP，尝试让 QUIC 回落到 TCP，不能单独去除视频广告 | 2026-12-28 |

<!-- /catalog:singbox -->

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
        "url": "https://toolkit.ifansclub.com/dist/singbox/adblock.json",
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

<!-- catalog:adguardhome -->

| DNS 黑名单 · TXT | 匹配范围 | 更新日期 |
| --- | --- | --- |
| [通用去广告](https://toolkit.ifansclub.com/dist/adguardhome/adblock.txt) | 260 个精确域名，含微博开屏 | 2026-12-28 |
| [红果 · 精简版](https://toolkit.ifansclub.com/dist/adguardhome/hongguo-loading-experimental.txt) | 15 个精确域名，建议先试此版 | 2026-11-15 |
| [红果 · 扩展版](https://toolkit.ifansclub.com/dist/adguardhome/hongguo-experimental.txt) | 17 个精确域名，可能影响启动或续播 | 2026-11-15 |

<!-- /catalog:adguardhome -->

- 红果两个版本只选一个。扩展版可能影响启动或续播。
- 每行只匹配列出的域名，不自动包含其子域名。使用此 DNS 的其他设备和应用也可能受到影响。
- DNS 无法区分应用访问的 URL 路径或后续连接使用的传输协议。此处只收录无条件拒绝的精确域名，省略 UDP 限制、重写和脚本。YouTube 和 Spotify 没有独立的 DNS 列表。

[↑ 返回软件列表](#选择软件)

## Karing (Beta)

[打开 Karing 订阅页](https://toolkit.ifansclub.com/#karing) · [iPhone 下载](https://apps.apple.com/us/app/karing/id6472431552) · [官方分流教程](https://karing.app/tutorial/custom-diversion)

首次使用建议只添加「通用去广告」。Karing 与 sing-box 共用同一份 JSON 规则集，链接中的 `/singbox/` 是正常的。无需 HTTPS 解密。

1. 复制下表中的规则集链接。在 Karing 打开「设置 → 分流 → 分流规则」，点右上角的编辑按钮。
2. 进入「自定义分流组」，点 ＋ 新建一组，命名为「iFansClub 去广告」。
3. 编辑该组，在 **Rule Set（远程规则集）** 中粘贴链接并保存。请避开内置规则集和节点订阅入口。
4. 返回「分流规则」，为该组选择 **拦截**。可通过「分流规则探测」检查规则集是否下载成功。

<!-- catalog:karing -->

| 规则集 · JSON | 匹配范围 | 更新日期 |
| --- | --- | --- |
| [通用去广告](https://toolkit.ifansclub.com/dist/singbox/adblock.json) | 260 个精确域名，含微博开屏 | 2026-12-28 |
| [红果 · 保留部分 TCP](https://toolkit.ifansclub.com/dist/singbox/hongguo-loading-experimental.json) | 15 个精确域名，2 条仅匹配 UDP | 2026-11-15 |
| [红果 · 纯域名版](https://toolkit.ifansclub.com/dist/singbox/hongguo-experimental.json) | 17 个精确域名，可能影响启动或续播 | 2026-11-15 |
| [YouTube · 仅限 UDP](https://toolkit.ifansclub.com/dist/singbox/youtube-udp.json) | 2 条仅匹配 UDP，尝试让 QUIC 回落到 TCP，不能单独去除视频广告 | 2026-12-28 |

<!-- /catalog:karing -->

**红果两个版本只选一个。** 建议把可选规则放在独立分流组，方便分别停用。YouTube 规则只限制相关 UDP 流量，不提供脚本、重写或后台播放功能。

[↑ 返回软件列表](#选择软件)

## 常见问题

<!-- catalog:faq -->

<details>
  <summary>更新后模块失效了怎么办？</summary>
  <ol>
    <li>升级系统或更新订阅后，先手动刷新订阅，确认下载成功，并检查当前配置是否启用了对应模块。</li>
    <li>暂时停用处理同一 App 的其他同类模块。需要 HTTPS 重写时，检查客户端的重写、脚本和 HTTPS 解密（MitM）设置，再按下方说明核对证书。</li>
    <li>重新应用配置，彻底退出受影响的 App，再打开测试。如果恢复正常，逐个启用之前停用的模块，排查冲突。</li>
  </ol>
</details>

<details>
  <summary>如何检查 HTTPS 证书？</summary>
  <p>在 iPhone 或 iPad 上，依次打开<strong>设置 → 通用 → 关于本机 → 证书信任设置</strong>，确认当前客户端在本机生成的根证书已开启完全信任。手动安装证书后，可能还需要单独开启信任。<a href="https://support.apple.com/zh-cn/102390">查看 Apple 说明</a></p>
  <p>如果重新生成过证书，请先核对已安装的是否为当前这一张。若缺失或不匹配，请从当前客户端安装对应证书，再检查信任状态。只信任自己在本机生成且能确认来源的证书。</p>
</details>

<details>
  <summary>分流和 DNS 过滤需要证书吗？</summary>
  <p>不需要。纯域名分流和 DNS 过滤无需 HTTPS 解密。Mihomo、sing-box 和 Karing 的 YouTube 规则只限制部分 UDP 流量，单独使用无法去除视频广告。</p>
</details>

<details>
  <summary>圈 X 导入报错怎么办？</summary>
  <p>在订阅中心选择「Quantumult X」（圈 X），把 .list 添加到分流，把 .conf 添加到重写。YouTube 和 Spotify 只需分别添加重写资源。请勿将单个资源当作完整配置导入，也不要导入小火箭的 .module 文件。</p>
</details>

<details>
  <summary>仍有广告或报错，如何反馈？</summary>
  <p>请在 <a href="https://github.com/akiralereal/ifansclub-toolkit/issues">GitHub Issues</a> 提供系统版本、代理客户端名称和版本、模块名称、目标 App 版本及复现步骤。请说明广告出现的位置，例如开屏、首页推荐或视频中途。</p>
  <p>如有报错，只贴相关片段并遮住账号、令牌和私人订阅地址。请勿上传证书、私钥或完整日志。</p>
</details>

<!-- /catalog:faq -->

[↑ 返回软件列表](#选择软件)

## 项目维护

<details>
<summary>规则源、构建与校验、脚本更新、旧订阅兼容</summary>

### 规则与脚本

八个平台共用 [profiles](profiles/) 和 [src](src/) 下的规则。修改后运行 `python3 tools/build.py`，各平台的订阅会生成在 [dist](dist/) 目录下。请勿直接编辑生成文件。

所有运行脚本均镜像在本仓并固定到不可变提交。第三方来源与许可证保存在 [third_party](third_party/)。

### 新增或修改订阅

1. **调整已有规则**时，编辑 `src/` 下的规则。涉及多个订阅的公共规则只改一次。
2. **新增独立订阅**时，添加规则并在 `profiles/` 下新建同名 JSON，填写 `name`、`description`、`updated`、`components` 和 `output`。文件名使用小写字母、数字、连字符或下划线，输出为 `dist/shadowrocket/同名.module`。
3. 在同一份 JSON 的可选 `catalog` 字段中设置展示信息。默认使用模块名称和描述，在有对应产物的平台展示。可参考 [通用去广告](profiles/adblock.json) 和 [红果短剧](profiles/hongguo-loading-experimental.json)。

| 可选字段 | 用途 |
| --- | --- |
| `title`、`icon`、`order` | 展示名、页面图标和排序，数字小的排在前面。默认使用盾牌图标。 |
| `experimental`、`tag` | 标注测试版、指定 Quantumult X 资源标签。 |
| `only` | 限制公开展示的平台，使用 [客户端清单](tools/clients.json) 的键名。空数组隐藏订阅，保留兼容文件。 |
| `routing_title`、`routing_note`、`routing_order` | 规则集的专用标题、补充说明与排序。域名和 UDP 数量由构建程序统计。 |
| `dns_title`、`dns_note` | AdGuard Home 专用标题与补充说明。 |

推送到 `main` 后，GitHub Actions 会为有内容变化的模块更新日期，生成各平台订阅、README 订阅表和网页目录，通过校验后自动提交差异并部署。拉取请求只做构建和校验。自动提交后，本地继续修改前先运行 `git pull --ff-only`。

本地预览可运行 `python3 tools/build.py --update-changed`，再打开 `docs/index.html`。普通构建 `python3 tools/build.py` 保留现有日期。请勿手改 `docs/catalog.js` 和 README 的 `catalog` 标记区。常见问题在 `docs/index.html` 的 `faq:start` 与 `faq:end` 之间维护，构建时自动同步到 README。标记区以外的使用说明可以直接编辑。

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

### 订阅分发与旧地址

- 新版发布到 [GitHub Pages](https://akiralereal.github.io/ifansclub-toolkit/) 后，Cloudflare 节点按需读取版本清单，清单缓存 20 秒。内容变化的文件会使用新的缓存，原订阅地址不变。
- 规则和订阅中心允许客户端缓存 2 分钟。实际更新时间取决于软件的自动更新周期，急需新规则时可手动刷新。按版本固定的脚本可缓存一年，脚本升级会使用新地址。
- 规则和脚本下载失败时自动尝试 jsDelivr。每次发布会刷新有变化的备用规则，并核对主站和备用源文件。备用源同步可能稍有延迟，校验结果见 [发布记录](https://github.com/akiralereal/ifansclub-toolkit/actions/workflows/validate.yml)。
- 使用新域名时，规则路径保持为 `/dist/<平台>/<文件>`。Karing 直接复用 `dist/singbox/`，无需生成第二份文件。脚本按提交版本固定在 `/pinned/<提交>/<路径>`。更新脚本时同时修改锁文件和版本引用。
- 已保存的 GitHub Raw、旧仓库和 GitHub Pages 链接继续保留。客户端更新模块后会使用新脚本地址，但旧订阅本身仍需从原地址下载。
- 手动备用地址可将新订阅的 `https://toolkit.ifansclub.com/` 替换为 `https://cdn.jsdelivr.net/gh/akiralereal/ifansclub-toolkit@main/`，后面的 `dist/...` 保持不变。

主分支通过校验后，GitHub Actions 将 `dist/shadowrocket/*.module` 同步到 [旧仓库](https://github.com/akiralereal/shadowrocket-toolkit) 的 `main/dist/`，同时更新红果测试分支。已发布的文件名应保持不变。停用模块时保留原文件并说明停用情况。

</details>

<!-- catalog:links -->

[shadowrocket-adblock]: https://toolkit.ifansclub.com/?app=shadowrocket&module=adblock
[shadowrocket-youtube]: https://toolkit.ifansclub.com/?app=shadowrocket&module=youtube
[shadowrocket-spotify]: https://toolkit.ifansclub.com/?app=shadowrocket&module=spotify
[shadowrocket-hongguo-loading-experimental]: https://toolkit.ifansclub.com/?app=shadowrocket&module=hongguo-loading-experimental
[surge-adblock]: https://toolkit.ifansclub.com/?app=surge&module=adblock
[surge-youtube]: https://toolkit.ifansclub.com/?app=surge&module=youtube
[surge-spotify]: https://toolkit.ifansclub.com/?app=surge&module=spotify
[surge-hongguo-loading-experimental]: https://toolkit.ifansclub.com/?app=surge&module=hongguo-loading-experimental
[loon-adblock]: https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Floon%2Fadblock.plugin
[loon-youtube]: https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Floon%2Fyoutube.plugin
[loon-spotify]: https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Floon%2Fspotify.plugin
[loon-hongguo-loading-experimental]: https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Floon%2Fhongguo-loading-experimental.plugin
[quantumultx-adblock]: https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22filter_remote%22%3A%5B%22https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Fquantumultx%2Fadblock.list%2C%20tag%3DiFansClub%20AdBlock%20Filter%2C%20enabled%3Dtrue%22%5D%2C%22rewrite_remote%22%3A%5B%22https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Fquantumultx%2Fadblock.conf%2C%20tag%3DiFansClub%20AdBlock%20Rewrite%2C%20enabled%3Dtrue%22%5D%7D
[quantumultx-youtube]: https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%5B%22https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Fquantumultx%2Fyoutube.conf%2C%20tag%3DiFansClub%20YouTube%20Rewrite%2C%20enabled%3Dtrue%22%5D%7D
[quantumultx-spotify]: https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%5B%22https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Fquantumultx%2Fspotify.conf%2C%20tag%3DiFansClub%20Spotify%20Rewrite%2C%20enabled%3Dtrue%22%5D%7D
[quantumultx-hongguo-loading-experimental]: https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22filter_remote%22%3A%5B%22https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Fquantumultx%2Fhongguo-loading-experimental.list%2C%20tag%3DiFansClub%20Hongguo%20Filter%2C%20enabled%3Dtrue%22%5D%2C%22rewrite_remote%22%3A%5B%22https%3A%2F%2Ftoolkit.ifansclub.com%2Fdist%2Fquantumultx%2Fhongguo-loading-experimental.conf%2C%20tag%3DiFansClub%20Hongguo%20Rewrite%2C%20enabled%3Dtrue%22%5D%7D

<!-- /catalog:links -->
