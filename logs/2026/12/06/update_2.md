# 更新日志 2026-12-06

**运行时间**: 2026-12-06 20:51:53 北京时间

---

## 直连模块

### 🔍 过滤海外/强制代理直连规则（共 945 条）

**原因**：规则域名匹配海外黑名单关键词，或属于强制代理域名（如定位模块）。

<details>
<summary>展开查看被过滤规则及命中关键词</summary>

```
- DOMAIN-SUFFIX,awsdns-cn-16.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yunqifly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dagongcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,cloudfront-cn.net,DIRECT  (命中: cloudfront)
- DOMAIN-SUFFIX,rainbutterfly.xyz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whoami.akamai.net,DIRECT  (命中: akamai)
- DOMAIN,gs-loc-cn.apple.com,DIRECT  (命中: 强制代理域名)
- DOMAIN-SUFFIX,squarecn.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,szpowerfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,omegatravel.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,awsdns-cn-05.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,edrawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hbhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-36.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hlhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aquayee.com,DIRECT  (命中: quay)
- DOMAIN-SUFFIX,hm025.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-43.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gxhhmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rohm-chip.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,smogfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmhzp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flashmemoryworld.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jiansujihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nhmuni.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-27.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-22.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-21.biz,DIRECT  (命中: aws)
- DOMAIN,dl.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,gacrnd.com,DIRECT  (命中: acr)
- DOMAIN,images-cn-8.ssl-images-amazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,awsdns-cn-63.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,webclose-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN,cdn.globalsigncdn.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,cloudflare-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,googleyixia.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmovie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-20.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,abcdocker.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,awsdns-cn-09.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmzixin.com,DIRECT  (命中: hm)
- DOMAIN,officemkt.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,yytiflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nikefans.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,awsdns-cn-62.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ugdocker.link,DIRECT  (命中: docker)
- DOMAIN,g0.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,lexuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmtgo.com,DIRECT  (命中: hm)
- DOMAIN,mpnbenefits.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aliexpress.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,megagenchina.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,alltechmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmnst.com,DIRECT  (命中: hm)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][a-e0-9]\.cn.*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yhm11.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bjhmcm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mpnbenefits.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,sharjahmadrasa.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-59.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,githubshare.com,DIRECT  (命中: github)
- DOMAIN,googleoptimize.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-37.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ahmif.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-35.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,surface.downloads.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,flyml.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,collaborateppe.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,whuznhmedj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,openai-hub.com,DIRECT  (命中: openai)
- DOMAIN,oemsoc.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,zhmodaoli.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azure.cc,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,awsdns-cn-48.com,DIRECT  (命中: aws)
- DOMAIN,tools.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,dockerinfo.net,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,awsdns-cn-53.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,haofly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flyco.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-28.biz,DIRECT  (命中: aws)
- DOMAIN,www-google-analytics.l.google.com,DIRECT  (命中: google)
- DOMAIN,vz.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,airtofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chinacreator.com,DIRECT  (命中: acr)
- DOMAIN,qpx.googleflights.net,DIRECT  (命中: google)
- DOMAIN,cbdstest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,zzfly.net,DIRECT  (命中: fly)
- DOMAIN,time.amazonaws.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,sphmc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chnrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,secretflow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-24.biz,DIRECT  (命中: aws)
- DOMAIN,mpnbenefitsrtl.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-01.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmting.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-44.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hm-optics.com,DIRECT  (命中: hm)
- DOMAIN,images-cn.ssl-images-amazon.com,DIRECT  (命中: amazon)
- DOMAIN,lex.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,seaflysoft.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-40.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmlan.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-58.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bixuecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,zjecredit.org,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,moonfly.net,DIRECT  (命中: fly)
- DOMAIN,fontfiles.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dylyghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hyundai-hmtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-48.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flymopaper.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,weflywifi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmltec.com,DIRECT  (命中: hm)
- DOMAIN,wear.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-61.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ncjrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,fly84.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chinaacryl.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,thwgetsy.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,chmia.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ucfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,znhhmedical.com,DIRECT  (命中: hm)
- DOMAIN,googleapis-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,ghsmpwalmart.com,DIRECT  (命中: walmart)
- DOMAIN,storeedge.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,iflyread.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,officemkt.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ttfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,oemsoc.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,pihmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmengyang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whichmba.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-60.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,megagamelog.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,cdnchatgpt.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,hmqjsb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrt.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-40.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fhmion.com,DIRECT  (命中: hm)
- DOMAIN,storeedgefd.dsx.mp.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-31.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ecrrc.com,DIRECT  (命中: ecr)
- DOMAIN,download.visualstudio.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,thmzedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awstar.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmz8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yzhmyy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,netsyq.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,collaborate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,whmj.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-44.biz,DIRECT  (命中: aws)
- DOMAIN,azuremigratetest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,52kfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmondial.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ihmch.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xczhmzb.com,DIRECT  (命中: hm)
- DOMAIN,download.mlcc.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,elongstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,shmds.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-15.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cmacredit.org,DIRECT  (命中: acr)
- DOMAIN,surface.downloads.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,msproduct.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,algorithmart.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-39.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmzkf.com,DIRECT  (命中: hm)
- DOMAIN,officemktuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,bmp.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,awsdns-cn-49.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chiconysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsonamazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,yindo-ohm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gxhmdjt.com,DIRECT  (命中: hm)
- DOMAIN,googlevads-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,yingyecraft.com,DIRECT  (命中: ecr)
- DOMAIN,safebrowsing.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,iflyrec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,sdhmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azuremigrate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,secrui.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,xn--vhq4ut2dsxd5xqnicjxxo55a756aovhik0aunm.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,kphm88.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bshmzx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dhmeri.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,weighment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,appsflyer-cn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,imags-google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,seersecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,shmet.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,i-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-27.biz,DIRECT  (命中: aws)
- DOMAIN,azuremigrate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-23.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,mikeauth.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,bulbsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awspony.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ghmcchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymeyun.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,bjhmdkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-16.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmylike.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flytcloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whminwei.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yhchmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-20.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,techmiao.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secretmine.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hmqg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fhmv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,4hmodel.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmgbtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-07.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmfxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmusicschool.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflarestoragegw.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,dockerone.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,hm152n.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nike.host,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,happypingpang.com,DIRECT  (命中: pypi)
- DOMAIN,mpnbenefitsrtluat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,24hmb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cqrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,mecru.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hefeilaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,smogflycloud.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zjgcreative.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,shtimessquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-56.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,jhqshfly.com,DIRECT  (命中: fly)
- DOMAIN,redirector.c.youtubeeducation.com,DIRECT  (命中: youtube)
- DOMAIN-SUFFIX,iflyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmoocs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flycua.com,DIRECT  (命中: fly)
- DOMAIN,googletagservices.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmszkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,tinsecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,chihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-54.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-34.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,akamai.com,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,awsdns-cn-50.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wish3d.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,neihanfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hhmage.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,squarefong.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,sectigochina.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,flyfunny.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hzhm888.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacrops.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,51google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-24.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-41.com,DIRECT  (命中: aws)
- DOMAIN,cache.pack.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,arefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,vecrp.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-62.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bwfhmall.com,DIRECT  (命中: hm)
- URL-REGEX,"^https?:\/\/r+[0-9]+(---|\.)sn-(2x3|ni5|j5o)\w{5}\.googlevideo\.com.*$",DIRECT  (命中: google)
- DOMAIN-SUFFIX,czhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qflyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ghmd448.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mikecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,rcolab.com,DIRECT  (命中: colab)
- DOMAIN-SUFFIX,chinacrane.net,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-60.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,storecorefulfillment.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-38.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fly3949.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmnls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hf-iflysse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,acrel-microgrid.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,smogfly.club,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,googlevoice.org,DIRECT  (命中: google)
- DOMAIN-SUFFIX,glhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-17.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,sdhmjt.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vz.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fly-exp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hearfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-39.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-07.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,msdprod-ad.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmtrhf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,touchmark.art,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmbzfjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm5988.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qeoagphm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-18.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-09.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-45.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ceolaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hifly.mobi,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,protontechcn.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,lgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,officecdn.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cthhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyme.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-46.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gdsunfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lzhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wbecrisfro.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cqhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,c-thme.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-50.net,DIRECT  (命中: aws)
- DOMAIN,download.tensorflow.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,iflyresearch.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,msdn.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fireflyacg.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-02.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bbgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,google-hub.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmgreat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,rsm.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,724pridecryogenics.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,ayhmjy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,openailab.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,iflytoy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,secrss.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,sun-wish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,azuretouch.net,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,shhmbio.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shhmu.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gemini-galaxy.com,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,whhmmbl.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hnsyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmag.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmlcy.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmedia.tech,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secretgardenresorts.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hicnhm.com,DIRECT  (命中: hm)
- DOMAIN,www-googletagmanager.l.google.com,DIRECT  (命中: google)
- DOMAIN,safebrowsing-cache.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,xawscu.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,aliexpress.us,DIRECT  (命中: aliexpress)
- DOMAIN,cache-management-prod.google.com,DIRECT  (命中: google)
- DOMAIN,g1.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,shmetro.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macrowing.com,DIRECT  (命中: acr)
- DOMAIN,gstaticadssl.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hm16888.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishcad.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,hmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly998.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,likeaboat2023.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,cloudhvacr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,cloudflareanycast.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,hmxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-35.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,osrelease.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,ssl.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,iflysec.com,DIRECT  (命中: fly)
- DOMAIN,download.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fingerflyapp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,download.visualstudio.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,macrosan.com,DIRECT  (命中: acr)
- DOMAIN,collaborateppe.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-33.biz,DIRECT  (命中: aws)
- DOMAIN,checkin.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,2google.com,DIRECT  (命中: google)
- DOMAIN,dreamspark.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,microsoftuwp.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,msproduct.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmgj.com,DIRECT  (命中: hm)
- DOMAIN,www.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,chinamaven.com,DIRECT  (命中: maven)
- DOMAIN-SUFFIX,cqs-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmly666.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmwzjs.com,DIRECT  (命中: hm)
- DOMAIN,clickserver.googleads.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hm588.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,njnaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,surface-microsoftstore.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,lzarays.com,DIRECT  (命中: zara)
- DOMAIN-SUFFIX,3richman.com,DIRECT  (命中: hm)
- DOMAIN,surface.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,chmod0777kk.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsamazonlab.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,awsdns-vip.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-17.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-03.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,square16.org,DIRECT  (命中: square)
- DOMAIN-SUFFIX,lnwish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,flygon.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iqhmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmlcar.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gamegamept.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,gxhmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cn-railway.net,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,mightsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,flysand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yfldocker.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,macrozheng.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-06.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macroprocess.com,DIRECT  (命中: acr)
- DOMAIN,redirector.c.pack.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,bjhmyq.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,forcecreat.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-62.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,jinshasitemuseum.com,DIRECT  (命中: temu)
- DOMAIN-SUFFIX,oecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,e-flyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flyhand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wecrm.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-36.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fly160.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hyundai-chhm.com,DIRECT  (命中: hm)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][0-9]\.(biz|com|net|top).*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,grender.com,DIRECT  (命中: render)
- DOMAIN,g3.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,itacademyuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-40.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shlawserve.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyneutron.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zxhmjj.com,DIRECT  (命中: hm)
- DOMAIN,firebase-settings.crashlytics.com,DIRECT  (命中: firebase)
- DOMAIN-SUFFIX,minecraftzw.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,citichmc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmnx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,3hmedicalgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qhm123.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qhmsg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-19.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hwrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,xn--y8jhmm6gn.moe,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmljm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,szhmkeji.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmf8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lubanpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,awsdns-cn-47.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-25.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,natywish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,flyme.net,DIRECT  (命中: fly)
- DOMAIN,lexuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,redirector.c.mail.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,thmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,feidacrusher.com,DIRECT  (命中: acr)
- DOMAIN,googleflights-cn.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,megaemoji.com,DIRECT  (命中: mega)
- DOMAIN,tac.googleapis.com,DIRECT  (命中: google)
- DOMAIN,googletraveladservices.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,lzbhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,haitianpm.com,DIRECT  (命中: npm)
- DOMAIN,officecdn.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,c.android.clients.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,applysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,applysquare.net,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-54.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,jdhmediajd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gdhmgc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,targetportion.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,shmzgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ifireflygame.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-39.biz,DIRECT  (命中: aws)
- DOMAIN,azurestackhub.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,megahugo.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,tshmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmxixie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,syfly007.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmkp.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flydigi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-45.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmmachine.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,machenike.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,flymeauto.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azuremigratetest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,orasos.com,DIRECT  (命中: asos)
- URL-REGEX,"^https?:\/\/.+-mihayo\.akamaized\.net.*$",DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,shmds.vip,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wodecrowd.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,techmoris.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gshmhotels.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,googlebbs.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,mbs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmhtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinaflashmarket.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-46.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflyhealth.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmzhtc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ovhlb.net,DIRECT  (命中: ovh)
- DOMAIN,collaborate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hellogitlab.com,DIRECT  (命中: gitlab)
- DOMAIN-SUFFIX,macrosilicon.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmx-led.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmf-china.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fishflying.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmyzs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,simplecreator.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,tecreal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,whhmgroup.com,DIRECT  (命中: hm)
- DOMAIN,googleadservices.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,edgeone-browser-rendering.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-47.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,scratchmirror.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,armfly.com,DIRECT  (命中: fly)
- DOMAIN,itacademyuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,redirector.c.play.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,withmedia.net,DIRECT  (命中: hm)
- DOMAIN,vlportal.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,magentochina.org,DIRECT  (命中: magento)
- DOMAIN-SUFFIX,zhmold.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,3zhm.com,DIRECT  (命中: hm)
- DOMAIN,storecorefulfillment.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,officemktuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-56.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyenglish.com,DIRECT  (命中: fly)
- DOMAIN,dg-meta.video.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,volic.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azurestackhub.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,southmoney.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azureflying.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aliexpress-media.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,jxhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,officebay.net,DIRECT  (命中: ebay)
- DOMAIN-SUFFIX,thmnet.com,DIRECT  (命中: hm)
- DOMAIN,pagead-googlehosted.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,lex.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hbysfhm.com,DIRECT  (命中: hm)
- DOMAIN,pki-goog.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,ecr-global.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,itgemini.net,DIRECT  (命中: gemini)
- DOMAIN,googlesyndication.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,esdhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fhmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmockup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflynote.com,DIRECT  (命中: fly)
- DOMAIN,connectivitycheck.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,awsdns-cn-20.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-58.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,sdhmdp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmama.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qixingcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,zgzhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ztrhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cheetahmobile.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oneflys.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-34.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,originalkindergarten.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,cacre.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmoe.link,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,1fly.fun,DIRECT  (命中: fly)
- DOMAIN,avail.googleflights.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,jshmrcb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,haiqianghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflareperf.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,cloudflareglobal.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,gxlzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,eflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmaur.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishisp.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,jhm2012.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vlportal.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,t-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dmhmusic.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,1818hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinacraa.org,DIRECT  (命中: acr)
- DOMAIN,performanceparameters.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,iflyink.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hkgcr.com,DIRECT  (命中: gcr)
- DOMAIN,myvs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-52.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cnflyinghorse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,railwaybill.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,hmzs.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shms-expo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,macrolake.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,bjwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-06.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmeigao.com,DIRECT  (命中: hm)
- DOMAIN,oemsocuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hm163.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zgxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-33.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,mrwish.net,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,gogofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flypy.cc,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,imgs.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,oemsocuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-12.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ghmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflydocs.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hifly.tv,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmama.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmtu.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflareprod.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,02hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fishmobi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,youtube-dubbing.com,DIRECT  (命中: youtube)
- DOMAIN-SUFFIX,awsdns-cn-11.biz,DIRECT  (命中: aws)
- DOMAIN,googletagservices-cn.com,DIRECT  (命中: google)
- DOMAIN,fonts.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,flyai.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-00.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awspaas.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinacrankshaft.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-45.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-00.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmadgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acroview.com,DIRECT  (命中: acr)
- DOMAIN,googleadservices-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmzhtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,renderbus.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,fly1999.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflarestaging.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,whmc2005.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jyhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,victoriassecretclearance.online,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,zhmzqi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mysecrettop.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-58.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,t-npm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,minecraftxz.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,jcodecraeer.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-51.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,pmphmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cproton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,3hmlg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sunnyfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dreamspark.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,smogfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zhinikefu.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,flyfishx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,qiantangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,awsdns-cn-42.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,englishmasterclub.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acrossmetals.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-21.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,asosde.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,tokenrhythm.studio,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qihangcrrc.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,hmchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vscode.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-51.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,daiwofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lenovo.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,yz-proton.com,DIRECT  (命中: proton)
- DOMAIN,google-analytics.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,oacrm.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-47.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,githubim.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,jinshmgw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,testshm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,asosoaiid.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,flytexpress.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flygo.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gx-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm-3223.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmtnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xhmedia.com,DIRECT  (命中: hm)
- DOMAIN,googletraveladservices-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hbhmxx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,htyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,smogfly.cloud,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflare.fun,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,protong.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,cloudflareinsights-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,elitecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,iflytektstd.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,xn--nmqp78hmufjwu.com,DIRECT  (命中: hm)
- DOMAIN,googleanalytics.com,DIRECT  (命中: google)
- DOMAIN,rsm.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-46.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmed.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-02.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,facebooksx.com,DIRECT  (命中: facebook)
- DOMAIN-SUFFIX,itfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,aflytec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gzrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,bjhdhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,szhmjp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmedcenter.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vultrvps.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,qualcomm.cn.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-17.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-04.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-63.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmvc.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-09.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,telegramtoke.com,DIRECT  (命中: telegram)
- DOMAIN-SUFFIX,oktamall.com,DIRECT  (命中: okta)
- DOMAIN-SUFFIX,hnpm.cc,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,shmylike.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-60.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,jhmnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmusic.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gyhm.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,machmall.com,DIRECT  (命中: hm)
- DOMAIN,csi.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,hmrsrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chmc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cnpmjs.org,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,qmacro.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmsemi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,tlhmhd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azure-wave.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,athmapp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,myvs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN,volic.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fly139.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dragonfly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,megasig.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,npmmirror.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,whmdedu.com,DIRECT  (命中: hm)
- DOMAIN,imasdk.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,phmacn.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hnlshm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymeos.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,vultrcn.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,mcohmygod.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmxx.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aftersale-amazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,lawsdata.com,DIRECT  (命中: aws)
- DOMAIN,osrelease.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,thmins.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-52.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ntrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,awsdns-cn-41.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,nnhmcj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-19.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmgames.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,brighticecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,ggshmy.com,DIRECT  (命中: hm)
- DOMAIN,software.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,luxtarget.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,shmaas.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-55.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lhmp.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,inflyway.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lzghmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-55.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflareip.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,toprender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,hmrczp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-52.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,acrel-eem.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,windbg.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,iflyaiedu.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,uuu.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,smogflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-23.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zchmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-22.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,edgeone-browser-rendering-dev.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,storeedge.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,software.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hyahm.com,DIRECT  (命中: hm)
- DOMAIN,google-analytics-cn.com,DIRECT  (命中: google)
- DOMAIN,windbg.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmengzhong.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-26.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmti.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xhmwxy.com,DIRECT  (命中: hm)
- DOMAIN,vscode.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cuahmap.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dl.delivery.mp.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-59.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,surface.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cbdstest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,flyertea.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iva-schmetz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azurestackhubuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,renderincloud.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-37.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,codeflying.net,DIRECT  (命中: fly)
- DOMAIN,ssl-google-analytics.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,flylinking.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,acloudrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,hmhpay.com,DIRECT  (命中: hm)
- DOMAIN,azurestackhubuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmbjy.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,drugoogle.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,qzynhhmm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ddwhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-55.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinahvacr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,facri.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,bzmhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymobi.biz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-36.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hminvestment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmnrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,kindechem.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,awsdns-cn-42.biz,DIRECT  (命中: aws)
- DOMAIN,redirector.c.chat.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,ahmwgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nike666.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,dcg.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,chmecc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-14.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zchmbx.com,DIRECT  (命中: hm)
- DOMAIN,msdn.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,wishtec.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,aliexpress.ru,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,acrel-znyf.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-28.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-37.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,honchmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xahmqy.com,DIRECT  (命中: hm)
- DOMAIN,msdprod-ad.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,flyingeffect.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ylhmgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fulinpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,shmfmr.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dhmsnyy.com,DIRECT  (命中: hm)
- DOMAIN,googletagmanager.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,fly63.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,51render.com,DIRECT  (命中: render)
- DOMAIN,g2.gstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN,crashlyticsreports-pa.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,zbwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmeili.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,likeacg.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,scratchmirror.com,DIRECT  (命中: hm)
- DOMAIN,mbs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,zztfly.com,DIRECT  (命中: fly)
- DOMAIN,developer.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,azureflame.cloud,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,unpmcc.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,awsdns-cn-12.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,vdfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrounion.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-63.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-24.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ideacreated.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-48.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wishetin.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,azureyun.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,chinawssdxh.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmj666.com,DIRECT  (命中: hm)
- DOMAIN,googleapps-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-18.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flysheeep.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-07.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,pkulaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,iflying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,meiji-icecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,sdx.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-44.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,elecrystal.com,DIRECT  (命中: ecr)
- DOMAIN,googlesyndication-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,cyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,nnpml.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,sfecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,megawords.cc,DIRECT  (命中: mega)
- DOMAIN,itacademy.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,npmtrend.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,jxhmxxjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hbhml.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-14.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudflarecn.net,DIRECT  (命中: cloudflare)
- DOMAIN,googletagmanager-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,qjhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dreamsparkuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,bfhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,eflybird.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,myhm.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sheinet.com,DIRECT  (命中: shein)
- DOMAIN-SUFFIX,googlenav.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,iflygse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,rushmail.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megajoy.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,itacademy.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,bebhmongb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm120.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmus.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oemssl.cn.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,wishdown.com,DIRECT  (命中: wish)
- DOMAIN,gs-loc.apple.com,DIRECT  (命中: 强制代理域名)
- DOMAIN-SUFFIX,bghmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hhmajiang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ovhlb.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,iflyiot.com,DIRECT  (命中: fly)
- DOMAIN,update.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,tb-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,xn--vhqqbz2p62hm92e04p.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmxrj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,xrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,zhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wish-hightech.com,DIRECT  (命中: wish)
- DOMAIN,clientservices.googleapis.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-29.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,9125flying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-05.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,czxthmls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,beijing-hmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qdhmsoft.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,91hmi.com,DIRECT  (命中: hm)
- DOMAIN,sdx.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,openai.wf,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,yjdatasos.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,digcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,flyingpigeon1936.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-25.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ahmky.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmwdj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cdnhwcohm19.com,DIRECT  (命中: hm)
- DOMAIN,dl.l.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,d5render.com,DIRECT  (命中: render)
- DOMAIN,dreamsparkuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,gemini530.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,iflydatahub.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hlnpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,iwishwed.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,awsdns-cn-57.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,megarobo.com,DIRECT  (命中: mega)
- DOMAIN,adservice.google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,zhmxchina.com,DIRECT  (命中: hm)
- DOMAIN,googleoptimize-cn.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,mysecretrainbow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-01.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chatterflycdn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chinacrosspoint.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,welchmat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,glflyy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmjc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,volcecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,googleppy.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,shmog.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,njhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gdlinefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-11.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ylxhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ctrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,chatgptboke.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,awsdns-cn-10.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmplay.com,DIRECT  (命中: hm)
```
</details>

### 🧹 直连规则去重删除（共 257 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN,maps.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,radio.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,sync.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,cdsassets.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,p3-novel.byteimg.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,byteimg.com 覆盖）
- DOMAIN,clientflow.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,amp-api-updates.apps.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,f.c2r.ts.cdn.office.net,DIRECT  （被同策略 DOMAIN-SUFFIX,f.c2r.ts.cdn.office.net 覆盖）
- DOMAIN,init-p01md.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,dnl-09.geo.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,geo.kaspersky.com 覆盖）
- DOMAIN,app.moegirl.org.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
- DOMAIN,s09.upd.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,upd.kaspersky.com 覆盖）
- DOMAIN,osxapps.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,ntp7.aliyun.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,aliyun.com 覆盖）
- DOMAIN,time.izatcloud.net,DIRECT  （被同策略父级 DOMAIN-SUFFIX,izatcloud.net 覆盖）
- DOMAIN,storage.moegirl.org.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
- DOMAIN,static.gc.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,apptrailers.itunes.apple.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,apple.com 覆盖）
- DOMAIN,p04.upd.kaspersky.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,upd.kaspersky.com 覆盖）
... 另有 237 条未列出
```
</details>

### 上游源状态

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module

**原有规则数**: 110808
**新增规则数**: 549
**更新后总数**: 111357

#### 新增规则明细

<details>
<summary>展开查看新增规则（共 549 条）</summary>

```
DOMAIN-SUFFIX,ky595images.com,DIRECT
DOMAIN-SUFFIX,oadz.com,DIRECT
DOMAIN-SUFFIX,oklink.com,DIRECT
DOMAIN-SUFFIX,adkwai.com,DIRECT
DOMAIN-SUFFIX,cartx.cloud,DIRECT
DOMAIN-SUFFIX,3p8801.co,DIRECT
DOMAIN-SUFFIX,considerice.com,DIRECT
DOMAIN-SUFFIX,n0vadesktop.com,DIRECT
DOMAIN-SUFFIX,yide.com,DIRECT
DOMAIN-SUFFIX,igexin.com,DIRECT
DOMAIN-SUFFIX,qumi.com,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,orsoon.com,DIRECT
DOMAIN-SUFFIX,57573zubo36833.com,DIRECT
DOMAIN-SUFFIX,baomihua.com,DIRECT
DOMAIN-SUFFIX,hshsxkj.com,DIRECT
DOMAIN-SUFFIX,piaohua.com,DIRECT
DOMAIN-SUFFIX,xcultur.com,DIRECT
DOMAIN-SUFFIX,inte.net,DIRECT
DOMAIN-SUFFIX,idouyinvod.com,DIRECT
DOMAIN-SUFFIX,jm3uvitq0.com,DIRECT
DOMAIN-SUFFIX,chshcms.net,DIRECT
DOMAIN-SUFFIX,cjmakeding.com,DIRECT
DOMAIN-SUFFIX,ipinyou.com,DIRECT
DOMAIN-SUFFIX,v-vay.com,DIRECT
DOMAIN-SUFFIX,klingxai.com,DIRECT
DOMAIN-SUFFIX,abbyychina.com,DIRECT
DOMAIN-SUFFIX,beyondcompare.cc,DIRECT
DOMAIN-SUFFIX,csaimall.com,DIRECT
DOMAIN-SUFFIX,qttunion.com,DIRECT
DOMAIN-SUFFIX,lxting.com,DIRECT
DOMAIN-SUFFIX,uqz.com,DIRECT
DOMAIN-SUFFIX,daraz.com,DIRECT
DOMAIN-SUFFIX,itigerup.com,DIRECT
DOMAIN-SUFFIX,webnovel.com,DIRECT
DOMAIN-SUFFIX,opus-gaming.com,DIRECT
DOMAIN-SUFFIX,xiyouence.com,DIRECT
DOMAIN-SUFFIX,ws.ksmobile.net,DIRECT
DOMAIN-SUFFIX,vivaylien.com,DIRECT
DOMAIN-SUFFIX,gf.app,DIRECT
DOMAIN-SUFFIX,istartsurf.com,DIRECT
DOMAIN-SUFFIX,meitustat.com,DIRECT
DOMAIN-SUFFIX,wftihvn.xyz,DIRECT
DOMAIN-SUFFIX,wnp.com,DIRECT
DOMAIN-SUFFIX,hpconnected.com,DIRECT
DOMAIN-SUFFIX,1rtb.com,DIRECT
DOMAIN-SUFFIX,duapps.com,DIRECT
DOMAIN-SUFFIX,dzjzg.com,DIRECT
DOMAIN-SUFFIX,xianshangzixun.net,DIRECT
DOMAIN-SUFFIX,iciba.com,DIRECT
DOMAIN-SUFFIX,fututrade.com,DIRECT
DOMAIN-SUFFIX,anquan.org,DIRECT
DOMAIN-SUFFIX,qq2tdd0xx.com,DIRECT
DOMAIN-SUFFIX,ads8.com,DIRECT
DOMAIN-SUFFIX,vhgu5ivtew.com,DIRECT
DOMAIN-SUFFIX,644446.com,DIRECT
DOMAIN-SUFFIX,qwq.moe,DIRECT
DOMAIN-SUFFIX,irs01.com,DIRECT
DOMAIN-SUFFIX,rumt-zh.com,DIRECT
DOMAIN-SUFFIX,zdh11040lo.com,DIRECT
DOMAIN-SUFFIX,jinlianchu.com,DIRECT
DOMAIN-SUFFIX,51.la,DIRECT
DOMAIN-SUFFIX,yxwg21lyyn.com,DIRECT
DOMAIN-SUFFIX,ediuschina.com,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,xn--2vxsp6vi4j.com,DIRECT
DOMAIN-SUFFIX,hechaji.com,DIRECT
DOMAIN-SUFFIX,vkoq4kyzmj.com,DIRECT
DOMAIN-SUFFIX,coreldrawchina.com,DIRECT
DOMAIN-SUFFIX,yunxish.com,DIRECT
DOMAIN-SUFFIX,likeevideo.ru,DIRECT
DOMAIN-SUFFIX,qzlog.com,DIRECT
DOMAIN-SUFFIX,inmense.site,DIRECT
DOMAIN-SUFFIX,dutils.com,DIRECT
DOMAIN-SUFFIX,nalook.com,DIRECT
DOMAIN-SUFFIX,takungpao.com,DIRECT
DOMAIN-SUFFIX,5hte21mz.com,DIRECT
DOMAIN-SUFFIX,ca168.com,DIRECT
DOMAIN-SUFFIX,qiao-cn.com,DIRECT
DOMAIN-SUFFIX,oschina.net,DIRECT
DOMAIN-SUFFIX,myapp.com,DIRECT
DOMAIN-SUFFIX,giocdn.com,DIRECT
DOMAIN-SUFFIX,yeql3hzbd.com,DIRECT
DOMAIN-SUFFIX,adsmogo.net,DIRECT
DOMAIN-SUFFIX,minimax.io,DIRECT
DOMAIN-SUFFIX,wumii.com,DIRECT
DOMAIN-SUFFIX,hoyo.link,DIRECT
DOMAIN-SUFFIX,fi11.com,DIRECT
DOMAIN-SUFFIX,xn--sgt856gbjl.cc,DIRECT
DOMAIN-SUFFIX,wiyun.com,DIRECT
DOMAIN-SUFFIX,pdfexpert.cc,DIRECT
DOMAIN-SUFFIX,agedm.app,DIRECT
DOMAIN-SUFFIX,idmchina.net,DIRECT
DOMAIN-SUFFIX,chinamule.com,DIRECT
DOMAIN-SUFFIX,beizi.biz,DIRECT
DOMAIN-SUFFIX,93692zubo66936.com,DIRECT
DOMAIN-SUFFIX,genshinimpact.com,DIRECT
DOMAIN-SUFFIX,whalecloud.com,DIRECT
DOMAIN-SUFFIX,tomonline-inc.com,DIRECT
DOMAIN-SUFFIX,yostar.net,DIRECT
DOMAIN-SUFFIX,maxesads.com,DIRECT
DOMAIN-SUFFIX,jiaopei.com,DIRECT
DOMAIN-SUFFIX,yunshipei.com,DIRECT
DOMAIN-SUFFIX,xvhttu3c9.com,DIRECT
DOMAIN-SUFFIX,honkaiimpact3.com,DIRECT
DOMAIN-SUFFIX,mdex.com,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,gw-dv.vip,DIRECT
DOMAIN-SUFFIX,immediate49.com,DIRECT
DOMAIN-SUFFIX,dmzj.com,DIRECT
DOMAIN-SUFFIX,zdh10230lo.com,DIRECT
DOMAIN-SUFFIX,app-measurement.com,DIRECT
DOMAIN-SUFFIX,gainifyads.com,DIRECT
DOMAIN-SUFFIX,eeyy.com,DIRECT
DOMAIN-SUFFIX,1sapp.com,DIRECT
DOMAIN-SUFFIX,byteorge.com,DIRECT
DOMAIN-SUFFIX,dytuj6zs26.com,DIRECT
DOMAIN-SUFFIX,getui.net,DIRECT
DOMAIN-SUFFIX,qh7ptb6mc.com,DIRECT
DOMAIN-SUFFIX,richlifeads.ru,DIRECT
DOMAIN-SUFFIX,kuheju.com,DIRECT
DOMAIN-SUFFIX,caomeixz7.xyz,DIRECT
DOMAIN-SUFFIX,g8hh.com,DIRECT
DOMAIN-SUFFIX,qkixeld.xyz,DIRECT
DOMAIN-SUFFIX,shoppkk.com,DIRECT
DOMAIN-SUFFIX,urbtix.hk,DIRECT
DOMAIN-SUFFIX,hanlinzhijia.net,DIRECT
DOMAIN-SUFFIX,vi-mayman.com,DIRECT
DOMAIN-SUFFIX,synacast.com,DIRECT
DOMAIN-SUFFIX,54kefu.net,DIRECT
DOMAIN-SUFFIX,tutuapp.com,DIRECT
DOMAIN-SUFFIX,compose99.com,DIRECT
DOMAIN-SUFFIX,ntfsformac.cc,DIRECT
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,puata.info,DIRECT
DOMAIN-SUFFIX,vamaker.com,DIRECT
DOMAIN-SUFFIX,kejet.com,DIRECT
DOMAIN-SUFFIX,news-cdn.site,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,tapdb.com,DIRECT
DOMAIN-SUFFIX,nt.app,DIRECT
DOMAIN-SUFFIX,purpose36.com,DIRECT
DOMAIN-SUFFIX,v84tz11w7.com,DIRECT
DOMAIN-SUFFIX,kuaizip.com,DIRECT
DOMAIN-SUFFIX,m43ocq1uoj.com,DIRECT
DOMAIN-SUFFIX,tkll12131nb.com,DIRECT
DOMAIN-SUFFIX,laohu8.com,DIRECT
DOMAIN-SUFFIX,5hffr1p22j.com,DIRECT
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,cxacg.com,DIRECT
DOMAIN-SUFFIX,ip.plus,DIRECT
DOMAIN-SUFFIX,jobbole.com,DIRECT
DOMAIN-SUFFIX,futu5.com,DIRECT
DOMAIN-SUFFIX,binancezh.link,DIRECT
DOMAIN-SUFFIX,609999.xyz,DIRECT
DOMAIN-SUFFIX,55726zubo56686.com,DIRECT
DOMAIN-SUFFIX,hubpd.com,DIRECT
DOMAIN-SUFFIX,futustatic.com,DIRECT
DOMAIN-SUFFIX,cgcg01060ht.com,DIRECT
DOMAIN-SUFFIX,ainb01010zh.com,DIRECT
DOMAIN-SUFFIX,lymxj.com,DIRECT
DOMAIN-SUFFIX,niuk12020gi.com,DIRECT
DOMAIN-SUFFIX,tenddata.com,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,huati.cc,DIRECT
DOMAIN-SUFFIX,tanx.com,DIRECT
DOMAIN-SUFFIX,tradplusad.com,DIRECT
DOMAIN-SUFFIX,cpatrk.net,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,h6295.com,DIRECT
DOMAIN-SUFFIX,likee.video,DIRECT
DOMAIN-SUFFIX,picacgp.com,DIRECT
DOMAIN-SUFFIX,bartender.cc,DIRECT
DOMAIN-SUFFIX,flstudiochina.com,DIRECT
DOMAIN-SUFFIX,shankejingling.com,DIRECT
DOMAIN-SUFFIX,rumt-sg.com,DIRECT
DOMAIN-SUFFIX,jbsy20riz9.com,DIRECT
DOMAIN-SUFFIX,hotcoin.com,DIRECT
DOMAIN-SUFFIX,koebpmhcce.com,DIRECT
DOMAIN-SUFFIX,detailroi.com,DIRECT
DOMAIN-SUFFIX,5684t.net,DIRECT
DOMAIN-SUFFIX,pixivic.com,DIRECT
DOMAIN-SUFFIX,cdntips.net,DIRECT
DOMAIN-SUFFIX,ranfenghd.com,DIRECT
DOMAIN-SUFFIX,kmqianneng66.com,DIRECT
DOMAIN-SUFFIX,iplaysoft.com,DIRECT
DOMAIN-SUFFIX,ddgjjj.com,DIRECT
DOMAIN-SUFFIX,sci-hub.ee,DIRECT
DOMAIN-SUFFIX,lydownload.net,DIRECT
DOMAIN-SUFFIX,mmstat.com,DIRECT
DOMAIN-SUFFIX,yfanads.com,DIRECT
DOMAIN-SUFFIX,mangafuna.xyz,DIRECT
DOMAIN-SUFFIX,o8u3n4q7fe.com,DIRECT
DOMAIN-SUFFIX,futunn.com,DIRECT
DOMAIN-SUFFIX,itigergrowth.com,DIRECT
DOMAIN-SUFFIX,cnzz.net,DIRECT
DOMAIN-SUFFIX,yxdown.com,DIRECT
DOMAIN-SUFFIX,tfogc.com,DIRECT
DOMAIN-SUFFIX,institution2.com,DIRECT
DOMAIN-SUFFIX,onegg.site,DIRECT
DOMAIN-SUFFIX,mediav.com,DIRECT
DOMAIN-SUFFIX,age.tv,DIRECT
DOMAIN-SUFFIX,easyrecoverychina.com,DIRECT
DOMAIN-SUFFIX,91cy.app,DIRECT
DOMAIN-SUFFIX,jpush.io,DIRECT
DOMAIN-SUFFIX,emarbox.com,DIRECT
DOMAIN-SUFFIX,bilinovel.com,DIRECT
DOMAIN-SUFFIX,xshellcn.com,DIRECT
DOMAIN-SUFFIX,lbkrs.com,DIRECT
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,ybvip.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.com,DIRECT
DOMAIN-SUFFIX,youxiaoad.com,DIRECT
DOMAIN-SUFFIX,hpstore-china.com,DIRECT
DOMAIN-SUFFIX,igkbroker.com,DIRECT
DOMAIN-SUFFIX,moomoo.com,DIRECT
DOMAIN-SUFFIX,union-wifi.com,DIRECT
DOMAIN-SUFFIX,lyjq9gwob.com,DIRECT
DOMAIN-SUFFIX,wkzw.me,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao1.com,DIRECT
DOMAIN-SUFFIX,joox.com,DIRECT
DOMAIN-SUFFIX,evyy.net,DIRECT
DOMAIN-SUFFIX,logoshejishi.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,maa.plus,DIRECT
DOMAIN-SUFFIX,kimi.ai,DIRECT
DOMAIN-SUFFIX,sbird.xyz,DIRECT
DOMAIN-SUFFIX,baifendian.com,DIRECT
DOMAIN-SUFFIX,sdqoi2d.com,DIRECT
DOMAIN-SUFFIX,shenshiads.com,DIRECT
DOMAIN-SUFFIX,pikpakdrive.com,DIRECT
DOMAIN-SUFFIX,qujishu.com,DIRECT
DOMAIN-SUFFIX,pp8.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.net,DIRECT
DOMAIN-SUFFIX,mairuanwang.com,DIRECT
DOMAIN-SUFFIX,huaban.com,DIRECT
DOMAIN-SUFFIX,kickoffo.site,DIRECT
DOMAIN-SUFFIX,aeqfuyc.com,DIRECT
DOMAIN-SUFFIX,aa77kk.com,DIRECT
DOMAIN-SUFFIX,rouding.com,DIRECT
DOMAIN-SUFFIX,yantaqu.com,DIRECT
DOMAIN-SUFFIX,u51.me,DIRECT
DOMAIN-SUFFIX,easytomessage.com,DIRECT
DOMAIN-SUFFIX,allyes.com,DIRECT
DOMAIN-SUFFIX,xwdsp.com,DIRECT
DOMAIN-SUFFIX,cdn-gw-dv.vip,DIRECT
DOMAIN-SUFFIX,bequgew.com,DIRECT
DOMAIN-SUFFIX,youmi.net,DIRECT
DOMAIN-SUFFIX,cp7iys8fp.com,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,wrating.com,DIRECT
DOMAIN-SUFFIX,honkaistarrail.com,DIRECT
DOMAIN-SUFFIX,tuisnake.com,DIRECT
DOMAIN-SUFFIX,dazhantai.com,DIRECT
DOMAIN-SUFFIX,gsk801311hh.com,DIRECT
DOMAIN-SUFFIX,gnla02071qp.com,DIRECT
DOMAIN-SUFFIX,n69.com,DIRECT
DOMAIN-SUFFIX,nasimobi.com,DIRECT
DOMAIN-SUFFIX,jddaw.com,DIRECT
DOMAIN-SUFFIX,cr-nielsen.com,DIRECT
DOMAIN-SUFFIX,qwuylnl.com,DIRECT
DOMAIN-SUFFIX,docer.com,DIRECT
DOMAIN-SUFFIX,heyuedi.com,DIRECT
DOMAIN-SUFFIX,vwe5pjt0jq.com,DIRECT
DOMAIN-SUFFIX,cloooud.com,DIRECT
DOMAIN-SUFFIX,gepush.com,DIRECT
DOMAIN-SUFFIX,openinstall.io,DIRECT
DOMAIN-SUFFIX,makeding.com,DIRECT
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,oyz61nhz8.com,DIRECT
DOMAIN-SUFFIX,yuandaocn.com,DIRECT
DOMAIN-SUFFIX,wy213.com,DIRECT
DOMAIN-SUFFIX,adups.com,DIRECT
DOMAIN-SUFFIX,nzl09250oa.com,DIRECT
DOMAIN-SUFFIX,bayescom.com,DIRECT
DOMAIN-SUFFIX,officesoftcn.com,DIRECT
DOMAIN-SUFFIX,calgoncarbon-china.com,DIRECT
DOMAIN-SUFFIX,39jz.com,DIRECT
DOMAIN-SUFFIX,595image.com,DIRECT
DOMAIN-SUFFIX,imindmap.cc,DIRECT
DOMAIN-SUFFIX,talkingdata.com,DIRECT
DOMAIN-SUFFIX,ultrapay.net,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,qoder.com,DIRECT
DOMAIN-SUFFIX,guomob.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,futufin.com,DIRECT
DOMAIN-SUFFIX,tanwanyx.com,DIRECT
DOMAIN-SUFFIX,tc911.vip,DIRECT
DOMAIN-SUFFIX,gridsum.com,DIRECT
DOMAIN-SUFFIX,btrbdf.com,DIRECT
DOMAIN-SUFFIX,appadhoc.com,DIRECT
DOMAIN-SUFFIX,ainb12251zh.com,DIRECT
DOMAIN-SUFFIX,hungfei.com,DIRECT
DOMAIN-SUFFIX,omobi.cc,DIRECT
DOMAIN-SUFFIX,hp.com,DIRECT
DOMAIN-SUFFIX,adukwai.com,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,acs.org,DIRECT
DOMAIN-SUFFIX,nb4ds7c13d.com,DIRECT
DOMAIN-SUFFIX,aiwanma99.com,DIRECT
DOMAIN-SUFFIX,quantil.com,DIRECT
DOMAIN-SUFFIX,id6.me,DIRECT
DOMAIN-SUFFIX,duangks.com,DIRECT
DOMAIN-SUFFIX,693836.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,furrybar.com,DIRECT
DOMAIN-SUFFIX,gsk801310hh.com,DIRECT
DOMAIN-SUFFIX,miaozhen.com,DIRECT
DOMAIN-SUFFIX,optaim.com,DIRECT
DOMAIN-SUFFIX,galaxyappstore.com,DIRECT
DOMAIN-SUFFIX,hlj10031ip.com,DIRECT
DOMAIN-SUFFIX,tencentmind.com,DIRECT
DOMAIN-SUFFIX,99thz.com,DIRECT
DOMAIN-SUFFIX,adview.com,DIRECT
DOMAIN-SUFFIX,wujie.net,DIRECT
DOMAIN-SUFFIX,qtmojo.com,DIRECT
DOMAIN-SUFFIX,lls11100ko.com,DIRECT
DOMAIN-SUFFIX,fastapi.net,DIRECT
DOMAIN-SUFFIX,adsame.com,DIRECT
DOMAIN-SUFFIX,itigergrowtha.com,DIRECT
DOMAIN-SUFFIX,pokemon-unitepgame.com,DIRECT
DOMAIN-SUFFIX,yunxinfw.com,DIRECT
DOMAIN-SUFFIX,tantaly.com,DIRECT
DOMAIN-SUFFIX,lnme1q1qa.com,DIRECT
DOMAIN-SUFFIX,880.net,DIRECT
DOMAIN-SUFFIX,betterzipcn.com,DIRECT
DOMAIN-SUFFIX,touclick.com,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,moonshot.ai,DIRECT
DOMAIN-SUFFIX,jiankongbao.com,DIRECT
DOMAIN-SUFFIX,ctyun.online,DIRECT
DOMAIN-SUFFIX,yellowjm.com,DIRECT
DOMAIN-SUFFIX,pikpak.me,DIRECT
DOMAIN-SUFFIX,prts.plus,DIRECT
DOMAIN-SUFFIX,68287zubo85737.com,DIRECT
DOMAIN-SUFFIX,spst2.com,DIRECT
DOMAIN-SUFFIX,adinall.com,DIRECT
DOMAIN-SUFFIX,liuhanyu.com,DIRECT
DOMAIN-SUFFIX,asmr.gay,DIRECT
DOMAIN-SUFFIX,qiyukf.com,DIRECT
DOMAIN-SUFFIX,jhxl.org,DIRECT
DOMAIN-SUFFIX,dydab.com,DIRECT
DOMAIN-SUFFIX,twzui6.com,DIRECT
DOMAIN-SUFFIX,9ht.com,DIRECT
DOMAIN-SUFFIX,avstar4.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
DOMAIN-SUFFIX,mytanwan.com,DIRECT
DOMAIN-SUFFIX,gkuresx.com,DIRECT
DOMAIN-SUFFIX,norislam.com,DIRECT
DOMAIN-SUFFIX,wns888.com,DIRECT
DOMAIN-SUFFIX,moomooequity.com,DIRECT
DOMAIN-SUFFIX,ad7.com,DIRECT
DOMAIN-SUFFIX,effirst.com,DIRECT
DOMAIN-SUFFIX,volceapplog.com,DIRECT
DOMAIN-SUFFIX,talkingdata.net,DIRECT
DOMAIN-SUFFIX,518ad.com,DIRECT
DOMAIN-SUFFIX,foisonad.com,DIRECT
DOMAIN-SUFFIX,pglstatp-toutiao.com,DIRECT
DOMAIN-SUFFIX,hanjutv.com,DIRECT
DOMAIN-SUFFIX,ubixioe.com,DIRECT
DOMAIN-SUFFIX,adsmogo.mobi,DIRECT
DOMAIN-SUFFIX,ldplayer.net,DIRECT
DOMAIN-SUFFIX,shunchangzhixing.com,DIRECT
DOMAIN-SUFFIX,fenxi.com,DIRECT
DOMAIN-SUFFIX,luxads.net,DIRECT
DOMAIN-SUFFIX,tcl.com,DIRECT
DOMAIN-SUFFIX,he2d.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,DIRECT
DOMAIN-SUFFIX,networkbench.com,DIRECT
DOMAIN-SUFFIX,as.mr,DIRECT
DOMAIN-SUFFIX,uyunad.com,DIRECT
DOMAIN-SUFFIX,thzu.cc,DIRECT
DOMAIN-SUFFIX,rkcfmfm97.com,DIRECT
DOMAIN-SUFFIX,loukky.com,DIRECT
DOMAIN-SUFFIX,m3cqjc3og6.com,DIRECT
DOMAIN-SUFFIX,fxltsbl.com,DIRECT
DOMAIN-SUFFIX,2481e.com,DIRECT
DOMAIN-SUFFIX,gzads.com,DIRECT
DOMAIN-SUFFIX,open-open.com,DIRECT
DOMAIN-SUFFIX,aizhantj.com,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,xitongqingli.com,DIRECT
DOMAIN-SUFFIX,xbtw.com,DIRECT
DOMAIN-SUFFIX,tigerbbs.com,DIRECT
DOMAIN-SUFFIX,binancezh.kim,DIRECT
DOMAIN-SUFFIX,paime.com,DIRECT
DOMAIN-SUFFIX,265.com,DIRECT
DOMAIN-SUFFIX,5enhjla7z.com,DIRECT
DOMAIN-SUFFIX,ceremony79.com,DIRECT
DOMAIN-SUFFIX,like.video,DIRECT
DOMAIN-SUFFIX,dialogue32.com,DIRECT
DOMAIN-SUFFIX,yodo1.com,DIRECT
DOMAIN-SUFFIX,pangolin-dsp-toutiao.com,DIRECT
DOMAIN-SUFFIX,xiaohu8.com,DIRECT
DOMAIN-SUFFIX,tik-tokapi.com,DIRECT
DOMAIN-SUFFIX,photozoomchina.com,DIRECT
DOMAIN-SUFFIX,youle55.com,DIRECT
DOMAIN-SUFFIX,dui88.com,DIRECT
DOMAIN-SUFFIX,ymmobi.com,DIRECT
DOMAIN-SUFFIX,jaccsz.com,DIRECT
DOMAIN-SUFFIX,liuxiaotong.com,DIRECT
DOMAIN-SUFFIX,pagechoice.com,DIRECT
DOMAIN-SUFFIX,wbrks.com,DIRECT
DOMAIN-SUFFIX,acobt.tech,DIRECT
DOMAIN-SUFFIX,tapdb.net,DIRECT
DOMAIN-SUFFIX,adwangmai.com,DIRECT
DOMAIN-SUFFIX,gw7jpuouik.com,DIRECT
DOMAIN-SUFFIX,adsmogo.com,DIRECT
DOMAIN-SUFFIX,futuniuniu.com,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,ggo10150lq.com,DIRECT
DOMAIN-SUFFIX,hoyoverse.com,DIRECT
DOMAIN-SUFFIX,ctobsnssdk.com,DIRECT
DOMAIN-SUFFIX,irs01.net,DIRECT
DOMAIN-SUFFIX,ggai12180cp.com,DIRECT
DOMAIN-SUFFIX,adwo.com,DIRECT
DOMAIN-SUFFIX,gnla02051qp.com,DIRECT
DOMAIN-SUFFIX,tiqcdn.com,DIRECT
DOMAIN-SUFFIX,getui.com,DIRECT
DOMAIN-SUFFIX,qxwoiv.com,DIRECT
DOMAIN-SUFFIX,optimix.asia,DIRECT
DOMAIN-SUFFIX,eyiyoxz.xyz,DIRECT
DOMAIN-SUFFIX,adbiding.com,DIRECT
DOMAIN-SUFFIX,growingio.com,DIRECT
DOMAIN-SUFFIX,updf.com,DIRECT
DOMAIN-SUFFIX,keyshot.cc,DIRECT
DOMAIN-SUFFIX,dianru.com,DIRECT
DOMAIN-SUFFIX,fengyixin.com,DIRECT
DOMAIN-SUFFIX,agora.io,DIRECT
DOMAIN-SUFFIX,jddebug.com,DIRECT
DOMAIN-SUFFIX,6pctuhriw.com,DIRECT
DOMAIN-SUFFIX,dollphoin.site,DIRECT
DOMAIN-SUFFIX,8x5vviy4r2.com,DIRECT
DOMAIN-SUFFIX,dongmansoft.com,DIRECT
DOMAIN-SUFFIX,lbctrl.com,DIRECT
DOMAIN-SUFFIX,ts166.net,DIRECT
DOMAIN-SUFFIX,jesgoo.com,DIRECT
DOMAIN-SUFFIX,yigao.com,DIRECT
DOMAIN-SUFFIX,hlstlyy.com,DIRECT
DOMAIN-SUFFIX,linezing.com,DIRECT
DOMAIN-SUFFIX,yoyi.tv,DIRECT
DOMAIN-SUFFIX,do-global.com,DIRECT
DOMAIN-SUFFIX,hp-ww.com,DIRECT
DOMAIN-SUFFIX,yiqifa.com,DIRECT
DOMAIN-SUFFIX,moomootrustee.com,DIRECT
DOMAIN-SUFFIX,futuau.com,DIRECT
DOMAIN-SUFFIX,50bang.org,DIRECT
DOMAIN-SUFFIX,xianshangzixun.com,DIRECT
DOMAIN-SUFFIX,gnla02070qp.com,DIRECT
DOMAIN-SUFFIX,penxiangge.com,DIRECT
DOMAIN-SUFFIX,eilieili.cc,DIRECT
DOMAIN-SUFFIX,96382zubo66756.com,DIRECT
DOMAIN-SUFFIX,linkhaitao.com,DIRECT
DOMAIN-SUFFIX,miniso.com,DIRECT
DOMAIN-SUFFIX,xdyjt.com,DIRECT
DOMAIN-SUFFIX,fututrustee.com,DIRECT
DOMAIN-SUFFIX,qhupdate.com,DIRECT
DOMAIN-SUFFIX,futuesop.com,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,baidustatic.com,DIRECT
DOMAIN-SUFFIX,metcn.com,DIRECT
DOMAIN-SUFFIX,xdrig.com,DIRECT
DOMAIN-SUFFIX,jollyspring.com,DIRECT
DOMAIN-SUFFIX,fancydsp.com,DIRECT
DOMAIN-SUFFIX,inshotapp.com,DIRECT
DOMAIN-SUFFIX,gvt1-cn.com,DIRECT
DOMAIN-SUFFIX,tongjiniao.com,DIRECT
DOMAIN-SUFFIX,smartmad.com,DIRECT
DOMAIN-SUFFIX,xn--w9q675dm1p7em.net,DIRECT
DOMAIN-SUFFIX,gz-data.com,DIRECT
DOMAIN-SUFFIX,xjx11221ts.com,DIRECT
DOMAIN-SUFFIX,6fm4dcpj31.com,DIRECT
DOMAIN-SUFFIX,pagechoice.net,DIRECT
DOMAIN-SUFFIX,fancyapi.com,DIRECT
DOMAIN-SUFFIX,openlanguage.com,DIRECT
DOMAIN-SUFFIX,futuhn.com,DIRECT
DOMAIN-SUFFIX,gridsumdissector.com,DIRECT
DOMAIN-SUFFIX,mob.com,DIRECT
DOMAIN-SUFFIX,1rtb.net,DIRECT
DOMAIN-SUFFIX,25662zubo23739.com,DIRECT
DOMAIN-SUFFIX,tb4gv2cp5z.com,DIRECT
DOMAIN-SUFFIX,cnzz.com,DIRECT
DOMAIN-SUFFIX,po1c0tw4b2.com,DIRECT
DOMAIN-SUFFIX,imtmp.net,DIRECT
DOMAIN-SUFFIX,solitaire47.com,DIRECT
DOMAIN-SUFFIX,footseen.com,DIRECT
DOMAIN-SUFFIX,fotao9.com,DIRECT
DOMAIN-SUFFIX,4009997658.com,DIRECT
DOMAIN-SUFFIX,imazingchina.com,DIRECT
DOMAIN-SUFFIX,qypaizhuo.com,DIRECT
DOMAIN-SUFFIX,aivaylaco.com,DIRECT
DOMAIN-SUFFIX,adxvip.com,DIRECT
DOMAIN-SUFFIX,okaapps.com,DIRECT
DOMAIN-SUFFIX,961.com,DIRECT
DOMAIN-SUFFIX,lady177.com,DIRECT
DOMAIN-SUFFIX,kuke.com,DIRECT
DOMAIN-SUFFIX,powercx.com,DIRECT
DOMAIN-SUFFIX,alicloud.com,DIRECT
DOMAIN-SUFFIX,xulizui6.com,DIRECT
DOMAIN-SUFFIX,zyiis.net,DIRECT
DOMAIN-SUFFIX,s0p6s02x28.com,DIRECT
DOMAIN-SUFFIX,tigerfintech.com,DIRECT
DOMAIN-SUFFIX,tiktokrow-cdn.com,DIRECT
DOMAIN-SUFFIX,guitarpro.cc,DIRECT
DOMAIN-SUFFIX,alibabacloud.com,DIRECT
DOMAIN-SUFFIX,huishenghuiying.com,DIRECT
DOMAIN-SUFFIX,gdtimg.com,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,6333.tv,DIRECT
DOMAIN-SUFFIX,ddmap.com,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
DOMAIN-SUFFIX,fugetech.com,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,jab88.com,DIRECT
DOMAIN-SUFFIX,cgcg01010ht.com,DIRECT
DOMAIN-SUFFIX,a4xvv2g18l.com,DIRECT
DOMAIN-SUFFIX,d7ytrv7yxa.com,DIRECT
DOMAIN-SUFFIX,webdissector.com,DIRECT
DOMAIN-SUFFIX,agefans.com,DIRECT
DOMAIN-SUFFIX,irs03.com,DIRECT
DOMAIN-SUFFIX,tapulsads.ru,DIRECT
DOMAIN-SUFFIX,madserving.com,DIRECT
DOMAIN-SUFFIX,ibwm5lynb6.com,DIRECT
DOMAIN-SUFFIX,sifangclub.com,DIRECT
DOMAIN-SUFFIX,soarpower.com,DIRECT
DOMAIN-SUFFIX,vid12060hl.com,DIRECT
DOMAIN-SUFFIX,qifake.com,DIRECT
DOMAIN-SUFFIX,longzhulive.com,DIRECT
DOMAIN-SUFFIX,rawchen.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,bxtag.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,mycleanmymac.com,DIRECT
DOMAIN-SUFFIX,iemiq.com,DIRECT
DOMAIN-SUFFIX,baihemob.com,DIRECT
DOMAIN-SUFFIX,gtags.net,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,aiclk.com,DIRECT
DOMAIN-SUFFIX,gvt2-cn.com,DIRECT
DOMAIN-SUFFIX,kaiyun.com,DIRECT
DOMAIN-SUFFIX,guangtuikeji.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,DIRECT
DOMAIN-SUFFIX,kejet.net,DIRECT
DOMAIN-SUFFIX,xwpbj.com,DIRECT
DOMAIN-SUFFIX,vpath.net,DIRECT
```
</details>

🩺 直连模块: 健康检查通过（111357 条规则，3.6 MB）

✅ 直连模块已写入，共 111357 条规则

## 代理分流模块

### 🛡️ 白名单豁免（代理规则，共 30 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从代理规则中移除，确保走直连。

<details>
<summary>展开查看被豁免的代理规则（30 条）</summary>


- `DOMAIN,hls.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN,uts-api.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN,np-edge.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN,xtls.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN,copilot-proxy.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,copilot-telemetry-service.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,play-edge.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,snssdk.com,PROXY`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,githubassets.com,PROXY`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN,nix-community.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,metacubex.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,hls-amt.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,bytegecko.com,PROXY`
  - 匹配白名单：`bytegecko.com`
  - 用途：字节跳动 CDN（网页资源）
- `DOMAIN,throneproj.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,ru.ccb.com,PROXY`
  - 匹配白名单：`ccb.com`
  - 用途：中国建设银行
- `DOMAIN,trojan-gfw.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN,bybit-exchange.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,mzstatic.com,PROXY`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN,copilot-telemetry.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,matsuridayo.github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,play.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,bag.itunes.apple.com,PROXY`
  - 匹配白名单：`itunes.apple.com`
  - 用途：iTunes/App Store 传统商店内容
- `DOMAIN-SUFFIX,raw.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,www.douyin.com,PROXY`
  - 匹配白名单：`douyin.com`
  - 用途：抖音主站
- `DOMAIN-SUFFIX,media.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,avatars2.githubusercontent.com,PROXY`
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
- `DOMAIN-SUFFIX,p3-ad-sign.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-SUFFIX,dm.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,mcs.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,mihoutao1868.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,googleads.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,mon.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,analytics.githubassets.com,REJECT`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN-SUFFIX,xlog.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,log-hl.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,copilot-telemetry.githubusercontent.com,REJECT`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,log.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector-cdn.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,log0-misc-hl.amemv.com,REJECT`
  - 匹配白名单：`amemv.com`
  - 用途：字节跳动短视频（抖音、火山等）
- `DOMAIN-SUFFIX,metrics.mzstatic.com,REJECT`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,ib.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,devgottia.github.io,REJECT`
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
- DOMAIN-SUFFIX,OMAIN-SUFFIX,BING.NET,PROXY  (原因: 策略 'BING.NET' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,64.23.132.171/32,no-resolve,PROXY  (原因: 策略 '64.23.132.171/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,143.198.200.27/32,no-resolve,PROXY  (原因: 策略 '143.198.200.27/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,24.199.123.28/32,no-resolve,PROXY  (原因: 策略 '24.199.123.28/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,45.76.214.191/32,no-resolve,PROXY  (原因: 策略 '45.76.214.191/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,159.89.204.203/32,no-resolve,PROXY  (原因: 策略 '159.89.204.203/32' 不合法)
```
</details>

### 🧹 代理规则去重删除（共 3073 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN,ntdofifreepc-tgc.cdn.hinet.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,hinet.net 覆盖）
- DOMAIN,steamugcquincy.blob.core.windows.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,windows.net 覆盖）
- DOMAIN,time-e-b.nist.gov,PROXY  （被同策略父级 DOMAIN-SUFFIX,nist.gov 覆盖）
- DOMAIN,3dns-3.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,scholar.google.be,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.be 覆盖）
- DOMAIN,gog-cdn.akamaized.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,akamaized.net 覆盖）
- DOMAIN-SUFFIX,mask-t.apple-dns.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,apple-dns.net 覆盖）
- DOMAIN-SUFFIX,skydrive.wns.windows.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,windows.com 覆盖）
- DOMAIN,d27xxe7juh1us6.cloudfront.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,cloudfront.net 覆盖）
- DOMAIN,d1g1f25tn8m2e6.cloudfront.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,cloudfront.net 覆盖）
- DOMAIN,ubistatic24-a.akamaihd.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,akamaihd.net 覆盖）
- DOMAIN,sni1dcb6gl.wpc.edgecastcdn.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,edgecastcdn.net 覆盖）
- DOMAIN,hlrcv.stage.adobe.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,adobe.com 覆盖）
- DOMAIN,audio-ak-spotify-com.akamaized.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,akamaized.net 覆盖）
- DOMAIN,steamcommunity-a.akamaihd.net.edgesuite.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,edgesuite.net 覆盖）
- DOMAIN,webvodad-hamivideo.cdn.hinet.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,hinet.net 覆盖）
- DOMAIN,dell.my.site.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,site.com 覆盖）
- DOMAIN,impala-media-production.s3.amazonaws.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,amazonaws.com 覆盖）
- DOMAIN-SUFFIX,images.prismic.io,PROXY  （被同策略父级 DOMAIN-SUFFIX,prismic.io 覆盖）
- DOMAIN,scholar.google.com.pr,PROXY  （被同策略父级 DOMAIN-SUFFIX,google.com.pr 覆盖）
... 另有 3053 条未列出
```
</details>

### 🧹 去广告规则去重删除（共 1585 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,www.1-1ads.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,1-1ads.com 覆盖）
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
... 另有 1565 条未列出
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

**原有代理规则数**: 48839
**新增代理规则数**: 6
**更新后代理规则总数**: 48845

#### 新增代理规则明细

<details>
<summary>展开查看新增代理规则（共 6 条）</summary>

```
DOMAIN-SUFFIX,bybit.kz,PROXY
DOMAIN-SUFFIX,wsot2022.com,PROXY
DOMAIN-SUFFIX,ffbbbdc6d3c353211fe2ba39c9f744cd.com,PROXY
DOMAIN-SUFFIX,ffe390afd658c19dcbf707e0597b846d.de,PROXY
DOMAIN-SUFFIX,bybit.eu,PROXY
DOMAIN-SUFFIX,bybit.org,PROXY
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

**原有去广告规则数**: 250240
**新增去广告规则数**: 370
**更新后去广告规则总数**: 250609

#### 新增去广告规则明细

<details>
<summary>展开查看新增去广告规则（共 370 条）</summary>

```
DOMAIN-SUFFIX,seasideramekinbudded.cfd,REJECT
DOMAIN-SUFFIX,stokvissoorky.com,REJECT
DOMAIN-SUFFIX,gqxplplxfrhmf.online,REJECT
DOMAIN-SUFFIX,ahsgkxnrvys.com,REJECT
DOMAIN-SUFFIX,qpolrukeqhxbb.site,REJECT
DOMAIN-SUFFIX,gibbousjarfuls.rest,REJECT
DOMAIN-SUFFIX,ybhteklrbprms.space,REJECT
DOMAIN-SUFFIX,lywgyielfwijeu.rest,REJECT
DOMAIN-SUFFIX,occaspapered.click,REJECT
DOMAIN-SUFFIX,plboidbbqmxfa.website,REJECT
DOMAIN-SUFFIX,mmkemxxzlmuof.website,REJECT
DOMAIN-SUFFIX,extrovertedreflection.pro,REJECT
DOMAIN-SUFFIX,phojpirkmivux.space,REJECT
DOMAIN-SUFFIX,aqfzufahshuk.in,REJECT
DOMAIN-SUFFIX,cdzpdvhgxwvqw.site,REJECT
DOMAIN-SUFFIX,jixgylusaz.icu,REJECT
DOMAIN-SUFFIX,mpiffayjablst.online,REJECT
DOMAIN-SUFFIX,atuxgizstgpwkl.com,REJECT
DOMAIN-SUFFIX,trouble54.com,REJECT
DOMAIN-SUFFIX,fitchturus.click,REJECT
DOMAIN-SUFFIX,prefillreavers.click,REJECT
DOMAIN-SUFFIX,gilgulbulbarcrommel.cfd,REJECT
DOMAIN-SUFFIX,funnycocoa.biz,REJECT
DOMAIN-SUFFIX,trailpark.biz,REJECT
DOMAIN-SUFFIX,wkjomefpqnngq.online,REJECT
DOMAIN-SUFFIX,1-1ads.com,REJECT
DOMAIN-SUFFIX,pizzleskloof.rest,REJECT
DOMAIN-SUFFIX,kgwjvxldsiwjc.website,REJECT
DOMAIN-SUFFIX,pgizyksgvdtgz.online,REJECT
DOMAIN-SUFFIX,aselliurea.com,REJECT
DOMAIN-SUFFIX,hgxoeazbktwxn.online,REJECT
DOMAIN-SUFFIX,wqieqxqdfwjcp.space,REJECT
DOMAIN-SUFFIX,ykrkjeggffskh.space,REJECT
DOMAIN-SUFFIX,finecomet.biz,REJECT
DOMAIN-SUFFIX,9pmxhcifexr2xruhzi52zt.cfd,REJECT
DOMAIN-SUFFIX,saithdiamb.cyou,REJECT
DOMAIN-SUFFIX,droolyanosia.cyou,REJECT
DOMAIN-SUFFIX,ivzepjcfvhoqx.online,REJECT
DOMAIN-SUFFIX,qhfavakbvvvwc.site,REJECT
DOMAIN-SUFFIX,q6rg31uii5fox4.rest,REJECT
DOMAIN-SUFFIX,37zv6g8qjx4gx69.cfd,REJECT
DOMAIN-SUFFIX,playfulworld.pro,REJECT
DOMAIN-SUFFIX,ranzvozcywrcl.site,REJECT
DOMAIN-SUFFIX,cochondrupose.cfd,REJECT
DOMAIN-SUFFIX,djtrwjhlz.com,REJECT
DOMAIN-SUFFIX,bxmkvqftjfvvs.website,REJECT
DOMAIN-SUFFIX,coolsphere.biz,REJECT
DOMAIN-SUFFIX,efficientbook.biz,REJECT
DOMAIN-SUFFIX,tjqskryhjibxj.site,REJECT
DOMAIN-SUFFIX,jpyrimwfrmnxo.website,REJECT
DOMAIN-SUFFIX,goghdkznvolsv.com,REJECT
DOMAIN-SUFFIX,sfhyvxbgitkin.site,REJECT
DOMAIN-SUFFIX,fcugvxzvrbmcp.website,REJECT
DOMAIN-SUFFIX,raiachytroibops.cfd,REJECT
DOMAIN-SUFFIX,eluantbested.com,REJECT
DOMAIN-SUFFIX,funnycocoa.info,REJECT
DOMAIN-SUFFIX,snoodedhills.cfd,REJECT
DOMAIN-SUFFIX,ztqwwkcdzbbtr.website,REJECT
DOMAIN-SUFFIX,palatablebath.pro,REJECT
DOMAIN-SUFFIX,cmxtbxbynqi.com,REJECT
DOMAIN-SUFFIX,countercommon.com,REJECT
DOMAIN-SUFFIX,platodabailey.click,REJECT
DOMAIN-SUFFIX,zafrtzjccqwqx.space,REJECT
DOMAIN-SUFFIX,jbyjpnn5uww9zthql245r1julke.rest,REJECT
DOMAIN-SUFFIX,eqoipgqasuebn.space,REJECT
DOMAIN-SUFFIX,benignjatoindic.cfd,REJECT
DOMAIN-SUFFIX,bwkxuqyqowlji.site,REJECT
DOMAIN-SUFFIX,fussercaam.com,REJECT
DOMAIN-SUFFIX,atwitchtalisay.com,REJECT
DOMAIN-SUFFIX,ivkjpfhbkynsb.site,REJECT
DOMAIN-SUFFIX,fixkpvxyxq.com,REJECT
DOMAIN-SUFFIX,alypacqfieinz.website,REJECT
DOMAIN-SUFFIX,fwnorokfdrvmt.website,REJECT
DOMAIN-SUFFIX,backsetaspises.com,REJECT
DOMAIN-SUFFIX,tillersdartosungrave.cfd,REJECT
DOMAIN-SUFFIX,camansiborane.cyou,REJECT
DOMAIN-SUFFIX,hlwbjfufqzlwc.site,REJECT
DOMAIN-SUFFIX,ipbnhuvivnjef.site,REJECT
DOMAIN-SUFFIX,stiff-rough.pro,REJECT
DOMAIN-SUFFIX,brightcoral.biz,REJECT
DOMAIN-SUFFIX,bumotavqfvvcl.website,REJECT
DOMAIN-SUFFIX,raghuenjamb.cyou,REJECT
DOMAIN-SUFFIX,y4euzgrb4xiohx3y2oc3z4i8jio.rest,REJECT
DOMAIN-SUFFIX,wpmiqfcrmgiff.com,REJECT
DOMAIN-SUFFIX,wstats.cyou,REJECT
DOMAIN-SUFFIX,ealariiuckkig.site,REJECT
DOMAIN-SUFFIX,unhairymammer.com,REJECT
DOMAIN-SUFFIX,palaiteconnersdaphnis.cyou,REJECT
DOMAIN-SUFFIX,7ut9n4f4ugecpyk1.rest,REJECT
DOMAIN-SUFFIX,erhwolcgs.com,REJECT
DOMAIN-SUFFIX,vzrlhyucpxuqt.website,REJECT
DOMAIN-SUFFIX,cyphersalferes.com,REJECT
DOMAIN-SUFFIX,ispcxnywkmmzk.space,REJECT
DOMAIN-SUFFIX,urdymetus.rest,REJECT
DOMAIN-SUFFIX,qfiafigmdphes.com,REJECT
DOMAIN-SUFFIX,hkvwzgulknuzb.space,REJECT
DOMAIN-SUFFIX,trucesgabbers.cfd,REJECT
DOMAIN-SUFFIX,squitechardsirones.cfd,REJECT
DOMAIN-SUFFIX,apyziknjepmfl.space,REJECT
DOMAIN-SUFFIX,mzxbyznjjnrqb.website,REJECT
DOMAIN-SUFFIX,rwipoobfobwun.site,REJECT
DOMAIN-SUFFIX,gdjtptvmevxrq.website,REJECT
DOMAIN-SUFFIX,akdfsgwvezwof.online,REJECT
DOMAIN-SUFFIX,tviwvfjuqnauy.space,REJECT
DOMAIN-SUFFIX,xyjtjvwyecyzs.site,REJECT
DOMAIN-SUFFIX,angulusbarfly.cfd,REJECT
DOMAIN-SUFFIX,g5by4yd5y.com,REJECT
DOMAIN-SUFFIX,fryffoxa.in,REJECT
DOMAIN-SUFFIX,hbrozkhxvxiiu.site,REJECT
DOMAIN-SUFFIX,schnookshastri.rest,REJECT
DOMAIN-SUFFIX,hpioqrjfyas.in,REJECT
DOMAIN-SUFFIX,wowjcdpdfyogo.space,REJECT
DOMAIN-SUFFIX,rispitsy.com,REJECT
DOMAIN-SUFFIX,ctivhrirkajdq.website,REJECT
DOMAIN-SUFFIX,brightcoral.pro,REJECT
DOMAIN-SUFFIX,bduchjoydmnjx.site,REJECT
DOMAIN-SUFFIX,daurgzcbhcbyd.site,REJECT
DOMAIN-SUFFIX,wsoahsbrmlwic.site,REJECT
DOMAIN-SUFFIX,blowsperatecappers.cfd,REJECT
DOMAIN-SUFFIX,bluntscalpel.com,REJECT
DOMAIN-SUFFIX,justestslacked.com,REJECT
DOMAIN-SUFFIX,pngxnzpr.com,REJECT
DOMAIN-SUFFIX,rrxkyswvpxxwz.site,REJECT
DOMAIN-SUFFIX,bckbjfywyvlzm.space,REJECT
DOMAIN-SUFFIX,unkissquohogs.com,REJECT
DOMAIN-SUFFIX,hendsnipes.com,REJECT
DOMAIN-SUFFIX,grainporn.com,REJECT
DOMAIN-SUFFIX,acdphtbdzzuhu.space,REJECT
DOMAIN-SUFFIX,wlyjowvphfywa.space,REJECT
DOMAIN-SUFFIX,anaudiaottawasjewish.cyou,REJECT
DOMAIN-SUFFIX,igyggpcamwv.com,REJECT
DOMAIN-SUFFIX,apitongcarcelracon.cfd,REJECT
DOMAIN-SUFFIX,adlhbfkgojhok.online,REJECT
DOMAIN-SUFFIX,ophitescrosnechazans.cfd,REJECT
DOMAIN-SUFFIX,chelaepentrit.click,REJECT
DOMAIN-SUFFIX,ingzkzngpedzz.website,REJECT
DOMAIN-SUFFIX,spruceplant.biz,REJECT
DOMAIN-SUFFIX,hxkoshfzqgpqz.website,REJECT
DOMAIN-SUFFIX,lovingmelon.biz,REJECT
DOMAIN-SUFFIX,iasveslyhtcir.site,REJECT
DOMAIN-SUFFIX,elfqkfunkqddj.online,REJECT
DOMAIN-SUFFIX,sfkxerdhuohwt.website,REJECT
DOMAIN-SUFFIX,wcyrikwbxlrbu.space,REJECT
DOMAIN-SUFFIX,gzlqxjxjdnkhn.online,REJECT
DOMAIN-SUFFIX,v8g2tfgntjwwn5hmtwb5y16.cfd,REJECT
DOMAIN-SUFFIX,rlmxouhrwddub.website,REJECT
DOMAIN-SUFFIX,stats.bingr.one,REJECT
DOMAIN-SUFFIX,opnzrygcias.in,REJECT
DOMAIN-SUFFIX,pommeenitrian.cyou,REJECT
DOMAIN-SUFFIX,wvytgefhjslwp.website,REJECT
DOMAIN-SUFFIX,lxswahjeinkcv.website,REJECT
DOMAIN-SUFFIX,jetplnvlivoku.site,REJECT
DOMAIN-SUFFIX,084462b47a.com,REJECT
DOMAIN-SUFFIX,jykxcqiefmaru.website,REJECT
DOMAIN-SUFFIX,qkspulxetwsib.site,REJECT
DOMAIN-SUFFIX,coralrainbow.biz,REJECT
DOMAIN-SUFFIX,cqfkvynlhdbov.website,REJECT
DOMAIN-SUFFIX,whorlekiddush.com,REJECT
DOMAIN-SUFFIX,ump3hr3k2myr5i8on4n7ixbrx6rn25li2u.cfd,REJECT
DOMAIN-SUFFIX,jvzajwjobwotl.space,REJECT
DOMAIN-SUFFIX,dtdsjoevwjldh.online,REJECT
DOMAIN-SUFFIX,dyqzwgcbmgwbg.site,REJECT
DOMAIN-SUFFIX,wmeodfqac.in,REJECT
DOMAIN-SUFFIX,rvkwfhxfewzco.online,REJECT
DOMAIN-SUFFIX,certainpapaya.pro,REJECT
DOMAIN-SUFFIX,bdvtvhacbwfzx.online,REJECT
DOMAIN-SUFFIX,3fqhf6ti2.com,REJECT
DOMAIN-SUFFIX,yqorjainadzwy.site,REJECT
DOMAIN-SUFFIX,wenfribble.com,REJECT
DOMAIN-SUFFIX,ccpnyxrevzqes.online,REJECT
DOMAIN-SUFFIX,wjwwkdibflcuv.space,REJECT
DOMAIN-SUFFIX,cosignsreeper.com,REJECT
DOMAIN-SUFFIX,wtdjaquuyfeae.space,REJECT
DOMAIN-SUFFIX,rvfbbncmdjmkd.online,REJECT
DOMAIN-SUFFIX,tag.lifmo.ai,REJECT
DOMAIN-SUFFIX,substrailcar.com,REJECT
DOMAIN-SUFFIX,oasahmsuflqwh.space,REJECT
DOMAIN-SUFFIX,deiparacineole.com,REJECT
DOMAIN-SUFFIX,sivodrrizzzo.in,REJECT
DOMAIN-SUFFIX,vixenlychikee.click,REJECT
DOMAIN-SUFFIX,saciandupes.com,REJECT
DOMAIN-SUFFIX,ztshhkjnazxuo.site,REJECT
DOMAIN-SUFFIX,pehocyqmbffob.space,REJECT
DOMAIN-SUFFIX,wjjdgthkjgijy.site,REJECT
DOMAIN-SUFFIX,onlepypygmy.click,REJECT
DOMAIN-SUFFIX,6vm7c1lrv8rubizgr.rest,REJECT
DOMAIN-SUFFIX,tuttisgynecol.com,REJECT
DOMAIN-SUFFIX,splleecokrfxf.website,REJECT
DOMAIN-SUFFIX,qrbptbpztjrwq.site,REJECT
DOMAIN-SUFFIX,fplotsyrup.com,REJECT
DOMAIN-SUFFIX,zoeajullwotj.com,REJECT
DOMAIN-SUFFIX,piiuxacppeqrh.website,REJECT
DOMAIN-SUFFIX,nhjsmvztzklno.website,REJECT
DOMAIN-SUFFIX,xlgyrtvusrqrc.online,REJECT
DOMAIN-SUFFIX,polarisuaupe.com,REJECT
DOMAIN-SUFFIX,becostnaim.cyou,REJECT
DOMAIN-SUFFIX,yexzbvhqnhree.website,REJECT
DOMAIN-SUFFIX,brushetlengthychorous.cyou,REJECT
DOMAIN-SUFFIX,ggdlpmelvpfd.com,REJECT
DOMAIN-SUFFIX,zciwsgpszgitr.website,REJECT
DOMAIN-SUFFIX,bjixjdcgmshfk.space,REJECT
DOMAIN-SUFFIX,qhfgcgylczzdq.website,REJECT
DOMAIN-SUFFIX,hbojbehxgsizy.site,REJECT
DOMAIN-SUFFIX,puuixbptkrjfe.space,REJECT
DOMAIN-SUFFIX,fuzcmdwyweksk.website,REJECT
DOMAIN-SUFFIX,sxjucumuasmes.space,REJECT
DOMAIN-SUFFIX,ojxmekvdmnpih.space,REJECT
DOMAIN-SUFFIX,greyscassenaoutsift.cyou,REJECT
DOMAIN-SUFFIX,floraleffuseswappet.cyou,REJECT
DOMAIN-SUFFIX,lxrc3jul4.com,REJECT
DOMAIN-SUFFIX,alrunacassiecasque.cfd,REJECT
DOMAIN-SUFFIX,thyrsuswasnt.rest,REJECT
DOMAIN-SUFFIX,verandaictericautoma.cyou,REJECT
DOMAIN-SUFFIX,xumctahyduixo.site,REJECT
DOMAIN-SUFFIX,profpteibpnqf.online,REJECT
DOMAIN-SUFFIX,ixodidspissy.com,REJECT
DOMAIN-SUFFIX,scntsyldyanjg.website,REJECT
DOMAIN-SUFFIX,ittbpzyoxdqmu.site,REJECT
DOMAIN-SUFFIX,hulmovvkhsyrp.website,REJECT
DOMAIN-SUFFIX,rjjcdhqstwtpc.website,REJECT
DOMAIN-SUFFIX,exnczzlqxaflb.site,REJECT
DOMAIN-SUFFIX,daqvubkuhfvgm.space,REJECT
DOMAIN-SUFFIX,xrsthbwqqqxnh.website,REJECT
DOMAIN-SUFFIX,squirequintar.click,REJECT
DOMAIN-SUFFIX,examchallah.com,REJECT
DOMAIN-SUFFIX,jkctxcsnnlvqk.website,REJECT
DOMAIN-SUFFIX,spurgecoca.rest,REJECT
DOMAIN-SUFFIX,xwmpyyfvitkoe.site,REJECT
DOMAIN-SUFFIX,utriculsalsolaratbag.cfd,REJECT
DOMAIN-SUFFIX,rwtsdjiik.com,REJECT
DOMAIN-SUFFIX,vulpicnoggins.com,REJECT
DOMAIN-SUFFIX,vuptarazma.in,REJECT
DOMAIN-SUFFIX,bb2fi7yr2fvt6mry.rest,REJECT
DOMAIN-SUFFIX,qadimkelclpnh.website,REJECT
DOMAIN-SUFFIX,plklgqedwlhfn.space,REJECT
DOMAIN-SUFFIX,rugosaaidman.click,REJECT
DOMAIN-SUFFIX,wymrycdctpnfj.space,REJECT
DOMAIN-SUFFIX,yjwueilusfjac.website,REJECT
DOMAIN-SUFFIX,ukfgpjnajshbr.site,REJECT
DOMAIN-SUFFIX,outgrewunscaly.click,REJECT
DOMAIN-SUFFIX,tczlnzsvxdrzo.site,REJECT
DOMAIN-SUFFIX,ieutoghvltnyy.space,REJECT
DOMAIN-SUFFIX,ynqcvtvnmzrtw.site,REJECT
DOMAIN-SUFFIX,tsqeciflbqamx.online,REJECT
DOMAIN-SUFFIX,pigmenthypnoid.rest,REJECT
DOMAIN-SUFFIX,stalkywhiteys.rest,REJECT
DOMAIN-SUFFIX,noxalinta.rest,REJECT
DOMAIN-SUFFIX,zoahvdjztkhne.online,REJECT
DOMAIN-SUFFIX,pangsymmory.com,REJECT
DOMAIN-SUFFIX,moiugzcbeoyyy.space,REJECT
DOMAIN-SUFFIX,quietspoon.biz,REJECT
DOMAIN-SUFFIX,ocmwqltbwfdnu.space,REJECT
DOMAIN-SUFFIX,xglwccwyqt.com,REJECT
DOMAIN-SUFFIX,darklinear.net,REJECT
DOMAIN-SUFFIX,bubblynest.biz,REJECT
DOMAIN-SUFFIX,bhbupjuxebpxd.online,REJECT
DOMAIN-SUFFIX,zxcockofrx.com,REJECT
DOMAIN-SUFFIX,lorienvampey.rest,REJECT
DOMAIN-SUFFIX,rfvbcdnoeffxv.online,REJECT
DOMAIN-SUFFIX,toiseddumous.rest,REJECT
DOMAIN-SUFFIX,vtsjebdiuvaiq.online,REJECT
DOMAIN-SUFFIX,ewtawabtpntqo.site,REJECT
DOMAIN-SUFFIX,wcqxuxknyytnd.website,REJECT
DOMAIN-SUFFIX,ywfvhftzuippz.site,REJECT
DOMAIN-SUFFIX,beaksattargarron.cfd,REJECT
DOMAIN-SUFFIX,hmnjkndesffag.online,REJECT
DOMAIN-SUFFIX,dejectsloins.rest,REJECT
DOMAIN-SUFFIX,vgmzhhzcpvece.website,REJECT
DOMAIN-SUFFIX,zkagoxzusyrsk.site,REJECT
DOMAIN-SUFFIX,t2at47l6r.com,REJECT
DOMAIN-SUFFIX,dingusafrete.com,REJECT
DOMAIN-SUFFIX,bloopersporouscaunch.cfd,REJECT
DOMAIN-SUFFIX,gandulpipery.rest,REJECT
DOMAIN-SUFFIX,vmtkqtpjuitbv.space,REJECT
DOMAIN-SUFFIX,thankfulbucket.biz,REJECT
DOMAIN-SUFFIX,pinjramoslem.com,REJECT
DOMAIN-SUFFIX,ampsglided.cyou,REJECT
DOMAIN-SUFFIX,infeeddumbcow.com,REJECT
DOMAIN-SUFFIX,vqwqhqtrkcsnu.website,REJECT
DOMAIN-SUFFIX,pjdszhppkuoya.site,REJECT
DOMAIN-SUFFIX,xnulzohhyelat.site,REJECT
DOMAIN-SUFFIX,hwbcxretsaqoc.online,REJECT
DOMAIN-SUFFIX,tipplecassate.cyou,REJECT
DOMAIN-SUFFIX,loufqcdqtyemt.com,REJECT
DOMAIN-SUFFIX,raekmwtgaorer.site,REJECT
DOMAIN-SUFFIX,lepagemyrrhed.cyou,REJECT
DOMAIN-SUFFIX,3n8jw0lox.com,REJECT
DOMAIN-SUFFIX,pkghnvgiutvuc.online,REJECT
DOMAIN-SUFFIX,qnyhhxpwvnetm.space,REJECT
DOMAIN-SUFFIX,usjuvmicttorn.website,REJECT
DOMAIN-SUFFIX,bunyaclass.com,REJECT
DOMAIN-SUFFIX,ge3ig2ptp7bz2t.cfd,REJECT
DOMAIN-SUFFIX,boleticchartssalvage.cfd,REJECT
DOMAIN-SUFFIX,picaraenamour.com,REJECT
DOMAIN-SUFFIX,zfbtyicysqsyo.site,REJECT
DOMAIN-SUFFIX,fgabkdfzadlbv.space,REJECT
DOMAIN-SUFFIX,vinhuktflbhtz.online,REJECT
DOMAIN-SUFFIX,ablebath.info,REJECT
DOMAIN-SUFFIX,cuseczoilism.click,REJECT
DOMAIN-SUFFIX,hiationpescod.cyou,REJECT
DOMAIN-SUFFIX,mahilumqtqeeg.space,REJECT
DOMAIN-SUFFIX,goznsiriuwirz.space,REJECT
DOMAIN-SUFFIX,magicalfern.info,REJECT
DOMAIN-SUFFIX,qzozgfo9qk12z7e.cfd,REJECT
DOMAIN-SUFFIX,bxgxdcdnvons.com,REJECT
DOMAIN-SUFFIX,3ev7jufqfloo8h2e36.cfd,REJECT
DOMAIN-SUFFIX,mtnojwgfuvlge.space,REJECT
DOMAIN-SUFFIX,rickeyswolvishcinched.cfd,REJECT
DOMAIN-SUFFIX,veygrecmbugnz.online,REJECT
DOMAIN-SUFFIX,btroakqtstykg.site,REJECT
DOMAIN-SUFFIX,rustingmajassubtask.cfd,REJECT
DOMAIN-SUFFIX,doservinculo.com,REJECT
DOMAIN-SUFFIX,haorisberated.com,REJECT
DOMAIN-SUFFIX,dazzlingalmond.biz,REJECT
DOMAIN-SUFFIX,gljlekpufjpqi.site,REJECT
DOMAIN-SUFFIX,tnqdoauzykjme.website,REJECT
DOMAIN-SUFFIX,juxpfowuga.in,REJECT
DOMAIN-SUFFIX,fqrwogwp5wljfukgco.rest,REJECT
DOMAIN-SUFFIX,klausacrity.cyou,REJECT
DOMAIN-SUFFIX,dhxmhdftrsqkv.space,REJECT
DOMAIN-SUFFIX,ckpuadkwbvmni.site,REJECT
DOMAIN-SUFFIX,wjnvdqkjmphsd.space,REJECT
DOMAIN-SUFFIX,dragcal.com,REJECT
DOMAIN-SUFFIX,gxqdydeanhxmb.site,REJECT
DOMAIN-SUFFIX,teuifzfyaavbr.website,REJECT
DOMAIN-SUFFIX,igidx20u6.com,REJECT
DOMAIN-SUFFIX,rotasheathy.click,REJECT
DOMAIN-SUFFIX,mgw5jk0m.xyz,REJECT
DOMAIN-SUFFIX,lmxpdhhtkjkvs.site,REJECT
DOMAIN-SUFFIX,jmtlzprgaruaj.space,REJECT
DOMAIN-SUFFIX,hrkncbjpb.com,REJECT
DOMAIN-SUFFIX,woolierinfants.com,REJECT
DOMAIN-SUFFIX,mauledcodedlumined.cfd,REJECT
DOMAIN-SUFFIX,axiferaponica.rest,REJECT
DOMAIN-SUFFIX,redirectthisclick.com,REJECT
DOMAIN-SUFFIX,kyhoaeuogezsd.website,REJECT
DOMAIN-SUFFIX,vzfagiyznejrn.site,REJECT
DOMAIN-SUFFIX,xzohglhkiaudq.online,REJECT
DOMAIN-SUFFIX,rprnakthxkxig.site,REJECT
DOMAIN-SUFFIX,czyoaztpaplmd.space,REJECT
DOMAIN-SUFFIX,ugpdyqavmwmwy.site,REJECT
DOMAIN-SUFFIX,vpjptjsvtlpuf.site,REJECT
DOMAIN-SUFFIX,yxslciizhhers.website,REJECT
DOMAIN-SUFFIX,abosoutas.click,REJECT
DOMAIN-SUFFIX,ujgedxuhnri.com,REJECT
DOMAIN-SUFFIX,xizseljgkzva.com,REJECT
DOMAIN-SUFFIX,xsqrsuwlbqsui.space,REJECT
DOMAIN-SUFFIX,vaquerogarvey.rest,REJECT
DOMAIN-SUFFIX,2qhqbjh9nlvpy5.cfd,REJECT
DOMAIN-SUFFIX,tvsagvzrifspl.online,REJECT
DOMAIN-SUFFIX,divellictuate.com,REJECT
DOMAIN-SUFFIX,eaycvhjga.com,REJECT
DOMAIN-SUFFIX,luyzofinhczmd.space,REJECT
DOMAIN-SUFFIX,7v53dxikm.com,REJECT
DOMAIN-SUFFIX,xalheuhazmwiq.online,REJECT
DOMAIN-SUFFIX,lowseturkdom.rest,REJECT
DOMAIN-SUFFIX,acinousidleset.com,REJECT
DOMAIN-SUFFIX,alertednanesnoebcd.cyou,REJECT
DOMAIN-SUFFIX,dewaxeyrir.cfd,REJECT
DOMAIN-SUFFIX,fwsrzdfbofyhk.space,REJECT
DOMAIN-SUFFIX,giljdsisebdav.website,REJECT
DOMAIN-SUFFIX,kwwjfkegmlqwv.space,REJECT
DOMAIN-SUFFIX,monohideout.com,REJECT
DOMAIN-SUFFIX,owovfdbpuymfa.online,REJECT
DOMAIN-SUFFIX,plbahldzxqmzj.online,REJECT
DOMAIN-SUFFIX,s.onlinharshmadia.com,REJECT
DOMAIN-SUFFIX,sbocncioyllgz.online,REJECT
DOMAIN-SUFFIX,scrinecavate.com,REJECT
DOMAIN-SUFFIX,unhusksveinous.com,REJECT
DOMAIN-SUFFIX,vmmqwkwhbrkhb.space,REJECT
```
</details>

## ⚠️ 敏感域名已自动过滤（银行/支付）

**原因**：域名包含银行/支付关键词，为防止隐私泄露，不加入解密列表。

<details>
<summary>展开查看被过滤的敏感域名（共 62 个）</summary>

```
image.spdbccc.com.cn
creditcardapp.bankcomm.cn
pacdn.m.stock.pingan.com
m.stock.pingan.com
ads.ysepay.com
m.creditcard.ecitic.com
api-pay.soulapp.cn
elife.icbc.com.cn
ccmsupport-sz.tenpay.com
cdnmobibank.bankofbeijing.com.cn
mobile-pic.cache.iciba.com
cgbank.oss-cn-shenzhen.aliyuncs.com
static.psbc.com
mapi-app.bestpay.com.cn
iobs.pingan.com.cn
rs.creditcard.cmbc.com.cn
musicpay.kuwo.cn
wap.bank.ecitic.com
v.icbc.com.cn
direct.z-bank.com
openapi.boc.cn
mcc.psbc.com
creditcard.bankcomm.cn
intellicc.bcs.cmbchina.com
ump.sz.creditcard.ecitic.com
service.iciba.com
hcz-member.pingan.com.cn
mbasecc.bas.cmbchina.com
file.cibfintech.com
zjmbank.js96008.com
webappcfg.paas.cmbchina.com
mbank.grcbank.com
api.waitwaitpay.com
cdn.jlbank.com.cn
dict-mobile.iciba.com
mlife.jf365.boc.cn
creditcardapp.bankcomm.com
images.cib.com.cn
d.psbc.com
mbmodule-openapi.paas.cmbchina.com
cdn-xyk-app.bankofbeijing.com.cn
adv.ccb.com
mbasecc.bcs.cmbchina.com
lban.spdb.com.cn
mbank5.jsbchina.cn
imcs.citicbank.com
www.cmbc.com.cn
mobile.cebbank.com
intellicc.bas.cmbchina.com
ad.ysepay.com
audiobookpay.kuwo.cn
static.creditcard.hxb.com.cn
promote-trx.helipay.com
mres.aibank.com
yghsh.cebbank.com
yunbusiness.ccb.com
creditcard.bankcomm.com
app.95598pay.com
mpos-pic.helipay.com
static.mobile-bank.psbc.com
pv.elife.icbc.com.cn
wap.spdb.com.cn
```
</details>

## 🧹 解密域名格式清理（瘦身 A）

**原因**：这些不是合法域名格式（纯 IP、IPv6、星号位置不对、含问号等），解密匹配永远命中不了，已从解密列表移除。

<details>
<summary>展开查看被清理的解密域名（共 102 个）</summary>

```
mapi.weibo.*
2402:4e00:1200:ed00:0:9089:6dac:96b6
118.31.125.171
p*.pstatp.com
175.102.178.52
omgup*.xiaojukeji.com
103.41.167.*
dl*.app.gtja.com
display*-sc.miguvideo.com
*ziben.com
l*.51fanli.net
212.129.159.79
api*.sparke.cn
116.85.2.14
123.249.33.119
182.92.251.113
140.179.224.63
tnc*-*.zijieapi.com
emdcad*.eastmoney.com
sf*-fe-tos.pglstatp-toutiao.com
125.215.147.40
mage*.if.qidian.com
182.92.145.50
103.41.167.237
api-mifit*.huami.com
i*.hoopchina.com.cn
api-access.pangolin-sdk-toutiao.*com
112.124.203.116
47.100.65.202
124.250.48.3
*.feidee.*
yxyapi*.drcuiyutao.com
101.91.69.26
v?-api.miaopai.com
m*.amap.com
pic?.ajkimg.com
ggx*.miguvideo.com
*-release.wuta-cam.com
47.57.182.96
120.241.*
cupid.51job*.com
*gaoqingdianshi.com
122.14.246.33
103.91.210.141
*default.ixigua.com
180.96.8.44
118.178.214.118
api.weibo.*
img0*.benlailife.com
203.107.1.97
39.103.79.14
*.pstatp.com.*
sa*.tuisong.baidu.com
182.92.244.70
103.37.155.60
*.pglstatp-toutiao.com.*
101.226.30.36
*mangaapi.manhuaren.*
i-lq.snssdk.com.*
101.227.139.118
pinggai*.caixin.com
119.29.29.98
118.31.123.175
api-access.pangolin-sdk-toutiao?.com
nnapp.cloudbae.cn:0
api*.futunn.com
i*.hdslb.com
-i.vip.iqiyi.com
*.xmcdn.*
47.57.181.112
img*.360buyimg.com
appapi.51job*.com
*.pangolin-sdk-toutiao.*
39.106.97.84
47.110.187.87
ap*.smzdm.com
47.95.49.75
cdn.*.chelaileapp.cn
118.89.204.198
api*.tuisong.baidu.com
101.201.62.20
p*.meituan.net
oimage*.ydstatic.com
*.api.weibo.*
img*.10101111cdn.com
*.xima*.*
ggic*.miguvideo.com
140.207.67.231
117.184.40.141
interface*.music.163.com
101.201.175.228
116.85.2.15
101.201.62.26
124.70.90.16
interface?.music.163.com
*cupid.iqiyi.com
*.flyert.*
img0*.luckincoffeecdn.com
*.ssjlicai.*
gurd.snssdk.com.*
42.187.199.248
capis*.didapinche.com
```
</details>

## JS 脚本本地化

<details>
<summary>展开查看 JS 本地化详情（共 296 条）</summary>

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
- ⏭️ wyres.js 内容未变，跳过写入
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
- ⏭️ freshippo_3.js 内容未变，跳过写入
- ✅ redbook.ads_2.js 下载成功（同名冲突，重命名）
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

🩺 Shield模块: 健康检查通过（299454 条规则，12.2 MB）

✅ Shield 模块已写入，代理 48845 条，去广告 250609 条

### 🧹 Direct 影子规则清理（共 549 条）

**原因**：这些域名在 Shield 里已有不同策略的同类型规则，Shield 排在上面先命中，Direct 里这条永远走不到。

<details>
<summary>展开查看被清理的影子规则（549 条）</summary>

```
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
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
DOMAIN-SUFFIX,6pctuhriw.com,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,880.net,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,8x5vviy4r2.com,DIRECT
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
DOMAIN-SUFFIX,bilinovel.com,DIRECT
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
DOMAIN-SUFFIX,compose99.com,DIRECT
DOMAIN-SUFFIX,considerice.com,DIRECT
DOMAIN-SUFFIX,coreldrawchina.com,DIRECT
DOMAIN-SUFFIX,cp7iys8fp.com,DIRECT
DOMAIN-SUFFIX,cpatrk.net,DIRECT
DOMAIN-SUFFIX,cr-nielsen.com,DIRECT
DOMAIN-SUFFIX,csaimall.com,DIRECT
DOMAIN-SUFFIX,ctobsnssdk.com,DIRECT
DOMAIN-SUFFIX,ctyun.online,DIRECT
DOMAIN-SUFFIX,cxacg.com,DIRECT
DOMAIN-SUFFIX,d7ytrv7yxa.com,DIRECT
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
DOMAIN-SUFFIX,ggo10150lq.com,DIRECT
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
DOMAIN-SUFFIX,hlj10031ip.com,DIRECT
DOMAIN-SUFFIX,hlstlyy.com,DIRECT
DOMAIN-SUFFIX,honkaiimpact3.com,DIRECT
DOMAIN-SUFFIX,honkaistarrail.com,DIRECT
DOMAIN-SUFFIX,hotcoin.com,DIRECT
DOMAIN-SUFFIX,hoyo.link,DIRECT
DOMAIN-SUFFIX,hoyoverse.com,DIRECT
DOMAIN-SUFFIX,hp-ww.com,DIRECT
DOMAIN-SUFFIX,hp.com,DIRECT
DOMAIN-SUFFIX,hpconnected.com,DIRECT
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
DOMAIN-SUFFIX,lls11100ko.com,DIRECT
DOMAIN-SUFFIX,lnme1q1qa.com,DIRECT
DOMAIN-SUFFIX,logoshejishi.com,DIRECT
DOMAIN-SUFFIX,longzhulive.com,DIRECT
DOMAIN-SUFFIX,loukky.com,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,luxads.net,DIRECT
DOMAIN-SUFFIX,lxting.com,DIRECT
DOMAIN-SUFFIX,lydownload.net,DIRECT
DOMAIN-SUFFIX,lyjq9gwob.com,DIRECT
DOMAIN-SUFFIX,lymxj.com,DIRECT
DOMAIN-SUFFIX,m3cqjc3og6.com,DIRECT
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
DOMAIN-SUFFIX,nt.app,DIRECT
DOMAIN-SUFFIX,ntfsformac.cc,DIRECT
DOMAIN-SUFFIX,nzl09250oa.com,DIRECT
DOMAIN-SUFFIX,o8u3n4q7fe.com,DIRECT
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
DOMAIN-SUFFIX,tb4gv2cp5z.com,DIRECT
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
DOMAIN-SUFFIX,xn--w9q675dm1p7em.net,DIRECT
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
DOMAIN-SUFFIX,zdh10230lo.com,DIRECT
DOMAIN-SUFFIX,zdh11040lo.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,zyiis.net,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
```
</details>

## 🩺 规则源健康状态

<details>
<summary>展开查看各上游源健康状态（共 15 个源）</summary>

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:51:54
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:07
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:07
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:08
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:08
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:09
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:09
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
  - 成功 204 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:09
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
  - 成功 43 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:07
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf
  - 成功 43 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:08
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
  - 成功 43 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:10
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
  - 成功 11 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:10
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module
  - 成功 11 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-06 20:52:10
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
