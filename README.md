# NetPilot

![NetPilot](assets/NetPilot.png)

> 一个自动维护的代理规则仓库：以 Shadowrocket（小火箭）模块为源，每天自动更新，并同步转换出 Surge、Loon、Clash、Stash、Quantumult X 等格式，帮你保持国内直连、国外代理、广告拦截的平衡。

---

## ✨ 项目特点

- ✅ **自动更新**：每天定时从多个上游规则源拉取最新规则，自动合并、去重、过滤敏感域名。
- 🧩 **模块化设计**：直连规则与去广告/代理分流分成独立模块，自由组合。
- 🛡️ **隐私保护**：自动过滤银行、支付类域名，绝不加入 HTTPS 解密列表。
- 🔍 **安全标记**：自动识别广告/追踪域名，你可选择拉黑或保留。
- 📅 **日志可追溯**：每天按日期保存运行日志和危险域名快照，方便排查问题。
- 📱 **手机直接订阅**：模块链接永久有效，更新后 Shadowrocket 自动拉取。

---

## 📦 模块说明

### 1. NetPilot Direct

国内直连规则模块，包含大量国内网站、APP、CDN 域名，让国内流量直连，避免绕路。

- 支持银行、支付、微信、支付宝、抖音、京东等常见国内服务。
- 自动更新，规则数量可在模块外部查看。

### 2. NetPilot Shield

去广告 + 代理分流模块。

- 包含国内外广告拦截规则、追踪域名拦截。
- 内置微博、微信等去广告脚本（需开启 HTTPS 解密）。
- 代理分流部分可手动添加或由上游更新。
- 自动过滤银行/支付类域名，保护隐私。

---

## 🚀 快速开始

在 Shadowrocket 中添加以下模块订阅链接：

| 模块 | 链接 |
|------|------|
| 直连模块 | [NetPilot_Direct.module](https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/NetPilot_Direct.module) |
| 去广告/代理模块 | [NetPilot_Shield.module](https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/NetPilot_Shield.module) |
| 主规则配置 | [NetPilot Route.conf](https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/NetPilot%20Route.conf) |

添加后，建议在 Shadowrocket 中将全局路由设置为“配置”，并按需开启 HTTPS 解密（仅解密去广告脚本涉及的域名）。

### 其他客户端格式（自动转换）

源模块每次自动更新后，会同步转换出以下格式，内容与 Shadowrocket 版保持一致：

| 客户端 | 链接 |
|------|------|
| Surge | [NetPilot_Shield.module](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/surge/NetPilot_Shield.module) · [NetPilot_Direct.module](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/surge/NetPilot_Direct.module) |
| Loon | [NetPilot_Shield.plugin](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/loon/NetPilot_Shield.plugin) · [NetPilot_Direct.plugin](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/loon/NetPilot_Direct.plugin) |
| Clash / Mihomo | [去广告规则集](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/clash/NetPilot_Ads.yaml) · [代理规则集](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/clash/NetPilot_Proxy.yaml) · [直连规则集](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/clash/NetPilot_Direct.yaml)（规则集，需挂到自己的配置上，示例见 [config_example.yaml](clash/config_example.yaml)） |
| Stash | [NetPilot.stoverride](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/stash/NetPilot.stoverride)（覆写示例，引用上面的 Clash 规则集） |
| Quantumult X | [去广告](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/quanx/filter/NetPilot_Ads.list) · [去广告·精简版](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/quanx/filter/NetPilot_Ads_Lite.list) · [代理](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/quanx/filter/NetPilot_Proxy.list) · [直连](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/quanx/filter/NetPilot_Direct.list) · [重写](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/quanx/rewrite/NetPilot_Rewrite.conf) · [脚本](https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/quanx/rewrite/NetPilot_Scripts.conf)（用法见 [quanx 说明](quanx/README.md)） |

---

## 🔄 更新机制

<!-- STATS_START -->
## 📊 更新统计
- 更新时间：2026-12-16
- 直连规则总数：**111082**（今日新增 1609 条）
- 代理规则总数：**48864**（今日新增 10 条）
- 去广告规则总数：**260388**（今日新增 5119 条）

<!-- STATS_END -->

- 通过 GitHub Actions 每天 **北京时间 12:00 和 00:00** 自动运行。
- 从多个可信上游源拉取规则，自动清洗、合并、去重。

---

---

## 📱 推荐客户端：Eclipse

[NetPilot](https://github.com/Unwhimsical/NetPilot) 的规则与模块为 Shadowrocket 格式设计，同样完美兼容 **[Eclipse](https://github.com/Unwhimsical/Eclipse)**——全平台开源代理客户端（Android / iOS / Windows / macOS / Linux）：

- 原生支持 `.sgmodule` 模块导入（规则 / Host / URL Rewrite / Script / MITM）
- 原生支持 `.conf` 配置导入
- 内置 CA 中心，一键生成 MITM 证书
- 场景模式、代理链、JS 脚本引擎

👉 [下载 Eclipse](https://github.com/Unwhimsical/Eclipse/releases)

---

## ⚠️ 免责声明

本项目仅供学习和技术交流，请勿用于非法用途。使用本规则可能影响部分应用功能，请自行测试和调整。作者不对因使用本规则造成的任何损失负责。

---

## 🙏 致谢

感谢所有开源规则和脚本的作者，本项目汇集了多位贡献者的成果。