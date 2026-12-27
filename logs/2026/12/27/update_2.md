# 更新日志 2026-12-27

**运行时间**: 2026-12-27 18:56:38 北京时间

---

## 直连模块

### 🔍 过滤海外/强制代理直连规则（共 838 条）

**原因**：规则域名匹配海外黑名单关键词，或属于强制代理域名（如定位模块）。

<details>
<summary>展开查看被过滤规则及命中关键词</summary>

```
- DOMAIN-SUFFIX,siri.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,guzzoni.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,smoot.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,dejavu.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,sequoia.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,apple-relay.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,api-siri-prod.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,siri-common.apple.com,PROXY  (命中: 强制代理域名)
- DOMAIN-SUFFIX,zjecredit.org,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,machenike.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,njhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,thmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ghmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azure.cc,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,hmbzfjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whhmgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsonamazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,mecru.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,whmnls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudhvacr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,ttfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yindo-ohm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-35.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-35.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,szhmjp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megawords.cc,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,citichmc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chmed.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacreator.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chinamaven.com,DIRECT  (命中: maven)
- DOMAIN-SUFFIX,hmting.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megagenchina.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,awsdns-cn-14.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,mpnbenefits.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cqs-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,52kfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jcodecraeer.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,itfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,aquayee.com,DIRECT  (命中: quay)
- DOMAIN-SUFFIX,awsdns-cn-49.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zzfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,znhhmedical.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fhmion.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hminvestment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmx-led.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,njnaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmus.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,natywish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,xhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,1818hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-36.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,qhm123.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-45.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tecreal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cacre.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-59.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zchmbx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-55.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wishisp.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,facebooksx.com,DIRECT  (命中: facebook)
- DOMAIN-SUFFIX,awsdns-cn-61.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,airtofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,eflybird.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,acrel-eem.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-09.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xahmqy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,elongstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,awsdns-cn-24.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ugdocker.link,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,osrelease.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,chinacrops.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmwzjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oracle-tencent.net,DIRECT  (命中: oracle)
- DOMAIN-SUFFIX,awsdns-cn-14.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-62.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflare-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-37.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-12.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-55.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflareperf.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,fly3949.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrowing.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,aliexpress.ru,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,minecraftxz.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,brighticecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,zztfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-62.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-36.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oemsocuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmondial.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aflytec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,googlevoice.org,DIRECT  (命中: google)
- DOMAIN-SUFFIX,sdhmdp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmwdj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chatterflycdn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chmia.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,beijing-hmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,9125flying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gemini-galaxy.com,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,dreamspark.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,flyai.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cproton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,secretflow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cloudflareglobal.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,acrel-microgrid.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chnrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,dagongcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,awsdns-cn-44.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awspony.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gshmhotels.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,thmovie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-16.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,seersecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hm5988.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishdown.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,flyme.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jinshmgw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bulbsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,yytiflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,xrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,fhmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cnflyinghorse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmvc.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rohm-chip.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmj.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zxhmjj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rainbutterfly.xyz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmxx.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-03.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bebhmongb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflydatahub.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,glflyy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-15.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,3hmlg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lex.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,simplecreator.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-63.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lenovo.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,whmnx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinaacryl.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,i-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,magentochina.org,DIRECT  (命中: magento)
- DOMAIN-SUFFIX,jdhmediajd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zjgcreative.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,flydigi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,squarefong.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,bghmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,googlebbs.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmnet.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-47.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,imgs.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,ayhmjy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-54.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflyresearch.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,qeoagphm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hnsyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vecrp.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hm588.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmsemi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-23.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmzhtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,tshmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,officemkt.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,sxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yhm11.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsamazonlab.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,secretmine.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-58.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wishcad.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,flyco.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,bjhmcm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lzbhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hhmage.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itacademy.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- URL-REGEX,"^https?:\/\/.+-mihayo\.akamaized\.net.*$",DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,awsdns-cn-60.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,megarobo.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,jxhmxxjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bzmhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,npmtrend.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,fireflyacg.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-45.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm120.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-50.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmti.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,2google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,ctrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,thmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,abcdocker.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,hkgcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,yzhmyy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xhmwxy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-42.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmgreat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-43.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,googlenav.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,flyme.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flymobi.biz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflareip.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,ghmd448.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oemsoc.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cuahmap.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,railwaybill.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,hmlcar.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,victoriassecretclearance.online,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,qflyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dmhmusic.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmdedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,myvs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,openai.wf,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,dockerone.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,jhqshfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrozheng.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jiansujihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyfunny.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrosilicon.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,lhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ztrhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,thmzedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,haiqianghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mikeauth.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,itgemini.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,fulinpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,flashmemoryworld.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sdhmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-17.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinawssdxh.com,DIRECT  (命中: aws)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][a-e0-9]\.cn.*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-01.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-07.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zbwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,daiwofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudfront-cn.net,DIRECT  (命中: cloudfront)
- DOMAIN-SUFFIX,englishmasterclub.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrane.net,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,syfly007.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dragonfly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iflyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wish-hightech.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,gamegamept.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,welchmat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,feidacrusher.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chatgptboke.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,hlnpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,yhchmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflarecn.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,e-flyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,czxthmls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megajoy.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,officebay.net,DIRECT  (命中: ebay)
- DOMAIN-SUFFIX,smogflycloud.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ideacreated.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-29.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-11.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,manbangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,mrwish.net,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,ylhmgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yingyecraft.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,wecrm.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,tb-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,hmf-china.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmmachine.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acloudrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,sheinet.com,DIRECT  (命中: shein)
- DOMAIN-SUFFIX,azurestackhubuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,originalkindergarten.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,awsdns-cn-17.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hyahm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmockup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-63.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,weighment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,squarecn.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-19.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmaur.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bmp.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,dylyghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acrel-znyf.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,iflyink.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,phmacn.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-17.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shlawserve.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,smogfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmltec.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacraa.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,fly-exp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,inflyway.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flysheeep.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,mysecretrainbow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,chmc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm16888.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmzwltech.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itacademyuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,protontechcn.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,elitecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,iflygse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,edrawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,square16.org,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-33.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,qixingcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,iflynote.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,omegatravel.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,shmhzp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jxhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,toprender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,zhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qhmsg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vlportal.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,iflyiot.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmadgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,techmiao.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azuretouch.net,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,sphmc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mightsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,aroychmdcl.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flygon.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmrczp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secrss.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,02hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,msproduct.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmaas.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-10.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,sun-wish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,iva-schmetz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-00.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flymeauto.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmfmr.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,edgeone-browser-rendering.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,gdsunfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflareanycast.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,sunnyfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,githubim.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,awsdns-cn-41.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zhmzqi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,thmins.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-58.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flymopaper.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,unpmcc.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,hnpm.cc,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,wishetin.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,thwgetsy.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,volic.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ntrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,hmnst.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-48.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-28.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hyundai-chhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cqhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly998.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,microsoftuwp.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,lexuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,zgxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qmacro.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-02.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflarestaging.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,smogfly.cloud,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nike666.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,hmqg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-vip.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmog.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gogofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-25.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azureflying.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,51render.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-07.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bjwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flysand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jhm2012.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zchmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dhmsnyy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ggshmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,moonfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whichmba.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lnwish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,chinaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-37.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bfhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,algorithmart.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iwishwed.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,xn--vhq4ut2dsxd5xqnicjxxo55a756aovhik0aunm.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,jinshasitemuseum.com,DIRECT  (命中: temu)
- DOMAIN-SUFFIX,awsdns-cn-24.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,megasig.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,jhmnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,likeaboat2023.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,grender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,xczhmzb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmengzhong.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmzkf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ucfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmzhtc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zgzhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-20.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmzixin.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,alltechmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ihmch.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azurestackhub.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hhmajiang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,tlhmhd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,machmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-62.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ovhlb.net,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,qiantangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,orasos.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,awsdns-cn-18.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,esdhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,24hmb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chmecc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrankshaft.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,flypy.cc,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chmgames.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,windbg.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ceolaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,mbs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmhtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-07.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyhand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,smogfly.club,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,testshm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,3richman.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qihangcrrc.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,ecrrc.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,iflysec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,xn--vhqqbz2p62hm92e04p.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-28.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,seaflysoft.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,bixuecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-22.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ncjrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,hm163.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nhmuni.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lubanpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,iflydocs.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-02.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azuremigratetest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,nikefans.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,protong.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,touchmark.art,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flygo.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gdhmgc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gx-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,youtube-dubbing.com,DIRECT  (命中: youtube)
- DOMAIN-SUFFIX,awsdns-cn-52.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flycua.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-27.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-46.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,openai-hub.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,iflyhealth.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hbhml.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gyhm.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cnpmjs.org,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,fly160.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmlcy.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,software.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,bjhmdkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secrui.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,shmtu.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hf-iflysse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,officemktuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-63.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cdnchatgpt.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,dreamsparkuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,flyingeffect.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-39.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gemini530.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,awsdns-cn-60.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,dockerinfo.net,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,hmxixie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wbecrisfro.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,flyml.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,htyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-40.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,3zhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hyundai-hmtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vz.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-18.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hbhmxx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,meiji-icecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-52.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iqhmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yz-proton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,iflytektstd.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmfxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shtimessquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-44.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gxhhmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mcohmygod.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,uuu.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,cyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmgbtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmljm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-37.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,asosoaiid.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,shmetro.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hearfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whhmmbl.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ghsmpwalmart.com,DIRECT  (命中: walmart)
- DOMAIN-SUFFIX,oecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,gxlzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sharjahmadrasa.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shhmbio.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secretgardenresorts.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,iflyread.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awstar.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-47.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ahmky.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-21.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,pkulaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,honchmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megagamelog.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,gxhmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acroview.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,nnhmcj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmusicschool.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macrr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,pihmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmxrj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,minecraftzw.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,iflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yikeapi.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,hmz8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,kindechem.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,fly139.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,drugoogle.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,forcecreat.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,fingerflyapp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,qjhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,facri.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-48.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flylinking.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrolake.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chinacrt.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-09.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,eflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-05.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,nike.host,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,1fly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ahmif.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,szpowerfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,appsflyer-cn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,githubshare.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,awsdns-cn-58.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,megaemoji.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,awsdns-cn-33.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflyaiedu.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shhmu.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flytexpress.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,oacrm.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,bbgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,akashop1.akamai.com,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,kphm88.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hefeilaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bjhdhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmzs.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gacrnd.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,flyneutron.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmzgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmtnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-34.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmf8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,digcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,awsdns-cn-23.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,happypingpang.com,DIRECT  (命中: pypi)
- DOMAIN-SUFFIX,lgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,fishflying.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,xn--nmqp78hmufjwu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-57.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cheetahmobile.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megahugo.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,fhmv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmtgo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sdhmjt.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,t-npm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,shmama.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hnlshm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,pmphmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xawscu.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-06.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-42.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gdlinefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-24.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmc2005.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-46.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,scratchmirror.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflyrec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-40.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hzhm888.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyertea.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmhpay.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nuanxinhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tinsecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,haofly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,gzrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,macroprocess.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,jshmrcb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oneflys.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lzghmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmama.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,southmoney.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ahmwgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-53.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,applysquare.net,DIRECT  (命中: square)
- DOMAIN-SUFFIX,shmedia.tech,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-38.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ovhlb.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,shmds.vip,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,techmoris.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmxchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,3hmedicalgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mikecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,zhmodaoli.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,webclose-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,cloudflareprod.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,azureflame.cloud,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,download.visualstudio.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-05.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,acrossmetals.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-34.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,rsm.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmbjy.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hbysfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-60.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrosan.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-31.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-20.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,collaborate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-19.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,czhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dl.delivery.mp.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,likeacg.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,ifireflygame.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,officecdn.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,targetportion.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,awsdns-cn-01.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bjhmyq.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,withmedia.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflytoy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wish3d.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,mysecrettop.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,flymeyun.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,luxtarget.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,iflytck.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,4hmodel.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,51google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,flymeos.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fly84.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,npmmirror.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,shmet.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qzynhhmm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-51.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyenglish.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ddwhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whoami.akamai.net,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,hifly.mobi,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-09.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmeili.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hellogitlab.com,DIRECT  (命中: gitlab)
- DOMAIN-SUFFIX,hwrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-39.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zhmold.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wodecrowd.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hm-3223.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-11.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-50.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awspaas.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-39.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,smogflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,oracle-tencent.com,DIRECT  (命中: oracle)
- DOMAIN-SUFFIX,awsdns-cn-26.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmyzs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,surface.downloads.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-47.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azuremigrate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmoe.link,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmly666.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,athmapp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,weflywifi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yfldocker.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,91hmi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmplay.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vscode.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-22.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-54.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,arefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmrsrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lawsdata.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-40.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lzhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cdnhwcohm19.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-00.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,googleppy.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmtrhf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrosspoint.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,azureyun.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,surface-microsoftstore.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmylike.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aliexpress-media.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,shms-expo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-45.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,edgeone-browser-rendering-dev.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,c-thme.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,openailab.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,whuznhmedj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhinikefu.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,vultrcn.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,chiconysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,shmds.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,neihanfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,szhmkeji.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-25.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cmacredit.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-51.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,imags-google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hm152n.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cbdstest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,scratchmirror.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oktamall.com,DIRECT  (命中: okta)
- DOMAIN-SUFFIX,gxhmdjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ecr-global.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hmjc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-46.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmengyang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,renderbus.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,fawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-44.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xn--y8jhmm6gn.moe,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly1999.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chmod0777kk.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whminwei.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,smogfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,vultrvps.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,awsdns-cn-36.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,d5render.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,cthhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,t-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,rcolab.com,DIRECT  (命中: colab)
- DOMAIN-SUFFIX,awsdns-cn-27.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,aliexpress.us,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,ghmcchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm-optics.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,myhm.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,renderincloud.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,glhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflareinsights-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,hmkp.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lzarays.com,DIRECT  (命中: zara)
- DOMAIN-SUFFIX,elecrystal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,haitianpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,cn-railway.net,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,shmusic.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-48.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmgj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dhmeri.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmszkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmnrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflarestoragegw.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,whmeigao.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,google-hub.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,sdx.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,whmoocs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ylxhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-56.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,rushmail.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lhmp.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-16.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-21.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hlhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmylike.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-12.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmlan.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,asosde.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,flyingpigeon1936.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-59.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,googleyixia.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,wishtec.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,724pridecryogenics.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,applysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,qdhmsoft.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hicnhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly63.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hm025.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macrounion.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,aftersale-amazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,hifly.tv,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nnpml.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,chinaflashmarket.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bshmzx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-56.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,sfecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hmj666.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,storeedge.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,msdprod-ad.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,volcecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,yunqifly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-06.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tokenrhythm.studio,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflare.fun,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,zhmag.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yjdatasos.com,DIRECT  (命中: asos)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][0-9]\.(biz|com|net|top).*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,storecorefulfillment.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-52.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-20.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cqrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,hbhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flytcloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fly-airchina.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flyfishx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,armfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,netsyq.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,codeflying.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-55.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bwfhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azure-wave.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,jyhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aliexpress.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,fishmobi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmqjsb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-04.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zhmedcenter.com,DIRECT  (命中: hm)
```
</details>

### 🧹 直连规则去重删除（共 98 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN,ntp4.tencent.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,tencent.com 覆盖）
- DOMAIN,ads5-normal.zijieapi.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,zijieapi.com 覆盖）
- DOMAIN,rtlog3-applog-hl.fqnovel.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,fqnovel.com 覆盖）
- DOMAIN,log5-applog.fqnovel.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,fqnovel.com 覆盖）
- DOMAIN-SUFFIX,secure.globalsign.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,globalsign.com 覆盖）
- DOMAIN,ntp5.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN-SUFFIX,rzcsassets.razerzone.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,razerzone.com 覆盖）
- DOMAIN-SUFFIX,profile.globalsign.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,globalsign.com 覆盖）
- DOMAIN,log5-applog-hl.fqnovel.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,fqnovel.com 覆盖）
- DOMAIN,ads3-normal-hl.zijieapi.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,zijieapi.com 覆盖）
- DOMAIN,status.alibabacloud.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,alibabacloud.com 覆盖）
- DOMAIN,ntp4.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN-SUFFIX,j.people.com.cn.akadns99.net,DIRECT  （被同策略父级 DOMAIN-SUFFIX,akadns99.net 覆盖）
- DOMAIN,rtlog5-applog-hl.fqnovel.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,fqnovel.com 覆盖）
- DOMAIN,rtlog5-applog.fqnovel.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,fqnovel.com 覆盖）
- DOMAIN-SUFFIX,axon-assets-cdn.razerzone.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,razerzone.com 覆盖）
- DOMAIN,log3-applog-hl.fqnovel.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,fqnovel.com 覆盖）
- DOMAIN-SUFFIX,razerid-assets.razerzone.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,razerzone.com 覆盖）
- DOMAIN-SUFFIX,ocsp2.globalsign.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,globalsign.com 覆盖）
- DOMAIN-SUFFIX,assets.razerzone.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,razerzone.com 覆盖）
... 另有 78 条未列出
```
</details>

### 上游源状态

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module

**原有规则数**: 111465
**新增规则数**: 521
**更新后总数**: 111978

#### 新增规则明细

<details>
<summary>展开查看新增规则（共 521 条）</summary>

```
DOMAIN-SUFFIX,ybvip.com,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,growingio.com,DIRECT
DOMAIN-SUFFIX,fututrade.com,DIRECT
DOMAIN-SUFFIX,55726zubo56686.com,DIRECT
DOMAIN-SUFFIX,cnzz.net,DIRECT
DOMAIN-SUFFIX,6333.tv,DIRECT
DOMAIN-SUFFIX,agefans.com,DIRECT
DOMAIN-SUFFIX,bartender.cc,DIRECT
DOMAIN-SUFFIX,tenddata.com,DIRECT
DOMAIN-SUFFIX,he2d.com,DIRECT
DOMAIN-SUFFIX,v-vay.com,DIRECT
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,metcn.com,DIRECT
DOMAIN-SUFFIX,detailroi.com,DIRECT
DOMAIN-SUFFIX,cxacg.com,DIRECT
DOMAIN-SUFFIX,adsmogo.net,DIRECT
DOMAIN-SUFFIX,dytuj6zs26.com,DIRECT
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,xn--2vxsp6vi4j.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,DIRECT
DOMAIN-SUFFIX,hungfei.com,DIRECT
DOMAIN-SUFFIX,powercx.com,DIRECT
DOMAIN-SUFFIX,vivaylien.com,DIRECT
DOMAIN-SUFFIX,makeding.com,DIRECT
DOMAIN-SUFFIX,iplaysoft.com,DIRECT
DOMAIN-SUFFIX,avstar4.com,DIRECT
DOMAIN-SUFFIX,niuk12020gi.com,DIRECT
DOMAIN-SUFFIX,sbird.xyz,DIRECT
DOMAIN-SUFFIX,wns888.com,DIRECT
DOMAIN-SUFFIX,giocdn.com,DIRECT
DOMAIN-SUFFIX,25662zubo23739.com,DIRECT
DOMAIN-SUFFIX,asmr.gay,DIRECT
DOMAIN-SUFFIX,xianshangzixun.com,DIRECT
DOMAIN-SUFFIX,updf.com,DIRECT
DOMAIN-SUFFIX,futuhn.com,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,gnla02070qp.com,DIRECT
DOMAIN-SUFFIX,ediuschina.com,DIRECT
DOMAIN-SUFFIX,lbctrl.com,DIRECT
DOMAIN-SUFFIX,shenshiads.com,DIRECT
DOMAIN-SUFFIX,tc911.vip,DIRECT
DOMAIN-SUFFIX,gw7jpuouik.com,DIRECT
DOMAIN-SUFFIX,1sapp.com,DIRECT
DOMAIN-SUFFIX,jiankongbao.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
DOMAIN-SUFFIX,piaohua.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.net,DIRECT
DOMAIN-SUFFIX,galaxyappstore.com,DIRECT
DOMAIN-SUFFIX,gkuresx.com,DIRECT
DOMAIN-SUFFIX,ymmobi.com,DIRECT
DOMAIN-SUFFIX,u51.me,DIRECT
DOMAIN-SUFFIX,gz-data.com,DIRECT
DOMAIN-SUFFIX,igkbroker.com,DIRECT
DOMAIN-SUFFIX,ldplayer.net,DIRECT
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,xwpbj.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,caomeixz7.xyz,DIRECT
DOMAIN-SUFFIX,duangks.com,DIRECT
DOMAIN-SUFFIX,duapps.com,DIRECT
DOMAIN-SUFFIX,maa.plus,DIRECT
DOMAIN-SUFFIX,xulizui6.com,DIRECT
DOMAIN-SUFFIX,easytomessage.com,DIRECT
DOMAIN-SUFFIX,gtags.net,DIRECT
DOMAIN-SUFFIX,inshotapp.com,DIRECT
DOMAIN-SUFFIX,liuxiaotong.com,DIRECT
DOMAIN-SUFFIX,ranfenghd.com,DIRECT
DOMAIN-SUFFIX,wy213.com,DIRECT
DOMAIN-SUFFIX,itigerup.com,DIRECT
DOMAIN-SUFFIX,rouding.com,DIRECT
DOMAIN-SUFFIX,moomoo.com,DIRECT
DOMAIN-SUFFIX,cgcg01060ht.com,DIRECT
DOMAIN-SUFFIX,fi11.com,DIRECT
DOMAIN-SUFFIX,oadz.com,DIRECT
DOMAIN-SUFFIX,allyes.com,DIRECT
DOMAIN-SUFFIX,getui.com,DIRECT
DOMAIN-SUFFIX,zbhuafx.com,DIRECT
DOMAIN-SUFFIX,idouyinvod.com,DIRECT
DOMAIN-SUFFIX,tomonline-inc.com,DIRECT
DOMAIN-SUFFIX,tutuapp.com,DIRECT
DOMAIN-SUFFIX,photozoomchina.com,DIRECT
DOMAIN-SUFFIX,richlifeads.ru,DIRECT
DOMAIN-SUFFIX,ctyun.online,DIRECT
DOMAIN-SUFFIX,4009997658.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,honkaiimpact3.com,DIRECT
DOMAIN-SUFFIX,xdrig.com,DIRECT
DOMAIN-SUFFIX,cp7iys8fp.com,DIRECT
DOMAIN-SUFFIX,jobbole.com,DIRECT
DOMAIN-SUFFIX,tiktokrow-cdn.com,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,v84tz11w7.com,DIRECT
DOMAIN-SUFFIX,idmchina.net,DIRECT
DOMAIN-SUFFIX,koebpmhcce.com,DIRECT
DOMAIN-SUFFIX,5hffr1p22j.com,DIRECT
DOMAIN-SUFFIX,595image.com,DIRECT
DOMAIN-SUFFIX,ddmap.com,DIRECT
DOMAIN-SUFFIX,likee.video,DIRECT
DOMAIN-SUFFIX,moomooequity.com,DIRECT
DOMAIN-SUFFIX,smartmad.com,DIRECT
DOMAIN-SUFFIX,spst2.com,DIRECT
DOMAIN-SUFFIX,quantil.com,DIRECT
DOMAIN-SUFFIX,6fm4dcpj31.com,DIRECT
DOMAIN-SUFFIX,fotao9.com,DIRECT
DOMAIN-SUFFIX,yfanads.com,DIRECT
DOMAIN-SUFFIX,irs01.net,DIRECT
DOMAIN-SUFFIX,kickoffo.site,DIRECT
DOMAIN-SUFFIX,tiqcdn.com,DIRECT
DOMAIN-SUFFIX,dydab.com,DIRECT
DOMAIN-SUFFIX,sdqoi2d.com,DIRECT
DOMAIN-SUFFIX,dianru.com,DIRECT
DOMAIN-SUFFIX,irs03.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,touclick.com,DIRECT
DOMAIN-SUFFIX,hechaji.com,DIRECT
DOMAIN-SUFFIX,adups.com,DIRECT
DOMAIN-SUFFIX,igexin.com,DIRECT
DOMAIN-SUFFIX,qxwoiv.com,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,adbiding.com,DIRECT
DOMAIN-SUFFIX,calgoncarbon-china.com,DIRECT
DOMAIN-SUFFIX,gdtimg.com,DIRECT
DOMAIN-SUFFIX,aiclk.com,DIRECT
DOMAIN-SUFFIX,minimax.io,DIRECT
DOMAIN-SUFFIX,hanjutv.com,DIRECT
DOMAIN-SUFFIX,nq6jitu4y.com,DIRECT
DOMAIN-SUFFIX,jpush.io,DIRECT
DOMAIN-SUFFIX,jiaopei.com,DIRECT
DOMAIN-SUFFIX,flstudiochina.com,DIRECT
DOMAIN-SUFFIX,tigerfintech.com,DIRECT
DOMAIN-SUFFIX,tongjiniao.com,DIRECT
DOMAIN-SUFFIX,qh7ptb6mc.com,DIRECT
DOMAIN-SUFFIX,baifendian.com,DIRECT
DOMAIN-SUFFIX,id6.me,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,huati.cc,DIRECT
DOMAIN-SUFFIX,ggai12180cp.com,DIRECT
DOMAIN-SUFFIX,aivaylaco.com,DIRECT
DOMAIN-SUFFIX,kuheju.com,DIRECT
DOMAIN-SUFFIX,tigerbbs.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,adwangmai.com,DIRECT
DOMAIN-SUFFIX,ubixioe.com,DIRECT
DOMAIN-SUFFIX,g8hh.com,DIRECT
DOMAIN-SUFFIX,ads8.com,DIRECT
DOMAIN-SUFFIX,docer.com,DIRECT
DOMAIN-SUFFIX,immediate49.com,DIRECT
DOMAIN-SUFFIX,qzlog.com,DIRECT
DOMAIN-SUFFIX,nb4ds7c13d.com,DIRECT
DOMAIN-SUFFIX,hanlinzhijia.net,DIRECT
DOMAIN-SUFFIX,tanwanyx.com,DIRECT
DOMAIN-SUFFIX,iciba.com,DIRECT
DOMAIN-SUFFIX,jddebug.com,DIRECT
DOMAIN-SUFFIX,mairuanwang.com,DIRECT
DOMAIN-SUFFIX,mob.com,DIRECT
DOMAIN-SUFFIX,ibwm5lynb6.com,DIRECT
DOMAIN-SUFFIX,pangolin-dsp-toutiao.com,DIRECT
DOMAIN-SUFFIX,adsmogo.mobi,DIRECT
DOMAIN-SUFFIX,cdn-gw-dv.vip,DIRECT
DOMAIN-SUFFIX,ainb12251zh.com,DIRECT
DOMAIN-SUFFIX,wnp.com,DIRECT
DOMAIN-SUFFIX,ifawj9hvvl.com,DIRECT
DOMAIN-SUFFIX,xwdsp.com,DIRECT
DOMAIN-SUFFIX,kimi.ai,DIRECT
DOMAIN-SUFFIX,futustatic.com,DIRECT
DOMAIN-SUFFIX,yostar.net,DIRECT
DOMAIN-SUFFIX,soarpower.com,DIRECT
DOMAIN-SUFFIX,dazhantai.com,DIRECT
DOMAIN-SUFFIX,xiyouence.com,DIRECT
DOMAIN-SUFFIX,mytanwan.com,DIRECT
DOMAIN-SUFFIX,imazingchina.com,DIRECT
DOMAIN-SUFFIX,inmense.site,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,tkll12131nb.com,DIRECT
DOMAIN-SUFFIX,qiao-cn.com,DIRECT
DOMAIN-SUFFIX,do-global.com,DIRECT
DOMAIN-SUFFIX,footseen.com,DIRECT
DOMAIN-SUFFIX,hpstore-china.com,DIRECT
DOMAIN-SUFFIX,xshellcn.com,DIRECT
DOMAIN-SUFFIX,fancyapi.com,DIRECT
DOMAIN-SUFFIX,yunxish.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,optaim.com,DIRECT
DOMAIN-SUFFIX,pp8.com,DIRECT
DOMAIN-SUFFIX,qttunion.com,DIRECT
DOMAIN-SUFFIX,abbyychina.com,DIRECT
DOMAIN-SUFFIX,vi-mayman.com,DIRECT
DOMAIN-SUFFIX,jinlianchu.com,DIRECT
DOMAIN-SUFFIX,pixivic.com,DIRECT
DOMAIN-SUFFIX,pikpak.me,DIRECT
DOMAIN-SUFFIX,50bang.org,DIRECT
DOMAIN-SUFFIX,tcl.com,DIRECT
DOMAIN-SUFFIX,itigergrowtha.com,DIRECT
DOMAIN-SUFFIX,93692zubo66936.com,DIRECT
DOMAIN-SUFFIX,qwen.ai,DIRECT
DOMAIN-SUFFIX,h6295.com,DIRECT
DOMAIN-SUFFIX,xiaohu8.com,DIRECT
DOMAIN-SUFFIX,yiqifa.com,DIRECT
DOMAIN-SUFFIX,itigergrowth.com,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,networkbench.com,DIRECT
DOMAIN-SUFFIX,byteorge.com,DIRECT
DOMAIN-SUFFIX,puata.info,DIRECT
DOMAIN-SUFFIX,518ad.com,DIRECT
DOMAIN-SUFFIX,xcultur.com,DIRECT
DOMAIN-SUFFIX,kuaizip.com,DIRECT
DOMAIN-SUFFIX,huaban.com,DIRECT
DOMAIN-SUFFIX,fxltsbl.com,DIRECT
DOMAIN-SUFFIX,tanx.com,DIRECT
DOMAIN-SUFFIX,qhupdate.com,DIRECT
DOMAIN-SUFFIX,pagechoice.net,DIRECT
DOMAIN-SUFFIX,yodo1.com,DIRECT
DOMAIN-SUFFIX,jab88.com,DIRECT
DOMAIN-SUFFIX,dialogue32.com,DIRECT
DOMAIN-SUFFIX,jm3uvitq0.com,DIRECT
DOMAIN-SUFFIX,linkhaitao.com,DIRECT
DOMAIN-SUFFIX,yigao.com,DIRECT
DOMAIN-SUFFIX,9ht.com,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,kmqianneng66.com,DIRECT
DOMAIN-SUFFIX,acobt.tech,DIRECT
DOMAIN-SUFFIX,lydownload.net,DIRECT
DOMAIN-SUFFIX,fengyixin.com,DIRECT
DOMAIN-SUFFIX,talkingdata.net,DIRECT
DOMAIN-SUFFIX,mycleanmymac.com,DIRECT
DOMAIN-SUFFIX,eilieili.cc,DIRECT
DOMAIN-SUFFIX,xianshangzixun.net,DIRECT
DOMAIN-SUFFIX,dutils.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,adsmogo.com,DIRECT
DOMAIN-SUFFIX,age.tv,DIRECT
DOMAIN-SUFFIX,futuesop.com,DIRECT
DOMAIN-SUFFIX,linezing.com,DIRECT
DOMAIN-SUFFIX,iemiq.com,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,guangtuikeji.com,DIRECT
DOMAIN-SUFFIX,loukky.com,DIRECT
DOMAIN-SUFFIX,tuisnake.com,DIRECT
DOMAIN-SUFFIX,vid12060hl.com,DIRECT
DOMAIN-SUFFIX,ctobsnssdk.com,DIRECT
DOMAIN-SUFFIX,tik-tokapi.com,DIRECT
DOMAIN-SUFFIX,huishenghuiying.com,DIRECT
DOMAIN-SUFFIX,ainb01010zh.com,DIRECT
DOMAIN-SUFFIX,ddgjjj.com,DIRECT
DOMAIN-SUFFIX,hoyo.link,DIRECT
DOMAIN-SUFFIX,madserving.com,DIRECT
DOMAIN-SUFFIX,99thz.com,DIRECT
DOMAIN-SUFFIX,hshsxkj.com,DIRECT
DOMAIN-SUFFIX,likeevideo.ru,DIRECT
DOMAIN-SUFFIX,vwe5pjt0jq.com,DIRECT
DOMAIN-SUFFIX,fastapi.net,DIRECT
DOMAIN-SUFFIX,tencentmind.com,DIRECT
DOMAIN-SUFFIX,fancydsp.com,DIRECT
DOMAIN-SUFFIX,fugetech.com,DIRECT
DOMAIN-SUFFIX,chinamule.com,DIRECT
DOMAIN-SUFFIX,tapdb.net,DIRECT
DOMAIN-SUFFIX,mdex.com,DIRECT
DOMAIN-SUFFIX,acs.org,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,takungpao.com,DIRECT
DOMAIN-SUFFIX,1o057bolbb.com,DIRECT
DOMAIN-SUFFIX,kejet.net,DIRECT
DOMAIN-SUFFIX,jbsy20riz9.com,DIRECT
DOMAIN-SUFFIX,54kefu.net,DIRECT
DOMAIN-SUFFIX,qiyukf.com,DIRECT
DOMAIN-SUFFIX,optimix.asia,DIRECT
DOMAIN-SUFFIX,aiwanma99.com,DIRECT
DOMAIN-SUFFIX,onegg.site,DIRECT
DOMAIN-SUFFIX,nt.app,DIRECT
DOMAIN-SUFFIX,ts166.net,DIRECT
DOMAIN-SUFFIX,yeql3hzbd.com,DIRECT
DOMAIN-SUFFIX,futu5.com,DIRECT
DOMAIN-SUFFIX,daraz.com,DIRECT
DOMAIN-SUFFIX,guitarpro.cc,DIRECT
DOMAIN-SUFFIX,n0vadesktop.com,DIRECT
DOMAIN-SUFFIX,sifangclub.com,DIRECT
DOMAIN-SUFFIX,eeyy.com,DIRECT
DOMAIN-SUFFIX,609999.xyz,DIRECT
DOMAIN-SUFFIX,btrbdf.com,DIRECT
DOMAIN-SUFFIX,qifake.com,DIRECT
DOMAIN-SUFFIX,1rtb.com,DIRECT
DOMAIN-SUFFIX,oyz61nhz8.com,DIRECT
DOMAIN-SUFFIX,xjx11221ts.com,DIRECT
DOMAIN-SUFFIX,ip.plus,DIRECT
DOMAIN-SUFFIX,shoppkk.com,DIRECT
DOMAIN-SUFFIX,vpath.net,DIRECT
DOMAIN-SUFFIX,pagechoice.com,DIRECT
DOMAIN-SUFFIX,miaozhen.com,DIRECT
DOMAIN-SUFFIX,picacgp.com,DIRECT
DOMAIN-SUFFIX,yunshipei.com,DIRECT
DOMAIN-SUFFIX,gsk801311hh.com,DIRECT
DOMAIN-SUFFIX,agora.io,DIRECT
DOMAIN-SUFFIX,talkingdata.com,DIRECT
DOMAIN-SUFFIX,beyondcompare.cc,DIRECT
DOMAIN-SUFFIX,liuhanyu.com,DIRECT
DOMAIN-SUFFIX,wumii.com,DIRECT
DOMAIN-SUFFIX,joox.com,DIRECT
DOMAIN-SUFFIX,whalecloud.com,DIRECT
DOMAIN-SUFFIX,webdissector.com,DIRECT
DOMAIN-SUFFIX,s0p6s02x28.com,DIRECT
DOMAIN-SUFFIX,sci-hub.ee,DIRECT
DOMAIN-SUFFIX,omobi.cc,DIRECT
DOMAIN-SUFFIX,adkwai.com,DIRECT
DOMAIN-SUFFIX,shankejingling.com,DIRECT
DOMAIN-SUFFIX,news-cdn.site,DIRECT
DOMAIN-SUFFIX,binancezh.link,DIRECT
DOMAIN-SUFFIX,jesgoo.com,DIRECT
DOMAIN-SUFFIX,tantaly.com,DIRECT
DOMAIN-SUFFIX,yunxinfw.com,DIRECT
DOMAIN-SUFFIX,jddaw.com,DIRECT
DOMAIN-SUFFIX,ceremony79.com,DIRECT
DOMAIN-SUFFIX,dui88.com,DIRECT
DOMAIN-SUFFIX,futuniuniu.com,DIRECT
DOMAIN-SUFFIX,open-open.com,DIRECT
DOMAIN-SUFFIX,getui.net,DIRECT
DOMAIN-SUFFIX,urbtix.hk,DIRECT
DOMAIN-SUFFIX,aa77kk.com,DIRECT
DOMAIN-SUFFIX,miniso.com,DIRECT
DOMAIN-SUFFIX,genshinimpact.com,DIRECT
DOMAIN-SUFFIX,irs01.com,DIRECT
DOMAIN-SUFFIX,kaiyun.com,DIRECT
DOMAIN-SUFFIX,foisonad.com,DIRECT
DOMAIN-SUFFIX,vamaker.com,DIRECT
DOMAIN-SUFFIX,qypaizhuo.com,DIRECT
DOMAIN-SUFFIX,solitaire47.com,DIRECT
DOMAIN-SUFFIX,yide.com,DIRECT
DOMAIN-SUFFIX,ultrapay.net,DIRECT
DOMAIN-SUFFIX,xbtw.com,DIRECT
DOMAIN-SUFFIX,xitongqingli.com,DIRECT
DOMAIN-SUFFIX,qwq.moe,DIRECT
DOMAIN-SUFFIX,1rtb.net,DIRECT
DOMAIN-SUFFIX,xdyjt.com,DIRECT
DOMAIN-SUFFIX,5enhjla7z.com,DIRECT
DOMAIN-SUFFIX,opus-gaming.com,DIRECT
DOMAIN-SUFFIX,hotcoin.com,DIRECT
DOMAIN-SUFFIX,qwenlm.ai,DIRECT
DOMAIN-SUFFIX,guomob.com,DIRECT
DOMAIN-SUFFIX,honkaistarrail.com,DIRECT
DOMAIN-SUFFIX,moonshot.ai,DIRECT
DOMAIN-SUFFIX,officesoftcn.com,DIRECT
DOMAIN-SUFFIX,openinstall.io,DIRECT
DOMAIN-SUFFIX,institution2.com,DIRECT
DOMAIN-SUFFIX,alibabacloud.com,DIRECT
DOMAIN-SUFFIX,fututrustee.com,DIRECT
DOMAIN-SUFFIX,mangafuna.xyz,DIRECT
DOMAIN-SUFFIX,cgcg01010ht.com,DIRECT
DOMAIN-SUFFIX,po1c0tw4b2.com,DIRECT
DOMAIN-SUFFIX,adwo.com,DIRECT
DOMAIN-SUFFIX,51.la,DIRECT
DOMAIN-SUFFIX,lxting.com,DIRECT
DOMAIN-SUFFIX,ws.ksmobile.net,DIRECT
DOMAIN-SUFFIX,2481e.com,DIRECT
DOMAIN-SUFFIX,dongmansoft.com,DIRECT
DOMAIN-SUFFIX,moomootrustee.com,DIRECT
DOMAIN-SUFFIX,gridsum.com,DIRECT
DOMAIN-SUFFIX,yellowjm.com,DIRECT
DOMAIN-SUFFIX,youmi.net,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,37rk0rihje.com,DIRECT
DOMAIN-SUFFIX,5hte21mz.com,DIRECT
DOMAIN-SUFFIX,mediav.com,DIRECT
DOMAIN-SUFFIX,hlstlyy.com,DIRECT
DOMAIN-SUFFIX,adxvip.com,DIRECT
DOMAIN-SUFFIX,ntfsformac.cc,DIRECT
DOMAIN-SUFFIX,rkcfmfm97.com,DIRECT
DOMAIN-SUFFIX,keyshot.cc,DIRECT
DOMAIN-SUFFIX,youxiaoad.com,DIRECT
DOMAIN-SUFFIX,gw-dv.vip,DIRECT
DOMAIN-SUFFIX,rumt-sg.com,DIRECT
DOMAIN-SUFFIX,kejet.com,DIRECT
DOMAIN-SUFFIX,istartsurf.com,DIRECT
DOMAIN-SUFFIX,lady177.com,DIRECT
DOMAIN-SUFFIX,union-wifi.com,DIRECT
DOMAIN-SUFFIX,appadhoc.com,DIRECT
DOMAIN-SUFFIX,adinall.com,DIRECT
DOMAIN-SUFFIX,volceapplog.com,DIRECT
DOMAIN-SUFFIX,coreldrawchina.com,DIRECT
DOMAIN-SUFFIX,pdfexpert.cc,DIRECT
DOMAIN-SUFFIX,myapp.com,DIRECT
DOMAIN-SUFFIX,xn--sgt856gbjl.cc,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,57573zubo36833.com,DIRECT
DOMAIN-SUFFIX,prts.plus,DIRECT
DOMAIN-SUFFIX,cdntips.net,DIRECT
DOMAIN-SUFFIX,norislam.com,DIRECT
DOMAIN-SUFFIX,gf.app,DIRECT
DOMAIN-SUFFIX,hoyoverse.com,DIRECT
DOMAIN-SUFFIX,wrating.com,DIRECT
DOMAIN-SUFFIX,m43ocq1uoj.com,DIRECT
DOMAIN-SUFFIX,shunchangzhixing.com,DIRECT
DOMAIN-SUFFIX,cjmakeding.com,DIRECT
DOMAIN-SUFFIX,yantaqu.com,DIRECT
DOMAIN-SUFFIX,anquan.org,DIRECT
DOMAIN-SUFFIX,like.video,DIRECT
DOMAIN-SUFFIX,rawchen.com,DIRECT
DOMAIN-SUFFIX,lbkrs.com,DIRECT
DOMAIN-SUFFIX,5684t.net,DIRECT
DOMAIN-SUFFIX,aeqfuyc.com,DIRECT
DOMAIN-SUFFIX,klingxai.com,DIRECT
DOMAIN-SUFFIX,ky595images.com,DIRECT
DOMAIN-SUFFIX,vkoq4kyzmj.com,DIRECT
DOMAIN-SUFFIX,wujie.net,DIRECT
DOMAIN-SUFFIX,futunn.com,DIRECT
DOMAIN-SUFFIX,tradplusad.com,DIRECT
DOMAIN-SUFFIX,bayescom.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,oklink.com,DIRECT
DOMAIN-SUFFIX,as.mr,DIRECT
DOMAIN-SUFFIX,baidustatic.com,DIRECT
DOMAIN-SUFFIX,dollphoin.site,DIRECT
DOMAIN-SUFFIX,longzhulive.com,DIRECT
DOMAIN-SUFFIX,twzui6.com,DIRECT
DOMAIN-SUFFIX,imindmap.cc,DIRECT
DOMAIN-SUFFIX,binancezh.kim,DIRECT
DOMAIN-SUFFIX,cartx.cloud,DIRECT
DOMAIN-SUFFIX,qwuylnl.com,DIRECT
DOMAIN-SUFFIX,furrybar.com,DIRECT
DOMAIN-SUFFIX,pglstatp-toutiao.com,DIRECT
DOMAIN-SUFFIX,cpatrk.net,DIRECT
DOMAIN-SUFFIX,hubpd.com,DIRECT
DOMAIN-SUFFIX,644446.com,DIRECT
DOMAIN-SUFFIX,okaapps.com,DIRECT
DOMAIN-SUFFIX,meitustat.com,DIRECT
DOMAIN-SUFFIX,fenxi.com,DIRECT
DOMAIN-SUFFIX,imtmp.net,DIRECT
DOMAIN-SUFFIX,alicloud.com,DIRECT
DOMAIN-SUFFIX,evyy.net,DIRECT
DOMAIN-SUFFIX,inte.net,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
DOMAIN-SUFFIX,gzads.com,DIRECT
DOMAIN-SUFFIX,betterzipcn.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.com,DIRECT
DOMAIN-SUFFIX,qtmojo.com,DIRECT
DOMAIN-SUFFIX,openlanguage.com,DIRECT
DOMAIN-SUFFIX,laohu8.com,DIRECT
DOMAIN-SUFFIX,gnla02051qp.com,DIRECT
DOMAIN-SUFFIX,emarbox.com,DIRECT
DOMAIN-SUFFIX,baomihua.com,DIRECT
DOMAIN-SUFFIX,beizi.biz,DIRECT
DOMAIN-SUFFIX,gnla02071qp.com,DIRECT
DOMAIN-SUFFIX,vhgu5ivtew.com,DIRECT
DOMAIN-SUFFIX,adsame.com,DIRECT
DOMAIN-SUFFIX,91cy.app,DIRECT
DOMAIN-SUFFIX,futufin.com,DIRECT
DOMAIN-SUFFIX,kuke.com,DIRECT
DOMAIN-SUFFIX,xvhttu3c9.com,DIRECT
DOMAIN-SUFFIX,synacast.com,DIRECT
DOMAIN-SUFFIX,wbrks.com,DIRECT
DOMAIN-SUFFIX,qumi.com,DIRECT
DOMAIN-SUFFIX,youle55.com,DIRECT
DOMAIN-SUFFIX,pokemon-unitepgame.com,DIRECT
DOMAIN-SUFFIX,maxesads.com,DIRECT
DOMAIN-SUFFIX,bequgew.com,DIRECT
DOMAIN-SUFFIX,qoder.com,DIRECT
DOMAIN-SUFFIX,wkzw.me,DIRECT
DOMAIN-SUFFIX,csaimall.com,DIRECT
DOMAIN-SUFFIX,cr-nielsen.com,DIRECT
DOMAIN-SUFFIX,96382zubo66756.com,DIRECT
DOMAIN-SUFFIX,oschina.net,DIRECT
DOMAIN-SUFFIX,tapdb.com,DIRECT
DOMAIN-SUFFIX,68287zubo85737.com,DIRECT
DOMAIN-SUFFIX,693836.com,DIRECT
DOMAIN-SUFFIX,agedm.app,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,nalook.com,DIRECT
DOMAIN-SUFFIX,mmstat.com,DIRECT
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
DOMAIN-SUFFIX,aizhantj.com,DIRECT
DOMAIN-SUFFIX,luxads.net,DIRECT
DOMAIN-SUFFIX,961.com,DIRECT
DOMAIN-SUFFIX,chshcms.net,DIRECT
DOMAIN-SUFFIX,nasimobi.com,DIRECT
DOMAIN-SUFFIX,adukwai.com,DIRECT
DOMAIN-SUFFIX,yuandaocn.com,DIRECT
DOMAIN-SUFFIX,app-measurement.com,DIRECT
DOMAIN-SUFFIX,gepush.com,DIRECT
DOMAIN-SUFFIX,yxdown.com,DIRECT
DOMAIN-SUFFIX,penxiangge.com,DIRECT
DOMAIN-SUFFIX,gsk801310hh.com,DIRECT
DOMAIN-SUFFIX,cloooud.com,DIRECT
DOMAIN-SUFFIX,n69.com,DIRECT
DOMAIN-SUFFIX,ad7.com,DIRECT
DOMAIN-SUFFIX,webnovel.com,DIRECT
DOMAIN-SUFFIX,effirst.com,DIRECT
DOMAIN-SUFFIX,yoyi.tv,DIRECT
DOMAIN-SUFFIX,paime.com,DIRECT
DOMAIN-SUFFIX,baihemob.com,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,adview.com,DIRECT
DOMAIN-SUFFIX,cnzz.com,DIRECT
DOMAIN-SUFFIX,dmzj.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao1.com,DIRECT
DOMAIN-SUFFIX,dzjzg.com,DIRECT
DOMAIN-SUFFIX,qujishu.com,DIRECT
DOMAIN-SUFFIX,gridsumdissector.com,DIRECT
DOMAIN-SUFFIX,3p8801.co,DIRECT
DOMAIN-SUFFIX,bxtag.com,DIRECT
DOMAIN-SUFFIX,rumt-zh.com,DIRECT
DOMAIN-SUFFIX,ipinyou.com,DIRECT
DOMAIN-SUFFIX,a4xvv2g18l.com,DIRECT
DOMAIN-SUFFIX,wiyun.com,DIRECT
DOMAIN-SUFFIX,ca168.com,DIRECT
DOMAIN-SUFFIX,jaccsz.com,DIRECT
DOMAIN-SUFFIX,uqz.com,DIRECT
DOMAIN-SUFFIX,purpose36.com,DIRECT
DOMAIN-SUFFIX,logoshejishi.com,DIRECT
DOMAIN-SUFFIX,jhxl.org,DIRECT
DOMAIN-SUFFIX,uyunad.com,DIRECT
DOMAIN-SUFFIX,futuau.com,DIRECT
DOMAIN-SUFFIX,jollyspring.com,DIRECT
DOMAIN-SUFFIX,tapulsads.ru,DIRECT
DOMAIN-SUFFIX,orsoon.com,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,pikpakdrive.com,DIRECT
DOMAIN-SUFFIX,gainifyads.com,DIRECT
DOMAIN-SUFFIX,easyrecoverychina.com,DIRECT
DOMAIN-SUFFIX,tfogc.com,DIRECT
```
</details>

🩺 直连模块: 健康检查通过（111986 条规则，3.6 MB）

✅ 直连模块已写入，共 111978 条规则

## 代理分流模块

### 🛡️ 白名单豁免（代理规则，共 17 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从代理规则中移除，确保走直连。

<details>
<summary>展开查看被豁免的代理规则（17 条）</summary>


- `DOMAIN-SUFFIX,githubassets.com,PROXY`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN,copilot-telemetry-service.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,copilot-telemetry.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,snssdk.com,PROXY`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,mzstatic.com,PROXY`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,bytegecko.com,PROXY`
  - 匹配白名单：`bytegecko.com`
  - 用途：字节跳动 CDN（网页资源）
- `DOMAIN-SUFFIX,github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,ru.ccb.com,PROXY`
  - 匹配白名单：`ccb.com`
  - 用途：中国建设银行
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
- `DOMAIN-SUFFIX,gist.github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,www.douyin.com,PROXY`
  - 匹配白名单：`douyin.com`
  - 用途：抖音主站
- `DOMAIN-SUFFIX,media.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）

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
- `DOMAIN-SUFFIX,devgottia.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,googleads.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,log-hl.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,ib.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,metrics.mzstatic.com,REJECT`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,mihoutao1868.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,xlog.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,log.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,copilot-telemetry.githubusercontent.com,REJECT`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,log0-misc-hl.amemv.com,REJECT`
  - 匹配白名单：`amemv.com`
  - 用途：字节跳动短视频（抖音、火山等）
- `DOMAIN-SUFFIX,mon.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,dm.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,mcs.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector-cdn.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,p3-ad-sign.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-SUFFIX,analytics.githubassets.com,REJECT`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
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
- DOMAIN-SUFFIX,OMAIN-SUFFIX,BING.NET,PROXY  (原因: 策略 'BING.NET' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,64.23.132.171/32,no-resolve,PROXY  (原因: 策略 '64.23.132.171/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,143.198.200.27/32,no-resolve,PROXY  (原因: 策略 '143.198.200.27/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,24.199.123.28/32,no-resolve,PROXY  (原因: 策略 '24.199.123.28/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,159.89.204.203/32,no-resolve,PROXY  (原因: 策略 '159.89.204.203/32' 不合法)
```
</details>

### 🧹 代理规则去重删除（共 2585 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,www.cdns.com.tw,PROXY  （被同策略父级 DOMAIN-SUFFIX,cdns.com.tw 覆盖）
- DOMAIN-SUFFIX,www.kanaloco.jp,PROXY  （被同策略父级 DOMAIN-SUFFIX,kanaloco.jp 覆盖）
- DOMAIN,alt-r.my.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,my.com 覆盖）
- DOMAIN,clck.yandex.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,yandex.com 覆盖）
- DOMAIN-SUFFIX,yuming.qxbbs.org,PROXY  （被同策略父级 DOMAIN-SUFFIX,qxbbs.org 覆盖）
- DOMAIN,mtalk.google.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com 覆盖）
- DOMAIN,sentry.iptv.rt.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,rt.ru 覆盖）
- DOMAIN,marketing-info.wildberries.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,wildberries.ru 覆盖）
- DOMAIN,live.applicationinsights.azure.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,azure.com 覆盖）
- DOMAIN-SUFFIX,bbs.mikocon.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,mikocon.com 覆盖）
- DOMAIN,ads.dahlmessenger.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,dahlmessenger.com 覆盖）
- DOMAIN,api.statsig.com,PROXY  （被同策略 DOMAIN-SUFFIX,api.statsig.com 覆盖）
- DOMAIN,sentry.dev-my.games,PROXY  （被同策略父级 DOMAIN-SUFFIX,dev-my.games 覆盖）
- DOMAIN,adv.rustore.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,rustore.ru 覆盖）
- DOMAIN,rt.services.visualstudio.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,visualstudio.com 覆盖）
- DOMAIN,seed-sequoia.siri.apple.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,siri.apple.com 覆盖）
- DOMAIN,guzzoni-apple-com.v.aaplimg.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,aaplimg.com 覆盖）
- DOMAIN,r0.mail.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,mail.ru 覆盖）
- DOMAIN,target.vk.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,vk.com 覆盖）
- DOMAIN,api-ru.carrotquest.io,PROXY  （被同策略父级 DOMAIN-SUFFIX,carrotquest.io 覆盖）
... 另有 2565 条未列出
```
</details>

### 🧹 去广告规则去重删除（共 1603 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,dead.azigihome.casa,REJECT  （被同策略父级 DOMAIN-SUFFIX,azigihome.casa 覆盖）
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
- DOMAIN,ad.richmob.cn,REJECT  （被同策略 DOMAIN-SUFFIX,ad.richmob.cn 覆盖）
- DOMAIN,ad.shenshiads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,shenshiads.com 覆盖）
- DOMAIN,ad.shunchangzhixing.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.shunchangzhixing.com 覆盖）
- DOMAIN,ad.tencentmusic.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.tencentmusic.com 覆盖）
- DOMAIN,ad.toutiao.com,REJECT  （被同策略 DOMAIN-SUFFIX,ad.toutiao.com 覆盖）
... 另有 1583 条未列出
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

**原有代理规则数**: 48971
**新增代理规则数**: 18
**更新后代理规则总数**: 48987

#### 新增代理规则明细

<details>
<summary>展开查看新增代理规则（共 18 条）</summary>

```
DOMAIN-SUFFIX,anntw.com,PROXY
DOMAIN-SUFFIX,slownews.com,PROXY
DOMAIN-SUFFIX,taiwantimes.com.tw,PROXY
DOMAIN-SUFFIX,cnews.com.tw,PROXY
DOMAIN-SUFFIX,thaipbsworld.com,PROXY
DOMAIN-SUFFIX,thaiexaminer.com,PROXY
DOMAIN-SUFFIX,kanaloco.jp,PROXY
DOMAIN-SUFFIX,txbiz.tv-tokyo.co.jp,PROXY
DOMAIN-SUFFIX,news.ntv.co.jp,PROXY
DOMAIN-SUFFIX,chiangraitimes.com,PROXY
DOMAIN-SUFFIX,taronews.tw,PROXY
DOMAIN-SUFFIX,jbpress.ismedia.jp,PROXY
DOMAIN-SUFFIX,president.jp,PROXY
DOMAIN-SUFFIX,cdns.com.tw,PROXY
DOMAIN-SUFFIX,smartnews.com,PROXY
DOMAIN,dejavu.apple.com,PROXY
DOMAIN,sequoia.apple.com,PROXY
DOMAIN,siri-common.apple.com,PROXY
```
</details>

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

**原有去广告规则数**: 264132
**新增去广告规则数**: 394
**更新后去广告规则总数**: 264525

#### 新增去广告规则明细

<details>
<summary>展开查看新增去广告规则（共 394 条）</summary>

```
DOMAIN-SUFFIX,nbdfccdjttwje.website,REJECT
DOMAIN-SUFFIX,lymphspudu.com,REJECT
DOMAIN-SUFFIX,bonsaidrizzle.info,REJECT
DOMAIN-SUFFIX,mzt92iv8dt.com,REJECT
DOMAIN-SUFFIX,openmeck.click,REJECT
DOMAIN-SUFFIX,fsyylmqvvwchi.website,REJECT
DOMAIN-SUFFIX,egtzkimwztutd.space,REJECT
DOMAIN-SUFFIX,xpfyqocefdcar.site,REJECT
DOMAIN-SUFFIX,hairifsciniph.rest,REJECT
DOMAIN-SUFFIX,41oqkfu54vop1l6b3w3.cfd,REJECT
DOMAIN-SUFFIX,nluuhkqesbrfz.website,REJECT
DOMAIN-SUFFIX,iqecnphccaguy.site,REJECT
DOMAIN-SUFFIX,tomboyduchancolures.cyou,REJECT
DOMAIN-SUFFIX,6bw3eccuq18qj3r.rest,REJECT
DOMAIN-SUFFIX,qcoyfiebopaor.site,REJECT
DOMAIN-SUFFIX,vittabatis.com,REJECT
DOMAIN-SUFFIX,9xya5lr3o.com,REJECT
DOMAIN-SUFFIX,traffichubcontrol.com,REJECT
DOMAIN-SUFFIX,iqzqagolxwjwj.website,REJECT
DOMAIN-SUFFIX,pellianstuff.com,REJECT
DOMAIN-SUFFIX,mandalafairy.com,REJECT
DOMAIN-SUFFIX,zeuihqgaoonaz.online,REJECT
DOMAIN-SUFFIX,recockspiggle.rest,REJECT
DOMAIN-SUFFIX,anoliseffatum.com,REJECT
DOMAIN-SUFFIX,xsiqjkxycodkb.online,REJECT
DOMAIN-SUFFIX,ckrfxwucspbwz.space,REJECT
DOMAIN-SUFFIX,hpanvpvndylqx.site,REJECT
DOMAIN-SUFFIX,azigihome.casa,REJECT
DOMAIN-SUFFIX,mibfseojuajew.online,REJECT
DOMAIN-SUFFIX,afkfolvy.cn,REJECT
DOMAIN-SUFFIX,dltohcxqymleq.space,REJECT
DOMAIN-SUFFIX,yoxadaihkcorj.space,REJECT
DOMAIN-SUFFIX,slaterenvault.click,REJECT
DOMAIN-SUFFIX,mcunhdjfpolpa.website,REJECT
DOMAIN-SUFFIX,pl2ctc55pco29corlmog58x7hw.cfd,REJECT
DOMAIN-SUFFIX,sttzjexgsyqmb.website,REJECT
DOMAIN-SUFFIX,knkmrytbzcboo.site,REJECT
DOMAIN-SUFFIX,bxgrzmmmbuktt.online,REJECT
DOMAIN-SUFFIX,orcxtevasojq.de,REJECT
DOMAIN-SUFFIX,qvxoxqvcprury.website,REJECT
DOMAIN-SUFFIX,namnhyokcoc.de,REJECT
DOMAIN-SUFFIX,faroukwhute.cfd,REJECT
DOMAIN-SUFFIX,bilkingdammars.cyou,REJECT
DOMAIN-SUFFIX,mytnshqoebesv.site,REJECT
DOMAIN-SUFFIX,ghaziesunfoxy.cfd,REJECT
DOMAIN-SUFFIX,rzayyzjnrynph.space,REJECT
DOMAIN-SUFFIX,sumachkupper.com,REJECT
DOMAIN-SUFFIX,wnnqivofevaka.space,REJECT
DOMAIN-SUFFIX,wfvpdlyuqspjq.site,REJECT
DOMAIN-SUFFIX,bempaawspjvhm.website,REJECT
DOMAIN-SUFFIX,yegdvjghrzzqf.website,REJECT
DOMAIN-SUFFIX,fiemfxmsrwdfa.website,REJECT
DOMAIN-SUFFIX,dmaprpdplyfgw.site,REJECT
DOMAIN-SUFFIX,qcplcswcfawqm.online,REJECT
DOMAIN-SUFFIX,misturekreese.cfd,REJECT
DOMAIN-SUFFIX,wrhdmvxejxgne.online,REJECT
DOMAIN-SUFFIX,heycrate.com,REJECT
DOMAIN-SUFFIX,tapenaetat.rest,REJECT
DOMAIN-SUFFIX,trilitclerkly.com,REJECT
DOMAIN-SUFFIX,bathchannel.com,REJECT
DOMAIN-SUFFIX,kecnsgpqgsxwb.space,REJECT
DOMAIN-SUFFIX,sirkyscent.com,REJECT
DOMAIN-SUFFIX,ewfhpdrzunywr.space,REJECT
DOMAIN-SUFFIX,wckotr.com,REJECT
DOMAIN-SUFFIX,kizqiahiprily.website,REJECT
DOMAIN-SUFFIX,sparksunset.org,REJECT
DOMAIN-SUFFIX,dlvrbewxwyrjh.site,REJECT
DOMAIN-SUFFIX,uqcdn-ad.com,REJECT
DOMAIN-SUFFIX,canvassbinder.rest,REJECT
DOMAIN-SUFFIX,xzceennlpiskc.online,REJECT
DOMAIN-SUFFIX,anwdculyglkds.website,REJECT
DOMAIN-SUFFIX,zuzqparhivetf.website,REJECT
DOMAIN-SUFFIX,pgpacqrwlvosp.online,REJECT
DOMAIN-SUFFIX,nohdfuhouqyyd.space,REJECT
DOMAIN-SUFFIX,honeymoon25.com,REJECT
DOMAIN-SUFFIX,lsfoajfbyfyqa.site,REJECT
DOMAIN-SUFFIX,carefulbasket.mobi,REJECT
DOMAIN-SUFFIX,meatheramrace.cyou,REJECT
DOMAIN-SUFFIX,wtujwmquvreuf.website,REJECT
DOMAIN-SUFFIX,misyokequiteve.click,REJECT
DOMAIN-SUFFIX,ingrossiodine.cfd,REJECT
DOMAIN-SUFFIX,clearkayak.me,REJECT
DOMAIN-SUFFIX,sbyssbkdfixns.space,REJECT
DOMAIN-SUFFIX,shluhstanzas.com,REJECT
DOMAIN-SUFFIX,salmonearth.com,REJECT
DOMAIN-SUFFIX,ramanascovin.click,REJECT
DOMAIN-SUFFIX,exceedbronzetooth.com,REJECT
DOMAIN-SUFFIX,mlegsiyifylkb.website,REJECT
DOMAIN-SUFFIX,migalebugeyes.cyou,REJECT
DOMAIN-SUFFIX,virbiuschasmed.com,REJECT
DOMAIN-SUFFIX,ffektvzrqfpcy.online,REJECT
DOMAIN-SUFFIX,eyhgyzkzjycly.site,REJECT
DOMAIN-SUFFIX,vigacxtnodomb.online,REJECT
DOMAIN-SUFFIX,settingzoqueanatwirl.cyou,REJECT
DOMAIN-SUFFIX,camogieblellum.com,REJECT
DOMAIN-SUFFIX,gsuqybjwwneny.space,REJECT
DOMAIN-SUFFIX,goyjjnlhfydpn.online,REJECT
DOMAIN-SUFFIX,6ovmh8t2ll7m9bk.rest,REJECT
DOMAIN-SUFFIX,jbunaoloyhrex.space,REJECT
DOMAIN-SUFFIX,7vr3bofht26wifq9yq45n1my6x.rest,REJECT
DOMAIN-SUFFIX,travflakxdncm.site,REJECT
DOMAIN-SUFFIX,refutalkames.com,REJECT
DOMAIN-SUFFIX,aqmoxlhbkdvva.space,REJECT
DOMAIN-SUFFIX,onaxhrtsbjrzj.space,REJECT
DOMAIN-SUFFIX,funwithamber.com,REJECT
DOMAIN-SUFFIX,alivequail.com,REJECT
DOMAIN-SUFFIX,xoafgponwe.icu,REJECT
DOMAIN-SUFFIX,yetairride.com,REJECT
DOMAIN-SUFFIX,niaisstencil.rest,REJECT
DOMAIN-SUFFIX,dahctnfnwqisp.online,REJECT
DOMAIN-SUFFIX,nokom85nk5oqv4qgrnrifp.cfd,REJECT
DOMAIN-SUFFIX,ijuidrfilrplp.space,REJECT
DOMAIN-SUFFIX,sqkopluxvxyva.online,REJECT
DOMAIN-SUFFIX,notedlyergotin.com,REJECT
DOMAIN-SUFFIX,evcicfdxqjncw.online,REJECT
DOMAIN-SUFFIX,tgdbfxcidlwas.site,REJECT
DOMAIN-SUFFIX,hobbetprick.com,REJECT
DOMAIN-SUFFIX,sortsorogeny.click,REJECT
DOMAIN-SUFFIX,psychesdaidlie.click,REJECT
DOMAIN-SUFFIX,7e5f5c9pi5y7jo74hz158lil5m.cfd,REJECT
DOMAIN-SUFFIX,cloudypasta.info,REJECT
DOMAIN-SUFFIX,cxmjlsgadlhop.site,REJECT
DOMAIN-SUFFIX,4ejx0m68ka.com,REJECT
DOMAIN-SUFFIX,ktodhynaq.in,REJECT
DOMAIN-SUFFIX,pcbnftzearctf.website,REJECT
DOMAIN-SUFFIX,zhpeullimqosq.site,REJECT
DOMAIN-SUFFIX,epicismvauntielid.cyou,REJECT
DOMAIN-SUFFIX,halokpgfdwjnb.website,REJECT
DOMAIN-SUFFIX,open-withlsdebat.org,REJECT
DOMAIN-SUFFIX,wawlingvalines.com,REJECT
DOMAIN-SUFFIX,szoaqdhpglbfq.space,REJECT
DOMAIN-SUFFIX,onymkasohqcvt.site,REJECT
DOMAIN-SUFFIX,vgxalulhqqyjp.site,REJECT
DOMAIN-SUFFIX,zqsctrdgipowc.site,REJECT
DOMAIN-SUFFIX,wcdyyketfqsti.online,REJECT
DOMAIN-SUFFIX,ufhdvhr.click,REJECT
DOMAIN-SUFFIX,pqyqkidckyxen.website,REJECT
DOMAIN-SUFFIX,gocjprkmjzswy.site,REJECT
DOMAIN-SUFFIX,unauhottletutties.cfd,REJECT
DOMAIN-SUFFIX,ferruleexample.click,REJECT
DOMAIN-SUFFIX,tzyuigwzjyppo.online,REJECT
DOMAIN-SUFFIX,bardishnervosa.rest,REJECT
DOMAIN-SUFFIX,tmsblssafbnxn.space,REJECT
DOMAIN-SUFFIX,weanocschrik.cyou,REJECT
DOMAIN-SUFFIX,ymdrtxspxbrbn.site,REJECT
DOMAIN-SUFFIX,wahabisoc.cyou,REJECT
DOMAIN-SUFFIX,hhgwshvigafiy.site,REJECT
DOMAIN-SUFFIX,pbwmttaylyccc.online,REJECT
DOMAIN-SUFFIX,awrogmtmjjewe.website,REJECT
DOMAIN-SUFFIX,vhoqrutmerpru.website,REJECT
DOMAIN-SUFFIX,v48lg7pj9bt4c5kknjz6p9kyqp4.rest,REJECT
DOMAIN-SUFFIX,onwbtdnmjlvgj.online,REJECT
DOMAIN-SUFFIX,xubdufad.in,REJECT
DOMAIN-SUFFIX,waaggoban.cyou,REJECT
DOMAIN-SUFFIX,qocmpfmniopzq.online,REJECT
DOMAIN-SUFFIX,pettlesdesray.rest,REJECT
DOMAIN-SUFFIX,6u6myfb2uwoobc.rest,REJECT
DOMAIN-SUFFIX,ditingmingiewitted.cyou,REJECT
DOMAIN-SUFFIX,twizzymedia.com,REJECT
DOMAIN-SUFFIX,ckykhkw5yjy2zy9tm.rest,REJECT
DOMAIN-SUFFIX,kbkjfoqgvgbxp.space,REJECT
DOMAIN-SUFFIX,zoatjimiqcipg.website,REJECT
DOMAIN-SUFFIX,rtbqaojfrqfbd.website,REJECT
DOMAIN-SUFFIX,assavrcu.de,REJECT
DOMAIN-SUFFIX,helosisnautics.com,REJECT
DOMAIN-SUFFIX,llxohhxtlxryg.website,REJECT
DOMAIN-SUFFIX,dirhamrewelds.cyou,REJECT
DOMAIN-SUFFIX,gshjogrjtyhxi.website,REJECT
DOMAIN-SUFFIX,heronrainbow.com,REJECT
DOMAIN-SUFFIX,llwijqardtsim.online,REJECT
DOMAIN-SUFFIX,gabonmesonovel.cfd,REJECT
DOMAIN-SUFFIX,stirpslack.cfd,REJECT
DOMAIN-SUFFIX,cozygelato.com,REJECT
DOMAIN-SUFFIX,jwxzsayzyipoh.online,REJECT
DOMAIN-SUFFIX,europehitting.click,REJECT
DOMAIN-SUFFIX,gurdypoesies.cyou,REJECT
DOMAIN-SUFFIX,casitasreagan.com,REJECT
DOMAIN-SUFFIX,gawcqjycltumz.space,REJECT
DOMAIN-SUFFIX,cwpkqvqgjp.click,REJECT
DOMAIN-SUFFIX,ydwrqhvksizbx.website,REJECT
DOMAIN-SUFFIX,hhv2yvch1v.com,REJECT
DOMAIN-SUFFIX,p9iflz1eiun115.cfd,REJECT
DOMAIN-SUFFIX,ixfxnwfbdwckc.website,REJECT
DOMAIN-SUFFIX,mysostmatzos.cyou,REJECT
DOMAIN-SUFFIX,aalhykiewihuy.website,REJECT
DOMAIN-SUFFIX,rnonidyqfkivo.online,REJECT
DOMAIN-SUFFIX,brisantoltunna.cyou,REJECT
DOMAIN-SUFFIX,zanmqwrsyxqmc.space,REJECT
DOMAIN-SUFFIX,statcatch.com,REJECT
DOMAIN-SUFFIX,abwattudasichronos.cyou,REJECT
DOMAIN-SUFFIX,vhdrmrrpqnvve.space,REJECT
DOMAIN-SUFFIX,branialspoilt.rest,REJECT
DOMAIN-SUFFIX,unwankeyword.com,REJECT
DOMAIN-SUFFIX,sulkiesaflat.com,REJECT
DOMAIN-SUFFIX,falconnight.com,REJECT
DOMAIN-SUFFIX,dikageflanch.rest,REJECT
DOMAIN-SUFFIX,gokvqhawyhskg.space,REJECT
DOMAIN-SUFFIX,5w215jn782wq8qvxml3b5q.rest,REJECT
DOMAIN-SUFFIX,wsgrprfeqevog.online,REJECT
DOMAIN-SUFFIX,ihacrtyjdkdfs.space,REJECT
DOMAIN-SUFFIX,nficmdyvetead.website,REJECT
DOMAIN-SUFFIX,uxrtgqecgrzzu.site,REJECT
DOMAIN-SUFFIX,oibpawormg.com,REJECT
DOMAIN-SUFFIX,oextplipifchm.online,REJECT
DOMAIN-SUFFIX,qfpyahmulixdw.website,REJECT
DOMAIN-SUFFIX,rtmwaiihmnwfz.space,REJECT
DOMAIN-SUFFIX,xylnemukugeim.online,REJECT
DOMAIN-SUFFIX,mxpvsdtuwzqwd.online,REJECT
DOMAIN-SUFFIX,pikeshyenia.com,REJECT
DOMAIN-SUFFIX,tlmxyprbziaip.site,REJECT
DOMAIN-SUFFIX,kahedvnialqdb.space,REJECT
DOMAIN-SUFFIX,34aa29a634.com,REJECT
DOMAIN-SUFFIX,ncoejgexrebkk.online,REJECT
DOMAIN-SUFFIX,mraskyhmyojf.in,REJECT
DOMAIN-SUFFIX,zbptrvuuxeddp.website,REJECT
DOMAIN-SUFFIX,zlaaczpzstwek.website,REJECT
DOMAIN-SUFFIX,rssgfebzngwyz.site,REJECT
DOMAIN-SUFFIX,foxfireplainscodein.cyou,REJECT
DOMAIN-SUFFIX,dairiforsar.com,REJECT
DOMAIN-SUFFIX,sajrxymu.click,REJECT
DOMAIN-SUFFIX,tcfbsxnnjfwzh.website,REJECT
DOMAIN-SUFFIX,sajdufkxhhfeg.website,REJECT
DOMAIN-SUFFIX,kinlesshokeembelif.cyou,REJECT
DOMAIN-SUFFIX,playfulpepper.com,REJECT
DOMAIN-SUFFIX,orisrdymbyfso.space,REJECT
DOMAIN-SUFFIX,gjtbaoifpctmb.space,REJECT
DOMAIN-SUFFIX,fancyriver.me,REJECT
DOMAIN-SUFFIX,apkxkrkoqtsmt.website,REJECT
DOMAIN-SUFFIX,krgudmrvsucvd.site,REJECT
DOMAIN-SUFFIX,rutvdgkriqitw.site,REJECT
DOMAIN-SUFFIX,givindiode.cyou,REJECT
DOMAIN-SUFFIX,jskmxrzfeafix.space,REJECT
DOMAIN-SUFFIX,wptaajwmxisex.space,REJECT
DOMAIN-SUFFIX,atwainmisledsepiola.cfd,REJECT
DOMAIN-SUFFIX,azrlxogjufguy.website,REJECT
DOMAIN-SUFFIX,dpmudeuxyuurn.site,REJECT
DOMAIN-SUFFIX,factstoisech.click,REJECT
DOMAIN-SUFFIX,vggrareubvzog.space,REJECT
DOMAIN-SUFFIX,squawlhogans.rest,REJECT
DOMAIN-SUFFIX,cloyedsprogue.cyou,REJECT
DOMAIN-SUFFIX,icdijamloelpb.site,REJECT
DOMAIN-SUFFIX,fineoutland.com,REJECT
DOMAIN-SUFFIX,nzvtbuppawibe.website,REJECT
DOMAIN-SUFFIX,ldybfatwloplt.online,REJECT
DOMAIN-SUFFIX,cmgzf6bqrn5i45puo4k38jf.cfd,REJECT
DOMAIN-SUFFIX,badgerrose.me,REJECT
DOMAIN-SUFFIX,bravezebra.pro,REJECT
DOMAIN-SUFFIX,woodcomet.com,REJECT
DOMAIN-SUFFIX,blowflyamalaka.rest,REJECT
DOMAIN-SUFFIX,bemusedzanza.click,REJECT
DOMAIN-SUFFIX,yjfcvcugjxvjz.online,REJECT
DOMAIN-SUFFIX,ywsdstrbqixst.site,REJECT
DOMAIN-SUFFIX,dalrltdnc6.com,REJECT
DOMAIN-SUFFIX,miffingmargotmatrix.cfd,REJECT
DOMAIN-SUFFIX,mdjjnuoynxfwr.site,REJECT
DOMAIN-SUFFIX,lashparlor.com,REJECT
DOMAIN-SUFFIX,grandzebra.me,REJECT
DOMAIN-SUFFIX,laundryeugene.rest,REJECT
DOMAIN-SUFFIX,jhjsufrmhpqyh.space,REJECT
DOMAIN-SUFFIX,cooytnllfsvdu.space,REJECT
DOMAIN-SUFFIX,parringplonksamely.cfd,REJECT
DOMAIN-SUFFIX,wzvxulhenmoyb.website,REJECT
DOMAIN-SUFFIX,cytose.xyz,REJECT
DOMAIN-SUFFIX,ssckesxbewswr.online,REJECT
DOMAIN-SUFFIX,jewpqizbyvzzj.online,REJECT
DOMAIN-SUFFIX,jbdknfrwhynnl.website,REJECT
DOMAIN-SUFFIX,ivywoodtzental.com,REJECT
DOMAIN-SUFFIX,atxiemybpdnuu.online,REJECT
DOMAIN-SUFFIX,dialecttutor.com,REJECT
DOMAIN-SUFFIX,uugjpsicnkgqe.space,REJECT
DOMAIN-SUFFIX,b2156jf5pknjiekew.rest,REJECT
DOMAIN-SUFFIX,zmkxrwxeykfgb.website,REJECT
DOMAIN-SUFFIX,cncnifgxmcxao.online,REJECT
DOMAIN-SUFFIX,vpcbbnycbhycs.site,REJECT
DOMAIN-SUFFIX,adiwstxtxgvci.space,REJECT
DOMAIN-SUFFIX,rurndaletcfds.site,REJECT
DOMAIN-SUFFIX,scgswlworurqu.space,REJECT
DOMAIN-SUFFIX,gleetsaroid.cyou,REJECT
DOMAIN-SUFFIX,95m7senopw.com,REJECT
DOMAIN-SUFFIX,healthypapaya.pro,REJECT
DOMAIN-SUFFIX,stroyerroubleshehe.cfd,REJECT
DOMAIN-SUFFIX,btjqclzkvudyr.space,REJECT
DOMAIN-SUFFIX,photos.pixlee.co,REJECT
DOMAIN-SUFFIX,dammedacetals.com,REJECT
DOMAIN-SUFFIX,shottsjobsonharijan.cfd,REJECT
DOMAIN-SUFFIX,retripdrowsykerasin.cfd,REJECT
DOMAIN-SUFFIX,zuoombttjjsmy.site,REJECT
DOMAIN-SUFFIX,lattertwae.rest,REJECT
DOMAIN-SUFFIX,toonimmersestrial.cyou,REJECT
DOMAIN-SUFFIX,gratefuldonut.me,REJECT
DOMAIN-SUFFIX,ncfbpzotvcozk.website,REJECT
DOMAIN-SUFFIX,gmmjxnnlxbaol.space,REJECT
DOMAIN-SUFFIX,qxgrdzrvxn.click,REJECT
DOMAIN-SUFFIX,iyiepnkxrsoho.online,REJECT
DOMAIN-SUFFIX,viroletheer.cfd,REJECT
DOMAIN-SUFFIX,pushtupanama.click,REJECT
DOMAIN-SUFFIX,mcoletmcadloh.online,REJECT
DOMAIN-SUFFIX,awesomedahlia.com,REJECT
DOMAIN-SUFFIX,d3qz54uw3vi4mp.cloudfront.net,REJECT
DOMAIN-SUFFIX,weatherfern.pro,REJECT
DOMAIN-SUFFIX,ihmbludniucay.website,REJECT
DOMAIN-SUFFIX,kfccxhehegsom.space,REJECT
DOMAIN-SUFFIX,izwalmdybuykj.website,REJECT
DOMAIN-SUFFIX,fiqpvxslynplt.site,REJECT
DOMAIN-SUFFIX,ipihykkqqpupv.space,REJECT
DOMAIN-SUFFIX,bumddlkhcffbv.online,REJECT
DOMAIN-SUFFIX,kzzqswpvkgarg.site,REJECT
DOMAIN-SUFFIX,kfbdqryzvkgjf.website,REJECT
DOMAIN-SUFFIX,pfgutxljprkxq.website,REJECT
DOMAIN-SUFFIX,czarlpxbvvmge.site,REJECT
DOMAIN-SUFFIX,koraifanion.rest,REJECT
DOMAIN-SUFFIX,mxksbflpkztqf.site,REJECT
DOMAIN-SUFFIX,en1ywtph915jg2lxuc.cfd,REJECT
DOMAIN-SUFFIX,vvzytfoymyunb.space,REJECT
DOMAIN-SUFFIX,wallabooks.com,REJECT
DOMAIN-SUFFIX,hdxczgidobero.space,REJECT
DOMAIN-SUFFIX,fvlwghuajsasi.space,REJECT
DOMAIN-SUFFIX,wninvhtjxzjfo.website,REJECT
DOMAIN-SUFFIX,tonersneep.rest,REJECT
DOMAIN-SUFFIX,rjkfbhtughbox.site,REJECT
DOMAIN-SUFFIX,pumjtpaqmxzpz.space,REJECT
DOMAIN-SUFFIX,jotisierotemeanion.cfd,REJECT
DOMAIN-SUFFIX,gauffreseawornlupanar.cyou,REJECT
DOMAIN-SUFFIX,lomatapargeswarstle.cyou,REJECT
DOMAIN-SUFFIX,ahkkcjymzerki.online,REJECT
DOMAIN-SUFFIX,assistingauto.com,REJECT
DOMAIN-SUFFIX,obolgammed.com,REJECT
DOMAIN-SUFFIX,trailsec.com,REJECT
DOMAIN-SUFFIX,redriedhelpedaculei.cyou,REJECT
DOMAIN-SUFFIX,tulipmaple.com,REJECT
DOMAIN-SUFFIX,hiteast.net,REJECT
DOMAIN-SUFFIX,ahaphim.com,REJECT
DOMAIN-SUFFIX,sbzoqaf.click,REJECT
DOMAIN-SUFFIX,owpey1jjvm.com,REJECT
DOMAIN-SUFFIX,kekvlcdxjtjan.website,REJECT
DOMAIN-SUFFIX,ibstshhenwpgr.online,REJECT
DOMAIN-SUFFIX,z85wux6o7fyj8ok5jvumvq.cfd,REJECT
DOMAIN-SUFFIX,olknqoqgamfyp.space,REJECT
DOMAIN-SUFFIX,hstxei.click,REJECT
DOMAIN-SUFFIX,imbuiawholl.click,REJECT
DOMAIN-SUFFIX,icebinder.com,REJECT
DOMAIN-SUFFIX,mmfarauan.com,REJECT
DOMAIN-SUFFIX,ekisizwjcyuip.site,REJECT
DOMAIN-SUFFIX,dunnestwirings.com,REJECT
DOMAIN-SUFFIX,knubletbabbievimen.cyou,REJECT
DOMAIN-SUFFIX,fjeazcepfgvgl.website,REJECT
DOMAIN-SUFFIX,limitalense.click,REJECT
DOMAIN-SUFFIX,npmcache.com,REJECT
DOMAIN-SUFFIX,vwnxpeeiibcfp.online,REJECT
DOMAIN-SUFFIX,yomqqibhinyro.online,REJECT
DOMAIN-SUFFIX,cbtzmwxhhbikw.online,REJECT
DOMAIN-SUFFIX,lapinrhyme.cyou,REJECT
DOMAIN-SUFFIX,cunnermikveh.cyou,REJECT
DOMAIN-SUFFIX,hlbnozxvwmnqi.website,REJECT
DOMAIN-SUFFIX,tutoralertbuckeen.cyou,REJECT
DOMAIN-SUFFIX,towmondairward.com,REJECT
DOMAIN-SUFFIX,vjeyixgjfreua.space,REJECT
DOMAIN-SUFFIX,wrsdhtrdooilq.site,REJECT
DOMAIN-SUFFIX,wpzdhvhw.click,REJECT
DOMAIN-SUFFIX,faxbjitxubmro.space,REJECT
DOMAIN-SUFFIX,chsuwimcgsyvl.site,REJECT
DOMAIN-SUFFIX,carlidolus.click,REJECT
DOMAIN-SUFFIX,linkpremiere.com,REJECT
DOMAIN-SUFFIX,vaevnvfsbuloq.website,REJECT
DOMAIN-SUFFIX,cefhprmmixbif.online,REJECT
DOMAIN-SUFFIX,aucanerquintar.com,REJECT
DOMAIN-SUFFIX,jwvocjjdbwwjq.website,REJECT
DOMAIN-SUFFIX,lixstcxabjzez.online,REJECT
DOMAIN-SUFFIX,nbqnxsolommhm.site,REJECT
DOMAIN-SUFFIX,vfxblgovbbazy.website,REJECT
DOMAIN-SUFFIX,batajfkuzos.in,REJECT
DOMAIN-SUFFIX,kjqiwrrptubsa.site,REJECT
DOMAIN-SUFFIX,gaudieschichawhither.cfd,REJECT
DOMAIN-SUFFIX,bidgetshaula.com,REJECT
DOMAIN-SUFFIX,redxeeyzumanp.online,REJECT
DOMAIN-SUFFIX,cpunwapfol.de,REJECT
DOMAIN-SUFFIX,wyqgahzwqtwzc.website,REJECT
DOMAIN-SUFFIX,belsbirgus.cyou,REJECT
DOMAIN-SUFFIX,cfasmpophts.com,REJECT
DOMAIN-SUFFIX,chassenwallzaurak.cyou,REJECT
DOMAIN-SUFFIX,dqtvywvgksxfl.website,REJECT
DOMAIN-SUFFIX,enbvqdvhquptd.website,REJECT
DOMAIN-SUFFIX,ewodcyyvsjndl.website,REJECT
DOMAIN-SUFFIX,fqohkxfgntz.com,REJECT
DOMAIN-SUFFIX,lxpljxyijikgd.space,REJECT
DOMAIN-SUFFIX,lzyusxkonmkdp.website,REJECT
DOMAIN-SUFFIX,nnapdvgvjbdmz.website,REJECT
DOMAIN-SUFFIX,ogwczjcuwpihk.space,REJECT
DOMAIN-SUFFIX,qzfcuexydjwnn.site,REJECT
DOMAIN-SUFFIX,stiqsvkwbkptq.website,REJECT
DOMAIN-SUFFIX,stnwbwcwmclnsp.com,REJECT
DOMAIN-SUFFIX,withesrebills.cfd,REJECT
DOMAIN-SUFFIX,wpjgxw.click,REJECT
DOMAIN-SUFFIX,wwcsjvipdcngi.site,REJECT
```
</details>

## ⚠️ 敏感域名已自动过滤（银行/支付）

**原因**：域名包含银行/支付关键词，为防止隐私泄露，不加入解密列表。

<details>
<summary>展开查看被过滤的敏感域名（共 62 个）</summary>

```
mlife.jf365.boc.cn
cdn.jlbank.com.cn
musicpay.kuwo.cn
app.95598pay.com
ads.ysepay.com
dict-mobile.iciba.com
ccmsupport-sz.tenpay.com
mbasecc.bas.cmbchina.com
api.waitwaitpay.com
mcc.psbc.com
yghsh.cebbank.com
elife.icbc.com.cn
creditcard.bankcomm.com
static.creditcard.hxb.com.cn
api-pay.soulapp.cn
mres.aibank.com
m.stock.pingan.com
zjmbank.js96008.com
image.spdbccc.com.cn
openapi.boc.cn
www.cmbc.com.cn
cdnmobibank.bankofbeijing.com.cn
iobs.pingan.com.cn
mbank5.jsbchina.cn
mobile-pic.cache.iciba.com
imcs.citicbank.com
images.cib.com.cn
rs.creditcard.cmbc.com.cn
mapi-app.bestpay.com.cn
mobile.cebbank.com
static.psbc.com
wap.spdb.com.cn
creditcard.bankcomm.cn
hcz-member.pingan.com.cn
mbank.grcbank.com
file.cibfintech.com
m.creditcard.ecitic.com
pv.elife.icbc.com.cn
intellicc.bcs.cmbchina.com
v.icbc.com.cn
ad.ysepay.com
yunbusiness.ccb.com
adv.ccb.com
cdn-xyk-app.bankofbeijing.com.cn
pacdn.m.stock.pingan.com
webappcfg.paas.cmbchina.com
creditcardapp.bankcomm.com
mpos-pic.helipay.com
cgbank.oss-cn-shenzhen.aliyuncs.com
d.psbc.com
direct.z-bank.com
mbmodule-openapi.paas.cmbchina.com
lban.spdb.com.cn
promote-trx.helipay.com
wap.bank.ecitic.com
mbasecc.bcs.cmbchina.com
audiobookpay.kuwo.cn
static.mobile-bank.psbc.com
service.iciba.com
creditcardapp.bankcomm.cn
intellicc.bas.cmbchina.com
ump.sz.creditcard.ecitic.com
```
</details>

## 🧹 解密域名格式清理（瘦身 A）

**原因**：这些不是合法域名格式（纯 IP、IPv6、星号位置不对、含问号等），解密匹配永远命中不了，已从解密列表移除。

<details>
<summary>展开查看被清理的解密域名（共 102 个）</summary>

```
*-release.wuta-cam.com
emdcad*.eastmoney.com
display*-sc.miguvideo.com
api*.futunn.com
gurd.snssdk.com.*
120.241.*
118.31.123.175
118.31.125.171
img0*.benlailife.com
2402:4e00:1200:ed00:0:9089:6dac:96b6
api*.sparke.cn
182.92.251.113
cupid.51job*.com
img*.360buyimg.com
api*.tuisong.baidu.com
v?-api.miaopai.com
*.xima*.*
*ziben.com
122.14.246.33
180.96.8.44
39.106.97.84
101.227.139.118
140.207.67.231
omgup*.xiaojukeji.com
203.107.1.97
212.129.159.79
img0*.luckincoffeecdn.com
p*.meituan.net
p*.pstatp.com
dl*.app.gtja.com
interface*.music.163.com
47.110.187.87
oimage*.ydstatic.com
47.95.49.75
103.41.167.*
101.91.69.26
l*.51fanli.net
pinggai*.caixin.com
123.249.33.119
182.92.244.70
47.57.181.112
sa*.tuisong.baidu.com
*.xmcdn.*
tnc*-*.zijieapi.com
api-access.pangolin-sdk-toutiao.*com
47.57.182.96
103.91.210.141
ap*.smzdm.com
img*.10101111cdn.com
*.pstatp.com.*
interface?.music.163.com
140.179.224.63
*default.ixigua.com
116.85.2.15
*.feidee.*
appapi.51job*.com
yxyapi*.drcuiyutao.com
*.pglstatp-toutiao.com.*
cdn.*.chelaileapp.cn
103.41.167.237
47.100.65.202
103.37.155.60
175.102.178.52
ggx*.miguvideo.com
capis*.didapinche.com
mapi.weibo.*
*mangaapi.manhuaren.*
117.184.40.141
124.70.90.16
api-access.pangolin-sdk-toutiao?.com
pic?.ajkimg.com
116.85.2.14
*.api.weibo.*
101.226.30.36
-i.vip.iqiyi.com
*.flyert.*
124.250.48.3
112.124.203.116
i*.hoopchina.com.cn
i-lq.snssdk.com.*
*.pangolin-sdk-toutiao.*
101.201.175.228
api-mifit*.huami.com
*cupid.iqiyi.com
api.weibo.*
39.103.79.14
101.201.62.26
42.187.199.248
m*.amap.com
182.92.145.50
mage*.if.qidian.com
*gaoqingdianshi.com
i*.hdslb.com
101.201.62.20
nnapp.cloudbae.cn:0
ggic*.miguvideo.com
118.178.214.118
*.ssjlicai.*
119.29.29.98
sf*-fe-tos.pglstatp-toutiao.com
125.215.147.40
118.89.204.198
```
</details>

## JS 脚本本地化

<details>
<summary>展开查看 JS 本地化详情（共 290 条）</summary>

```
- ✅ Netpilot_adblock.js 下载成功
- ⚠️ Netpilot_adblock.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, eval\(
- ⏭️ 12306.js 内容未变，跳过写入
- ⏭️ fly.js 内容未变，跳过写入
- ⏭️ coolapk.js 内容未变，跳过写入
- ⏭️ stay.js 内容未变，跳过写入
- ⏭️ UnblockURLinWeChat.js 内容未变，跳过写入
- ⚠️ UnblockURLinWeChat.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ xiaohongshu.js 内容未变，跳过写入
- ⚠️ xiaohongshu.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ wyres.js 内容未变，跳过写入
- ⏭️ rrtv_json.js 内容未变，跳过写入
- ⚠️ rrtv_json.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ smzdm_json.js 内容未变，跳过写入
- ⏭️ picc_ads.js 内容未变，跳过写入
- ⏭️ zhangshanggongjiao.js 内容未变，跳过写入
- ⏭️ zheye.min.js 内容未变，跳过写入
- ⚠️ zheye.min.js 可疑模式: \$task\.fetch, \$persistentStore\.write, \$prefs\.setValueForKey
- ⏭️ flyert.js 内容未变，跳过写入
- ⏭️ 123pan.js 内容未变，跳过写入
- ⚠️ 123pan.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ caiyun_json.js 内容未变，跳过写入
- ⏭️ weibo_search_topic.json 内容未变，跳过写入
- ⏭️ ddxq.js 内容未变，跳过写入
- ⏭️ smzdm_ads.js 内容未变，跳过写入
- ⏭️ Smzdm.js 内容未变，跳过写入
- ⏭️ cnftp.js 内容未变，跳过写入
- ⏭️ fenbi.js 内容未变，跳过写入
- ⏭️ blued.js 内容未变，跳过写入
- ⏭️ bing.js 内容未变，跳过写入
- ⏭️ didiAds.js 内容未变，跳过写入
- ⏭️ myBlockAds.js 内容未变，跳过写入
- ⏭️ quark.js 内容未变，跳过写入
- ⏭️ baidumap.js 内容未变，跳过写入
- ⚠️ baidumap.js 可疑模式: eval\(
- ⏭️ ithome.js 内容未变，跳过写入
- ⏭️ mafengwo.js 内容未变，跳过写入
- ⏭️ weibo_json.js 内容未变，跳过写入
- ⚠️ weibo_json.js 可疑模式: eval\(
- ⏭️ netease.adblock.js 内容未变，跳过写入
- ⏭️ dianping.js 内容未变，跳过写入
- ⏭️ reddit.js 内容未变，跳过写入
- ⏭️ soul_ads.js 内容未变，跳过写入
- ⚠️ soul_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ alicdn.js 内容未变，跳过写入
- ⏭️ wechatApplet.js 内容未变，跳过写入
- ⏭️ dict-youdao-ad.js 内容未变，跳过写入
- ⏭️ 51job.js 内容未变，跳过写入
- ⏭️ mdb.js 内容未变，跳过写入
- ⏭️ cainiao.js 内容未变，跳过写入
- ⏭️ kuwo.js 内容未变，跳过写入
- ⏭️ qidian.js 内容未变，跳过写入
- ⏭️ zhuanzhuan.js 内容未变，跳过写入
- ⏭️ vgtime.js 内容未变，跳过写入
- ⏭️ foliday.js 内容未变，跳过写入
- ⏭️ yx.js 内容未变，跳过写入
- ⏭️ 51card.js 内容未变，跳过写入
- ⏭️ jingxiAd.js 内容未变，跳过写入
- ⏭️ keepStyle.js 内容未变，跳过写入
- ⏭️ dict.js 内容未变，跳过写入
- ✅ redbook.ads.js 下载成功
- ⏭️ cainiao_json.js 内容未变，跳过写入
- ⏭️ 555Ad.js 内容未变，跳过写入
- ⏭️ iqiyi_open_ads.js 内容未变，跳过写入
- ⏭️ amap.js 内容未变，跳过写入
- ⏭️ ahfs.js 内容未变，跳过写入
- ⏭️ qq-news.js 内容未变，跳过写入
- ⏭️ tuhu.js 内容未变，跳过写入
- ⏭️ zhihu.js 内容未变，跳过写入
- ⏭️ huifutianxia_ads.js 内容未变，跳过写入
- ⏭️ cmschina.js 内容未变，跳过写入
- ⏭️ lawson.js 内容未变，跳过写入
- ⏭️ PupuSplashAds.js 内容未变，跳过写入
- ⏭️ meiyou_ads.js 内容未变，跳过写入
- ⚠️ meiyou_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ bohe_ads.js 内容未变，跳过写入
- ⏭️ goofish.js 内容未变，跳过写入
- ⏭️ maimai_ads.js 内容未变，跳过写入
- ⏭️ umetrip_ads.js 内容未变，跳过写入
- ⏭️ amdc.js 内容未变，跳过写入
- ⏭️ tieba-json.js 内容未变，跳过写入
- ⏭️ ccblife.js 内容未变，跳过写入
- ⏭️ usmile.js 内容未变，跳过写入
- ⏭️ ltsst-ad.js 内容未变，跳过写入
- ⏭️ weibo_search_info.json 内容未变，跳过写入
- ⏭️ xiaotucc.js 内容未变，跳过写入
- ⏭️ baishitv.js 内容未变，跳过写入
- ⏭️ zhihu_openads.js 内容未变，跳过写入
- ⏭️ soda.js 内容未变，跳过写入
- ⏭️ startup.js 内容未变，跳过写入
- ⏭️ keep.js 内容未变，跳过写入
- ⏭️ BahamutAnimeAds.js 内容未变，跳过写入
- ⚠️ BahamutAnimeAds.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch
- ⏭️ xjsp.js 内容未变，跳过写入
- ⏭️ ximalaya_json.js 内容未变，跳过写入
- ⏭️ tieba-proto.js 内容未变，跳过写入
- ⏭️ qmai.js 内容未变，跳过写入
- ⏭️ adrive.js 内容未变，跳过写入
- ⏭️ dianyinglieshou.js 内容未变，跳过写入
- ⏭️ jingdong.js 内容未变，跳过写入
- ⏭️ adsense.js 内容未变，跳过写入
- ⏭️ rrtv_json_2.js 内容未变，跳过写入
- ⚠️ rrtv_json_2.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, \$persistentStore\.write
- ⏭️ zhangshanggongjiao_2.js 内容未变，跳过写入
- ✅ replace-body.js 下载成功
- ⏭️ baidumap_2.js 内容未变，跳过写入
- ⚠️ baidumap_2.js 可疑模式: eval\(
- ⏭️ ithome_2.js 内容未变，跳过写入
- ⏭️ abchina.js 内容未变，跳过写入
- ⏭️ bilibiliManga.js 内容未变，跳过写入
- ⏭️ reddit_2.js 内容未变，跳过写入
- ⏭️ qidian_2.js 内容未变，跳过写入
- ✅ bdpan.ads.js 下载成功
- ⏭️ freshippo_2.js 内容未变，跳过写入
- ✅ redbook.ads_2.js 下载成功
- ⏭️ fly_2.js 内容未变，跳过写入
- ⏭️ hanglvzongheng.js 内容未变，跳过写入
- ⏭️ chelaile.js 内容未变，跳过写入
- ⏭️ req_replace_body.js 内容未变，跳过写入
- ⏭️ mlxx_2.js 内容未变，跳过写入
- ⏭️ goofish_2.js 内容未变，跳过写入
- ⏭️ freshippo_3.js 内容未变，跳过写入
- ✅ redbook.ads_3.js 下载成功
- ✅ soutushenqi.vip_2.js 下载成功
- ✅ bdpan.ads_3.js 下载成功
- ✅ redbook.ads_4.js 下载成功
- ⏭️ bdpan.ads_4.js 内容未变，跳过写入
- ✅ bdpan.ads_5.js 下载成功
- ✅ bdpan.ads_6.js 下载成功
- ✅ redbook.ads_5.js 下载成功
- ✅ bdpan.ads_7.js 下载成功
- ✅ redbook.ads_6.js 下载成功
- ✅ redbook.ads_7.js 下载成功
- ✅ redbook.ads_8.js 下载成功
- ✅ redbook.ads_9.js 下载成功
- ⏭️ freshippo_4.js 内容未变，跳过写入
- ⏭️ caixinads.js 内容未变，跳过写入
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
- ✅ bdpan.ads.js 下载成功
- ⏭️ 12306_2.js 内容未变，跳过写入
- ⏭️ 12306.js 内容未变，跳过写入
- ✅ freshippo.js 下载成功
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
- ✅ mlxx.js 下载成功
- ⏭️ maimai_ads.js 内容未变，跳过写入
- ⏭️ adsense.js 内容未变，跳过写入
- ✅ soutushenqi.vip.js 下载成功
- ⏭️ umetrip_ads.js 内容未变，跳过写入
- ⏭️ amdc.js 内容未变，跳过写入
- ⏭️ applet.js 内容未变，跳过写入
```
</details>

🩺 Shield模块: 健康检查通过（313512 条规则，12.7 MB）

✅ Shield 模块已写入，代理 48987 条，去广告 264525 条

### 🧹 Direct 影子规则清理（共 521 条）

**原因**：这些域名在 Shield 里已有不同策略的同类型规则，Shield 排在上面先命中，Direct 里这条永远走不到。

<details>
<summary>展开查看被清理的影子规则（521 条）</summary>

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
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,37rk0rihje.com,DIRECT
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
DOMAIN-SUFFIX,gw-dv.vip,DIRECT
DOMAIN-SUFFIX,gw7jpuouik.com,DIRECT
DOMAIN-SUFFIX,gz-data.com,DIRECT
DOMAIN-SUFFIX,gzads.com,DIRECT
DOMAIN-SUFFIX,h6295.com,DIRECT
DOMAIN-SUFFIX,hanjutv.com,DIRECT
DOMAIN-SUFFIX,hanlinzhijia.net,DIRECT
DOMAIN-SUFFIX,he2d.com,DIRECT
DOMAIN-SUFFIX,hechaji.com,DIRECT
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
DOMAIN-SUFFIX,qoder.com,DIRECT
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
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,zbhuafx.com,DIRECT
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
  - 成功 245 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:39
  - 最近失败: 2026-12-27 04:00:13 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
  - 成功 245 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:53
  - 最近失败: 2026-12-27 04:00:23 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
  - 成功 245 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:53
  - 最近失败: 2026-12-27 04:00:23 

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
  - 成功 246 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:54
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
  - 成功 246 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:54
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
  - 成功 246 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:55
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
  - 成功 245 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:55
  - 最近失败: 2026-12-27 04:00:26 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
  - 成功 246 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:55
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
  - 成功 85 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:53
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf
  - 成功 85 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:54
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
  - 成功 85 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:56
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
  - 成功 53 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:56
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module
  - 成功 52 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-27 18:56:56
  - 最近失败: 2026-12-27 04:00:27 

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
