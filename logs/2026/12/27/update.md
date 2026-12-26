# 更新日志 2026-12-27

**运行时间**: 2026-12-27 04:00:13 北京时间

---

## 直连模块

### 上游源状态

- ❌ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module

**原有规则数**: 111457
**新增规则数**: 0
**更新后总数**: 111457

🩺 直连模块: 健康检查通过（111457 条规则，3.6 MB）

✅ 直连模块已写入，共 111457 条规则

## 代理分流模块

### 🛡️ 白名单豁免（代理规则，共 11 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从代理规则中移除，确保走直连。

<details>
<summary>展开查看被豁免的代理规则（11 条）</summary>


- `DOMAIN-SUFFIX,play.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,bag.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,raw.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,githubassets.com,PROXY`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN-SUFFIX,github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,media.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,www.douyin.com,PROXY`
  - 匹配白名单：`douyin.com`
  - 用途：抖音主站
- `DOMAIN-SUFFIX,gist.github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,avatars2.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）

</details>

### 🛡️ 白名单豁免（去广告规则，共 31 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从去广告规则中移除，避免误拦截。

<details>
<summary>展开查看被豁免的去广告规则（31 条）</summary>


- `DOMAIN,abtest-ch.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,ads.95516.com,REJECT`
  - 匹配白名单：`95516.com`
  - 用途：银联客服
- `DOMAIN,ads.cup.com.cn,REJECT`
  - 匹配白名单：`cup.com.cn`
  - 用途：银联
- `DOMAIN,log.amemv.com,REJECT`
  - 匹配白名单：`amemv.com`
  - 用途：字节跳动短视频（抖音、火山等）
- `DOMAIN,metrics.mzstatic.com,REJECT`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN,open.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,p3-tt.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN,tnc3-aliec2.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,tnc3-alisc1.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,tnc3-bjlgy.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,ads.cup.com.cn,REJECT`
  - 匹配白名单：`cup.com.cn`
  - 用途：银联
- `DOMAIN-SUFFIX,adv.ccb.com,REJECT`
  - 匹配白名单：`ccb.com`
  - 用途：中国建设银行
- `DOMAIN-SUFFIX,log.snssdk.com,REJECT-200`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,p3-ad-sign.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-SUFFIX,dm.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,log0-misc-hl.amemv.com,REJECT`
  - 匹配白名单：`amemv.com`
  - 用途：字节跳动短视频（抖音、火山等）
- `DOMAIN-SUFFIX,log.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,googleads.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,xlog.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,analytics.githubassets.com,REJECT`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN-SUFFIX,ib.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,devgottia.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,mon.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,mcs.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,copilot-telemetry.githubusercontent.com,REJECT`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,mihoutao1868.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,collector-cdn.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,log-hl.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,metrics.mzstatic.com,REJECT`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,log.cmbchina.com,REJECT`
  - 匹配白名单：`cmbchina.com`
  - 用途：招商银行

</details>

### 🧹 代理规则去重删除（共 2365 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,www-google-analytics.l.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,ssl-google-analytics.l.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,partnerad.l.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,pagead.l.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,pagead.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,pagead-tpc.l.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,mobileads.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,ads.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,afd.l.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN-SUFFIX,skyapi.live.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,live.net 覆盖）
- DOMAIN-SUFFIX,centralus1.mediap.svc.ms,PROXY  （被同策略父级 DOMAIN-SUFFIX,svc.ms 覆盖）
- DOMAIN-SUFFIX,dm.files.1drv.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,1drv.com 覆盖）
- DOMAIN-SUFFIX,api.onedrive.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,onedrive.com 覆盖）
- DOMAIN-SUFFIX,play-cdn.itunes-apple.com.akadns.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,itunes-apple.com.akadns.net 覆盖）
- DOMAIN-SUFFIX,cvws.apple-dns.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,apple-dns.net 覆盖）
- DOMAIN-SUFFIX,news.apple-dns.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,apple-dns.net 覆盖）
- DOMAIN-SUFFIX,gateway.fe.apple-dns.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,apple-dns.net 覆盖）
- DOMAIN-SUFFIX,adcdownload.apple.com.akadns.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,akadns.net 覆盖）
- DOMAIN-SUFFIX,appldnld.g.aaplimg.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,aaplimg.com 覆盖）
- DOMAIN-SUFFIX,cds-cdn.v.aaplimg.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,aaplimg.com 覆盖）
... 另有 2345 条未列出
```
</details>

### 🧹 去广告规则去重删除（共 1052 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN,ad-splash-tracking.hktvmall.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad-splash-tracking.hktvmall.com 覆盖）
- DOMAIN,ad-splash.hktvmall.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad-splash.hktvmall.com 覆盖）
- DOMAIN,ad.12306.cn,REJECT  （被同策略 DOMAIN-SUFFIX,ad.12306.cn 覆盖）
- DOMAIN,ad.51wnl.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.51wnl.com 覆盖）
- DOMAIN,ad.api.3g.youku.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.api.3g.youku.com 覆盖）
- DOMAIN,ad.bn.netease.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.bn.netease.com 覆盖）
- DOMAIN,ad.bwton.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.bwton.com 覆盖）
- DOMAIN,ad.cctv.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.cctv.com 覆盖）
- DOMAIN,ad.doubleclick.net,REJECT  （被同策略父级 DOMAIN-SUFFIX,doubleclick.net 覆盖）
- DOMAIN,ad.duoduo.link,REJECT  （被同策略 DOMAIN-SUFFIX,ad.duoduo.link 覆盖）
- DOMAIN,ad.gameley.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.gameley.com 覆盖）
- DOMAIN,ad.hpplay.cn,REJECT  （被同策略 DOMAIN-SUFFIX,ad.hpplay.cn 覆盖）
- DOMAIN,ad.player.baidu.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.player.baidu.com 覆盖）
- DOMAIN,ad.qq.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.qq.com 覆盖）
- DOMAIN,ad.richmob.cn,REJECT  （被同策略父级 DOMAIN-SUFFIX,richmob.cn 覆盖）
- DOMAIN,ad.shenshiads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,shenshiads.com 覆盖）
- DOMAIN,ad.shunchangzhixing.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.shunchangzhixing.com 覆盖）
- DOMAIN,ad.tencentmusic.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.tencentmusic.com 覆盖）
- DOMAIN,ad.toutiao.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.toutiao.com 覆盖）
- DOMAIN,ad.ximalaya.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.ximalaya.com 覆盖）
... 另有 1032 条未列出
```
</details>

### ⚠️ Shield 模块同域名策略冲突（共 18 组）

**判断依据**：同一域名出现多个规则，且策略不同。

**处理动作**：排序后靠前的规则优先生效，后续冲突规则不会影响最终策略，但已记录。

<details>
<summary>展开查看冲突详情</summary>

**DOMAIN-SUFFIX:adashbc.ut.taobao.com**
```
- DOMAIN-SUFFIX,adashbc.ut.taobao.com,REJECT
- DOMAIN-SUFFIX,adashbc.ut.taobao.com,REJECT-200
```
**DOMAIN-SUFFIX:adashx.m.taobao.com**
```
- DOMAIN-SUFFIX,adashx.m.taobao.com,REJECT
- DOMAIN-SUFFIX,adashx.m.taobao.com,REJECT-200
```
**DOMAIN-SUFFIX:adashxgc.ut.taobao.com**
```
- DOMAIN-SUFFIX,adashxgc.ut.taobao.com,REJECT
- DOMAIN-SUFFIX,adashxgc.ut.taobao.com,REJECT-200
```
**DOMAIN-SUFFIX:amdc.m.taobao.com**
```
- DOMAIN-SUFFIX,amdc.m.taobao.com,REJECT
- DOMAIN-SUFFIX,amdc.m.taobao.com,REJECT-200
```
**DOMAIN-SUFFIX:applog.uc.cn**
```
- DOMAIN-SUFFIX,applog.uc.cn,REJECT
- DOMAIN-SUFFIX,applog.uc.cn,REJECT-200
```
**DOMAIN-SUFFIX:cnlogs.umengcloud.com**
```
- DOMAIN-SUFFIX,cnlogs.umengcloud.com,REJECT
- DOMAIN-SUFFIX,cnlogs.umengcloud.com,REJECT-DICT
```
**DOMAIN-SUFFIX:dualstack-logs.amap.com**
```
- DOMAIN-SUFFIX,dualstack-logs.amap.com,REJECT
- DOMAIN-SUFFIX,dualstack-logs.amap.com,REJECT-200
```
**DOMAIN-SUFFIX:e.qq.com**
```
- DOMAIN-SUFFIX,e.qq.com,REJECT
- DOMAIN-SUFFIX,e.qq.com,REJECT-DICT
```
**DOMAIN-SUFFIX:h-adashx.ut.taobao.com**
```
- DOMAIN-SUFFIX,h-adashx.ut.taobao.com,REJECT
- DOMAIN-SUFFIX,h-adashx.ut.taobao.com,REJECT-200
```
**DOMAIN-SUFFIX:imasdk.googleapis.com**
```
- DOMAIN-SUFFIX,imasdk.googleapis.com,REJECT
- DOMAIN-SUFFIX,imasdk.googleapis.com,REJECT-DICT
```
**DOMAIN-SUFFIX:iyes.youku.com**
```
- DOMAIN-SUFFIX,iyes.youku.com,REJECT
- DOMAIN-SUFFIX,iyes.youku.com,REJECT-200
```
**DOMAIN-SUFFIX:lf-static.tiktokpangle-cdn-us.com**
```
- DOMAIN-SUFFIX,lf-static.tiktokpangle-cdn-us.com,REJECT
- DOMAIN-SUFFIX,lf-static.tiktokpangle-cdn-us.com,REJECT-200
```
**DOMAIN-SUFFIX:logs.amap.com**
```
- DOMAIN-SUFFIX,logs.amap.com,REJECT
- DOMAIN-SUFFIX,logs.amap.com,REJECT-200
```
**DOMAIN-SUFFIX:pangolin-sdk-toutiao-b.com**
```
- DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,REJECT
- DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,REJECT-DICT
```
**DOMAIN-SUFFIX:pangolin-sdk-toutiao.com**
```
- DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,REJECT
- DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,REJECT-DICT
```
**DOMAIN-SUFFIX:pglstatp-toutiao.com**
```
- DOMAIN-SUFFIX,pglstatp-toutiao.com,REJECT
- DOMAIN-SUFFIX,pglstatp-toutiao.com,REJECT-DICT
```
**DOMAIN-SUFFIX:tanx.com**
```
- DOMAIN-SUFFIX,tanx.com,REJECT
- DOMAIN-SUFFIX,tanx.com,REJECT-200
```
**DOMAIN-SUFFIX:ulogs.umengcloud.com**
```
- DOMAIN-SUFFIX,ulogs.umengcloud.com,REJECT
- DOMAIN-SUFFIX,ulogs.umengcloud.com,REJECT-DICT
```
</details>

### ⚠️ 父子域冲突（合计 10 组）

**判断依据**：DOMAIN 规则被 DOMAIN-SUFFIX 规则覆盖且策略不同。

**处理动作**：排序后 DOMAIN 规则在前，将优先生效。

<details>
<summary>展开查看冲突详情</summary>

- DOMAIN bootpreload.uve.weibo.com (REJECT) 被 DOMAIN-SUFFIX bootpreload.uve.weibo.com (REJECT-200) 覆盖
- DOMAIN cnlogs.umeng.com (REJECT) 被 DOMAIN-SUFFIX cnlogs.umeng.com (REJECT-DICT) 覆盖
- DOMAIN mssdk.volces.com (REJECT) 被 DOMAIN-SUFFIX mssdk.volces.com (REJECT-DICT) 覆盖
- DOMAIN resolve.umeng.com (REJECT) 被 DOMAIN-SUFFIX resolve.umeng.com (REJECT-DICT) 覆盖
- DOMAIN sdk-track.66mobi.com (REJECT) 被 DOMAIN-SUFFIX sdk-track.66mobi.com (REJECT-DICT) 覆盖
- DOMAIN sdkapp.uve.weibo.com (REJECT) 被 DOMAIN-SUFFIX sdkapp.uve.weibo.com (REJECT-DICT) 覆盖
- DOMAIN smartad.10010.com (REJECT) 被 DOMAIN-SUFFIX smartad.10010.com (REJECT-200) 覆盖
- DOMAIN success.ctobsnssdk.com (REJECT) 被 DOMAIN-SUFFIX ctobsnssdk.com (REJECT-DICT) 覆盖
- DOMAIN ulogs.umeng.com (REJECT) 被 DOMAIN-SUFFIX ulogs.umeng.com (REJECT-DICT) 覆盖
- DOMAIN utoken.umeng.com (REJECT) 被 DOMAIN-SUFFIX utoken.umeng.com (REJECT-DICT) 覆盖
</details>

### 上游源状态

- ❌ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
- ❌ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf

**原有代理规则数**: 48971
**新增代理规则数**: 0
**更新后代理规则总数**: 48971

## 去广告模块

### 上游源状态

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
- ❌ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/AdBlock.module
- ❌ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module

**原有去广告规则数**: 264132
**新增去广告规则数**: 0
**更新后去广告规则总数**: 264132

## ⚠️ 敏感域名已自动过滤（银行/支付）

**原因**：域名包含银行/支付关键词，为防止隐私泄露，不加入解密列表。

<details>
<summary>展开查看被过滤的敏感域名（共 7 个）</summary>

```
yunbusiness.ccb.com
creditcardapp.bankcomm.com
webappcfg.paas.cmbchina.com
m.creditcard.ecitic.com
mpos-pic.helipay.com
creditcardapp.bankcomm.cn
lban.spdb.com.cn
```
</details>

## 🧹 解密域名格式清理（瘦身 A）

**原因**：这些不是合法域名格式（纯 IP、IPv6、星号位置不对、含问号等），解密匹配永远命中不了，已从解密列表移除。

<details>
<summary>展开查看被清理的解密域名（共 24 个）</summary>

```
122.14.246.33
m*.amap.com
175.102.178.52
116.85.2.14
ap*.smzdm.com
p*.meituan.net
img*.10101111cdn.com
103.91.210.141
116.85.2.15
mage*.if.qidian.com
pic?.ajkimg.com
cdn.*.chelaileapp.cn
api*.futunn.com
*-release.wuta-cam.com
yxyapi*.drcuiyutao.com
47.100.65.202
img*.360buyimg.com
interface*.music.163.com
nnapp.cloudbae.cn:0
*gaoqingdianshi.com
182.92.251.113
118.178.214.118
capis*.didapinche.com
101.201.175.228
```
</details>

## JS 脚本本地化

<details>
<summary>展开查看 JS 本地化详情（共 274 条）</summary>

```
- ✅ Netpilot_adblock.js 下载成功
- ⚠️ Netpilot_adblock.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, eval\(
- ⏭️ 12306.js 内容未变，跳过写入
- ❌ caixinads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/caixinads.js
- ⏭️ fly.js 内容未变，跳过写入
- ❌ startup.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/startup.js
- ❌ jd_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/jd_json.js
- ⏭️ coolapk.js 内容未变，跳过写入
- ❌ shunfeng_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/shunfeng_json.js
- ⏭️ stay.js 内容未变，跳过写入
- ⏭️ UnblockURLinWeChat.js 内容未变，跳过写入
- ⚠️ UnblockURLinWeChat.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ xiaohongshu.js 内容未变，跳过写入
- ⚠️ xiaohongshu.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/wyres.js
- ⏭️ wyres.js 内容未变，跳过写入
- ❌ xmApp.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/xmApp.js
- ❌ shunfeng_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/shunfeng_json.js
- ❌ rrtv_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/rrtv_json.js
- ⏭️ rrtv_json.js 内容未变，跳过写入
- ⚠️ rrtv_json.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ smzdm_json.js 内容未变，跳过写入
- ❌ picc_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/picc_ads.js
- ⏭️ picc_ads.js 内容未变，跳过写入
- ❌ ccblife.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ccblife.js
- ⏭️ zhangshanggongjiao.js 内容未变，跳过写入
- ⏭️ zheye.min.js 内容未变，跳过写入
- ⚠️ zheye.min.js 可疑模式: \$task\.fetch, \$persistentStore\.write, \$prefs\.setValueForKey
- ❌ usmile.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/usmile.js
- ⏭️ flyert.js 内容未变，跳过写入
- ❌ ltsst-ad.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ltsst-ad.js
- ⏭️ 123pan.js 内容未变，跳过写入
- ⚠️ 123pan.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ caiyun_json.js 内容未变，跳过写入
- ❌ weibo_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_json.js
- ❌ weibo_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_json.js
- ❌ weibo_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_json.js
- ❌ weibo_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_json.js
- ⏭️ weibo_search_topic.json 内容未变，跳过写入
- ❌ weibo_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_json.js
- ❌ weibo_search_info.json 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_search_info.json
- ❌ kuwo.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/kuwo.js
- ❌ kuwo.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/kuwo.js
- ⏭️ ddxq.js 内容未变，跳过写入
- ⏭️ smzdm_ads.js 内容未变，跳过写入
- ⏭️ Smzdm.js 内容未变，跳过写入
- ⏭️ cnftp.js 内容未变，跳过写入
- ❌ wechatApplet.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/wechatApplet.js
- ⏭️ fenbi.js 内容未变，跳过写入
- ⏭️ blued.js 内容未变，跳过写入
- ⏭️ bing.js 内容未变，跳过写入
- ⏭️ didiAds.js 内容未变，跳过写入
- ❌ soul_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soul_ads.js
- ❌ soul_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soul_ads.js
- ❌ soul_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soul_ads.js
- ⏭️ myBlockAds.js 内容未变，跳过写入
- ⏭️ quark.js 内容未变，跳过写入
- ❌ pixivAds.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/pixivAds.js
- ⏭️ baidumap.js 内容未变，跳过写入
- ⚠️ baidumap.js 可疑模式: eval\(
- ⏭️ ithome.js 内容未变，跳过写入
- ❌ kuwo.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/kuwo.js
- ❌ xiaotucc.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/xiaotucc.js
- ⏭️ mafengwo.js 内容未变，跳过写入
- ❌ qidian.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/qidian.js
- ❌ weibo_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/weibo_json.js
- ⏭️ weibo_json.js 内容未变，跳过写入
- ⚠️ weibo_json.js 可疑模式: eval\(
- ❌ pupumarket.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/pupumarket.js
- ❌ QuDa.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/QuDa.js
- ❌ netease.adblock.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/netease.adblock.js
- ⏭️ netease.adblock.js 内容未变，跳过写入
- ⏭️ dianping.js 内容未变，跳过写入
- ⏭️ reddit.js 内容未变，跳过写入
- ❌ caixinAd.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/caixinAd.js
- ❌ caixinads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/caixinads.js
- ⏭️ soul_ads.js 内容未变，跳过写入
- ⚠️ soul_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ alicdn.js 内容未变，跳过写入
- ⏭️ wechatApplet.js 内容未变，跳过写入
- ❌ miguvideo_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/miguvideo_ads.js
- ⏭️ dict-youdao-ad.js 内容未变，跳过写入
- ⏭️ 51job.js 内容未变，跳过写入
- ⏭️ mdb.js 内容未变，跳过写入
- ❌ cainiao.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/cainiao.js
- ⏭️ cainiao.js 内容未变，跳过写入
- ❌ baishitv.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/baishitv.js
- ⏭️ kuwo.js 内容未变，跳过写入
- ⏭️ qidian.js 内容未变，跳过写入
- ⏭️ zhuanzhuan.js 内容未变，跳过写入
- ⏭️ vgtime.js 内容未变，跳过写入
- ⏭️ foliday.js 内容未变，跳过写入
- ❌ dict.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/dict.js
- ❌ zhihu_openads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/zhihu_openads.js
- ⏭️ yx.js 内容未变，跳过写入
- ❌ 51card.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/51card.js
- ⏭️ 51card.js 内容未变，跳过写入
- ❌ soda.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soda.js
- ❌ jd_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/jd_json.js
- ⏭️ jingxiAd.js 内容未变，跳过写入
- ❌ startup.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/startup.js
- ❌ keep.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/keep.js
- ❌ keep.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/keep.js
- ❌ keep.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/keep.js
- ❌ keepStyle.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/keepStyle.js
- ❌ keep.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/keep.js
- ⏭️ keepStyle.js 内容未变，跳过写入
- ❌ BahamutAnimeAds.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/BahamutAnimeAds.js
- ⏭️ dict.js 内容未变，跳过写入
- ❌ freshippo.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/freshippo.js
- ✅ redbook.ads.js 下载成功
- ❌ cainiao_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/cainiao_json.js
- ⏭️ cainiao_json.js 内容未变，跳过写入
- ⏭️ 555Ad.js 内容未变，跳过写入
- ❌ xjsp.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/xjsp.js
- ⏭️ iqiyi_open_ads.js 内容未变，跳过写入
- ❌ ximalaya_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ximalaya_json.js
- ❌ ximalaya_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ximalaya_json.js
- ❌ ximalaya_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ximalaya_json.js
- ❌ ximalaya_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ximalaya_json.js
- ❌ ximalaya_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/ximalaya_json.js
- ❌ amap.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/amap.js
- ❌ amap.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/amap.js
- ⏭️ amap.js 内容未变，跳过写入
- ⏭️ ahfs.js 内容未变，跳过写入
- ❌ tieba-proto.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/tieba-proto.js
- ❌ tieba-json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/tieba-json.js
- ⏭️ qq-news.js 内容未变，跳过写入
- ⏭️ tuhu.js 内容未变，跳过写入
- ❌ qmai.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/qmai.js
- ⏭️ zhihu.js 内容未变，跳过写入
- ❌ wnbz.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/wnbz.js
- ❌ huifutianxia_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/huifutianxia_ads.js
- ❌ adrive.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/adrive.js
- ⏭️ huifutianxia_ads.js 内容未变，跳过写入
- ⏭️ cmschina.js 内容未变，跳过写入
- ⏭️ lawson.js 内容未变，跳过写入
- ⏭️ PupuSplashAds.js 内容未变，跳过写入
- ❌ goofish.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/goofish.js
- ⏭️ meiyou_ads.js 内容未变，跳过写入
- ⚠️ meiyou_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ❌ dianyinglieshou.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/dianyinglieshou.js
- ❌ jingdong.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/jingdong.js
- ❌ bohe_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bohe_ads.js
- ⏭️ bohe_ads.js 内容未变，跳过写入
- ❌ mlxx.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/mlxx.js
- ❌ adrive.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/adrive.js
- ❌ goofish.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/goofish.js
- ❌ goofish.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/goofish.js
- ⏭️ goofish.js 内容未变，跳过写入
- ❌ maimai_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/maimai_ads.js
- ⏭️ maimai_ads.js 内容未变，跳过写入
- ❌ adsense.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/adsense.js
- ⏭️ umetrip_ads.js 内容未变，跳过写入
- ❌ amdc.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/amdc.js
- ⏭️ amdc.js 内容未变，跳过写入
- ❌ tieba-proto.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/tieba-proto.js
- ⏭️ tieba-json.js 内容未变，跳过写入
- ❌ applet.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/applet.js
- ❌ xmApp.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/xmApp.js
- ❌ shunfeng_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/shunfeng_json.js
- ⏭️ ccblife.js 内容未变，跳过写入
- ⏭️ usmile.js 内容未变，跳过写入
- ⏭️ ltsst-ad.js 内容未变，跳过写入
- ⏭️ weibo_search_info.json 内容未变，跳过写入
- ❌ pixivAds.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/pixivAds.js
- ⏭️ xiaotucc.js 内容未变，跳过写入
- ❌ pupumarket.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/pupumarket.js
- ❌ QuDa.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/QuDa.js
- ❌ caixinAd.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/caixinAd.js
- ❌ caixinads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/caixinads.js
- ❌ miguvideo_ads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/miguvideo_ads.js
- ⏭️ baishitv.js 内容未变，跳过写入
- ⏭️ zhihu_openads.js 内容未变，跳过写入
- ⏭️ soda.js 内容未变，跳过写入
- ❌ jd_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/jd_json.js
- ⏭️ startup.js 内容未变，跳过写入
- ⏭️ keep.js 内容未变，跳过写入
- ⏭️ BahamutAnimeAds.js 内容未变，跳过写入
- ⚠️ BahamutAnimeAds.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ xjsp.js 内容未变，跳过写入
- ⏭️ ximalaya_json.js 内容未变，跳过写入
- ⏭️ tieba-proto.js 内容未变，跳过写入
- ⏭️ qmai.js 内容未变，跳过写入
- ❌ wnbz.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/wnbz.js
- ⏭️ adrive.js 内容未变，跳过写入
- ⏭️ dianyinglieshou.js 内容未变，跳过写入
- ⏭️ jingdong.js 内容未变，跳过写入
- ⏭️ adsense.js 内容未变，跳过写入
- ❌ applet.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/applet.js
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ❌ rrtv_json_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/rrtv_json_2.js
- ⏭️ rrtv_json_2.js 内容未变，跳过写入
- ⚠️ rrtv_json_2.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ zhangshanggongjiao_2.js 内容未变，跳过写入
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ❌ replace-body.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/replace-body.js
- ✅ replace-body.js 下载成功
- ⏭️ baidumap_2.js 内容未变，跳过写入
- ⚠️ baidumap_2.js 可疑模式: eval\(
- ⏭️ ithome_2.js 内容未变，跳过写入
- ⏭️ abchina.js 内容未变，跳过写入
- ❌ bilibiliManga.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bilibiliManga.js
- ⏭️ bilibiliManga.js 内容未变，跳过写入
- ⏭️ reddit_2.js 内容未变，跳过写入
- ⏭️ qidian_2.js 内容未变，跳过写入
- ❌ pinganads.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/pinganads.js
- ❌ coolapk_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/coolapk_2.js
- ❌ coolapk_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/coolapk_2.js
- ❌ coolapk_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/coolapk_2.js
- ✅ bdpan.ads.js 下载成功
- ❌ 12306_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/12306_2.js
- ⏭️ freshippo_2.js 内容未变，跳过写入
- ✅ redbook.ads_2.js 下载成功
- ❌ 555Ad_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/555Ad_2.js
- ⏭️ fly_2.js 内容未变，跳过写入
- ⏭️ hanglvzongheng.js 内容未变，跳过写入
- ⏭️ chelaile.js 内容未变，跳过写入
- ❌ airchina.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/airchina.js
- ❌ goofish_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/goofish_2.js
- ⏭️ req_replace_body.js 内容未变，跳过写入
- ⏭️ mlxx_2.js 内容未变，跳过写入
- ❌ goofish_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/goofish_2.js
- ❌ goofish_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/goofish_2.js
- ⏭️ goofish_2.js 内容未变，跳过写入
- ❌ soutushenqi.vip.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soutushenqi.vip.js
- ❌ soutushenqi.vip.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soutushenqi.vip.js
- ❌ bdpan.ads_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bdpan.ads_2.js
- ⏭️ freshippo_3.js 内容未变，跳过写入
- ✅ redbook.ads_3.js 下载成功
- ❌ bdpan.ads_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bdpan.ads_2.js
- ❌ bdpan.ads_2.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bdpan.ads_2.js
- ✅ soutushenqi.vip_2.js 下载成功
- ✅ bdpan.ads_3.js 下载成功
- ❌ bdpan.ads_4.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bdpan.ads_4.js
- ❌ redbook.ads_4.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_4.js
- ✅ redbook.ads_4.js 下载成功
- ⏭️ bdpan.ads_4.js 内容未变，跳过写入
- ❌ soutushenqi.vip_3.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soutushenqi.vip_3.js
- ❌ soutushenqi.vip_3.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/soutushenqi.vip_3.js
- ❌ bdpan.ads_5.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bdpan.ads_5.js
- ❌ bdpan.ads_5.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/bdpan.ads_5.js
- ✅ bdpan.ads_5.js 下载成功
- ✅ bdpan.ads_6.js 下载成功
- ❌ redbook.ads_5.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_5.js
- ❌ redbook.ads_5.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_5.js
- ❌ redbook.ads_5.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_5.js
- ✅ redbook.ads_5.js 下载成功
- ✅ bdpan.ads_7.js 下载成功
- ✅ redbook.ads_6.js 下载成功
- ❌ redbook.ads_7.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_7.js
- ❌ redbook.ads_7.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_7.js
- ✅ redbook.ads_7.js 下载成功
- ❌ redbook.ads_8.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/local_js/redbook.ads_8.js
- ✅ redbook.ads_8.js 下载成功
- ✅ redbook.ads_9.js 下载成功
- ⏭️ freshippo_4.js 内容未变，跳过写入
- ⏭️ 12306.js 内容未变，跳过写入
- ⏭️ caixinads.js 内容未变，跳过写入
- ❌ fly.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/ddgksf2013/Scripts/master/fly.js
- ⏭️ startup.js 内容未变，跳过写入
- ❌ jd_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/ddgksf2013/Scripts/master/jd_json.js
- ⏭️ coolapk.js 内容未变，跳过写入
- ❌ shunfeng_json.js 下载失败，已丢弃引用（下次会重试）: 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/ddgksf2013/Scripts/master/shunfeng_json.js
- ⏭️ stay.js 内容未变，跳过写入
- ⏭️ UnblockURLinWeChat.js 内容未变，跳过写入
- ⚠️ UnblockURLinWeChat.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ❌ xiaohongshu.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://github.com/ddgksf2013/Scripts/raw/master/xiaohongshu.js
- ❌ xiaohongshu.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://github.com/ddgksf2013/Scripts/raw/master/xiaohongshu.js
- ❌ xiaohongshu.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://github.com/ddgksf2013/Scripts/raw/master/xiaohongshu.js
```
</details>

🩺 Shield模块: 健康检查通过（313103 条规则，12.7 MB）

✅ Shield 模块已写入，代理 48971 条，去广告 264132 条

## 🩺 规则源健康状态

<details>
<summary>展开查看各上游源健康状态（共 15 个源）</summary>

- ⚠️ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module
  - 成功 244 次，失败 1 次，连续失败 1 次
  - 最近成功: 2026-12-26 18:47:50
  - 最近失败: 2026-12-27 04:00:13 - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module

- ⚠️ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
  - 成功 244 次，失败 1 次，连续失败 1 次
  - 最近成功: 2026-12-26 18:47:57
  - 最近失败: 2026-12-27 04:00:23 - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module

- ⚠️ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
  - 成功 244 次，失败 1 次，连续失败 1 次
  - 最近成功: 2026-12-26 18:47:57
  - 最近失败: 2026-12-27 04:00:23 - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
  - 成功 245 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:24
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
  - 成功 245 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:25
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
  - 成功 245 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:26
  - 最近失败: 无 

- ⚠️ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
  - 成功 244 次，失败 1 次，连续失败 1 次
  - 最近成功: 2026-12-26 18:47:59
  - 最近失败: 2026-12-27 04:00:26 - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
  - 成功 245 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:26
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
  - 成功 84 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:24
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf
  - 成功 84 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:24
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
  - 成功 84 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:26
  - 最近失败: 无 

- ✅ https://yfamilys.com/module/AdBlock.module
  - 成功 32 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-11-30 06:37:18
  - 最近失败: 无 

- ✅ https://yfamilys.com/module/adultraplus.module
  - 成功 32 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-11-30 06:37:18
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/AdBlock.module
  - 成功 52 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 04:00:27
  - 最近失败: 无 

- ⚠️ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module
  - 成功 51 次，失败 1 次，连续失败 1 次
  - 最近成功: 2026-12-26 18:48:00
  - 最近失败: 2026-12-27 04:00:27 - 503 Server Error: Backend.max_conn reached for url: https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module

</details>

## 🔒 DNS 泄漏风险检测

### 🔴 高风险（89 条）

<details>
<summary>展开查看高风险详情</summary>

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,adcdownload.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,amp-api-edge-lb-cn.itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,amp-api-edge-lb.itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,app-site-association.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,appleid.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,bag-cdn.itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn-cn.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn-cn1.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn-cn2.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn-cn3.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn-cn4.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn1.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn2.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn3.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cdn4.apple-mapkit.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cds.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,certs-lb.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cl1-cdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cl2-cdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cl2.apple.com.edgekey.net.globalredir.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cl3-cdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cl4-cdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cl5-cdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,clientflow.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,configuration.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,crl-lb.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,cstat.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,dd-cdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,gsp4-cn.ls.apple.com.edgekey.net.globalredir.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,gspe19-2-cn-ssl.ls-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,gspe19-cn.ls-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,images.apple.com.edgekey.net.globalredir.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,inappcheck-cn.itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,inappcheck-lb.itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,init-p01md-lb.push-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,init-p01st-lb.push-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,init-s01st-lb.push-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,init.gc-lb.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,iphone-ld.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,is-ssl.mzstatic.com-cn-lb.itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,itunes-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,mensura.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,mesu-cdn.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,mesu-china.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,ml.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,oscdn.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,prod-support.apple-support.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,publicassets.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,shazam-insights.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,stocks-sparkline-lb.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,store.apple.com.edgekey.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,store.apple.com.edgekey.net.globalredir.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,store.storeimages.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,store.storeimages.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,support-china.apple-support.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,swcatalog-cdn.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,swdist.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,swscan-cdn.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,updates-http.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,updates-http.cdn-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,updates.cdn-apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,valid.origin-apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,weather-data.apple.com.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN,www.apple.com.edgekey.net.globalredir.akadns.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple-corer.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple110.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple114.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple17.club,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple4.us,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple523.club,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,apple886.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,applebl.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,applejp.cloud,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,applemei.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,applepopo.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,appletuan.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,applex.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,applezhang.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,badapple.pro,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,china-applefix.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,iappler.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,nnpurapple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,red-apple.net,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,redapplechina.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,simapple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,svip5-applefix.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

- **直连海外域名**
  直连规则包含海外域名: DOMAIN-SUFFIX,tuiapple.com,DIRECT，可能导致 DNS 查询在本地解析，暴露访问记录。

</details>

### 🟡 中风险（8 条）

<details>
<summary>展开查看中风险详情</summary>

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,104.18.0.0/15,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,143.198.200.27/32,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,159.89.204.203/32,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,172.64.0.0/13,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,24.199.123.28/32,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,45.76.214.191/32,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **代理规则使用 no-resolve**
  代理规则带 no-resolve: IP-CIDR,64.23.132.171/32,PROXY,no-resolve，该域名的 DNS 将在本地解析，可能泄漏。

- **dns-direct-system 开启**
  主配置中 dns-direct-system = true，直连域名将使用系统 DNS，可能造成 DNS 泄漏。建议改为 false。

</details>



---
