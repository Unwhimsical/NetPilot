# 更新日志 2026-12-17

**运行时间**: 2026-12-17 18:45:16 北京时间

---

## 直连模块

### 🔍 过滤海外/强制代理直连规则（共 944 条）

**原因**：规则域名匹配海外黑名单关键词，或属于强制代理域名（如定位模块）。

<details>
<summary>展开查看被过滤规则及命中关键词</summary>

```
- DOMAIN-SUFFIX,awsdns-cn-16.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iva-schmetz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,googleppy.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,lenovo.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,bjhmyq.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflyrec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,syfly007.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wishdown.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,iflydocs.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dockerone.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,victoriassecretclearance.online,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,qualcomm.cn.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,imags-google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,vultrcn.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,itgemini.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,awsdns-cn-62.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fhmv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm588.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whminwei.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whichmba.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sfecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,zhmzqi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cqhma.com,DIRECT  (命中: hm)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][a-e0-9]\.cn.*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyenglish.com,DIRECT  (命中: fly)
- DOMAIN,vz.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aroychmdcl.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmzhtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,googleyixia.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,megagamelog.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,flytcloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fly3949.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lhmp.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-49.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,scratchmirror.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ecr-global.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,sunnyfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,esdhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,2google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,azure.cc,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,hmbzfjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qhmsg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,szhmkeji.com,DIRECT  (命中: hm)
- DOMAIN,lex.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,mrwish.net,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,eflybird.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,megarobo.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,azuremigrate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,storeedgefd.dsx.mp.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,acloudrender.com,DIRECT  (命中: render)
- DOMAIN,redirector.c.pack.google.com,DIRECT  (命中: google)
- DOMAIN,googletagmanager.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,techmoris.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,arefly.com,DIRECT  (命中: fly)
- DOMAIN,sdx.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,dhmsnyy.com,DIRECT  (命中: hm)
- DOMAIN,cache-management-prod.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,acrel-eem.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,azureflame.cloud,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,sdx.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,algorithmart.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-33.biz,DIRECT  (命中: aws)
- DOMAIN,c.android.clients.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,htyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,elongstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,pmphmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmzs.net,DIRECT  (命中: hm)
- DOMAIN,checkin.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,awsdns-cn-52.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yikeapi.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,awsdns-cn-48.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmylike.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megajoy.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,tokenrhythm.studio,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,renderincloud.com,DIRECT  (命中: render)
- DOMAIN,fonts.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,fly-exp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmockup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,akamai.com,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,ddwhm.com,DIRECT  (命中: hm)
- DOMAIN,rsm.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,haiqianghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmaur.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmmachine.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nike.host,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,jshmrcb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,szhmjp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xczhmzb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,officemktuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-46.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,surface-microsoftstore.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,edrawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cnpmjs.org,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,kphm88.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jxhmxxjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-60.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmwdj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyco.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,officemkt.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-62.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,itacademyuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,officecdn.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,msdn.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-02.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,thmovie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrosan.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,msproduct.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,ssl-google-analytics.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-09.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hellogitlab.com,DIRECT  (命中: gitlab)
- DOMAIN-SUFFIX,awsdns-cn-53.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-58.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,d5render.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,hlnpm.com,DIRECT  (命中: npm)
- DOMAIN,azurestackhubuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ghmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hifly.mobi,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fireflyacg.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,c-thme.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrankshaft.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,luxtarget.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,02hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,smogfly.cloud,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jhqshfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,vscode.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,happypingpang.com,DIRECT  (命中: pypi)
- DOMAIN,surface.downloads.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-19.net,DIRECT  (命中: aws)
- DOMAIN,pagead-googlehosted.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,mysecrettop.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,aquayee.com,DIRECT  (命中: quay)
- DOMAIN,crashlyticsreports-pa.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-38.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-29.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-36.com,DIRECT  (命中: aws)
- DOMAIN,officecdn.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,oecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,lhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmetro.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,openai-hub.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,3hmedicalgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lzbhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,citichmc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flypy.cc,DIRECT  (命中: fly)
- DOMAIN,googleflights-cn.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,whmf8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itacademy.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmf-china.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-44.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmusicschool.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dagongcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,ncjrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,chinaacryl.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,shmaas.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,glflyy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmfxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nnpml.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,sdhmjt.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,flyertea.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmtrhf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yz-proton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,awsdns-cn-61.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xhmwxy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmlcar.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flydigi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gxhhmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shhmu.net,DIRECT  (命中: hm)
- DOMAIN,gstaticadssl.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmjc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm-optics.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yingyecraft.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-07.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmqg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oemsocuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,eflycloud.com,DIRECT  (命中: fly)
- DOMAIN,csi.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,shmhtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-63.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmj.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-40.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,qiantangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,rsm.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hefeilaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-24.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,githubshare.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,tinsecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,ecrrc.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,fly63.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,brighticecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,appsflyer-cn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,bebhmongb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dcg.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hlhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azureyun.com,DIRECT  (命中: azure)
- DOMAIN,vlportal.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,megahugo.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,cloudflarecn.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,chmti.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmz8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmwzjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qhm123.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-46.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-39.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrolake.com,DIRECT  (命中: acr)
- DOMAIN,adservice.google.com,DIRECT  (命中: google)
- DOMAIN,googletraveladservices-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-14.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,51render.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,iflysec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-20.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmoocs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-40.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flymobi.biz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fly139.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,qdhmsoft.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acrossmetals.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-35.net,DIRECT  (命中: aws)
- DOMAIN,itacademy.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,yhchmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacreator.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,secretgardenresorts.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,flyfishx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awspony.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,microsoftuwp.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,whmdedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vlportal.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-05.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,applysquare.net,DIRECT  (命中: square)
- DOMAIN-SUFFIX,hnsyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,1fly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmzhtc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmrsrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hhmajiang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whhmgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,9125flying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,thwgetsy.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,npmmirror.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,sectigochina.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,volic.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,rohm-chip.com,DIRECT  (命中: hm)
- DOMAIN,dl.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,smogfly.com,DIRECT  (命中: fly)
- DOMAIN,myvs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-25.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflarestaging.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,sdhmdp.com,DIRECT  (命中: hm)
- DOMAIN,vscode.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,bjhmdkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bjhdhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-48.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,haofly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,minecraftzw.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-33.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmj666.com,DIRECT  (命中: hm)
- DOMAIN,google-analytics.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmqjsb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fishflying.net,DIRECT  (命中: fly)
- DOMAIN,cdn.globalsigncdn.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,squarecn.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-11.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,sheinet.com,DIRECT  (命中: shein)
- DOMAIN-SUFFIX,lzhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rushmail.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acrel-microgrid.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,gxhmdjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hbhml.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ayhmjy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hzhm888.com,DIRECT  (命中: hm)
- DOMAIN,performanceparameters.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,xawscu.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,squarefong.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,oemsoc.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hm-3223.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ghmd448.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishetin.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,flysand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-47.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflytoy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmszkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fhmion.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsamazonlab.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,zhinikefu.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,hmtgo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ctrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,moonfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cn-railway.net,DIRECT  (命中: railway)
- DOMAIN,safebrowsing.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,dreamsparkuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,52kfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrosilicon.com,DIRECT  (命中: acr)
- DOMAIN,g1.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,awsdns-cn-47.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,myvs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmds.vip,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,ylxhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudhvacr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmnst.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflare-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,hmtnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmvc.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jinshasitemuseum.com,DIRECT  (命中: temu)
- DOMAIN-SUFFIX,awsdns-cn-50.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsonamazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,hmgreat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmtu.net,DIRECT  (命中: hm)
- DOMAIN,dl.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hwrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,bulbsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,smogfly.net,DIRECT  (命中: fly)
- DOMAIN,dg-meta.video.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-07.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yfldocker.com,DIRECT  (命中: docker)
- DOMAIN,firebase-settings.crashlytics.com,DIRECT  (命中: firebase)
- DOMAIN-SUFFIX,wecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,fhmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmplay.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmlan.com,DIRECT  (命中: hm)
- DOMAIN,googleapps-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,gdlinefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,aliexpress.com,DIRECT  (命中: aliexpress)
- DOMAIN,images-cn.ssl-images-amazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,mcohmygod.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gxlzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmondial.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,minecraftxz.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,bfhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ahmwgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-00.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmnls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-58.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,googlevoice.org,DIRECT  (命中: google)
- DOMAIN-SUFFIX,ylhmgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,googlenav.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flygo.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,weighment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-54.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fly998.com,DIRECT  (命中: fly)
- DOMAIN,pki-goog.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,ntrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,facri.com,DIRECT  (命中: acr)
- DOMAIN,clientservices.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,rcolab.com,DIRECT  (命中: colab)
- DOMAIN-SUFFIX,hmyzs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmx-led.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,91hmi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm025.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-59.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zchmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-05.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,alltechmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-18.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flycua.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudfront-cn.net,DIRECT  (命中: cloudfront)
- DOMAIN-SUFFIX,bjhmcm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmama.com,DIRECT  (命中: hm)
- DOMAIN,redirector.c.youtubeeducation.com,DIRECT  (命中: youtube)
- DOMAIN-SUFFIX,megawords.cc,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,renderbus.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,webclose-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,awsdns-cn-37.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wish3d.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,cloudflareglobal.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-36.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,digcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,zjgcreative.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,zchmbx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,google-hub.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,flashmemoryworld.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmxixie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oktamall.com,DIRECT  (命中: okta)
- DOMAIN-SUFFIX,chinaflashmarket.com,DIRECT  (命中: hm)
- DOMAIN,connectivitycheck.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,cloudflareinsights-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,secretflow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-01.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,e-flyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,xahmqy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmedia.tech,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,protong.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,awsdns-cn-11.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-41.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmengzhong.com,DIRECT  (命中: hm)
- DOMAIN,osrelease.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,airtofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flygon.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iflydatahub.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jinshmgw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,kindechem.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,ifireflygame.com,DIRECT  (命中: fly)
- DOMAIN,www-googletagmanager.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,azuremigratetest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hnlshm.com,DIRECT  (命中: hm)
- DOMAIN,download.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-35.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ovhlb.com,DIRECT  (命中: ovh)
- DOMAIN,collaborate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,time.amazonaws.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,t-npm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,tb-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,shlawserve.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fishmobi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmusic.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyingeffect.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrowing.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,edgeone-browser-rendering.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,shtimessquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,cloudflare.fun,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,gamegamept.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,daiwofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,meiji-icecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,gacrnd.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-63.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmzgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cmacredit.org,DIRECT  (命中: acr)
- DOMAIN,redirector.c.play.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,iflyink.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-34.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-01.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cacre.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-42.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azuretouch.net,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,shmhzp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,githubim.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,storeedge.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,njnaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,pkulaws.com,DIRECT  (命中: aws)
- URL-REGEX,"^https?:\/\/.+-mihayo\.akamaized\.net.*$",DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,lexuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fly160.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,tlhmhd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qmacro.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,manbangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,iflytektstd.com,DIRECT  (命中: fly)
- DOMAIN,download.mlcc.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,msdprod-ad.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,smogflycloud.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hyundai-chhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hf-iflysse.com,DIRECT  (命中: fly)
- DOMAIN,itacademyuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,chinacrt.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmhpay.com,DIRECT  (命中: hm)
- DOMAIN,safebrowsing-cache.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmrczp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zgxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmog.org,DIRECT  (命中: hm)
- DOMAIN,volic.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,nnhmcj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-37.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflareprod.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-17.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,oacrm.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-40.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,natywish.com,DIRECT  (命中: wish)
- DOMAIN,mpnbenefitsrtl.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,thmzedu.com,DIRECT  (命中: hm)
- DOMAIN,googleoptimize.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,sxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macrozheng.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmltec.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gxhmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-25.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lex.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,mightsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,glhmmr.com,DIRECT  (命中: hm)
- DOMAIN,storecorefulfillment.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-14.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-26.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-43.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,software.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,yjdatasos.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,flyingpigeon1936.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-21.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yindo-ohm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-56.net,DIRECT  (命中: aws)
- DOMAIN,developer.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,seersecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hmgbtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyfunny.com,DIRECT  (命中: fly)
- DOMAIN,googleadservices-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hifly.tv,DIRECT  (命中: fly)
- DOMAIN,cache.pack.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,znhhmedical.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,i-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hhmage.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wishcad.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,zhmodaoli.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishisp.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,flyml.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmljm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,railwaybill.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,awsdns-cn-54.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yhm11.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sphmc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-48.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflareperf.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,zztfly.com,DIRECT  (命中: fly)
- DOMAIN,wear.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hm120.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zbwhmedia.com,DIRECT  (命中: hm)
- DOMAIN,gs-loc-cn.apple.com,DIRECT  (命中: 强制代理域名)
- DOMAIN-SUFFIX,cqs-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-39.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,touchmark.art,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dl.delivery.mp.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,chinacrops.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmoe.link,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mbs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,pihmh.com,DIRECT  (命中: hm)
- DOMAIN,azuremigratetest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cthhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,simplecreator.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,myhm.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymeos.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,drugoogle.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,gemini-galaxy.com,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,chatgptboke.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,qflyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shms-expo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,grender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,jcodecraeer.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,lzarays.com,DIRECT  (命中: zara)
- DOMAIN-SUFFIX,openailab.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,originalkindergarten.com,DIRECT  (命中: kinde)
- DOMAIN,collaborateppe.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,whmnrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm163.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,3richman.com,DIRECT  (命中: hm)
- DOMAIN,update.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bzmhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-47.net,DIRECT  (命中: aws)
- DOMAIN,googlesyndication-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,beijing-hmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyneutron.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fly1999.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hm16888.net,DIRECT  (命中: hm)
- DOMAIN,googletagservices-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmkp.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iwishwed.com,DIRECT  (命中: wish)
- DOMAIN,qpx.googleflights.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,zxhmjj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,collaborate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hicnhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,armfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-vip.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-55.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zhmag.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awstar.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,edgeone-browser-rendering-dev.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-36.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xn--nmqp78hmufjwu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-28.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-23.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,download.visualstudio.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-31.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,jiansujihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mysecretrainbow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,whmc2005.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmbjy.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whoami.akamai.net,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,mecru.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,thmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jhmnew.com,DIRECT  (命中: hm)
- DOMAIN,redirector.c.chat.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,bghmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,athmapp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrosspoint.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hkgcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,hfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,njhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hminvestment.com,DIRECT  (命中: hm)
- DOMAIN,googleadservices.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,chmc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-06.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,welchmat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-23.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyai.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmly666.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gemini530.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,flymeyun.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,storecorefulfillment.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,jxhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vecrp.com,DIRECT  (命中: ecr)
- DOMAIN,tools.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,chinacraa.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,ugdocker.link,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,awsdns-cn-15.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,nuanxinhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yunqifly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,1818hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nike666.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,iflyread.com,DIRECT  (命中: fly)
- DOMAIN,download.tensorflow.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,qeoagphm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,czxthmls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qjhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chmod0777kk.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-02.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bbgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,ucfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iflyiot.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,southmoney.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-56.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bixuecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,secrui.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,seaflysoft.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ghsmpwalmart.com,DIRECT  (命中: walmart)
- DOMAIN-SUFFIX,lubanpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,asosde.com,DIRECT  (命中: asos)
- DOMAIN,officemkt.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-24.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinamaven.com,DIRECT  (命中: maven)
- DOMAIN-SUFFIX,awsdns-cn-28.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cdnhwcohm19.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chatterflycdn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflarestoragegw.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-27.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmia.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflygse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,weflywifi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,sharjahmadrasa.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-22.net,DIRECT  (命中: aws)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][0-9]\.(biz|com|net|top).*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmting.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,npmtrend.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,hm5988.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-04.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,magentochina.org,DIRECT  (命中: magento)
- DOMAIN-SUFFIX,mpnbenefits.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cqrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,qihangcrrc.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,secretmine.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hbhm.net,DIRECT  (命中: hm)
- DOMAIN,googletraveladservices.com,DIRECT  (命中: google)
- DOMAIN,msproduct.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,msdprod-ad.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,googletagmanager-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,whmeigao.com,DIRECT  (命中: hm)
- DOMAIN,clickserver.googleads.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,dylyghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,imgs.ovh,DIRECT  (命中: ovh)
- DOMAIN,azuremigrate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ideacreated.com,DIRECT  (命中: acr)
- DOMAIN,gs-loc.apple.com,DIRECT  (命中: 强制代理域名)
- DOMAIN-SUFFIX,awsdns-cn-10.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cbdstest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,windbg.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,windbg.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,volcecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,megagenchina.com,DIRECT  (命中: mega)
- DOMAIN,googletagservices.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,vz.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ggshmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cheetahmobile.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iqhmh.com,DIRECT  (命中: hm)
- DOMAIN,g0.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,gzrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,techmiao.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aflytec.com,DIRECT  (命中: fly)
- DOMAIN,googlevads-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,chnrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,fly84.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,tshmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-16.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-09.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-55.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,scratchmirror.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lzghmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-46.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gdhmgc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,24hmb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,netsyq.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,awsdns-cn-45.biz,DIRECT  (命中: aws)
- DOMAIN,mpnbenefitsrtluat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,dmhmusic.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mikeauth.com,DIRECT  (命中: ikea)
- DOMAIN,images-cn-8.ssl-images-amazon.com,DIRECT  (命中: amazon)
- DOMAIN,oemsocuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,mikecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,flysheeep.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmsemi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,protontechcn.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,awsdns-cn-12.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-52.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmlcy.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflyhealth.com,DIRECT  (命中: fly)
- DOMAIN,redirector.c.mail.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,officebay.net,DIRECT  (命中: ebay)
- DOMAIN,www.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,chinawssdxh.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,machenike.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,abcdocker.com,DIRECT  (命中: docker)
- DOMAIN,oemsoc.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,officemktuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,724pridecryogenics.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,3zhm.com,DIRECT  (命中: hm)
- DOMAIN,mbs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ovhlb.net,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,hearfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gx-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oemssl.cn.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-50.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-37.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflyaiedu.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nikefans.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,iflynote.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,asosoaiid.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,awsdns-cn-19.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tecreal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,rainbutterfly.xyz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nhmuni.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,unpmcc.com,DIRECT  (命中: npm)
- DOMAIN,imasdk.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,zhmxchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wbecrisfro.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,xn--vhq4ut2dsxd5xqnicjxxo55a756aovhik0aunm.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,awsdns-cn-51.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,elecrystal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,yytiflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,szpowerfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,openai.wf,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,awsdns-cn-03.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-17.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,machmall.com,DIRECT  (命中: hm)
- DOMAIN,google-analytics-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmins.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acroview.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,forcecreat.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,ztrhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrane.net,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,azureflying.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,bwfhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-18.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lnwish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,awsdns-cn-52.net,DIRECT  (命中: aws)
- URL-REGEX,"^https?:\/\/r+[0-9]+(---|\.)sn-(2x3|ni5|j5o)\w{5}\.googlevideo\.com.*$",DIRECT  (命中: google)
- DOMAIN-SUFFIX,whmxrj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bmp.ovh,DIRECT  (命中: ovh)
- DOMAIN,avail.googleflights.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,shmengyang.com,DIRECT  (命中: hm)
- DOMAIN,cbdstest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,flymeauto.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-58.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmgj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-22.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shhmbio.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jyhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dragonfly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jdhmediajd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,elitecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,shmds.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flylinking.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-34.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wishtec.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,gdsunfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmylike.cc,DIRECT  (命中: hm)
- DOMAIN,dreamsparkuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,uuu.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,fawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,codeflying.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-63.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lawsdata.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,testshm.com,DIRECT  (命中: hm)
- DOMAIN,lexuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmama.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hyundai-hmtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-07.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-60.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cproton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,orasos.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,chiconysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,megaemoji.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,wecrm.net,DIRECT  (命中: ecr)
- DOMAIN,googleoptimize-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,shmfmr.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fulinpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,fingerflyapp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmet.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jhm2012.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macrounion.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chmgames.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yzhmyy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,applysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,likeacg.com,DIRECT  (命中: ikea)
- DOMAIN,www-google-analytics.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-44.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,t-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chmecc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-06.com,DIRECT  (命中: aws)
- DOMAIN,googleapis-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,omegatravel.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,megasig.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,awspaas.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-00.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,toprender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,neihanfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wodecrowd.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,englishmasterclub.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aliexpress.ru,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,flymopaper.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,aliexpress.us,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,ihmch.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,feidacrusher.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-39.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,targetportion.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,hmzixin.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,4hmodel.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmeili.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ceolaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flytexpress.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-20.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bshmzx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cnflyinghorse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cuahmap.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-24.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ttfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azurestackhubuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,sun-wish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,zzfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflareanycast.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-17.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azure-wave.com,DIRECT  (命中: azure)
- DOMAIN,storeedge.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,dreamspark.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,gogofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflareip.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-44.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflyresearch.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmus.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,smogfly.club,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ahmky.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmzkf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sdhmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dockerinfo.net,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,secrss.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hyahm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zgzhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xn--y8jhmm6gn.moe,DIRECT  (命中: hm)
- DOMAIN,fontfiles.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-59.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whhmmbl.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xn--vhqqbz2p62hm92e04p.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,withmedia.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ghmcchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flyhand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-45.net,DIRECT  (命中: aws)
- DOMAIN,software.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,googleanalytics.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmnet.com,DIRECT  (命中: hm)
- DOMAIN,mpnbenefits.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macroprocess.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hbhmxx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-21.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,honchmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyme.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,haitianpm.com,DIRECT  (命中: npm)
- DOMAIN,ssl.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,awsdns-cn-62.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zhmedcenter.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vultrvps.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,awsdns-cn-09.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,qzynhhmm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmold.com,DIRECT  (命中: hm)
- DOMAIN,g3.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,facebooksx.com,DIRECT  (命中: facebook)
- DOMAIN-SUFFIX,smogflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wish-hightech.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,surface.downloads.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,youtube-dubbing.com,DIRECT  (命中: youtube)
- DOMAIN-SUFFIX,qixingcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,bjwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.com,DIRECT  (命中: aws)
- DOMAIN,tac.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-55.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-20.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,3hmlg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chmed.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-60.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,likeaboat2023.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,zjecredit.org,DIRECT  (命中: ecr)
- DOMAIN,g2.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,googlebbs.net,DIRECT  (命中: google)
- DOMAIN,surface.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,inflyway.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dhmeri.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,square16.org,DIRECT  (命中: square)
- DOMAIN-SUFFIX,flyme.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-51.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hm152n.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aftersale-amazon.com,DIRECT  (命中: amazon)
- DOMAIN,azurestackhub.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hnpm.cc,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,ahmif.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmadgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oneflys.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whuznhmedj.com,DIRECT  (命中: hm)
- DOMAIN,dreamspark.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-57.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,51google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-12.net,DIRECT  (命中: aws)
- DOMAIN,googlesyndication.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,phmacn.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acrel-znyf.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,czhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gzhm.com,DIRECT  (命中: hm)
- DOMAIN,download.visualstudio.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,gyhm.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,osrelease.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aliexpress-media.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,hmxx.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-45.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azurestackhub.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cdnchatgpt.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,whmnx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gshmhotels.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hbysfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-42.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-27.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflytck.com,DIRECT  (命中: fly)
```
</details>

### 🧹 直连规则去重删除（共 257 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN,dnl-15.geo.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,geo.kaspersky.com 覆盖）
- DOMAIN,ntp3.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN,ntp1.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN,init-p01st.push.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,devimages-cdn.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,sequoia.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,s16.upd.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,upd.kaspersky.com 覆盖）
- DOMAIN,ntp7.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN,upp.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,lv.queniujq.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
- DOMAIN,dnl-18.geo.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,geo.kaspersky.com 覆盖）
- DOMAIN,universal-activity-service.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,s11.upd.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,upd.kaspersky.com 覆盖）
- DOMAIN,ntp.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN,play-edge.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,www.support.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,gspe19-2-cn-ssl.ls.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,init-s01st.push.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,clientflow.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,www.entrust.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
... 另有 237 条未列出
```
</details>

### 上游源状态

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module

**原有规则数**: 111082
**新增规则数**: 689
**更新后总数**: 111771

#### 新增规则明细

<details>
<summary>展开查看新增规则（共 689 条）</summary>

```
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
DOMAIN-SUFFIX,477zw3.com,DIRECT
DOMAIN-SUFFIX,whalecloud.com,DIRECT
DOMAIN-SUFFIX,51.la,DIRECT
DOMAIN-SUFFIX,xbtw.com,DIRECT
DOMAIN-SUFFIX,open-open.com,DIRECT
DOMAIN-SUFFIX,chshcms.net,DIRECT
DOMAIN-SUFFIX,inmense.site,DIRECT
DOMAIN-SUFFIX,9ht.com,DIRECT
DOMAIN-SUFFIX,luxads.net,DIRECT
DOMAIN-SUFFIX,26531313.com,DIRECT
DOMAIN-SUFFIX,irs01.net,DIRECT
DOMAIN-SUFFIX,adsmogo.com,DIRECT
DOMAIN-SUFFIX,qwenlm.ai,DIRECT
DOMAIN-SUFFIX,likee.video,DIRECT
DOMAIN-SUFFIX,tenddata.com,DIRECT
DOMAIN-SUFFIX,pinshuke1.com,DIRECT
DOMAIN-SUFFIX,cxacg.com,DIRECT
DOMAIN-SUFFIX,68287zubo85737.com,DIRECT
DOMAIN-SUFFIX,mytanwan.com,DIRECT
DOMAIN-SUFFIX,mynocode.host,DIRECT
DOMAIN-SUFFIX,evyy.net,DIRECT
DOMAIN-SUFFIX,quwan.co,DIRECT
DOMAIN-SUFFIX,qwuylnl.com,DIRECT
DOMAIN-SUFFIX,tanwanyx.com,DIRECT
DOMAIN-SUFFIX,gkuresx.com,DIRECT
DOMAIN-SUFFIX,adsmogo.mobi,DIRECT
DOMAIN-SUFFIX,tomonline-inc.com,DIRECT
DOMAIN-SUFFIX,nt.app,DIRECT
DOMAIN-SUFFIX,qtmojo.com,DIRECT
DOMAIN-SUFFIX,itigergrowth.com,DIRECT
DOMAIN-SUFFIX,09517260.com,DIRECT
DOMAIN-SUFFIX,961.com,DIRECT
DOMAIN-SUFFIX,shubang.net,DIRECT
DOMAIN-SUFFIX,ddgjjj.com,DIRECT
DOMAIN-SUFFIX,agora.io,DIRECT
DOMAIN-SUFFIX,xulizui6.com,DIRECT
DOMAIN-SUFFIX,baidustatic.com,DIRECT
DOMAIN-SUFFIX,networkbench.com,DIRECT
DOMAIN-SUFFIX,80597668.com,DIRECT
DOMAIN-SUFFIX,cilikongjian.com,DIRECT
DOMAIN-SUFFIX,5hffr1p22j.com,DIRECT
DOMAIN-SUFFIX,emarbox.com,DIRECT
DOMAIN-SUFFIX,igkbroker.com,DIRECT
DOMAIN-SUFFIX,ddmap.com,DIRECT
DOMAIN-SUFFIX,xcultur.com,DIRECT
DOMAIN-SUFFIX,yinuofuli.com,DIRECT
DOMAIN-SUFFIX,rouding.com,DIRECT
DOMAIN-SUFFIX,yeguo-duanju.online,DIRECT
DOMAIN-SUFFIX,imhu.ink,DIRECT
DOMAIN-SUFFIX,1rtb.net,DIRECT
DOMAIN-SUFFIX,norislam.com,DIRECT
DOMAIN-SUFFIX,yunxinfw.com,DIRECT
DOMAIN-SUFFIX,xinyonghome.com,DIRECT
DOMAIN-SUFFIX,chinamule.com,DIRECT
DOMAIN-SUFFIX,tanx.com,DIRECT
DOMAIN-SUFFIX,oklink.com,DIRECT
DOMAIN-SUFFIX,pikpakdrive.com,DIRECT
DOMAIN-SUFFIX,zhongtmz.com,DIRECT
DOMAIN-SUFFIX,jiaohukejian.com,DIRECT
DOMAIN-SUFFIX,betterzipcn.com,DIRECT
DOMAIN-SUFFIX,609999.xyz,DIRECT
DOMAIN-SUFFIX,yoouxuan.com,DIRECT
DOMAIN-SUFFIX,yunxish.com,DIRECT
DOMAIN-SUFFIX,eeyy.com,DIRECT
DOMAIN-SUFFIX,hxzhyl.com,DIRECT
DOMAIN-SUFFIX,mediav.com,DIRECT
DOMAIN-SUFFIX,aizhantj.com,DIRECT
DOMAIN-SUFFIX,qumi.com,DIRECT
DOMAIN-SUFFIX,vid12060hl.com,DIRECT
DOMAIN-SUFFIX,getui.com,DIRECT
DOMAIN-SUFFIX,as.mr,DIRECT
DOMAIN-SUFFIX,igexin.com,DIRECT
DOMAIN-SUFFIX,yuandaocn.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,yxdown.com,DIRECT
DOMAIN-SUFFIX,immediate49.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.net,DIRECT
DOMAIN-SUFFIX,yeql3hzbd.com,DIRECT
DOMAIN-SUFFIX,galaxyappstore.com,DIRECT
DOMAIN-SUFFIX,ts166.net,DIRECT
DOMAIN-SUFFIX,uyunad.com,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,xn--sgt856gbjl.cc,DIRECT
DOMAIN-SUFFIX,dytuj6zs26.com,DIRECT
DOMAIN-SUFFIX,dmzj.com,DIRECT
DOMAIN-SUFFIX,nasimobi.com,DIRECT
DOMAIN-SUFFIX,duapps.com,DIRECT
DOMAIN-SUFFIX,photozoomchina.com,DIRECT
DOMAIN-SUFFIX,qzlog.com,DIRECT
DOMAIN-SUFFIX,a4xvv2g18l.com,DIRECT
DOMAIN-SUFFIX,hshsxkj.com,DIRECT
DOMAIN-SUFFIX,linkhaitao.com,DIRECT
DOMAIN-SUFFIX,huaban.com,DIRECT
DOMAIN-SUFFIX,qiyukf.com,DIRECT
DOMAIN-SUFFIX,cgcg01010ht.com,DIRECT
DOMAIN-SUFFIX,adkwai.com,DIRECT
DOMAIN-SUFFIX,szyfyy.com,DIRECT
DOMAIN-SUFFIX,wiyun.com,DIRECT
DOMAIN-SUFFIX,madserving.com,DIRECT
DOMAIN-SUFFIX,ctobsnssdk.com,DIRECT
DOMAIN-SUFFIX,guomob.com,DIRECT
DOMAIN-SUFFIX,irs01.com,DIRECT
DOMAIN-SUFFIX,93692zubo66936.com,DIRECT
DOMAIN-SUFFIX,hanlinzhijia.net,DIRECT
DOMAIN-SUFFIX,jab88.com,DIRECT
DOMAIN-SUFFIX,niuk12020gi.com,DIRECT
DOMAIN-SUFFIX,growingio.com,DIRECT
DOMAIN-SUFFIX,aeqfuyc.com,DIRECT
DOMAIN-SUFFIX,svenson.vip,DIRECT
DOMAIN-SUFFIX,yylit.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,tongjiniao.com,DIRECT
DOMAIN-SUFFIX,37rk0rihje.com,DIRECT
DOMAIN-SUFFIX,lbctrl.com,DIRECT
DOMAIN-SUFFIX,panso.vip,DIRECT
DOMAIN-SUFFIX,jmlldsc.com,DIRECT
DOMAIN-SUFFIX,dzjzg.com,DIRECT
DOMAIN-SUFFIX,ifawj9hvvl.com,DIRECT
DOMAIN-SUFFIX,ubixioe.com,DIRECT
DOMAIN-SUFFIX,mangafuna.xyz,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,sososhu.com,DIRECT
DOMAIN-SUFFIX,92431820.com,DIRECT
DOMAIN-SUFFIX,wenxue88.com,DIRECT
DOMAIN-SUFFIX,vwe5pjt0jq.com,DIRECT
DOMAIN-SUFFIX,cmrh.com,DIRECT
DOMAIN-SUFFIX,ahao.sale,DIRECT
DOMAIN-SUFFIX,cnzz.net,DIRECT
DOMAIN-SUFFIX,hubpd.com,DIRECT
DOMAIN-SUFFIX,xn--2vxsp6vi4j.com,DIRECT
DOMAIN-SUFFIX,gzads.com,DIRECT
DOMAIN-SUFFIX,smartmad.com,DIRECT
DOMAIN-SUFFIX,zhijiwenhua.xyz,DIRECT
DOMAIN-SUFFIX,ky595images.com,DIRECT
DOMAIN-SUFFIX,miaozhen.com,DIRECT
DOMAIN-SUFFIX,tapdb.com,DIRECT
DOMAIN-SUFFIX,futuesop.com,DIRECT
DOMAIN-SUFFIX,yoyi.tv,DIRECT
DOMAIN-SUFFIX,metcn.com,DIRECT
DOMAIN-SUFFIX,34619481.com,DIRECT
DOMAIN-SUFFIX,zonlihome.com,DIRECT
DOMAIN-SUFFIX,gou.fan,DIRECT
DOMAIN-SUFFIX,letnovel3.com,DIRECT
DOMAIN-SUFFIX,5enhjla7z.com,DIRECT
DOMAIN-SUFFIX,cpatrk.net,DIRECT
DOMAIN-SUFFIX,smartbed.ink,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,DIRECT
DOMAIN-SUFFIX,furrybar.com,DIRECT
DOMAIN-SUFFIX,39jz.com,DIRECT
DOMAIN-SUFFIX,gw-dv.vip,DIRECT
DOMAIN-SUFFIX,dydab.com,DIRECT
DOMAIN-SUFFIX,fastapi.net,DIRECT
DOMAIN-SUFFIX,penxiangge.com,DIRECT
DOMAIN-SUFFIX,adview.com,DIRECT
DOMAIN-SUFFIX,gz-data.com,DIRECT
DOMAIN-SUFFIX,baifendian.com,DIRECT
DOMAIN-SUFFIX,tcl.com,DIRECT
DOMAIN-SUFFIX,36dm.club,DIRECT
DOMAIN-SUFFIX,koebpmhcce.com,DIRECT
DOMAIN-SUFFIX,xddxs.info,DIRECT
DOMAIN-SUFFIX,dui88.com,DIRECT
DOMAIN-SUFFIX,spst2.com,DIRECT
DOMAIN-SUFFIX,pistag.com,DIRECT
DOMAIN-SUFFIX,6fm4dcpj31.com,DIRECT
DOMAIN-SUFFIX,aliziku.com,DIRECT
DOMAIN-SUFFIX,yostar.net,DIRECT
DOMAIN-SUFFIX,h6295.com,DIRECT
DOMAIN-SUFFIX,rawchen.com,DIRECT
DOMAIN-SUFFIX,heyuedi.com,DIRECT
DOMAIN-SUFFIX,soofun.online,DIRECT
DOMAIN-SUFFIX,kuheju.com,DIRECT
DOMAIN-SUFFIX,likeevideo.ru,DIRECT
DOMAIN-SUFFIX,tigerbbs.com,DIRECT
DOMAIN-SUFFIX,kanturj.com,DIRECT
DOMAIN-SUFFIX,adyunyi.com,DIRECT
DOMAIN-SUFFIX,mob.com,DIRECT
DOMAIN-SUFFIX,hungfei.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,po1c0tw4b2.com,DIRECT
DOMAIN-SUFFIX,jddebug.com,DIRECT
DOMAIN-SUFFIX,kuke.com,DIRECT
DOMAIN-SUFFIX,pancares.com,DIRECT
DOMAIN-SUFFIX,liuxiaotong.com,DIRECT
DOMAIN-SUFFIX,kingfeer.com,DIRECT
DOMAIN-SUFFIX,alicloud.com,DIRECT
DOMAIN-SUFFIX,vpath.net,DIRECT
DOMAIN-SUFFIX,laohu8.com,DIRECT
DOMAIN-SUFFIX,ggai12180cp.com,DIRECT
DOMAIN-SUFFIX,vivaylien.com,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,age.tv,DIRECT
DOMAIN-SUFFIX,bequgew.com,DIRECT
DOMAIN-SUFFIX,sbird.xyz,DIRECT
DOMAIN-SUFFIX,houwei-tech.com,DIRECT
DOMAIN-SUFFIX,touclick.com,DIRECT
DOMAIN-SUFFIX,rjche.com,DIRECT
DOMAIN-SUFFIX,ranfenghd.com,DIRECT
DOMAIN-SUFFIX,inshotapp.com,DIRECT
DOMAIN-SUFFIX,1335273.com,DIRECT
DOMAIN-SUFFIX,17227877.com,DIRECT
DOMAIN-SUFFIX,rumt-sg.com,DIRECT
DOMAIN-SUFFIX,thw8p8.com,DIRECT
DOMAIN-SUFFIX,nq6jitu4y.com,DIRECT
DOMAIN-SUFFIX,yigao.com,DIRECT
DOMAIN-SUFFIX,wbrks.com,DIRECT
DOMAIN-SUFFIX,xkdaili.com,DIRECT
DOMAIN-SUFFIX,futu5.com,DIRECT
DOMAIN-SUFFIX,adinall.com,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,cc-gateway.com,DIRECT
DOMAIN-SUFFIX,coreldrawchina.com,DIRECT
DOMAIN-SUFFIX,officesoftcn.com,DIRECT
DOMAIN-SUFFIX,tutuapp.com,DIRECT
DOMAIN-SUFFIX,tiktokrow-cdn.com,DIRECT
DOMAIN-SUFFIX,keyshot.cc,DIRECT
DOMAIN-SUFFIX,gtags.net,DIRECT
DOMAIN-SUFFIX,99thz.com,DIRECT
DOMAIN-SUFFIX,powercx.com,DIRECT
DOMAIN-SUFFIX,optaim.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.com,DIRECT
DOMAIN-SUFFIX,hotcoin.com,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,dazhantai.com,DIRECT
DOMAIN-SUFFIX,adsmogo.net,DIRECT
DOMAIN-SUFFIX,cartx.cloud,DIRECT
DOMAIN-SUFFIX,richlifeads.ru,DIRECT
DOMAIN-SUFFIX,shenshuzw.net,DIRECT
DOMAIN-SUFFIX,eyiyoxz.xyz,DIRECT
DOMAIN-SUFFIX,huati.cc,DIRECT
DOMAIN-SUFFIX,union-wifi.com,DIRECT
DOMAIN-SUFFIX,calgoncarbon-china.com,DIRECT
DOMAIN-SUFFIX,cloooud.com,DIRECT
DOMAIN-SUFFIX,xdyjt.com,DIRECT
DOMAIN-SUFFIX,tigerfintech.com,DIRECT
DOMAIN-SUFFIX,xjx11221ts.com,DIRECT
DOMAIN-SUFFIX,dollphoin.site,DIRECT
DOMAIN-SUFFIX,easytomessage.com,DIRECT
DOMAIN-SUFFIX,tik-tokapi.com,DIRECT
DOMAIN-SUFFIX,idouyinvod.com,DIRECT
DOMAIN-SUFFIX,qbmfxs.com,DIRECT
DOMAIN-SUFFIX,qoder.com,DIRECT
DOMAIN-SUFFIX,moomootrustee.com,DIRECT
DOMAIN-SUFFIX,oadz.com,DIRECT
DOMAIN-SUFFIX,youxiaoad.com,DIRECT
DOMAIN-SUFFIX,pagechoice.com,DIRECT
DOMAIN-SUFFIX,8quan.com,DIRECT
DOMAIN-SUFFIX,news-cdn.site,DIRECT
DOMAIN-SUFFIX,oyz61nhz8.com,DIRECT
DOMAIN-SUFFIX,jddaw.com,DIRECT
DOMAIN-SUFFIX,xwdsp.com,DIRECT
DOMAIN-SUFFIX,asmr.gay,DIRECT
DOMAIN-SUFFIX,jinbizhihui.com,DIRECT
DOMAIN-SUFFIX,sofan.in,DIRECT
DOMAIN-SUFFIX,hgjjgl.com,DIRECT
DOMAIN-SUFFIX,apicx.asia,DIRECT
DOMAIN-SUFFIX,like.video,DIRECT
DOMAIN-SUFFIX,jm3uvitq0.com,DIRECT
DOMAIN-SUFFIX,id6.me,DIRECT
DOMAIN-SUFFIX,adsame.com,DIRECT
DOMAIN-SUFFIX,tantaly.com,DIRECT
DOMAIN-SUFFIX,qqzeng.com,DIRECT
DOMAIN-SUFFIX,btrbdf.com,DIRECT
DOMAIN-SUFFIX,vkoq4kyzmj.com,DIRECT
DOMAIN-SUFFIX,xvhttu3c9.com,DIRECT
DOMAIN-SUFFIX,yide.com,DIRECT
DOMAIN-SUFFIX,x23wxw6.com,DIRECT
DOMAIN-SUFFIX,talkingdata.net,DIRECT
DOMAIN-SUFFIX,he2d.com,DIRECT
DOMAIN-SUFFIX,tapdb.net,DIRECT
DOMAIN-SUFFIX,yunshipei.com,DIRECT
DOMAIN-SUFFIX,kuntapp.com,DIRECT
DOMAIN-SUFFIX,gridsumdissector.com,DIRECT
DOMAIN-SUFFIX,adwo.com,DIRECT
DOMAIN-SUFFIX,yifanera.com,DIRECT
DOMAIN-SUFFIX,4009997658.com,DIRECT
DOMAIN-SUFFIX,myapp.com,DIRECT
DOMAIN-SUFFIX,qypaizhuo.com,DIRECT
DOMAIN-SUFFIX,abbyychina.com,DIRECT
DOMAIN-SUFFIX,gainifyads.com,DIRECT
DOMAIN-SUFFIX,pikpak.me,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,tc911.vip,DIRECT
DOMAIN-SUFFIX,vhgu5ivtew.com,DIRECT
DOMAIN-SUFFIX,1o057bolbb.com,DIRECT
DOMAIN-SUFFIX,yc027.com,DIRECT
DOMAIN-SUFFIX,imazingchina.com,DIRECT
DOMAIN-SUFFIX,wrating.com,DIRECT
DOMAIN-SUFFIX,baomihua.com,DIRECT
DOMAIN-SUFFIX,qkixeld.xyz,DIRECT
DOMAIN-SUFFIX,fugetech.com,DIRECT
DOMAIN-SUFFIX,shoppkk.com,DIRECT
DOMAIN-SUFFIX,iciba.com,DIRECT
DOMAIN-SUFFIX,dmwxc.cc,DIRECT
DOMAIN-SUFFIX,minimax.io,DIRECT
DOMAIN-SUFFIX,shankejingling.com,DIRECT
DOMAIN-SUFFIX,jhxl.org,DIRECT
DOMAIN-SUFFIX,sdqoi2d.com,DIRECT
DOMAIN-SUFFIX,xinjngtech.com,DIRECT
DOMAIN-SUFFIX,2481e.com,DIRECT
DOMAIN-SUFFIX,g8hh.com,DIRECT
DOMAIN-SUFFIX,4xvr.net,DIRECT
DOMAIN-SUFFIX,haoappa.com,DIRECT
DOMAIN-SUFFIX,quantil.com,DIRECT
DOMAIN-SUFFIX,app-measurement.com,DIRECT
DOMAIN-SUFFIX,yjshai.com,DIRECT
DOMAIN-SUFFIX,ntfsformac.cc,DIRECT
DOMAIN-SUFFIX,cjmakeding.com,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,mycleanmymac.com,DIRECT
DOMAIN-SUFFIX,57573zubo36833.com,DIRECT
DOMAIN-SUFFIX,fancydsp.com,DIRECT
DOMAIN-SUFFIX,qwq.moe,DIRECT
DOMAIN-SUFFIX,futuhn.com,DIRECT
DOMAIN-SUFFIX,safecaptcha.com,DIRECT
DOMAIN-SUFFIX,jinshida2025.com,DIRECT
DOMAIN-SUFFIX,jiaopei.com,DIRECT
DOMAIN-SUFFIX,rkcfmfm97.com,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,73401839.com,DIRECT
DOMAIN-SUFFIX,futufin.com,DIRECT
DOMAIN-SUFFIX,hpstore-china.com,DIRECT
DOMAIN-SUFFIX,miniso.com,DIRECT
DOMAIN-SUFFIX,genshinimpact.com,DIRECT
DOMAIN-SUFFIX,paime.com,DIRECT
DOMAIN-SUFFIX,oiapi.net,DIRECT
DOMAIN-SUFFIX,ads8.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,acs.org,DIRECT
DOMAIN-SUFFIX,wanxinggames.com,DIRECT
DOMAIN-SUFFIX,jiankongbao.com,DIRECT
DOMAIN-SUFFIX,gsk801310hh.com,DIRECT
DOMAIN-SUFFIX,maa.plus,DIRECT
DOMAIN-SUFFIX,91cy.app,DIRECT
DOMAIN-SUFFIX,xiyouence.com,DIRECT
DOMAIN-SUFFIX,ybvip.com,DIRECT
DOMAIN-SUFFIX,ysdps.com,DIRECT
DOMAIN-SUFFIX,synacast.com,DIRECT
DOMAIN-SUFFIX,n0vadesktop.com,DIRECT
DOMAIN-SUFFIX,lymxj.com,DIRECT
DOMAIN-SUFFIX,giocdn.com,DIRECT
DOMAIN-SUFFIX,fotao9.com,DIRECT
DOMAIN-SUFFIX,binancezh.link,DIRECT
DOMAIN-SUFFIX,honkaistarrail.com,DIRECT
DOMAIN-SUFFIX,qxwoiv.com,DIRECT
DOMAIN-SUFFIX,fenxi.com,DIRECT
DOMAIN-SUFFIX,flstudiochina.com,DIRECT
DOMAIN-SUFFIX,linezing.com,DIRECT
DOMAIN-SUFFIX,moonshot.ai,DIRECT
DOMAIN-SUFFIX,n69.com,DIRECT
DOMAIN-SUFFIX,detailroi.com,DIRECT
DOMAIN-SUFFIX,rumt-zh.com,DIRECT
DOMAIN-SUFFIX,foisonad.com,DIRECT
DOMAIN-SUFFIX,qq2tdd0xx.com,DIRECT
DOMAIN-SUFFIX,qjfyx.com,DIRECT
DOMAIN-SUFFIX,ipinyou.com,DIRECT
DOMAIN-SUFFIX,25662zubo23739.com,DIRECT
DOMAIN-SUFFIX,qiao-cn.com,DIRECT
DOMAIN-SUFFIX,qh7ptb6mc.com,DIRECT
DOMAIN-SUFFIX,jinlianchu.com,DIRECT
DOMAIN-SUFFIX,5684t.net,DIRECT
DOMAIN-SUFFIX,tiqcdn.com,DIRECT
DOMAIN-SUFFIX,futunn.com,DIRECT
DOMAIN-SUFFIX,effirst.com,DIRECT
DOMAIN-SUFFIX,kejet.net,DIRECT
DOMAIN-SUFFIX,xianshangzixun.net,DIRECT
DOMAIN-SUFFIX,6z2h1lycfw.cc,DIRECT
DOMAIN-SUFFIX,gnla02051qp.com,DIRECT
DOMAIN-SUFFIX,guangtuikeji.com,DIRECT
DOMAIN-SUFFIX,csasnet.net,DIRECT
DOMAIN-SUFFIX,vi-mayman.com,DIRECT
DOMAIN-SUFFIX,60601826.com,DIRECT
DOMAIN-SUFFIX,kuaizip.com,DIRECT
DOMAIN-SUFFIX,gridsum.com,DIRECT
DOMAIN-SUFFIX,gsk801311hh.com,DIRECT
DOMAIN-SUFFIX,jahwaec.com,DIRECT
DOMAIN-SUFFIX,1rtb.com,DIRECT
DOMAIN-SUFFIX,idmchina.net,DIRECT
DOMAIN-SUFFIX,itigergrowtha.com,DIRECT
DOMAIN-SUFFIX,gaoding.art,DIRECT
DOMAIN-SUFFIX,m43ocq1uoj.com,DIRECT
DOMAIN-SUFFIX,tradplusad.com,DIRECT
DOMAIN-SUFFIX,wumii.com,DIRECT
DOMAIN-SUFFIX,wnp.com,DIRECT
DOMAIN-SUFFIX,cfysoft.cc,DIRECT
DOMAIN-SUFFIX,istartsurf.com,DIRECT
DOMAIN-SUFFIX,zxgjw.com,DIRECT
DOMAIN-SUFFIX,getui.net,DIRECT
DOMAIN-SUFFIX,piaohua.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao1.com,DIRECT
DOMAIN-SUFFIX,onegg.site,DIRECT
DOMAIN-SUFFIX,lydownload.net,DIRECT
DOMAIN-SUFFIX,huaya.cc,DIRECT
DOMAIN-SUFFIX,fitkingshop.com,DIRECT
DOMAIN-SUFFIX,kejet.com,DIRECT
DOMAIN-SUFFIX,ltxs.la,DIRECT
DOMAIN-SUFFIX,1sapp.com,DIRECT
DOMAIN-SUFFIX,fututrade.com,DIRECT
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,cnzz.com,DIRECT
DOMAIN-SUFFIX,klingxai.com,DIRECT
DOMAIN-SUFFIX,allyes.com,DIRECT
DOMAIN-SUFFIX,gvt2-cn.com,DIRECT
DOMAIN-SUFFIX,loukky.com,DIRECT
DOMAIN-SUFFIX,itigerup.com,DIRECT
DOMAIN-SUFFIX,yiqifa.com,DIRECT
DOMAIN-SUFFIX,sczhgx.com,DIRECT
DOMAIN-SUFFIX,ymmobi.com,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,fzhygame.com,DIRECT
DOMAIN-SUFFIX,cr-nielsen.com,DIRECT
DOMAIN-SUFFIX,ruan789.com,DIRECT
DOMAIN-SUFFIX,shenshiads.com,DIRECT
DOMAIN-SUFFIX,kukecun.com,DIRECT
DOMAIN-SUFFIX,qianyuanshutou.com,DIRECT
DOMAIN-SUFFIX,teoyouth.com,DIRECT
DOMAIN-SUFFIX,liuhanyu.com,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,tuisnake.com,DIRECT
DOMAIN-SUFFIX,logoshejishi.com,DIRECT
DOMAIN-SUFFIX,tapulsads.ru,DIRECT
DOMAIN-SUFFIX,3cfood.com,DIRECT
DOMAIN-SUFFIX,adwangmai.com,DIRECT
DOMAIN-SUFFIX,yilihui.com,DIRECT
DOMAIN-SUFFIX,bayescom.com,DIRECT
DOMAIN-SUFFIX,shu009.com,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,byteorge.com,DIRECT
DOMAIN-SUFFIX,qhupdate.com,DIRECT
DOMAIN-SUFFIX,pp8.com,DIRECT
DOMAIN-SUFFIX,acobt.tech,DIRECT
DOMAIN-SUFFIX,nalook.com,DIRECT
DOMAIN-SUFFIX,baihemob.com,DIRECT
DOMAIN-SUFFIX,hanjutv.com,DIRECT
DOMAIN-SUFFIX,jpush.io,DIRECT
DOMAIN-SUFFIX,693836.com,DIRECT
DOMAIN-SUFFIX,iemiq.com,DIRECT
DOMAIN-SUFFIX,webdissector.com,DIRECT
DOMAIN-SUFFIX,fututrustee.com,DIRECT
DOMAIN-SUFFIX,fancyapi.com,DIRECT
DOMAIN-SUFFIX,wns888.com,DIRECT
DOMAIN-SUFFIX,dialogue32.com,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,cdntips.net,DIRECT
DOMAIN-SUFFIX,twzui6.com,DIRECT
DOMAIN-SUFFIX,ychpt.com,DIRECT
DOMAIN-SUFFIX,jzywy.com,DIRECT
DOMAIN-SUFFIX,gvt1-cn.com,DIRECT
DOMAIN-SUFFIX,1254225.com,DIRECT
DOMAIN-SUFFIX,shunchangzhixing.com,DIRECT
DOMAIN-SUFFIX,pokemon-unitepgame.com,DIRECT
DOMAIN-SUFFIX,ldplayer.net,DIRECT
DOMAIN-SUFFIX,agefans.com,DIRECT
DOMAIN-SUFFIX,youmi.net,DIRECT
DOMAIN-SUFFIX,soarpower.com,DIRECT
DOMAIN-SUFFIX,595image.com,DIRECT
DOMAIN-SUFFIX,duangks.com,DIRECT
DOMAIN-SUFFIX,vr001.net,DIRECT
DOMAIN-SUFFIX,dianru.com,DIRECT
DOMAIN-SUFFIX,03917003.com,DIRECT
DOMAIN-SUFFIX,cp7iys8fp.com,DIRECT
DOMAIN-SUFFIX,tkll12131nb.com,DIRECT
DOMAIN-SUFFIX,xshellcn.com,DIRECT
DOMAIN-SUFFIX,14590562.com,DIRECT
DOMAIN-SUFFIX,518ad.com,DIRECT
DOMAIN-SUFFIX,xiaohu8.com,DIRECT
DOMAIN-SUFFIX,moomooequity.com,DIRECT
DOMAIN-SUFFIX,adxvip.com,DIRECT
DOMAIN-SUFFIX,institution2.com,DIRECT
DOMAIN-SUFFIX,urbtix.hk,DIRECT
DOMAIN-SUFFIX,meitustat.com,DIRECT
DOMAIN-SUFFIX,beizi.biz,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,chaodingjizhi.com,DIRECT
DOMAIN-SUFFIX,ydxian.xyz,DIRECT
DOMAIN-SUFFIX,u51.me,DIRECT
DOMAIN-SUFFIX,dccztux.com,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,anquan.org,DIRECT
DOMAIN-SUFFIX,joox.com,DIRECT
DOMAIN-SUFFIX,vamaker.com,DIRECT
DOMAIN-SUFFIX,8dks.com,DIRECT
DOMAIN-SUFFIX,azpromotion.com,DIRECT
DOMAIN-SUFFIX,jaccsz.com,DIRECT
DOMAIN-SUFFIX,aivaylaco.com,DIRECT
DOMAIN-SUFFIX,jobbole.com,DIRECT
DOMAIN-SUFFIX,tvlumi.com,DIRECT
DOMAIN-SUFFIX,gonkamasn.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,wujie.net,DIRECT
DOMAIN-SUFFIX,18927710.com,DIRECT
DOMAIN-SUFFIX,puata.info,DIRECT
DOMAIN-SUFFIX,openinstall.io,DIRECT
DOMAIN-SUFFIX,b675211.com,DIRECT
DOMAIN-SUFFIX,orsoon.com,DIRECT
DOMAIN-SUFFIX,solitaire47.com,DIRECT
DOMAIN-SUFFIX,abctimecdn.com,DIRECT
DOMAIN-SUFFIX,hoyo.link,DIRECT
DOMAIN-SUFFIX,hx0.store,DIRECT
DOMAIN-SUFFIX,opus-gaming.com,DIRECT
DOMAIN-SUFFIX,docer.com,DIRECT
DOMAIN-SUFFIX,honkaiimpact3.com,DIRECT
DOMAIN-SUFFIX,6333.tv,DIRECT
DOMAIN-SUFFIX,ediuschina.com,DIRECT
DOMAIN-SUFFIX,gslock.com,DIRECT
DOMAIN-SUFFIX,jbsy20riz9.com,DIRECT
DOMAIN-SUFFIX,tjfuxinjia.com,DIRECT
DOMAIN-SUFFIX,inte.net,DIRECT
DOMAIN-SUFFIX,ibwm5lynb6.com,DIRECT
DOMAIN-SUFFIX,xitongqingli.com,DIRECT
DOMAIN-SUFFIX,talkingdata.com,DIRECT
DOMAIN-SUFFIX,takungpao.com,DIRECT
DOMAIN-SUFFIX,5hte21mz.com,DIRECT
DOMAIN-SUFFIX,gnla02071qp.com,DIRECT
DOMAIN-SUFFIX,50bang.org,DIRECT
DOMAIN-SUFFIX,mairuanwang.com,DIRECT
DOMAIN-SUFFIX,dongmansoft.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,cdn-gw-dv.vip,DIRECT
DOMAIN-SUFFIX,chaodingroi.com,DIRECT
DOMAIN-SUFFIX,shenshuzw.info,DIRECT
DOMAIN-SUFFIX,volceapplog.com,DIRECT
DOMAIN-SUFFIX,duswx.com,DIRECT
DOMAIN-SUFFIX,nb4ds7c13d.com,DIRECT
DOMAIN-SUFFIX,265.com,DIRECT
DOMAIN-SUFFIX,futustatic.com,DIRECT
DOMAIN-SUFFIX,imindmap.cc,DIRECT
DOMAIN-SUFFIX,xbiquwk.com,DIRECT
DOMAIN-SUFFIX,tvustream.com,DIRECT
DOMAIN-SUFFIX,gf.app,DIRECT
DOMAIN-SUFFIX,pdfexpert.cc,DIRECT
DOMAIN-SUFFIX,fengyixin.com,DIRECT
DOMAIN-SUFFIX,adups.com,DIRECT
DOMAIN-SUFFIX,radnova.com,DIRECT
DOMAIN-SUFFIX,kaiqi.xin,DIRECT
DOMAIN-SUFFIX,54kefu.net,DIRECT
DOMAIN-SUFFIX,makeding.com,DIRECT
DOMAIN-SUFFIX,dutils.com,DIRECT
DOMAIN-SUFFIX,wkzw.me,DIRECT
DOMAIN-SUFFIX,lady177.com,DIRECT
DOMAIN-SUFFIX,azurpromilia.com,DIRECT
DOMAIN-SUFFIX,jesgoo.com,DIRECT
DOMAIN-SUFFIX,shumengsomate.com,DIRECT
DOMAIN-SUFFIX,moomoo.com,DIRECT
DOMAIN-SUFFIX,aiwanma99.com,DIRECT
DOMAIN-SUFFIX,chuangke.tv,DIRECT
DOMAIN-SUFFIX,gnla02070qp.com,DIRECT
DOMAIN-SUFFIX,wy213.com,DIRECT
DOMAIN-SUFFIX,alibabacloud.com,DIRECT
DOMAIN-SUFFIX,gny.net,DIRECT
DOMAIN-SUFFIX,yfanads.com,DIRECT
DOMAIN-SUFFIX,huishenghuiying.com,DIRECT
DOMAIN-SUFFIX,hechaji.com,DIRECT
DOMAIN-SUFFIX,96382zubo66756.com,DIRECT
DOMAIN-SUFFIX,55726zubo56686.com,DIRECT
DOMAIN-SUFFIX,qwen.ai,DIRECT
DOMAIN-SUFFIX,hlstlyy.com,DIRECT
DOMAIN-SUFFIX,kaiyun.com,DIRECT
DOMAIN-SUFFIX,bartender.cc,DIRECT
DOMAIN-SUFFIX,kimi.ai,DIRECT
DOMAIN-SUFFIX,feiniaobt.com,DIRECT
DOMAIN-SUFFIX,yodo1.com,DIRECT
DOMAIN-SUFFIX,youle55.com,DIRECT
DOMAIN-SUFFIX,v84tz11w7.com,DIRECT
DOMAIN-SUFFIX,beyondcompare.cc,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,fxltsbl.com,DIRECT
DOMAIN-SUFFIX,adukwai.com,DIRECT
DOMAIN-SUFFIX,kmqianneng66.com,DIRECT
DOMAIN-SUFFIX,644446.com,DIRECT
DOMAIN-SUFFIX,appadhoc.com,DIRECT
DOMAIN-SUFFIX,qifake.com,DIRECT
DOMAIN-SUFFIX,gulufenfa.com,DIRECT
DOMAIN-SUFFIX,xianshangzixun.com,DIRECT
DOMAIN-SUFFIX,sci-hub.ee,DIRECT
DOMAIN-SUFFIX,bjpaa.org,DIRECT
DOMAIN-SUFFIX,wftihvn.xyz,DIRECT
DOMAIN-SUFFIX,huajian.ink,DIRECT
DOMAIN-SUFFIX,sjshuku.com,DIRECT
DOMAIN-SUFFIX,ycpw1chbvb.com,DIRECT
DOMAIN-SUFFIX,gw7jpuouik.com,DIRECT
DOMAIN-SUFFIX,ip.plus,DIRECT
DOMAIN-SUFFIX,agedm.app,DIRECT
DOMAIN-SUFFIX,do-global.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,DIRECT
DOMAIN-SUFFIX,xuanhuange.info,DIRECT
DOMAIN-SUFFIX,xn--nsr30b.cc,DIRECT
DOMAIN-SUFFIX,gxau.net,DIRECT
DOMAIN-SUFFIX,ultrapay.net,DIRECT
DOMAIN-SUFFIX,guitarpro.cc,DIRECT
DOMAIN-SUFFIX,gdtimg.com,DIRECT
DOMAIN-SUFFIX,avstar4.com,DIRECT
DOMAIN-SUFFIX,lbkrs.com,DIRECT
DOMAIN-SUFFIX,maxesads.com,DIRECT
DOMAIN-SUFFIX,purpose36.com,DIRECT
DOMAIN-SUFFIX,41563901.com,DIRECT
DOMAIN-SUFFIX,arctime.pro,DIRECT
DOMAIN-SUFFIX,thzu.cc,DIRECT
DOMAIN-SUFFIX,qujishu.com,DIRECT
DOMAIN-SUFFIX,mojuedu.com,DIRECT
DOMAIN-SUFFIX,oschina.net,DIRECT
DOMAIN-SUFFIX,v-vay.com,DIRECT
DOMAIN-SUFFIX,fi11.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,gtl-test.com,DIRECT
DOMAIN-SUFFIX,daraz.com,DIRECT
DOMAIN-SUFFIX,qttunion.com,DIRECT
DOMAIN-SUFFIX,omobi.cc,DIRECT
DOMAIN-SUFFIX,picacgp.com,DIRECT
DOMAIN-SUFFIX,noth.me,DIRECT
DOMAIN-SUFFIX,iplaysoft.com,DIRECT
DOMAIN-SUFFIX,cgcg01060ht.com,DIRECT
DOMAIN-SUFFIX,irs03.com,DIRECT
DOMAIN-SUFFIX,xwpbj.com,DIRECT
DOMAIN-SUFFIX,gepush.com,DIRECT
DOMAIN-SUFFIX,binancezh.kim,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,optimix.asia,DIRECT
DOMAIN-SUFFIX,webnovel.com,DIRECT
DOMAIN-SUFFIX,fexsqz.com,DIRECT
DOMAIN-SUFFIX,aiclk.com,DIRECT
DOMAIN-SUFFIX,pagechoice.net,DIRECT
DOMAIN-SUFFIX,tencentmind.com,DIRECT
DOMAIN-SUFFIX,jufenba.com,DIRECT
DOMAIN-SUFFIX,ctyun.online,DIRECT
DOMAIN-SUFFIX,aixiashu.la,DIRECT
DOMAIN-SUFFIX,jianqingtech.com,DIRECT
DOMAIN-SUFFIX,openlanguage.com,DIRECT
DOMAIN-SUFFIX,caomeixz7.xyz,DIRECT
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,eilieili.cc,DIRECT
DOMAIN-SUFFIX,xinxinlan.ink,DIRECT
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,mdex.com,DIRECT
DOMAIN-SUFFIX,kickoffo.site,DIRECT
DOMAIN-SUFFIX,xdrig.com,DIRECT
DOMAIN-SUFFIX,mimipow.com,DIRECT
DOMAIN-SUFFIX,n5m2m.cc,DIRECT
DOMAIN-SUFFIX,ad7.com,DIRECT
DOMAIN-SUFFIX,s0p6s02x28.com,DIRECT
DOMAIN-SUFFIX,imtmp.net,DIRECT
DOMAIN-SUFFIX,yantaqu.com,DIRECT
DOMAIN-SUFFIX,iadlioo.com,DIRECT
DOMAIN-SUFFIX,heifeichixu.com,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,longzhulive.com,DIRECT
DOMAIN-SUFFIX,jollyspring.com,DIRECT
DOMAIN-SUFFIX,limaogushi.com,DIRECT
DOMAIN-SUFFIX,irealer.com,DIRECT
DOMAIN-SUFFIX,54684661.com,DIRECT
DOMAIN-SUFFIX,bxtag.com,DIRECT
DOMAIN-SUFFIX,adbiding.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
DOMAIN-SUFFIX,lxting.com,DIRECT
DOMAIN-SUFFIX,fosunxcz.com,DIRECT
DOMAIN-SUFFIX,ws.ksmobile.net,DIRECT
DOMAIN-SUFFIX,yxwg21lyyn.com,DIRECT
DOMAIN-SUFFIX,pangolin-dsp-toutiao.com,DIRECT
DOMAIN-SUFFIX,ho9.cc,DIRECT
DOMAIN-SUFFIX,aa77kk.com,DIRECT
DOMAIN-SUFFIX,ainb12251zh.com,DIRECT
DOMAIN-SUFFIX,ainb01010zh.com,DIRECT
DOMAIN-SUFFIX,ca168.com,DIRECT
DOMAIN-SUFFIX,doc110.com,DIRECT
DOMAIN-SUFFIX,nmjsjs.com,DIRECT
DOMAIN-SUFFIX,uqz.com,DIRECT
DOMAIN-SUFFIX,futuau.com,DIRECT
DOMAIN-SUFFIX,3p8801.co,DIRECT
DOMAIN-SUFFIX,okaapps.com,DIRECT
DOMAIN-SUFFIX,misoso.cc,DIRECT
DOMAIN-SUFFIX,updf.com,DIRECT
DOMAIN-SUFFIX,jijia-co.com,DIRECT
DOMAIN-SUFFIX,futuniuniu.com,DIRECT
DOMAIN-SUFFIX,yellowjm.com,DIRECT
DOMAIN-SUFFIX,pglstatp-toutiao.com,DIRECT
DOMAIN-SUFFIX,pixivic.com,DIRECT
DOMAIN-SUFFIX,upoem1.com,DIRECT
DOMAIN-SUFFIX,mssxapp.com,DIRECT
DOMAIN-SUFFIX,mmstat.com,DIRECT
DOMAIN-SUFFIX,sifangclub.com,DIRECT
DOMAIN-SUFFIX,shukuge.info,DIRECT
DOMAIN-SUFFIX,csaimall.com,DIRECT
DOMAIN-SUFFIX,tfogc.com,DIRECT
DOMAIN-SUFFIX,hoyoverse.com,DIRECT
DOMAIN-SUFFIX,ceremony79.com,DIRECT
DOMAIN-SUFFIX,easyrecoverychina.com,DIRECT
DOMAIN-SUFFIX,footseen.com,DIRECT
DOMAIN-SUFFIX,prts.plus,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
```
</details>

🩺 直连模块: 健康检查通过（111771 条规则，3.6 MB）

✅ 直连模块已写入，共 111771 条规则

## 代理分流模块

### 🛡️ 白名单豁免（代理规则，共 30 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从代理规则中移除，确保走直连。

<details>
<summary>展开查看被豁免的代理规则（30 条）</summary>


- `DOMAIN,throneproj.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,nix-community.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,trojan-gfw.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,np-edge.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,bytegecko.com,PROXY`
  - 匹配白名单：`bytegecko.com`
  - 用途：字节跳动 CDN（网页资源）
- `DOMAIN-SUFFIX,snssdk.com,PROXY`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,copilot-proxy.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,xtls.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,copilot-telemetry-service.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,copilot-telemetry.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,ru.ccb.com,PROXY`
  - 匹配白名单：`ccb.com`
  - 用途：中国建设银行
- `DOMAIN-SUFFIX,githubassets.com,PROXY`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN,matsuridayo.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN,metacubex.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,bybit-exchange.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,hls.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,mzstatic.com,PROXY`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN,uts-api.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN,hls-amt.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN,play-edge.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,play.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,bag.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,raw.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,avatars2.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,www.douyin.com,PROXY`
  - 匹配白名单：`douyin.com`
  - 用途：抖音主站
- `DOMAIN-SUFFIX,media.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,gist.github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站

</details>

### 🛡️ 白名单豁免（去广告规则，共 63 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从去广告规则中移除，避免误拦截。

<details>
<summary>展开查看被豁免的去广告规则（63 条）</summary>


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
- `DOMAIN-SUFFIX,log-hl.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,log.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,mcs.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector-cdn.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,analytics.githubassets.com,REJECT`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN-SUFFIX,collector.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,googleads.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,ib.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,p3-ad-sign.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-SUFFIX,mon.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,xlog.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,dm.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,copilot-telemetry.githubusercontent.com,REJECT`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,metrics.mzstatic.com,REJECT`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,devgottia.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,log0-misc-hl.amemv.com,REJECT`
  - 匹配白名单：`amemv.com`
  - 用途：字节跳动短视频（抖音、火山等）
- `DOMAIN-SUFFIX,mihoutao1868.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,log.cmbchina.com,REJECT`
  - 匹配白名单：`cmbchina.com`
  - 用途：招商银行
- `DOMAIN-SUFFIX,video-cn.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,tos.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,temai.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,sdfp.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,s3a.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,pb3.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,pangolin.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,extlog.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,events.pingan.com,REJECT`
  - 匹配白名单：`pingan.com`
  - 用途：平安银行
- `DOMAIN-SUFFIX,baidut.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,ad-sign.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-KEYWORD,s3.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-KEYWORD,s2.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-KEYWORD,s1.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-KEYWORD,p6-pack.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-KEYWORD,p3.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-KEYWORD,p3-pack.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-KEYWORD,dm.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-KEYWORD,bds.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-KEYWORD,a3.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-KEYWORD,a3.bytecdn.cn,REJECT`
  - 匹配白名单：`bytecdn.cn`
  - 用途：字节跳动 CDN
- `DOMAIN,tysdk.95516.com,REJECT`
  - 匹配白名单：`95516.com`
  - 用途：银联客服
- `DOMAIN,tbm.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,switch.cup.com.cn,REJECT`
  - 匹配白名单：`cup.com.cn`
  - 用途：银联
- `DOMAIN,security-lq.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,mercury-sdk.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,mcs.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,lf9-cdn-tos.bytegecko.com,REJECT`
  - 匹配白名单：`bytegecko.com`
  - 用途：字节跳动 CDN（网页资源）
- `DOMAIN,is-lq.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,i-lq.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,gecko-pangle-lf.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN,banners.itunes.apple.com,REJECT`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容

</details>

### ❌ 代理规则质量检查异常（共 6 条）

**处理动作**：异常规则已从最终模块中移除。

<details>
<summary>展开查看异常规则及原因</summary>

```
- DOMAIN-SUFFIX,IP-CIDR,45.76.214.191/32,no-resolve,PROXY  (原因: 策略 '45.76.214.191/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,24.199.123.28/32,no-resolve,PROXY  (原因: 策略 '24.199.123.28/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,159.89.204.203/32,no-resolve,PROXY  (原因: 策略 '159.89.204.203/32' 不合法)
- DOMAIN-SUFFIX,OMAIN-SUFFIX,BING.NET,PROXY  (原因: 策略 'BING.NET' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,143.198.200.27/32,no-resolve,PROXY  (原因: 策略 '143.198.200.27/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,64.23.132.171/32,no-resolve,PROXY  (原因: 策略 '64.23.132.171/32' 不合法)
```
</details>

### 🧹 代理规则去重删除（共 3078 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,cn.shafaqna.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,shafaqna.com 覆盖）
- DOMAIN,doy2mn9upadnk.cloudfront.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,cloudfront.net 覆盖）
- DOMAIN,d22qjgkvxw22r6.cloudfront.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,cloudfront.net 覆盖）
- DOMAIN,geminiweb-pa.clients6.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN,wwis-dubc1-vip35.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,scholar.google.com.eg,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com.eg 覆盖）
- DOMAIN,wwis-dubc1-vip92.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,wip.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,abematv.akamaized.net,PROXY  （被同策略 DOMAIN-SUFFIX,abematv.akamaized.net 覆盖）
- DOMAIN,ubistatic21-a.akamaihd.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,akamaihd.net 覆盖）
- DOMAIN,activate.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,roblox-poc.global.ssl.fastly.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,global.ssl.fastly.net 覆盖）
- DOMAIN,ntp.ubuntu.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,ubuntu.com 覆盖）
- DOMAIN,wwis-dubc1-vip73.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,scholar.google.de,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.de 覆盖）
- DOMAIN,copilot-workspace.githubnext.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,githubnext.com 覆盖）
- DOMAIN,ubistatic6-a.akamaihd.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,akamaihd.net 覆盖）
- DOMAIN,alt5-mtalk.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN,api.viu.now.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,now.com 覆盖）
- DOMAIN,scholar.google.lu,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.lu 覆盖）
... 另有 3058 条未列出
```
</details>

### 🧹 去广告规则去重删除（共 1617 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,5944a79615.62f439dde7.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,62f439dde7.com 覆盖）
- DOMAIN-SUFFIX,filter-eu.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,filter.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,login.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,rtb-apac-v4.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,rtb-eu-v4.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,rtb-eu.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,rtb-useast-v4.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,rtb-useast.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,rtb-uswest-v4.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,static.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,xml-eu-v4.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,xml-eu.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,xml-v4.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN-SUFFIX,xml.epikads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,epikads.com 覆盖）
- DOMAIN,ad-splash-tracking.hktvmall.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad-splash-tracking.hktvmall.com 覆盖）
- DOMAIN,ad-splash.hktvmall.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad-splash.hktvmall.com 覆盖）
- DOMAIN,ad.12306.cn,REJECT  （被同策略 DOMAIN-SUFFIX,ad.12306.cn 覆盖）
- DOMAIN,ad.51wnl.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.51wnl.com 覆盖）
- DOMAIN,ad.api.3g.youku.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.api.3g.youku.com 覆盖）
... 另有 1597 条未列出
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

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf

**原有代理规则数**: 48864
**新增代理规则数**: 0
**更新后代理规则总数**: 48864

## 去广告模块

### 上游源状态

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/AdBlock.module
- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module

**原有去广告规则数**: 260388
**新增去广告规则数**: 400
**更新后去广告规则总数**: 260773

#### 新增去广告规则明细

<details>
<summary>展开查看新增去广告规则（共 400 条）</summary>

```
DOMAIN-SUFFIX,ggmaniuoqqgcf.website,REJECT
DOMAIN-SUFFIX,zwbodmccixhnx.space,REJECT
DOMAIN-SUFFIX,fdumqsggteegd.space,REJECT
DOMAIN-SUFFIX,bzefcjifovbgx.website,REJECT
DOMAIN-SUFFIX,enhortwrack.com,REJECT
DOMAIN-SUFFIX,dp-collect.elementagames.com,REJECT
DOMAIN-SUFFIX,grandiose-object.com,REJECT
DOMAIN-SUFFIX,bxgyvwuizfipu.website,REJECT
DOMAIN-SUFFIX,ahhzabvhezimy.com,REJECT
DOMAIN-SUFFIX,psserffgkfkcf.website,REJECT
DOMAIN-SUFFIX,yjmtrgosjgstz.space,REJECT
DOMAIN-SUFFIX,excuditcycle.cfd,REJECT
DOMAIN-SUFFIX,oteectqgvugij.site,REJECT
DOMAIN-SUFFIX,baniansdrinks.rest,REJECT
DOMAIN-SUFFIX,oh4jvaxpas.com,REJECT
DOMAIN-SUFFIX,eyepowers.com,REJECT
DOMAIN-SUFFIX,kujaflzus.in,REJECT
DOMAIN-SUFFIX,bringedenrib.click,REJECT
DOMAIN-SUFFIX,civorymellate.com,REJECT
DOMAIN-SUFFIX,pmffnwbmqcyeh.site,REJECT
DOMAIN-SUFFIX,nihghthvhrjle.website,REJECT
DOMAIN-SUFFIX,sentimentrichfling.org,REJECT
DOMAIN-SUFFIX,ybbserver.com,REJECT
DOMAIN-SUFFIX,tdeyscywpcxzm.space,REJECT
DOMAIN-SUFFIX,yizwpadmieynp.space,REJECT
DOMAIN-SUFFIX,expertcaterers.com,REJECT
DOMAIN-SUFFIX,miefrrewdxras.site,REJECT
DOMAIN-SUFFIX,cmvgisitaslsd.online,REJECT
DOMAIN-SUFFIX,mbwitpzknjmao.space,REJECT
DOMAIN-SUFFIX,czatal.com,REJECT
DOMAIN-SUFFIX,juihmbpgedcxr.site,REJECT
DOMAIN-SUFFIX,gzvtlzehaeccw.website,REJECT
DOMAIN-SUFFIX,7neeyfec6lnh5lj3cuutebey6jmvprzol.rest,REJECT
DOMAIN-SUFFIX,zoseozbsytshe.space,REJECT
DOMAIN-SUFFIX,inleistkiszdj.site,REJECT
DOMAIN-SUFFIX,rtuotpldpcayn.space,REJECT
DOMAIN-SUFFIX,bufvrxymutjwx.online,REJECT
DOMAIN-SUFFIX,ydmfiquboahcl.online,REJECT
DOMAIN-SUFFIX,revolthem.com,REJECT
DOMAIN-SUFFIX,v57ujb9puiy3mcg7y48etyk9c.rest,REJECT
DOMAIN-SUFFIX,shuckedremerge.cfd,REJECT
DOMAIN-SUFFIX,ptn7zwjq1i74x1gtxlx8nn6fmp.cfd,REJECT
DOMAIN-SUFFIX,cinchwrap.com,REJECT
DOMAIN-SUFFIX,lehmeraciculamarsha.cfd,REJECT
DOMAIN-SUFFIX,onandasmilee.com,REJECT
DOMAIN-SUFFIX,gmuxvfvapnynk.online,REJECT
DOMAIN-SUFFIX,diamatpaiwari.com,REJECT
DOMAIN-SUFFIX,caromelripsaw.cyou,REJECT
DOMAIN-SUFFIX,gvshyqntzohcmg.com,REJECT
DOMAIN-SUFFIX,caestusfatback.com,REJECT
DOMAIN-SUFFIX,yinmorbus.com,REJECT
DOMAIN-SUFFIX,reliedhounder.com,REJECT
DOMAIN-SUFFIX,nlrumpgvgrrs.com,REJECT
DOMAIN-SUFFIX,luxulgxiguybb.website,REJECT
DOMAIN-SUFFIX,xoqcbhzllsqsn.space,REJECT
DOMAIN-SUFFIX,ostpozjwqtjhu.space,REJECT
DOMAIN-SUFFIX,cimvtyofjg.in,REJECT
DOMAIN-SUFFIX,subahsovert.click,REJECT
DOMAIN-SUFFIX,dhobyindiumscatha.cfd,REJECT
DOMAIN-SUFFIX,qpkykbcrykyjl.website,REJECT
DOMAIN-SUFFIX,jzjaonvsphmbi.space,REJECT
DOMAIN-SUFFIX,mnejnvpxwbyil.website,REJECT
DOMAIN-SUFFIX,pothuntdoodia.cyou,REJECT
DOMAIN-SUFFIX,stageseila.com,REJECT
DOMAIN-SUFFIX,gtfphkejfimwz.space,REJECT
DOMAIN-SUFFIX,doting-luck.com,REJECT
DOMAIN-SUFFIX,nelo2-col.navercorp.com,REJECT
DOMAIN-SUFFIX,sniiwbgyrsnbd.site,REJECT
DOMAIN-SUFFIX,yqdjggozddach.website,REJECT
DOMAIN-SUFFIX,yzwmgzborxrfq.website,REJECT
DOMAIN-SUFFIX,tsihbeldtbuwr.space,REJECT
DOMAIN-SUFFIX,afders.org,REJECT
DOMAIN-SUFFIX,realtime-signalr.roblox.com,REJECT
DOMAIN-SUFFIX,zsephah.click,REJECT
DOMAIN-SUFFIX,vkvmvsyhpmwqd.online,REJECT
DOMAIN-SUFFIX,livjmqinkxmqb.space,REJECT
DOMAIN-SUFFIX,genieskerfsherry.cfd,REJECT
DOMAIN-SUFFIX,gxdxoikxecy.com,REJECT
DOMAIN-SUFFIX,plkfzcwtoxazm.online,REJECT
DOMAIN-SUFFIX,hvfifibkhxrvy.online,REJECT
DOMAIN-SUFFIX,kiieoijxelipb.space,REJECT
DOMAIN-SUFFIX,octoipdhblqks.space,REJECT
DOMAIN-SUFFIX,buildedclubbywigs.cyou,REJECT
DOMAIN-SUFFIX,log.elementagames.com,REJECT
DOMAIN-SUFFIX,partesacanthi.click,REJECT
DOMAIN-SUFFIX,uuhilcymbprkl.website,REJECT
DOMAIN-SUFFIX,haupiadived.com,REJECT
DOMAIN-SUFFIX,p5y45sk1v3.com,REJECT
DOMAIN-SUFFIX,sdvnalywjleyj.online,REJECT
DOMAIN-SUFFIX,pxflejiqzekjx.online,REJECT
DOMAIN-SUFFIX,beclownhaggard.rest,REJECT
DOMAIN-SUFFIX,morthgarudadragoon.cfd,REJECT
DOMAIN-SUFFIX,pusku.pro,REJECT
DOMAIN-SUFFIX,kvrpzamc.com,REJECT
DOMAIN-SUFFIX,tetchgags.rest,REJECT
DOMAIN-SUFFIX,notatesssingabysses.cfd,REJECT
DOMAIN-SUFFIX,ixkrvoclhdjtj.website,REJECT
DOMAIN-SUFFIX,cfzgyroisrpse.website,REJECT
DOMAIN-SUFFIX,media.by.camp,REJECT
DOMAIN-SUFFIX,retansongbag.com,REJECT
DOMAIN-SUFFIX,wuwwgsrvcekbv.online,REJECT
DOMAIN-SUFFIX,hpwzqebwlqnsf.space,REJECT
DOMAIN-SUFFIX,woqtqutcqvhqp.site,REJECT
DOMAIN-SUFFIX,analytics.funsites.app,REJECT
DOMAIN-SUFFIX,lqpgqbtafi.com,REJECT
DOMAIN-SUFFIX,fcfkcnduikpsp.site,REJECT
DOMAIN-SUFFIX,oz5uwflvlvwxi4z3jhgc2hxy.cfd,REJECT
DOMAIN-SUFFIX,linkmil.com,REJECT
DOMAIN-SUFFIX,kentleflash.com,REJECT
DOMAIN-SUFFIX,bghhzvylzzbcb.space,REJECT
DOMAIN-SUFFIX,xoibpuajrrpkm.space,REJECT
DOMAIN-SUFFIX,fxjoqnrkkdtiw.website,REJECT
DOMAIN-SUFFIX,minderdecision.com,REJECT
DOMAIN-SUFFIX,dewwormyoni.com,REJECT
DOMAIN-SUFFIX,lnrkewnbpnqpk.online,REJECT
DOMAIN-SUFFIX,eglinghistrio.rest,REJECT
DOMAIN-SUFFIX,yseaftztnuwjq.site,REJECT
DOMAIN-SUFFIX,bfczpkltindiv.website,REJECT
DOMAIN-SUFFIX,eafplbohfueml.space,REJECT
DOMAIN-SUFFIX,h58hwmrxlyxhzvfzncbzbrewp2c.cfd,REJECT
DOMAIN-SUFFIX,nplzwbknsuncy.site,REJECT
DOMAIN-SUFFIX,lightdiner.com,REJECT
DOMAIN-SUFFIX,zbhugtnlfspno.website,REJECT
DOMAIN-SUFFIX,mgjnhxlqbhv.com,REJECT
DOMAIN-SUFFIX,blowiervialstripl.cyou,REJECT
DOMAIN-SUFFIX,tawpyballet.com,REJECT
DOMAIN-SUFFIX,egbdvmytzqtih.com,REJECT
DOMAIN-SUFFIX,lcygixfi.in,REJECT
DOMAIN-SUFFIX,seiningspanged.rest,REJECT
DOMAIN-SUFFIX,fbbqdflzsfbtq.website,REJECT
DOMAIN-SUFFIX,stralia.link,REJECT
DOMAIN-SUFFIX,spbdkiohsfaov.online,REJECT
DOMAIN-SUFFIX,jgnnmrntsghjk.online,REJECT
DOMAIN-SUFFIX,vfiqnxcsanrjb.space,REJECT
DOMAIN-SUFFIX,xgatoubrklgkb.space,REJECT
DOMAIN-SUFFIX,hangepmweather.cfd,REJECT
DOMAIN-SUFFIX,deusvardy.com,REJECT
DOMAIN-SUFFIX,zsyoqmtpsguex.website,REJECT
DOMAIN-SUFFIX,ifvazkpifynte.site,REJECT
DOMAIN-SUFFIX,cmrrdifokkcfc.website,REJECT
DOMAIN-SUFFIX,videcationfilets.cfd,REJECT
DOMAIN-SUFFIX,fiptbcdtxckde.online,REJECT
DOMAIN-SUFFIX,boreankuruma.click,REJECT
DOMAIN-SUFFIX,atreticnerdstandour.cfd,REJECT
DOMAIN-SUFFIX,mercurymouth.com,REJECT
DOMAIN-SUFFIX,wnqvvcfcafpka.space,REJECT
DOMAIN-SUFFIX,nyxfxhrvaoykh.space,REJECT
DOMAIN-SUFFIX,dfbuahiebtjcu.space,REJECT
DOMAIN-SUFFIX,withoutmoetlairy.cfd,REJECT
DOMAIN-SUFFIX,wassplgphrjhw.site,REJECT
DOMAIN-SUFFIX,frzfauqpurypw.space,REJECT
DOMAIN-SUFFIX,vannetpillet.com,REJECT
DOMAIN-SUFFIX,allooparmack.com,REJECT
DOMAIN-SUFFIX,ckrnvbzzyjihe.site,REJECT
DOMAIN-SUFFIX,vqigkokdfskyh.space,REJECT
DOMAIN-SUFFIX,yixiginxurayk.website,REJECT
DOMAIN-SUFFIX,boiteuangtitbits.cyou,REJECT
DOMAIN-SUFFIX,feodumreit.cyou,REJECT
DOMAIN-SUFFIX,berheubdjrmu.com,REJECT
DOMAIN-SUFFIX,ubehnzdiqesat.space,REJECT
DOMAIN-SUFFIX,wfxlcerjmcucv.space,REJECT
DOMAIN-SUFFIX,xhehiushctdgf.website,REJECT
DOMAIN-SUFFIX,coreads.net,REJECT
DOMAIN-SUFFIX,upumyerkcgorab.com,REJECT
DOMAIN-SUFFIX,kp5zzqx7q76tifwwy.cfd,REJECT
DOMAIN-SUFFIX,5pb5kbx4i5.com,REJECT
DOMAIN-SUFFIX,mfrdknwfrkgzv.site,REJECT
DOMAIN-SUFFIX,sunnismappert.cfd,REJECT
DOMAIN-SUFFIX,nardeffulge.com,REJECT
DOMAIN-SUFFIX,jukkaepeyfcnw.website,REJECT
DOMAIN-SUFFIX,dogedomzemeism.com,REJECT
DOMAIN-SUFFIX,etxxbxofgcrhi.site,REJECT
DOMAIN-SUFFIX,dnsafyhyqodmp.website,REJECT
DOMAIN-SUFFIX,harmbarhal.cyou,REJECT
DOMAIN-SUFFIX,gripping-table.com,REJECT
DOMAIN-SUFFIX,snluhjlurwlkp.space,REJECT
DOMAIN-SUFFIX,gttmtqoxwvuwf.website,REJECT
DOMAIN-SUFFIX,fishmetres.cyou,REJECT
DOMAIN-SUFFIX,uzsp2p4ca8.com,REJECT
DOMAIN-SUFFIX,beastcelia.com,REJECT
DOMAIN-SUFFIX,pzftjbzejdzue.space,REJECT
DOMAIN-SUFFIX,tikxaztvqtsqg.website,REJECT
DOMAIN-SUFFIX,bmuzuqpiqo5ppz24lmb6qffl.cfd,REJECT
DOMAIN-SUFFIX,kbhgyvoquqcfz.online,REJECT
DOMAIN-SUFFIX,prlnlwybpzoru.online,REJECT
DOMAIN-SUFFIX,uuovidcchivgw.site,REJECT
DOMAIN-SUFFIX,yamaexchange.com,REJECT
DOMAIN-SUFFIX,esxskova.com,REJECT
DOMAIN-SUFFIX,beaversculicid.cyou,REJECT
DOMAIN-SUFFIX,xunlaot.com,REJECT
DOMAIN-SUFFIX,clothfarm.com,REJECT
DOMAIN-SUFFIX,track-tvope2.xyz,REJECT
DOMAIN-SUFFIX,phoningnapoo.rest,REJECT
DOMAIN-SUFFIX,gvwdjhwpwivby.website,REJECT
DOMAIN-SUFFIX,qvfyvpdowfmez.online,REJECT
DOMAIN-SUFFIX,ovalpapulae.click,REJECT
DOMAIN-SUFFIX,syfsmwszjphuk.online,REJECT
DOMAIN-SUFFIX,ampoulebeers.com,REJECT
DOMAIN-SUFFIX,ulqwsbohmzooh.online,REJECT
DOMAIN-SUFFIX,large-ear.pro,REJECT
DOMAIN-SUFFIX,zionismbrook.com,REJECT
DOMAIN-SUFFIX,dmpinbygoivad.space,REJECT
DOMAIN-SUFFIX,9fjc23irftnzchqq7eo.cfd,REJECT
DOMAIN-SUFFIX,redleglamista.cfd,REJECT
DOMAIN-SUFFIX,dhaeonisms.com,REJECT
DOMAIN-SUFFIX,zgufqqyryecyj.online,REJECT
DOMAIN-SUFFIX,triplcoolant.cyou,REJECT
DOMAIN-SUFFIX,nbzpdcbmvofkh.online,REJECT
DOMAIN-SUFFIX,svwvrvxcajsoz.space,REJECT
DOMAIN-SUFFIX,laivue.xyz,REJECT
DOMAIN-SUFFIX,outsighsettos.com,REJECT
DOMAIN-SUFFIX,irydxyrhbilvn.site,REJECT
DOMAIN-SUFFIX,grotsilly.com,REJECT
DOMAIN-SUFFIX,mahdicroftslums.cfd,REJECT
DOMAIN-SUFFIX,bxlvvljskchxu.online,REJECT
DOMAIN-SUFFIX,safelevel.pro,REJECT
DOMAIN-SUFFIX,sayooqhgsxntj.online,REJECT
DOMAIN-SUFFIX,muggarreedits.click,REJECT
DOMAIN-SUFFIX,nddubgyefstjo.space,REJECT
DOMAIN-SUFFIX,limbaponcecharco.cyou,REJECT
DOMAIN-SUFFIX,zfqxyptkobvpq.online,REJECT
DOMAIN-SUFFIX,smugbicrons.click,REJECT
DOMAIN-SUFFIX,zsujnaquvmknf.website,REJECT
DOMAIN-SUFFIX,baovhfivpzfhh.site,REJECT
DOMAIN-SUFFIX,perceptive47.com,REJECT
DOMAIN-SUFFIX,jfbqdazbxigov.space,REJECT
DOMAIN-SUFFIX,zmlyltflfjpdn.site,REJECT
DOMAIN-SUFFIX,evokeschistsdigmeat.cyou,REJECT
DOMAIN-SUFFIX,gewyatwnspcoe.online,REJECT
DOMAIN-SUFFIX,hypvclgvuviuq.website,REJECT
DOMAIN-SUFFIX,gowlandseginus.com,REJECT
DOMAIN-SUFFIX,ustrk.com,REJECT
DOMAIN-SUFFIX,wbmyvlcdgxjnn.space,REJECT
DOMAIN-SUFFIX,tjuiriiscwgnl.space,REJECT
DOMAIN-SUFFIX,beamletunttrodcuchan.cfd,REJECT
DOMAIN-SUFFIX,oendvllkbpazm.site,REJECT
DOMAIN-SUFFIX,yc2gn9ctbvweqn6qehp.rest,REJECT
DOMAIN-SUFFIX,dzfocgtxql.com,REJECT
DOMAIN-SUFFIX,ikppwwzhuputo.website,REJECT
DOMAIN-SUFFIX,dpurwchphqgqv.website,REJECT
DOMAIN-SUFFIX,lugsomebibulus.click,REJECT
DOMAIN-SUFFIX,ynpmvvjiwrkbh.space,REJECT
DOMAIN-SUFFIX,zotdqyanon.icu,REJECT
DOMAIN-SUFFIX,castorswhicken.com,REJECT
DOMAIN-SUFFIX,gcwjzmskqecmt.space,REJECT
DOMAIN-SUFFIX,xavgsejayhyfr.site,REJECT
DOMAIN-SUFFIX,topmenpoppets.cyou,REJECT
DOMAIN-SUFFIX,lnrkqugsmnafe.website,REJECT
DOMAIN-SUFFIX,pvyaezptceaba.website,REJECT
DOMAIN-SUFFIX,bnudvbnkebtzp.online,REJECT
DOMAIN-SUFFIX,baridnecker.com,REJECT
DOMAIN-SUFFIX,jpbszplfbscgj.site,REJECT
DOMAIN-SUFFIX,bhffcosoneydf.online,REJECT
DOMAIN-SUFFIX,hjyumtm65zzv4pc5bytjf.rest,REJECT
DOMAIN-SUFFIX,bhisjevrohilx.space,REJECT
DOMAIN-SUFFIX,pwxficwnvzjlr.website,REJECT
DOMAIN-SUFFIX,rzsfjutxpfwvy.online,REJECT
DOMAIN-SUFFIX,eschewsmuspike.com,REJECT
DOMAIN-SUFFIX,cass-romandie.org,REJECT
DOMAIN-SUFFIX,isonymyrehearingenit.cyou,REJECT
DOMAIN-SUFFIX,beingravers.cyou,REJECT
DOMAIN-SUFFIX,nndplagpjtdtp.site,REJECT
DOMAIN-SUFFIX,whopsspears.com,REJECT
DOMAIN-SUFFIX,whorishcropped.rest,REJECT
DOMAIN-SUFFIX,ajrsuaeuwfljj.site,REJECT
DOMAIN-SUFFIX,ignifylipworkbaizas.cyou,REJECT
DOMAIN-SUFFIX,subsignbiblos.cyou,REJECT
DOMAIN-SUFFIX,fhbhwdepmifbv.website,REJECT
DOMAIN-SUFFIX,functusmought.com,REJECT
DOMAIN-SUFFIX,rhabdomsemitic.click,REJECT
DOMAIN-SUFFIX,horasavulses.cyou,REJECT
DOMAIN-SUFFIX,wauksoutlip.cyou,REJECT
DOMAIN-SUFFIX,bemeetyappy.com,REJECT
DOMAIN-SUFFIX,umvgapsyxpbcj.site,REJECT
DOMAIN-SUFFIX,xceotlsa.in,REJECT
DOMAIN-SUFFIX,kmamziabfo.in,REJECT
DOMAIN-SUFFIX,oqdfvnjvrsqta.site,REJECT
DOMAIN-SUFFIX,sclsmqnkfytlz.site,REJECT
DOMAIN-SUFFIX,qffqhjqpjuwgh.website,REJECT
DOMAIN-SUFFIX,eagylmlymkcce.online,REJECT
DOMAIN-SUFFIX,custodyfogeyoba.cfd,REJECT
DOMAIN-SUFFIX,rrzaymoibbrxk.online,REJECT
DOMAIN-SUFFIX,urgqkrswjdwhx.online,REJECT
DOMAIN-SUFFIX,w88kwcuyxm4t8o87z8x.rest,REJECT
DOMAIN-SUFFIX,edtlwttairkkn.online,REJECT
DOMAIN-SUFFIX,averageblue.com,REJECT
DOMAIN-SUFFIX,62f439dde7.com,REJECT
DOMAIN-SUFFIX,studauqsdxebl.site,REJECT
DOMAIN-SUFFIX,flayburelly.com,REJECT
DOMAIN-SUFFIX,jyguujhwqjykq.website,REJECT
DOMAIN-SUFFIX,gpheudqgrcnkt.site,REJECT
DOMAIN-SUFFIX,eiidoeqthyqlk.site,REJECT
DOMAIN-SUFFIX,674n92lq5gbrui1jzc7k33bvwbqe4.cfd,REJECT
DOMAIN-SUFFIX,dukkerpunkin.rest,REJECT
DOMAIN-SUFFIX,nbwmyhdgkgxst.site,REJECT
DOMAIN-SUFFIX,mwbfchluxoovy.online,REJECT
DOMAIN-SUFFIX,kolisyards.rest,REJECT
DOMAIN-SUFFIX,zyctyhixejivr.online,REJECT
DOMAIN-SUFFIX,qgoxmkalmktln.space,REJECT
DOMAIN-SUFFIX,dlsihvemqkywa.online,REJECT
DOMAIN-SUFFIX,72u4tnijh5r292r7fr6me9.rest,REJECT
DOMAIN-SUFFIX,agilesrv.com,REJECT
DOMAIN-SUFFIX,aclinicmangyan.cyou,REJECT
DOMAIN-SUFFIX,adpumqncovvvc.online,REJECT
DOMAIN-SUFFIX,banjukespintry.com,REJECT
DOMAIN-SUFFIX,ljuxpmrcjkmsg.space,REJECT
DOMAIN-SUFFIX,xirmutvuroj.in,REJECT
DOMAIN-SUFFIX,nypersonprotected.org,REJECT
DOMAIN-SUFFIX,uybtuqphvoirv.site,REJECT
DOMAIN-SUFFIX,helvintorture.cfd,REJECT
DOMAIN-SUFFIX,xphzkptqmfsbm.website,REJECT
DOMAIN-SUFFIX,swoonunbaste.click,REJECT
DOMAIN-SUFFIX,consequentlys.com,REJECT
DOMAIN-SUFFIX,brewagestylersbyline.cfd,REJECT
DOMAIN-SUFFIX,szaakhpxrruum.site,REJECT
DOMAIN-SUFFIX,trackwbamedia.com,REJECT
DOMAIN-SUFFIX,qlhthxhmhgjkk.site,REJECT
DOMAIN-SUFFIX,invertsmuth.com,REJECT
DOMAIN-SUFFIX,hereonanoint.com,REJECT
DOMAIN-SUFFIX,jjawkuiltqrfh.online,REJECT
DOMAIN-SUFFIX,ffubmgajwgoiw.online,REJECT
DOMAIN-SUFFIX,3wibcizhv1ifgpgk.rest,REJECT
DOMAIN-SUFFIX,dlgphfmqxnysc.site,REJECT
DOMAIN-SUFFIX,acolousjustify.rest,REJECT
DOMAIN-SUFFIX,zaswrahuvvru.in,REJECT
DOMAIN-SUFFIX,beamishkeyletpangium.cyou,REJECT
DOMAIN-SUFFIX,epikads.com,REJECT
DOMAIN-SUFFIX,evitedmolge.com,REJECT
DOMAIN-SUFFIX,bdvdeygkhsadw.website,REJECT
DOMAIN-SUFFIX,wtuwgbjrkj.com,REJECT
DOMAIN-SUFFIX,ezuqoaxakaklr.website,REJECT
DOMAIN-SUFFIX,izkec4l744l7pvx5yjg5zp9rm6rjexlk9x.rest,REJECT
DOMAIN-SUFFIX,spurgebrantle.com,REJECT
DOMAIN-SUFFIX,rzecaebbmdfrz.site,REJECT
DOMAIN-SUFFIX,clunksturd.com,REJECT
DOMAIN-SUFFIX,nziavxakvju.in,REJECT
DOMAIN-SUFFIX,alicheldackers.com,REJECT
DOMAIN-SUFFIX,rgwxkutftfnsb.site,REJECT
DOMAIN-SUFFIX,rcrillzpcjgto.site,REJECT
DOMAIN-SUFFIX,nmedhjklrofbq.site,REJECT
DOMAIN-SUFFIX,dkekeokuibsue.site,REJECT
DOMAIN-SUFFIX,gxanvsntrrmdm.site,REJECT
DOMAIN-SUFFIX,formerrewall.cfd,REJECT
DOMAIN-SUFFIX,qsiikbrqpfcld.site,REJECT
DOMAIN-SUFFIX,goajegbtlriwd.site,REJECT
DOMAIN-SUFFIX,bfbeopgukqgtc.site,REJECT
DOMAIN-SUFFIX,bemudlycidaeoughts.cyou,REJECT
DOMAIN-SUFFIX,acidicshoulder.pro,REJECT
DOMAIN-SUFFIX,bettiespignon.com,REJECT
DOMAIN-SUFFIX,kzccygvqbjpto.space,REJECT
DOMAIN-SUFFIX,roilbereave.click,REJECT
DOMAIN-SUFFIX,fibulaeanicut.com,REJECT
DOMAIN-SUFFIX,ifknfqcfksyrb.space,REJECT
DOMAIN-SUFFIX,pciykygquroef.site,REJECT
DOMAIN-SUFFIX,rzjvqkdpcffab.online,REJECT
DOMAIN-SUFFIX,tymllefupe.com,REJECT
DOMAIN-SUFFIX,pvtshsxmbnuei.space,REJECT
DOMAIN-SUFFIX,hixz8po6ui9t3pq8v.cfd,REJECT
DOMAIN-SUFFIX,fznmt5c71b.com,REJECT
DOMAIN-SUFFIX,evt.red-conversion.com,REJECT
DOMAIN-SUFFIX,qwuwfbfoqkihk.site,REJECT
DOMAIN-SUFFIX,tkbrzqpducdzo.site,REJECT
DOMAIN-SUFFIX,apl73.xyz,REJECT
DOMAIN-SUFFIX,xzrghjevmksre.online,REJECT
DOMAIN-SUFFIX,uavcqhuhkdrny.online,REJECT
DOMAIN-SUFFIX,traumatic-smell.com,REJECT
DOMAIN-SUFFIX,dkhugroxzjylp.website,REJECT
DOMAIN-SUFFIX,kankrejmoulins.cyou,REJECT
DOMAIN-SUFFIX,izdqjwkgioinb.site,REJECT
DOMAIN-SUFFIX,mwplppzrcxiqk.online,REJECT
DOMAIN-SUFFIX,imputesgunsel.cyou,REJECT
DOMAIN-SUFFIX,buddyhold.com,REJECT
DOMAIN-SUFFIX,kneedalleyed.cfd,REJECT
DOMAIN-SUFFIX,dfdmrfaafkliu.online,REJECT
DOMAIN-SUFFIX,jj0vthns6k.com,REJECT
DOMAIN-SUFFIX,rancorpoldron.cfd,REJECT
DOMAIN-SUFFIX,nshyeddlmogud.site,REJECT
DOMAIN-SUFFIX,slashercampit.com,REJECT
DOMAIN-SUFFIX,overtipterrorsdites.cfd,REJECT
DOMAIN-SUFFIX,ootogjssagsnn.space,REJECT
DOMAIN-SUFFIX,routesdeepish.cfd,REJECT
DOMAIN-SUFFIX,lxcqxkdcierdd.online,REJECT
DOMAIN-SUFFIX,braidpizzazz.rest,REJECT
DOMAIN-SUFFIX,crateport.info,REJECT
DOMAIN-SUFFIX,polyoloolakan.click,REJECT
DOMAIN-SUFFIX,cwkbitbivzcpc.site,REJECT
DOMAIN-SUFFIX,conflowwailful.click,REJECT
DOMAIN-SUFFIX,krxyqnbwtcakk.space,REJECT
DOMAIN-SUFFIX,ovofagdhgjqqx.site,REJECT
DOMAIN-SUFFIX,fabdolls.com,REJECT
DOMAIN-SUFFIX,inilzbasplbsc.website,REJECT
DOMAIN-SUFFIX,queasebervie.com,REJECT
DOMAIN-SUFFIX,gqwrtfjiiqvqi.site,REJECT
DOMAIN-SUFFIX,hoaryticklyfoxish.cfd,REJECT
DOMAIN-SUFFIX,oeoieswlfwvlz.space,REJECT
DOMAIN-SUFFIX,qgafxqrbwmmlz.site,REJECT
DOMAIN-SUFFIX,qkhzziyvncwio.website,REJECT
DOMAIN-SUFFIX,qzdkxfibnvcxx.website,REJECT
DOMAIN-SUFFIX,veblrqpsbnqih.online,REJECT
DOMAIN-SUFFIX,wmdxykxavgudx.online,REJECT
```
</details>

## ⚠️ 敏感域名已自动过滤（银行/支付）

**原因**：域名包含银行/支付关键词，为防止隐私泄露，不加入解密列表。

<details>
<summary>展开查看被过滤的敏感域名（共 62 个）</summary>

```
image.spdbccc.com.cn
app.95598pay.com
yunbusiness.ccb.com
webappcfg.paas.cmbchina.com
adv.ccb.com
dict-mobile.iciba.com
service.iciba.com
wap.spdb.com.cn
intellicc.bas.cmbchina.com
rs.creditcard.cmbc.com.cn
mpos-pic.helipay.com
ad.ysepay.com
www.cmbc.com.cn
static.creditcard.hxb.com.cn
creditcard.bankcomm.com
mbmodule-openapi.paas.cmbchina.com
mbasecc.bcs.cmbchina.com
file.cibfintech.com
creditcardapp.bankcomm.cn
mbank.grcbank.com
iobs.pingan.com.cn
cdn-xyk-app.bankofbeijing.com.cn
v.icbc.com.cn
d.psbc.com
mbank5.jsbchina.cn
m.creditcard.ecitic.com
m.stock.pingan.com
zjmbank.js96008.com
promote-trx.helipay.com
elife.icbc.com.cn
mobile-pic.cache.iciba.com
wap.bank.ecitic.com
hcz-member.pingan.com.cn
images.cib.com.cn
cdnmobibank.bankofbeijing.com.cn
api.waitwaitpay.com
cgbank.oss-cn-shenzhen.aliyuncs.com
mapi-app.bestpay.com.cn
ump.sz.creditcard.ecitic.com
lban.spdb.com.cn
imcs.citicbank.com
mbasecc.bas.cmbchina.com
musicpay.kuwo.cn
pacdn.m.stock.pingan.com
yghsh.cebbank.com
creditcardapp.bankcomm.com
pv.elife.icbc.com.cn
ccmsupport-sz.tenpay.com
direct.z-bank.com
static.mobile-bank.psbc.com
audiobookpay.kuwo.cn
ads.ysepay.com
cdn.jlbank.com.cn
mres.aibank.com
mobile.cebbank.com
creditcard.bankcomm.cn
intellicc.bcs.cmbchina.com
openapi.boc.cn
mcc.psbc.com
static.psbc.com
mlife.jf365.boc.cn
api-pay.soulapp.cn
```
</details>

## 🧹 解密域名格式清理（瘦身 A）

**原因**：这些不是合法域名格式（纯 IP、IPv6、星号位置不对、含问号等），解密匹配永远命中不了，已从解密列表移除。

<details>
<summary>展开查看被清理的解密域名（共 102 个）</summary>

```
api*.sparke.cn
p*.meituan.net
emdcad*.eastmoney.com
img*.360buyimg.com
omgup*.xiaojukeji.com
oimage*.ydstatic.com
124.250.48.3
101.226.30.36
ggx*.miguvideo.com
nnapp.cloudbae.cn:0
39.103.79.14
103.41.167.*
118.89.204.198
api.weibo.*
appapi.51job*.com
*.xima*.*
180.96.8.44
112.124.203.116
119.29.29.98
*.xmcdn.*
*ziben.com
img0*.benlailife.com
*.api.weibo.*
203.107.1.97
124.70.90.16
api-mifit*.huami.com
182.92.145.50
display*-sc.miguvideo.com
img*.10101111cdn.com
42.187.199.248
i*.hdslb.com
118.31.123.175
101.201.175.228
-i.vip.iqiyi.com
*mangaapi.manhuaren.*
175.102.178.52
cupid.51job*.com
47.100.65.202
api*.tuisong.baidu.com
*-release.wuta-cam.com
*.feidee.*
101.201.62.20
101.227.139.118
tnc*-*.zijieapi.com
v?-api.miaopai.com
cdn.*.chelaileapp.cn
118.31.125.171
39.106.97.84
mage*.if.qidian.com
i-lq.snssdk.com.*
pic?.ajkimg.com
122.14.246.33
gurd.snssdk.com.*
sf*-fe-tos.pglstatp-toutiao.com
103.91.210.141
212.129.159.79
m*.amap.com
140.207.67.231
interface?.music.163.com
101.91.69.26
api-access.pangolin-sdk-toutiao.*com
103.41.167.237
api*.futunn.com
capis*.didapinche.com
103.37.155.60
*.pangolin-sdk-toutiao.*
116.85.2.14
dl*.app.gtja.com
*cupid.iqiyi.com
api-access.pangolin-sdk-toutiao?.com
i*.hoopchina.com.cn
*gaoqingdianshi.com
pinggai*.caixin.com
2402:4e00:1200:ed00:0:9089:6dac:96b6
47.95.49.75
125.215.147.40
47.110.187.87
182.92.244.70
ggic*.miguvideo.com
116.85.2.15
*.pglstatp-toutiao.com.*
yxyapi*.drcuiyutao.com
*.pstatp.com.*
ap*.smzdm.com
l*.51fanli.net
123.249.33.119
118.178.214.118
47.57.181.112
*.ssjlicai.*
101.201.62.26
sa*.tuisong.baidu.com
117.184.40.141
*.flyert.*
img0*.luckincoffeecdn.com
mapi.weibo.*
p*.pstatp.com
interface*.music.163.com
182.92.251.113
47.57.182.96
140.179.224.63
*default.ixigua.com
120.241.*
```
</details>

## JS 脚本本地化

<details>
<summary>展开查看 JS 本地化详情（共 309 条）</summary>

```
- ✅ Netpilot_adblock.js 下载成功
- ⚠️ Netpilot_adblock.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, eval\(
- ⏭️ 12306.js 内容未变，跳过写入
- ⏭️ caixinads.js 内容未变，跳过写入
- ⏭️ fly.js 内容未变，跳过写入
- ⏭️ startup.js 内容未变，跳过写入
- ⏭️ jd_json.js 内容未变，跳过写入
- ⏭️ coolapk.js 内容未变，跳过写入
- ⏭️ shunfeng_json.js 内容未变，跳过写入
- ⏭️ stay.js 内容未变，跳过写入
- ⏭️ UnblockURLinWeChat.js 内容未变，跳过写入
- ⚠️ UnblockURLinWeChat.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ xiaohongshu.js 内容未变，跳过写入
- ⚠️ xiaohongshu.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ wyres.js 内容未变，跳过写入
- ⏭️ xmApp.js 内容未变，跳过写入
- ⏭️ rrtv_json.js 内容未变，跳过写入
- ⚠️ rrtv_json.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ smzdm_json.js 内容未变，跳过写入
- ⏭️ picc_ads.js 内容未变，跳过写入
- ⏭️ ccblife.js 内容未变，跳过写入
- ⏭️ zhangshanggongjiao.js 内容未变，跳过写入
- ⏭️ zheye.min.js 内容未变，跳过写入
- ⚠️ zheye.min.js 可疑模式: \$task\.fetch, \$persistentStore\.write, \$prefs\.setValueForKey
- ⏭️ usmile.js 内容未变，跳过写入
- ⏭️ flyert.js 内容未变，跳过写入
- ⏭️ ltsst-ad.js 内容未变，跳过写入
- ⏭️ 123pan.js 内容未变，跳过写入
- ⚠️ 123pan.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ caiyun_json.js 内容未变，跳过写入
- ⏭️ weibo_json.js 内容未变，跳过写入
- ⚠️ weibo_json.js 可疑模式: eval\(
- ⏭️ weibo_search_topic.json 内容未变，跳过写入
- ⏭️ weibo_search_info.json 内容未变，跳过写入
- ⏭️ kuwo.js 内容未变，跳过写入
- ⏭️ ddxq.js 内容未变，跳过写入
- ⏭️ smzdm_ads.js 内容未变，跳过写入
- ⏭️ Smzdm.js 内容未变，跳过写入
- ⏭️ cnftp.js 内容未变，跳过写入
- ⏭️ wechatApplet.js 内容未变，跳过写入
- ⏭️ fenbi.js 内容未变，跳过写入
- ⏭️ blued.js 内容未变，跳过写入
- ⏭️ bing.js 内容未变，跳过写入
- ⏭️ didiAds.js 内容未变，跳过写入
- ⏭️ soul_ads.js 内容未变，跳过写入
- ⚠️ soul_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ myBlockAds.js 内容未变，跳过写入
- ⏭️ quark.js 内容未变，跳过写入
- ⏭️ pixivAds.js 内容未变，跳过写入
- ⏭️ baidumap.js 内容未变，跳过写入
- ⚠️ baidumap.js 可疑模式: eval\(
- ⏭️ ithome.js 内容未变，跳过写入
- ⏭️ xiaotucc.js 内容未变，跳过写入
- ⏭️ mafengwo.js 内容未变，跳过写入
- ⏭️ qidian.js 内容未变，跳过写入
- ⏭️ pupumarket.js 内容未变，跳过写入
- ⏭️ QuDa.js 内容未变，跳过写入
- ⏭️ netease.adblock.js 内容未变，跳过写入
- ⏭️ dianping.js 内容未变，跳过写入
- ⏭️ reddit.js 内容未变，跳过写入
- ⏭️ caixinAd.js 内容未变，跳过写入
- ⏭️ alicdn.js 内容未变，跳过写入
- ⏭️ miguvideo_ads.js 内容未变，跳过写入
- ⚠️ miguvideo_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ dict-youdao-ad.js 内容未变，跳过写入
- ⏭️ 51job.js 内容未变，跳过写入
- ⏭️ mdb.js 内容未变，跳过写入
- ⏭️ cainiao.js 内容未变，跳过写入
- ⏭️ baishitv.js 内容未变，跳过写入
- ⏭️ zhuanzhuan.js 内容未变，跳过写入
- ⏭️ vgtime.js 内容未变，跳过写入
- ⏭️ foliday.js 内容未变，跳过写入
- ⏭️ dict.js 内容未变，跳过写入
- ⏭️ zhihu_openads.js 内容未变，跳过写入
- ⏭️ yx.js 内容未变，跳过写入
- ⏭️ 51card.js 内容未变，跳过写入
- ⏭️ soda.js 内容未变，跳过写入
- ⏭️ jingxiAd.js 内容未变，跳过写入
- ⏭️ keep.js 内容未变，跳过写入
- ⏭️ keepStyle.js 内容未变，跳过写入
- ⏭️ BahamutAnimeAds.js 内容未变，跳过写入
- ⚠️ BahamutAnimeAds.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ freshippo.js 内容未变，跳过写入
- ✅ redbook.ads.js 下载成功
- ⏭️ cainiao_json.js 内容未变，跳过写入
- ⏭️ 555Ad.js 内容未变，跳过写入
- ⏭️ xjsp.js 内容未变，跳过写入
- ⏭️ iqiyi_open_ads.js 内容未变，跳过写入
- ⏭️ ximalaya_json.js 内容未变，跳过写入
- ⏭️ amap.js 内容未变，跳过写入
- ⏭️ ahfs.js 内容未变，跳过写入
- ⏭️ tieba-proto.js 内容未变，跳过写入
- ⏭️ tieba-json.js 内容未变，跳过写入
- ⏭️ qq-news.js 内容未变，跳过写入
- ⏭️ tuhu.js 内容未变，跳过写入
- ⏭️ qmai.js 内容未变，跳过写入
- ⏭️ zhihu.js 内容未变，跳过写入
- ⏭️ wnbz.js 内容未变，跳过写入
- ⏭️ huifutianxia_ads.js 内容未变，跳过写入
- ⏭️ adrive.js 内容未变，跳过写入
- ⏭️ cmschina.js 内容未变，跳过写入
- ⏭️ lawson.js 内容未变，跳过写入
- ⏭️ PupuSplashAds.js 内容未变，跳过写入
- ⏭️ goofish.js 内容未变，跳过写入
- ⏭️ meiyou_ads.js 内容未变，跳过写入
- ⚠️ meiyou_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ dianyinglieshou.js 内容未变，跳过写入
- ⏭️ jingdong.js 内容未变，跳过写入
- ⏭️ bohe_ads.js 内容未变，跳过写入
- ⏭️ mlxx.js 内容未变，跳过写入
- ⏭️ maimai_ads.js 内容未变，跳过写入
- ⏭️ adsense.js 内容未变，跳过写入
- ⏭️ umetrip_ads.js 内容未变，跳过写入
- ⏭️ amdc.js 内容未变，跳过写入
- ⏭️ applet.js 内容未变，跳过写入
- ✅ replace-body.js 下载成功
- ⏭️ rrtv_json_2.js 内容未变，跳过写入
- ⚠️ rrtv_json_2.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ zhangshanggongjiao_2.js 内容未变，跳过写入
- ⏭️ baidumap_2.js 内容未变，跳过写入
- ⚠️ baidumap_2.js 可疑模式: eval\(
- ⏭️ ithome_2.js 内容未变，跳过写入
- ⏭️ abchina.js 内容未变，跳过写入
- ⏭️ bilibiliManga.js 内容未变，跳过写入
- ⏭️ reddit_2.js 内容未变，跳过写入
- ⏭️ qidian_2.js 内容未变，跳过写入
- ⏭️ pinganads.js 内容未变，跳过写入
- ⏭️ coolapk_2.js 内容未变，跳过写入
- ✅ bdpan.ads.js 下载成功
- ⏭️ 12306_2.js 内容未变，跳过写入
- ⏭️ freshippo_2.js 内容未变，跳过写入
- ✅ redbook.ads_2.js 下载成功
- ⏭️ 555Ad_2.js 内容未变，跳过写入
- ⏭️ fly_2.js 内容未变，跳过写入
- ⏭️ hanglvzongheng.js 内容未变，跳过写入
- ⏭️ chelaile.js 内容未变，跳过写入
- ⏭️ airchina.js 内容未变，跳过写入
- ⏭️ goofish_2.js 内容未变，跳过写入
- ⏭️ req_replace_body.js 内容未变，跳过写入
- ⏭️ mlxx_2.js 内容未变，跳过写入
- ✅ soutushenqi.vip.js 下载成功
- ✅ bdpan.ads_2.js 下载成功
- ⏭️ freshippo_3.js 内容未变，跳过写入
- ✅ redbook.ads_3.js 下载成功
- ✅ soutushenqi.vip_2.js 下载成功
- ✅ bdpan.ads_3.js 下载成功
- ⏭️ bdpan.ads_4.js 内容未变，跳过写入
- ✅ redbook.ads_4.js 下载成功
- ⏭️ soutushenqi.vip_3.js 内容未变，跳过写入
- ✅ bdpan.ads_5.js 下载成功
- ✅ bdpan.ads_6.js 下载成功
- ✅ redbook.ads_5.js 下载成功
- ✅ bdpan.ads_7.js 下载成功
- ✅ redbook.ads_6.js 下载成功
- ✅ redbook.ads_7.js 下载成功
- ✅ redbook.ads_8.js 下载成功
- ⏭️ 12306.js 内容未变，跳过写入
- ⏭️ caixinads.js 内容未变，跳过写入
- ⏭️ fly.js 内容未变，跳过写入
- ⏭️ startup.js 内容未变，跳过写入
- ⏭️ jd_json.js 内容未变，跳过写入
- ⏭️ coolapk.js 内容未变，跳过写入
- ⏭️ shunfeng_json.js 内容未变，跳过写入
- ⏭️ stay.js 内容未变，跳过写入
- ⏭️ UnblockURLinWeChat.js 内容未变，跳过写入
- ⚠️ UnblockURLinWeChat.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ❌ xiaohongshu.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://github.com/ddgksf2013/Scripts/raw/master/xiaohongshu.js
- ❌ xiaohongshu.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://github.com/ddgksf2013/Scripts/raw/master/xiaohongshu.js
- ❌ xiaohongshu.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://github.com/ddgksf2013/Scripts/raw/master/xiaohongshu.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ❌ wyres.js 下载失败，已丢弃引用（下次会重试）: 404 Client Error: Not Found for url: https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js
- ⏭️ xmApp.js 内容未变，跳过写入
- ⏭️ shunfeng_json.js 内容未变，跳过写入
- ✅ replace-body.js 下载成功
- ⏭️ rrtv_json_2.js 内容未变，跳过写入
- ⚠️ rrtv_json_2.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ rrtv_json.js 内容未变，跳过写入
- ⚠️ rrtv_json.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ smzdm_json.js 内容未变，跳过写入
- ⏭️ picc_ads.js 内容未变，跳过写入
- ⏭️ ccblife.js 内容未变，跳过写入
- ⏭️ zhangshanggongjiao_2.js 内容未变，跳过写入
- ⏭️ zhangshanggongjiao.js 内容未变，跳过写入
- ⏭️ zheye.min.js 内容未变，跳过写入
- ⚠️ zheye.min.js 可疑模式: \$task\.fetch, \$persistentStore\.write, \$prefs\.setValueForKey
- ⏭️ usmile.js 内容未变，跳过写入
- ⏭️ flyert.js 内容未变，跳过写入
- ⏭️ ltsst-ad.js 内容未变，跳过写入
- ⏭️ 123pan.js 内容未变，跳过写入
- ⚠️ 123pan.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ caiyun_json.js 内容未变，跳过写入
- ⏭️ weibo_json.js 内容未变，跳过写入
- ⚠️ weibo_json.js 可疑模式: eval\(
- ⏭️ weibo_search_topic.json 内容未变，跳过写入
- ⏭️ weibo_search_info.json 内容未变，跳过写入
- ⏭️ kuwo.js 内容未变，跳过写入
- ⏭️ ddxq.js 内容未变，跳过写入
- ⏭️ smzdm_ads.js 内容未变，跳过写入
- ⏭️ Smzdm.js 内容未变，跳过写入
- ⏭️ cnftp.js 内容未变，跳过写入
- ⏭️ wechatApplet.js 内容未变，跳过写入
- ⏭️ fenbi.js 内容未变，跳过写入
- ⏭️ blued.js 内容未变，跳过写入
- ⏭️ bing.js 内容未变，跳过写入
- ⏭️ didiAds.js 内容未变，跳过写入
- ⏭️ soul_ads.js 内容未变，跳过写入
- ⚠️ soul_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ myBlockAds.js 内容未变，跳过写入
- ⏭️ quark.js 内容未变，跳过写入
- ⏭️ quark.js 内容未变，跳过写入
- ⏭️ pixivAds.js 内容未变，跳过写入
- ⏭️ baidumap_2.js 内容未变，跳过写入
- ⚠️ baidumap_2.js 可疑模式: eval\(
- ⏭️ ithome_2.js 内容未变，跳过写入
- ⏭️ ithome.js 内容未变，跳过写入
- ⏭️ abchina.js 内容未变，跳过写入
- ⏭️ xiaotucc.js 内容未变，跳过写入
- ⏭️ mafengwo.js 内容未变，跳过写入
- ⏭️ bilibiliManga.js 内容未变，跳过写入
- ⏭️ qidian.js 内容未变，跳过写入
- ⏭️ pupumarket.js 内容未变，跳过写入
- ⏭️ QuDa.js 内容未变，跳过写入
- ⏭️ netease.adblock.js 内容未变，跳过写入
- ⏭️ dianping.js 内容未变，跳过写入
- ⏭️ reddit_2.js 内容未变，跳过写入
- ⏭️ reddit.js 内容未变，跳过写入
- ⏭️ caixinAd.js 内容未变，跳过写入
- ⏭️ caixinads.js 内容未变，跳过写入
- ⏭️ alicdn.js 内容未变，跳过写入
- ⏭️ xiaohongshu.js 内容未变，跳过写入
- ⚠️ xiaohongshu.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ miguvideo_ads.js 内容未变，跳过写入
- ⚠️ miguvideo_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ dict-youdao-ad.js 内容未变，跳过写入
- ⏭️ 51job.js 内容未变，跳过写入
- ⏭️ mdb.js 内容未变，跳过写入
- ⏭️ cainiao.js 内容未变，跳过写入
- ⏭️ baishitv.js 内容未变，跳过写入
- ⏭️ qidian_2.js 内容未变，跳过写入
- ⏭️ zhuanzhuan.js 内容未变，跳过写入
- ⏭️ vgtime.js 内容未变，跳过写入
- ⏭️ foliday.js 内容未变，跳过写入
- ⏭️ dict.js 内容未变，跳过写入
- ⏭️ zhihu_openads.js 内容未变，跳过写入
- ⏭️ yx.js 内容未变，跳过写入
- ⏭️ 51card.js 内容未变，跳过写入
- ⏭️ soda.js 内容未变，跳过写入
- ⏭️ stay.js 内容未变，跳过写入
- ⏭️ jd_json.js 内容未变，跳过写入
- ⏭️ jingxiAd.js 内容未变，跳过写入
- ⏭️ startup.js 内容未变，跳过写入
- ⏭️ pinganads.js 内容未变，跳过写入
- ⏭️ keepStyle.js 内容未变，跳过写入
- ⏭️ keep.js 内容未变，跳过写入
- ⏭️ BahamutAnimeAds.js 内容未变，跳过写入
- ⚠️ BahamutAnimeAds.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ coolapk_2.js 内容未变，跳过写入
- ⏭️ coolapk.js 内容未变，跳过写入
- ✅ bdpan.ads_3.js 下载成功（同名冲突，重命名）
- ⏭️ 12306_2.js 内容未变，跳过写入
- ⏭️ 12306.js 内容未变，跳过写入
- ⏭️ freshippo_3.js 内容未变，跳过写入
- ✅ redbook.ads.js 下载成功
- ⏭️ cainiao_json.js 内容未变，跳过写入
- ⏭️ 555Ad_2.js 内容未变，跳过写入
- ⏭️ 555Ad.js 内容未变，跳过写入
- ⏭️ fly_2.js 内容未变，跳过写入
- ⏭️ xjsp.js 内容未变，跳过写入
- ⏭️ hanglvzongheng.js 内容未变，跳过写入
- ⏭️ fly.js 内容未变，跳过写入
- ⏭️ iqiyi_open_ads.js 内容未变，跳过写入
- ⏭️ chelaile.js 内容未变，跳过写入
- ⏭️ ximalaya_json.js 内容未变，跳过写入
- ⏭️ amap.js 内容未变，跳过写入
- ⏭️ ahfs.js 内容未变，跳过写入
- ⏭️ tieba-proto.js 内容未变，跳过写入
- ⏭️ tieba-json.js 内容未变，跳过写入
- ⏭️ qq-news.js 内容未变，跳过写入
- ⏭️ tuhu.js 内容未变，跳过写入
- ⏭️ qmai.js 内容未变，跳过写入
- ⏭️ zhihu.js 内容未变，跳过写入
- ⏭️ wnbz.js 内容未变，跳过写入
- ⏭️ huifutianxia_ads.js 内容未变，跳过写入
- ⏭️ baidumap.js 内容未变，跳过写入
- ⚠️ baidumap.js 可疑模式: eval\(
- ⏭️ adrive.js 内容未变，跳过写入
- ⏭️ cmschina.js 内容未变，跳过写入
- ⏭️ airchina.js 内容未变，跳过写入
- ⏭️ lawson.js 内容未变，跳过写入
- ⏭️ PupuSplashAds.js 内容未变，跳过写入
- ⏭️ goofish_2.js 内容未变，跳过写入
- ⏭️ req_replace_body.js 内容未变，跳过写入
- ⏭️ meiyou_ads.js 内容未变，跳过写入
- ⚠️ meiyou_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ dianyinglieshou.js 内容未变，跳过写入
- ⏭️ jingdong.js 内容未变，跳过写入
- ⏭️ bohe_ads.js 内容未变，跳过写入
- ⏭️ mlxx_2.js 内容未变，跳过写入
- ⏭️ maimai_ads.js 内容未变，跳过写入
- ⏭️ adsense.js 内容未变，跳过写入
- ✅ soutushenqi.vip.js 下载成功
- ⏭️ umetrip_ads.js 内容未变，跳过写入
- ⏭️ amdc.js 内容未变，跳过写入
- ⏭️ applet.js 内容未变，跳过写入
```
</details>

🩺 Shield模块: 健康检查通过（309637 条规则，12.6 MB）

✅ Shield 模块已写入，代理 48864 条，去广告 260773 条

### 🧹 Direct 影子规则清理（共 532 条）

**原因**：这些域名在 Shield 里已有不同策略的同类型规则，Shield 排在上面先命中，Direct 里这条永远走不到。

<details>
<summary>展开查看被清理的影子规则（532 条）</summary>

```
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
DOMAIN-SUFFIX,1o057bolbb.com,DIRECT
DOMAIN-SUFFIX,1rtb.com,DIRECT
DOMAIN-SUFFIX,1rtb.net,DIRECT
DOMAIN-SUFFIX,1sapp.com,DIRECT
DOMAIN-SUFFIX,2481e.com,DIRECT
DOMAIN-SUFFIX,25662zubo23739.com,DIRECT
DOMAIN-SUFFIX,265.com,DIRECT
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,37rk0rihje.com,DIRECT
DOMAIN-SUFFIX,39jz.com,DIRECT
DOMAIN-SUFFIX,3p8801.co,DIRECT
DOMAIN-SUFFIX,4009997658.com,DIRECT
DOMAIN-SUFFIX,50bang.org,DIRECT
DOMAIN-SUFFIX,51.la,DIRECT
DOMAIN-SUFFIX,518ad.com,DIRECT
DOMAIN-SUFFIX,54kefu.net,DIRECT
DOMAIN-SUFFIX,55726zubo56686.com,DIRECT
DOMAIN-SUFFIX,5684t.net,DIRECT
DOMAIN-SUFFIX,57573zubo36833.com,DIRECT
DOMAIN-SUFFIX,595image.com,DIRECT
DOMAIN-SUFFIX,5enhjla7z.com,DIRECT
DOMAIN-SUFFIX,5hffr1p22j.com,DIRECT
DOMAIN-SUFFIX,5hte21mz.com,DIRECT
DOMAIN-SUFFIX,609999.xyz,DIRECT
DOMAIN-SUFFIX,6333.tv,DIRECT
DOMAIN-SUFFIX,644446.com,DIRECT
DOMAIN-SUFFIX,68287zubo85737.com,DIRECT
DOMAIN-SUFFIX,693836.com,DIRECT
DOMAIN-SUFFIX,6fm4dcpj31.com,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,91cy.app,DIRECT
DOMAIN-SUFFIX,93692zubo66936.com,DIRECT
DOMAIN-SUFFIX,961.com,DIRECT
DOMAIN-SUFFIX,96382zubo66756.com,DIRECT
DOMAIN-SUFFIX,99thz.com,DIRECT
DOMAIN-SUFFIX,9ht.com,DIRECT
DOMAIN-SUFFIX,a4xvv2g18l.com,DIRECT
DOMAIN-SUFFIX,aa77kk.com,DIRECT
DOMAIN-SUFFIX,abbyychina.com,DIRECT
DOMAIN-SUFFIX,acobt.tech,DIRECT
DOMAIN-SUFFIX,acs.org,DIRECT
DOMAIN-SUFFIX,ad7.com,DIRECT
DOMAIN-SUFFIX,adbiding.com,DIRECT
DOMAIN-SUFFIX,adinall.com,DIRECT
DOMAIN-SUFFIX,adkwai.com,DIRECT
DOMAIN-SUFFIX,ads8.com,DIRECT
DOMAIN-SUFFIX,adsame.com,DIRECT
DOMAIN-SUFFIX,adsmogo.com,DIRECT
DOMAIN-SUFFIX,adsmogo.mobi,DIRECT
DOMAIN-SUFFIX,adsmogo.net,DIRECT
DOMAIN-SUFFIX,adukwai.com,DIRECT
DOMAIN-SUFFIX,adups.com,DIRECT
DOMAIN-SUFFIX,adview.com,DIRECT
DOMAIN-SUFFIX,adwangmai.com,DIRECT
DOMAIN-SUFFIX,adwo.com,DIRECT
DOMAIN-SUFFIX,adxvip.com,DIRECT
DOMAIN-SUFFIX,aeqfuyc.com,DIRECT
DOMAIN-SUFFIX,age.tv,DIRECT
DOMAIN-SUFFIX,agedm.app,DIRECT
DOMAIN-SUFFIX,agefans.com,DIRECT
DOMAIN-SUFFIX,agora.io,DIRECT
DOMAIN-SUFFIX,aiclk.com,DIRECT
DOMAIN-SUFFIX,ainb01010zh.com,DIRECT
DOMAIN-SUFFIX,ainb12251zh.com,DIRECT
DOMAIN-SUFFIX,aivaylaco.com,DIRECT
DOMAIN-SUFFIX,aiwanma99.com,DIRECT
DOMAIN-SUFFIX,aizhantj.com,DIRECT
DOMAIN-SUFFIX,alibabacloud.com,DIRECT
DOMAIN-SUFFIX,alicloud.com,DIRECT
DOMAIN-SUFFIX,allyes.com,DIRECT
DOMAIN-SUFFIX,anquan.org,DIRECT
DOMAIN-SUFFIX,app-measurement.com,DIRECT
DOMAIN-SUFFIX,appadhoc.com,DIRECT
DOMAIN-SUFFIX,as.mr,DIRECT
DOMAIN-SUFFIX,asmr.gay,DIRECT
DOMAIN-SUFFIX,avstar4.com,DIRECT
DOMAIN-SUFFIX,baidustatic.com,DIRECT
DOMAIN-SUFFIX,baifendian.com,DIRECT
DOMAIN-SUFFIX,baihemob.com,DIRECT
DOMAIN-SUFFIX,baomihua.com,DIRECT
DOMAIN-SUFFIX,bartender.cc,DIRECT
DOMAIN-SUFFIX,bayescom.com,DIRECT
DOMAIN-SUFFIX,beizi.biz,DIRECT
DOMAIN-SUFFIX,bequgew.com,DIRECT
DOMAIN-SUFFIX,betterzipcn.com,DIRECT
DOMAIN-SUFFIX,beyondcompare.cc,DIRECT
DOMAIN-SUFFIX,binancezh.kim,DIRECT
DOMAIN-SUFFIX,binancezh.link,DIRECT
DOMAIN-SUFFIX,btrbdf.com,DIRECT
DOMAIN-SUFFIX,bxtag.com,DIRECT
DOMAIN-SUFFIX,byteorge.com,DIRECT
DOMAIN-SUFFIX,ca168.com,DIRECT
DOMAIN-SUFFIX,calgoncarbon-china.com,DIRECT
DOMAIN-SUFFIX,caomeixz7.xyz,DIRECT
DOMAIN-SUFFIX,cartx.cloud,DIRECT
DOMAIN-SUFFIX,cdn-gw-dv.vip,DIRECT
DOMAIN-SUFFIX,cdntips.net,DIRECT
DOMAIN-SUFFIX,ceremony79.com,DIRECT
DOMAIN-SUFFIX,cgcg01010ht.com,DIRECT
DOMAIN-SUFFIX,cgcg01060ht.com,DIRECT
DOMAIN-SUFFIX,chinamule.com,DIRECT
DOMAIN-SUFFIX,chshcms.net,DIRECT
DOMAIN-SUFFIX,cjmakeding.com,DIRECT
DOMAIN-SUFFIX,cloooud.com,DIRECT
DOMAIN-SUFFIX,cnzz.com,DIRECT
DOMAIN-SUFFIX,cnzz.net,DIRECT
DOMAIN-SUFFIX,coreldrawchina.com,DIRECT
DOMAIN-SUFFIX,cp7iys8fp.com,DIRECT
DOMAIN-SUFFIX,cpatrk.net,DIRECT
DOMAIN-SUFFIX,cr-nielsen.com,DIRECT
DOMAIN-SUFFIX,csaimall.com,DIRECT
DOMAIN-SUFFIX,ctobsnssdk.com,DIRECT
DOMAIN-SUFFIX,ctyun.online,DIRECT
DOMAIN-SUFFIX,cxacg.com,DIRECT
DOMAIN-SUFFIX,daraz.com,DIRECT
DOMAIN-SUFFIX,dazhantai.com,DIRECT
DOMAIN-SUFFIX,ddgjjj.com,DIRECT
DOMAIN-SUFFIX,ddmap.com,DIRECT
DOMAIN-SUFFIX,detailroi.com,DIRECT
DOMAIN-SUFFIX,dialogue32.com,DIRECT
DOMAIN-SUFFIX,dianru.com,DIRECT
DOMAIN-SUFFIX,dmzj.com,DIRECT
DOMAIN-SUFFIX,do-global.com,DIRECT
DOMAIN-SUFFIX,docer.com,DIRECT
DOMAIN-SUFFIX,dollphoin.site,DIRECT
DOMAIN-SUFFIX,dongmansoft.com,DIRECT
DOMAIN-SUFFIX,duangks.com,DIRECT
DOMAIN-SUFFIX,duapps.com,DIRECT
DOMAIN-SUFFIX,dui88.com,DIRECT
DOMAIN-SUFFIX,dutils.com,DIRECT
DOMAIN-SUFFIX,dydab.com,DIRECT
DOMAIN-SUFFIX,dytuj6zs26.com,DIRECT
DOMAIN-SUFFIX,dzjzg.com,DIRECT
DOMAIN-SUFFIX,easyrecoverychina.com,DIRECT
DOMAIN-SUFFIX,easytomessage.com,DIRECT
DOMAIN-SUFFIX,ediuschina.com,DIRECT
DOMAIN-SUFFIX,eeyy.com,DIRECT
DOMAIN-SUFFIX,effirst.com,DIRECT
DOMAIN-SUFFIX,eilieili.cc,DIRECT
DOMAIN-SUFFIX,emarbox.com,DIRECT
DOMAIN-SUFFIX,evyy.net,DIRECT
DOMAIN-SUFFIX,eyiyoxz.xyz,DIRECT
DOMAIN-SUFFIX,fancyapi.com,DIRECT
DOMAIN-SUFFIX,fancydsp.com,DIRECT
DOMAIN-SUFFIX,fastapi.net,DIRECT
DOMAIN-SUFFIX,fengyixin.com,DIRECT
DOMAIN-SUFFIX,fenxi.com,DIRECT
DOMAIN-SUFFIX,fi11.com,DIRECT
DOMAIN-SUFFIX,flstudiochina.com,DIRECT
DOMAIN-SUFFIX,foisonad.com,DIRECT
DOMAIN-SUFFIX,footseen.com,DIRECT
DOMAIN-SUFFIX,fotao9.com,DIRECT
DOMAIN-SUFFIX,fugetech.com,DIRECT
DOMAIN-SUFFIX,furrybar.com,DIRECT
DOMAIN-SUFFIX,futu5.com,DIRECT
DOMAIN-SUFFIX,futuau.com,DIRECT
DOMAIN-SUFFIX,futuesop.com,DIRECT
DOMAIN-SUFFIX,futufin.com,DIRECT
DOMAIN-SUFFIX,futuhn.com,DIRECT
DOMAIN-SUFFIX,futuniuniu.com,DIRECT
DOMAIN-SUFFIX,futunn.com,DIRECT
DOMAIN-SUFFIX,futustatic.com,DIRECT
DOMAIN-SUFFIX,fututrade.com,DIRECT
DOMAIN-SUFFIX,fututrustee.com,DIRECT
DOMAIN-SUFFIX,fxltsbl.com,DIRECT
DOMAIN-SUFFIX,g8hh.com,DIRECT
DOMAIN-SUFFIX,gainifyads.com,DIRECT
DOMAIN-SUFFIX,galaxyappstore.com,DIRECT
DOMAIN-SUFFIX,gdtimg.com,DIRECT
DOMAIN-SUFFIX,genshinimpact.com,DIRECT
DOMAIN-SUFFIX,gepush.com,DIRECT
DOMAIN-SUFFIX,getui.com,DIRECT
DOMAIN-SUFFIX,getui.net,DIRECT
DOMAIN-SUFFIX,gf.app,DIRECT
DOMAIN-SUFFIX,ggai12180cp.com,DIRECT
DOMAIN-SUFFIX,giocdn.com,DIRECT
DOMAIN-SUFFIX,gkuresx.com,DIRECT
DOMAIN-SUFFIX,gnla02051qp.com,DIRECT
DOMAIN-SUFFIX,gnla02070qp.com,DIRECT
DOMAIN-SUFFIX,gnla02071qp.com,DIRECT
DOMAIN-SUFFIX,gridsum.com,DIRECT
DOMAIN-SUFFIX,gridsumdissector.com,DIRECT
DOMAIN-SUFFIX,growingio.com,DIRECT
DOMAIN-SUFFIX,gsk801310hh.com,DIRECT
DOMAIN-SUFFIX,gsk801311hh.com,DIRECT
DOMAIN-SUFFIX,gtags.net,DIRECT
DOMAIN-SUFFIX,guangtuikeji.com,DIRECT
DOMAIN-SUFFIX,guitarpro.cc,DIRECT
DOMAIN-SUFFIX,guomob.com,DIRECT
DOMAIN-SUFFIX,gvt1-cn.com,DIRECT
DOMAIN-SUFFIX,gvt2-cn.com,DIRECT
DOMAIN-SUFFIX,gw-dv.vip,DIRECT
DOMAIN-SUFFIX,gw7jpuouik.com,DIRECT
DOMAIN-SUFFIX,gz-data.com,DIRECT
DOMAIN-SUFFIX,gzads.com,DIRECT
DOMAIN-SUFFIX,h6295.com,DIRECT
DOMAIN-SUFFIX,hanjutv.com,DIRECT
DOMAIN-SUFFIX,hanlinzhijia.net,DIRECT
DOMAIN-SUFFIX,he2d.com,DIRECT
DOMAIN-SUFFIX,hechaji.com,DIRECT
DOMAIN-SUFFIX,heyuedi.com,DIRECT
DOMAIN-SUFFIX,hlstlyy.com,DIRECT
DOMAIN-SUFFIX,honkaiimpact3.com,DIRECT
DOMAIN-SUFFIX,honkaistarrail.com,DIRECT
DOMAIN-SUFFIX,hotcoin.com,DIRECT
DOMAIN-SUFFIX,hoyo.link,DIRECT
DOMAIN-SUFFIX,hoyoverse.com,DIRECT
DOMAIN-SUFFIX,hpstore-china.com,DIRECT
DOMAIN-SUFFIX,hshsxkj.com,DIRECT
DOMAIN-SUFFIX,huaban.com,DIRECT
DOMAIN-SUFFIX,huati.cc,DIRECT
DOMAIN-SUFFIX,hubpd.com,DIRECT
DOMAIN-SUFFIX,huishenghuiying.com,DIRECT
DOMAIN-SUFFIX,hungfei.com,DIRECT
DOMAIN-SUFFIX,ibwm5lynb6.com,DIRECT
DOMAIN-SUFFIX,iciba.com,DIRECT
DOMAIN-SUFFIX,id6.me,DIRECT
DOMAIN-SUFFIX,idmchina.net,DIRECT
DOMAIN-SUFFIX,idouyinvod.com,DIRECT
DOMAIN-SUFFIX,iemiq.com,DIRECT
DOMAIN-SUFFIX,ifawj9hvvl.com,DIRECT
DOMAIN-SUFFIX,igexin.com,DIRECT
DOMAIN-SUFFIX,igkbroker.com,DIRECT
DOMAIN-SUFFIX,imazingchina.com,DIRECT
DOMAIN-SUFFIX,imindmap.cc,DIRECT
DOMAIN-SUFFIX,immediate49.com,DIRECT
DOMAIN-SUFFIX,imtmp.net,DIRECT
DOMAIN-SUFFIX,inmense.site,DIRECT
DOMAIN-SUFFIX,inshotapp.com,DIRECT
DOMAIN-SUFFIX,institution2.com,DIRECT
DOMAIN-SUFFIX,inte.net,DIRECT
DOMAIN-SUFFIX,ip.plus,DIRECT
DOMAIN-SUFFIX,ipinyou.com,DIRECT
DOMAIN-SUFFIX,iplaysoft.com,DIRECT
DOMAIN-SUFFIX,irs01.com,DIRECT
DOMAIN-SUFFIX,irs01.net,DIRECT
DOMAIN-SUFFIX,irs03.com,DIRECT
DOMAIN-SUFFIX,istartsurf.com,DIRECT
DOMAIN-SUFFIX,itigergrowth.com,DIRECT
DOMAIN-SUFFIX,itigergrowtha.com,DIRECT
DOMAIN-SUFFIX,itigerup.com,DIRECT
DOMAIN-SUFFIX,jab88.com,DIRECT
DOMAIN-SUFFIX,jaccsz.com,DIRECT
DOMAIN-SUFFIX,jbsy20riz9.com,DIRECT
DOMAIN-SUFFIX,jddaw.com,DIRECT
DOMAIN-SUFFIX,jddebug.com,DIRECT
DOMAIN-SUFFIX,jesgoo.com,DIRECT
DOMAIN-SUFFIX,jhxl.org,DIRECT
DOMAIN-SUFFIX,jiankongbao.com,DIRECT
DOMAIN-SUFFIX,jiaopei.com,DIRECT
DOMAIN-SUFFIX,jinlianchu.com,DIRECT
DOMAIN-SUFFIX,jm3uvitq0.com,DIRECT
DOMAIN-SUFFIX,jobbole.com,DIRECT
DOMAIN-SUFFIX,jollyspring.com,DIRECT
DOMAIN-SUFFIX,joox.com,DIRECT
DOMAIN-SUFFIX,jpush.io,DIRECT
DOMAIN-SUFFIX,kaiyun.com,DIRECT
DOMAIN-SUFFIX,kejet.com,DIRECT
DOMAIN-SUFFIX,kejet.net,DIRECT
DOMAIN-SUFFIX,keyshot.cc,DIRECT
DOMAIN-SUFFIX,kickoffo.site,DIRECT
DOMAIN-SUFFIX,kimi.ai,DIRECT
DOMAIN-SUFFIX,klingxai.com,DIRECT
DOMAIN-SUFFIX,kmqianneng66.com,DIRECT
DOMAIN-SUFFIX,koebpmhcce.com,DIRECT
DOMAIN-SUFFIX,kuaizip.com,DIRECT
DOMAIN-SUFFIX,kuheju.com,DIRECT
DOMAIN-SUFFIX,kuke.com,DIRECT
DOMAIN-SUFFIX,ky595images.com,DIRECT
DOMAIN-SUFFIX,lady177.com,DIRECT
DOMAIN-SUFFIX,laohu8.com,DIRECT
DOMAIN-SUFFIX,lbctrl.com,DIRECT
DOMAIN-SUFFIX,lbkrs.com,DIRECT
DOMAIN-SUFFIX,ldplayer.net,DIRECT
DOMAIN-SUFFIX,like.video,DIRECT
DOMAIN-SUFFIX,likee.video,DIRECT
DOMAIN-SUFFIX,likeevideo.ru,DIRECT
DOMAIN-SUFFIX,linezing.com,DIRECT
DOMAIN-SUFFIX,linkhaitao.com,DIRECT
DOMAIN-SUFFIX,liuhanyu.com,DIRECT
DOMAIN-SUFFIX,liuxiaotong.com,DIRECT
DOMAIN-SUFFIX,logoshejishi.com,DIRECT
DOMAIN-SUFFIX,longzhulive.com,DIRECT
DOMAIN-SUFFIX,loukky.com,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,luxads.net,DIRECT
DOMAIN-SUFFIX,lxting.com,DIRECT
DOMAIN-SUFFIX,lydownload.net,DIRECT
DOMAIN-SUFFIX,lymxj.com,DIRECT
DOMAIN-SUFFIX,m43ocq1uoj.com,DIRECT
DOMAIN-SUFFIX,maa.plus,DIRECT
DOMAIN-SUFFIX,madserving.com,DIRECT
DOMAIN-SUFFIX,mairuanwang.com,DIRECT
DOMAIN-SUFFIX,makeding.com,DIRECT
DOMAIN-SUFFIX,mangafuna.xyz,DIRECT
DOMAIN-SUFFIX,maxesads.com,DIRECT
DOMAIN-SUFFIX,mdex.com,DIRECT
DOMAIN-SUFFIX,mediav.com,DIRECT
DOMAIN-SUFFIX,meitustat.com,DIRECT
DOMAIN-SUFFIX,metcn.com,DIRECT
DOMAIN-SUFFIX,miaozhen.com,DIRECT
DOMAIN-SUFFIX,minimax.io,DIRECT
DOMAIN-SUFFIX,miniso.com,DIRECT
DOMAIN-SUFFIX,mmstat.com,DIRECT
DOMAIN-SUFFIX,mob.com,DIRECT
DOMAIN-SUFFIX,moomoo.com,DIRECT
DOMAIN-SUFFIX,moomooequity.com,DIRECT
DOMAIN-SUFFIX,moomootrustee.com,DIRECT
DOMAIN-SUFFIX,moonshot.ai,DIRECT
DOMAIN-SUFFIX,myapp.com,DIRECT
DOMAIN-SUFFIX,mycleanmymac.com,DIRECT
DOMAIN-SUFFIX,mytanwan.com,DIRECT
DOMAIN-SUFFIX,n0vadesktop.com,DIRECT
DOMAIN-SUFFIX,n69.com,DIRECT
DOMAIN-SUFFIX,nalook.com,DIRECT
DOMAIN-SUFFIX,nasimobi.com,DIRECT
DOMAIN-SUFFIX,nb4ds7c13d.com,DIRECT
DOMAIN-SUFFIX,networkbench.com,DIRECT
DOMAIN-SUFFIX,news-cdn.site,DIRECT
DOMAIN-SUFFIX,niuk12020gi.com,DIRECT
DOMAIN-SUFFIX,norislam.com,DIRECT
DOMAIN-SUFFIX,nq6jitu4y.com,DIRECT
DOMAIN-SUFFIX,nt.app,DIRECT
DOMAIN-SUFFIX,ntfsformac.cc,DIRECT
DOMAIN-SUFFIX,oadz.com,DIRECT
DOMAIN-SUFFIX,officesoftcn.com,DIRECT
DOMAIN-SUFFIX,okaapps.com,DIRECT
DOMAIN-SUFFIX,oklink.com,DIRECT
DOMAIN-SUFFIX,omobi.cc,DIRECT
DOMAIN-SUFFIX,onegg.site,DIRECT
DOMAIN-SUFFIX,open-open.com,DIRECT
DOMAIN-SUFFIX,openinstall.io,DIRECT
DOMAIN-SUFFIX,openlanguage.com,DIRECT
DOMAIN-SUFFIX,optaim.com,DIRECT
DOMAIN-SUFFIX,optimix.asia,DIRECT
DOMAIN-SUFFIX,opus-gaming.com,DIRECT
DOMAIN-SUFFIX,orsoon.com,DIRECT
DOMAIN-SUFFIX,oschina.net,DIRECT
DOMAIN-SUFFIX,oyz61nhz8.com,DIRECT
DOMAIN-SUFFIX,pagechoice.com,DIRECT
DOMAIN-SUFFIX,pagechoice.net,DIRECT
DOMAIN-SUFFIX,paime.com,DIRECT
DOMAIN-SUFFIX,pangolin-dsp-toutiao.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao1.com,DIRECT
DOMAIN-SUFFIX,pdfexpert.cc,DIRECT
DOMAIN-SUFFIX,penxiangge.com,DIRECT
DOMAIN-SUFFIX,pglstatp-toutiao.com,DIRECT
DOMAIN-SUFFIX,photozoomchina.com,DIRECT
DOMAIN-SUFFIX,piaohua.com,DIRECT
DOMAIN-SUFFIX,picacgp.com,DIRECT
DOMAIN-SUFFIX,pikpak.me,DIRECT
DOMAIN-SUFFIX,pikpakdrive.com,DIRECT
DOMAIN-SUFFIX,pixivic.com,DIRECT
DOMAIN-SUFFIX,po1c0tw4b2.com,DIRECT
DOMAIN-SUFFIX,pokemon-unitepgame.com,DIRECT
DOMAIN-SUFFIX,powercx.com,DIRECT
DOMAIN-SUFFIX,pp8.com,DIRECT
DOMAIN-SUFFIX,prts.plus,DIRECT
DOMAIN-SUFFIX,puata.info,DIRECT
DOMAIN-SUFFIX,purpose36.com,DIRECT
DOMAIN-SUFFIX,qh7ptb6mc.com,DIRECT
DOMAIN-SUFFIX,qhupdate.com,DIRECT
DOMAIN-SUFFIX,qiao-cn.com,DIRECT
DOMAIN-SUFFIX,qifake.com,DIRECT
DOMAIN-SUFFIX,qiyukf.com,DIRECT
DOMAIN-SUFFIX,qkixeld.xyz,DIRECT
DOMAIN-SUFFIX,qoder.com,DIRECT
DOMAIN-SUFFIX,qq2tdd0xx.com,DIRECT
DOMAIN-SUFFIX,qtmojo.com,DIRECT
DOMAIN-SUFFIX,qttunion.com,DIRECT
DOMAIN-SUFFIX,quantil.com,DIRECT
DOMAIN-SUFFIX,qujishu.com,DIRECT
DOMAIN-SUFFIX,qumi.com,DIRECT
DOMAIN-SUFFIX,qwen.ai,DIRECT
DOMAIN-SUFFIX,qwenlm.ai,DIRECT
DOMAIN-SUFFIX,qwq.moe,DIRECT
DOMAIN-SUFFIX,qwuylnl.com,DIRECT
DOMAIN-SUFFIX,qxwoiv.com,DIRECT
DOMAIN-SUFFIX,qypaizhuo.com,DIRECT
DOMAIN-SUFFIX,qzlog.com,DIRECT
DOMAIN-SUFFIX,ranfenghd.com,DIRECT
DOMAIN-SUFFIX,rawchen.com,DIRECT
DOMAIN-SUFFIX,richlifeads.ru,DIRECT
DOMAIN-SUFFIX,rkcfmfm97.com,DIRECT
DOMAIN-SUFFIX,rouding.com,DIRECT
DOMAIN-SUFFIX,rumt-sg.com,DIRECT
DOMAIN-SUFFIX,rumt-zh.com,DIRECT
DOMAIN-SUFFIX,s0p6s02x28.com,DIRECT
DOMAIN-SUFFIX,sbird.xyz,DIRECT
DOMAIN-SUFFIX,sci-hub.ee,DIRECT
DOMAIN-SUFFIX,sdqoi2d.com,DIRECT
DOMAIN-SUFFIX,shankejingling.com,DIRECT
DOMAIN-SUFFIX,shenshiads.com,DIRECT
DOMAIN-SUFFIX,shoppkk.com,DIRECT
DOMAIN-SUFFIX,shunchangzhixing.com,DIRECT
DOMAIN-SUFFIX,sifangclub.com,DIRECT
DOMAIN-SUFFIX,smartmad.com,DIRECT
DOMAIN-SUFFIX,soarpower.com,DIRECT
DOMAIN-SUFFIX,solitaire47.com,DIRECT
DOMAIN-SUFFIX,spst2.com,DIRECT
DOMAIN-SUFFIX,synacast.com,DIRECT
DOMAIN-SUFFIX,takungpao.com,DIRECT
DOMAIN-SUFFIX,talkingdata.com,DIRECT
DOMAIN-SUFFIX,talkingdata.net,DIRECT
DOMAIN-SUFFIX,tantaly.com,DIRECT
DOMAIN-SUFFIX,tanwanyx.com,DIRECT
DOMAIN-SUFFIX,tanx.com,DIRECT
DOMAIN-SUFFIX,tapdb.com,DIRECT
DOMAIN-SUFFIX,tapdb.net,DIRECT
DOMAIN-SUFFIX,tapulsads.ru,DIRECT
DOMAIN-SUFFIX,tc911.vip,DIRECT
DOMAIN-SUFFIX,tcl.com,DIRECT
DOMAIN-SUFFIX,tencentmind.com,DIRECT
DOMAIN-SUFFIX,tenddata.com,DIRECT
DOMAIN-SUFFIX,tfogc.com,DIRECT
DOMAIN-SUFFIX,thzu.cc,DIRECT
DOMAIN-SUFFIX,tigerbbs.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.net,DIRECT
DOMAIN-SUFFIX,tigerfintech.com,DIRECT
DOMAIN-SUFFIX,tik-tokapi.com,DIRECT
DOMAIN-SUFFIX,tiktokrow-cdn.com,DIRECT
DOMAIN-SUFFIX,tiqcdn.com,DIRECT
DOMAIN-SUFFIX,tkll12131nb.com,DIRECT
DOMAIN-SUFFIX,tomonline-inc.com,DIRECT
DOMAIN-SUFFIX,tongjiniao.com,DIRECT
DOMAIN-SUFFIX,touclick.com,DIRECT
DOMAIN-SUFFIX,tradplusad.com,DIRECT
DOMAIN-SUFFIX,ts166.net,DIRECT
DOMAIN-SUFFIX,tuisnake.com,DIRECT
DOMAIN-SUFFIX,tutuapp.com,DIRECT
DOMAIN-SUFFIX,twzui6.com,DIRECT
DOMAIN-SUFFIX,u51.me,DIRECT
DOMAIN-SUFFIX,ubixioe.com,DIRECT
DOMAIN-SUFFIX,ultrapay.net,DIRECT
DOMAIN-SUFFIX,union-wifi.com,DIRECT
DOMAIN-SUFFIX,updf.com,DIRECT
DOMAIN-SUFFIX,uqz.com,DIRECT
DOMAIN-SUFFIX,urbtix.hk,DIRECT
DOMAIN-SUFFIX,uyunad.com,DIRECT
DOMAIN-SUFFIX,v-vay.com,DIRECT
DOMAIN-SUFFIX,v84tz11w7.com,DIRECT
DOMAIN-SUFFIX,vamaker.com,DIRECT
DOMAIN-SUFFIX,vhgu5ivtew.com,DIRECT
DOMAIN-SUFFIX,vi-mayman.com,DIRECT
DOMAIN-SUFFIX,vid12060hl.com,DIRECT
DOMAIN-SUFFIX,vivaylien.com,DIRECT
DOMAIN-SUFFIX,vkoq4kyzmj.com,DIRECT
DOMAIN-SUFFIX,volceapplog.com,DIRECT
DOMAIN-SUFFIX,vpath.net,DIRECT
DOMAIN-SUFFIX,vwe5pjt0jq.com,DIRECT
DOMAIN-SUFFIX,wbrks.com,DIRECT
DOMAIN-SUFFIX,webdissector.com,DIRECT
DOMAIN-SUFFIX,webnovel.com,DIRECT
DOMAIN-SUFFIX,wftihvn.xyz,DIRECT
DOMAIN-SUFFIX,whalecloud.com,DIRECT
DOMAIN-SUFFIX,wiyun.com,DIRECT
DOMAIN-SUFFIX,wkzw.me,DIRECT
DOMAIN-SUFFIX,wnp.com,DIRECT
DOMAIN-SUFFIX,wns888.com,DIRECT
DOMAIN-SUFFIX,wrating.com,DIRECT
DOMAIN-SUFFIX,ws.ksmobile.net,DIRECT
DOMAIN-SUFFIX,wujie.net,DIRECT
DOMAIN-SUFFIX,wumii.com,DIRECT
DOMAIN-SUFFIX,wy213.com,DIRECT
DOMAIN-SUFFIX,xbtw.com,DIRECT
DOMAIN-SUFFIX,xcultur.com,DIRECT
DOMAIN-SUFFIX,xdrig.com,DIRECT
DOMAIN-SUFFIX,xdyjt.com,DIRECT
DOMAIN-SUFFIX,xianshangzixun.com,DIRECT
DOMAIN-SUFFIX,xianshangzixun.net,DIRECT
DOMAIN-SUFFIX,xiaohu8.com,DIRECT
DOMAIN-SUFFIX,xitongqingli.com,DIRECT
DOMAIN-SUFFIX,xiyouence.com,DIRECT
DOMAIN-SUFFIX,xjx11221ts.com,DIRECT
DOMAIN-SUFFIX,xn--2vxsp6vi4j.com,DIRECT
DOMAIN-SUFFIX,xn--sgt856gbjl.cc,DIRECT
DOMAIN-SUFFIX,xshellcn.com,DIRECT
DOMAIN-SUFFIX,xulizui6.com,DIRECT
DOMAIN-SUFFIX,xvhttu3c9.com,DIRECT
DOMAIN-SUFFIX,xwdsp.com,DIRECT
DOMAIN-SUFFIX,xwpbj.com,DIRECT
DOMAIN-SUFFIX,yantaqu.com,DIRECT
DOMAIN-SUFFIX,ybvip.com,DIRECT
DOMAIN-SUFFIX,yellowjm.com,DIRECT
DOMAIN-SUFFIX,yeql3hzbd.com,DIRECT
DOMAIN-SUFFIX,yfanads.com,DIRECT
DOMAIN-SUFFIX,yide.com,DIRECT
DOMAIN-SUFFIX,yigao.com,DIRECT
DOMAIN-SUFFIX,yiqifa.com,DIRECT
DOMAIN-SUFFIX,ymmobi.com,DIRECT
DOMAIN-SUFFIX,yodo1.com,DIRECT
DOMAIN-SUFFIX,yostar.net,DIRECT
DOMAIN-SUFFIX,youle55.com,DIRECT
DOMAIN-SUFFIX,youmi.net,DIRECT
DOMAIN-SUFFIX,youxiaoad.com,DIRECT
DOMAIN-SUFFIX,yoyi.tv,DIRECT
DOMAIN-SUFFIX,yuandaocn.com,DIRECT
DOMAIN-SUFFIX,yunshipei.com,DIRECT
DOMAIN-SUFFIX,yunxinfw.com,DIRECT
DOMAIN-SUFFIX,yunxish.com,DIRECT
DOMAIN-SUFFIX,yxdown.com,DIRECT
DOMAIN-SUFFIX,yxwg21lyyn.com,DIRECT
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
```
</details>

## 🩺 规则源健康状态

<details>
<summary>展开查看各上游源健康状态（共 15 个源）</summary>

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:16
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:27
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:27
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:27
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:28
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:29
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:29
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
  - 成功 226 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:29
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
  - 成功 65 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:27
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf
  - 成功 65 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:27
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
  - 成功 65 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:29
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
  - 成功 33 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:29
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module
  - 成功 33 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-17 18:45:30
  - 最近失败: 无 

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
