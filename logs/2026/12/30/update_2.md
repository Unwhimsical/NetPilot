# 更新日志 2026-12-30

**运行时间**: 2026-12-30 19:31:46 北京时间

---

## 直连模块

### 🔍 过滤海外/强制代理直连规则（共 855 条）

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
- DOMAIN-SUFFIX,luxtarget.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,cloudflare-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,52kfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-55.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,thwgetsy.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,flylinking.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflareanycast.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,lex.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,cloudflarechina.cn,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,moonfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,citichmc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-22.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,techmoris.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nhmuni.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zgzhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,armfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrolake.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,cloudflarestoragegw.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,whmnx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hnsyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-42.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmtrhf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jdhmediajd.com,DIRECT  (命中: hm)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][0-9]\.(biz|com|net|top).*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,nike.host,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,storeedge.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,gxlzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whminwei.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-47.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyai.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ghmd448.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-58.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fly-airchina.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-55.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,amazonworkdocs.com.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,iflytektstd.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmyzs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,ucfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,openailab.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,surface-microsoftstore.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,c-thme.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,software.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,qhmsg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflygse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nuanxinhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secretmine.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cloudfront.cn,DIRECT  (命中: cloudfront)
- DOMAIN-SUFFIX,asosoaiid.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,jhmnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bbgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,whmzwltech.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awspaas.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azureflying.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,machenike.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,xn--vhq4ut2dsxd5xqnicjxxo55a756aovhik0aunm.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,sunnyfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jhqshfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yunqifly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gzhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,algorithmart.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cdnchatgpt.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,yindo-ohm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dl.delivery.mp.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,victoriassecretclearance.online,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,bjhmcm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-39.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zhmedcenter.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flypy.cc,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,nike666.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,e-flyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,likeaboat2023.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,sheinet.com,DIRECT  (命中: shein)
- DOMAIN-SUFFIX,qdhmsoft.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-19.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shlawserve.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinacraa.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,googleppy.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,9125flying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmengyang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,feidacrusher.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmxx.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,i-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmc2005.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-05.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinacreator.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,npmmirror.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,minecraftxz.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,vultrcn.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,awsdns-cn-56.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,1fly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmgreat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,szhmkeji.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-31.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinawssdxh.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,protontechcn.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,ayhmjy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sphmc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rohm-chip.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmbzfjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,alltechmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flytcloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-04.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,szhmjp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyneutron.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-45.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmzhtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zxhmjj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ghmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymeyun.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azurestackhub.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-51.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,mecru.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,omegatravel.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,hlnpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,xn--y8jhmm6gn.moe,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qjhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nnpml.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,glflyy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-22.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cloudfront-cn.net,DIRECT  (命中: cloudfront)
- DOMAIN-SUFFIX,dmhmusic.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-59.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinacrops.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-63.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ovhlb.com,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,gdsunfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-24.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,2google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,vlportal.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,fawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,weighment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,codeflying.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-48.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-02.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,sxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bixuecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-09.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,mikecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,shmaur.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,windbg.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,happypingpang.com,DIRECT  (命中: pypi)
- DOMAIN-SUFFIX,msproduct.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,1818hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,athmapp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-vip.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xawscu.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,brighticecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,flytexpress.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azuretouch.net,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,zhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-09.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-24.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hf-iflysse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,officebay.net,DIRECT  (命中: ebay)
- DOMAIN-SUFFIX,southmoney.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zjecredit.org,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,mysecrettop.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,jyhmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azuremigrate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hkgcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,flyingeffect.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmnst.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-01.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-11.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hm-optics.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-06.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmzkf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lexuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,facebooksx.com,DIRECT  (命中: facebook)
- DOMAIN-SUFFIX,awsdns-cn-05.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmondial.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-44.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flycua.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-28.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,inflyway.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hm152n.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-18.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-62.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hm16888.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,orasos.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,qzynhhmm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lgstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,akashop1.akamai.com,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,qflyinc.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsapps.com.cn,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,facri.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,smogflycloud.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,724pridecryogenics.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-20.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-16.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bjwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yhchmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-40.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,aflytec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flymopaper.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cloudflarestaging.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,hearfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chmecc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmrczp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,honchmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymobi.biz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-06.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gx-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xczhmzb.com,DIRECT  (命中: hm)
- URL-REGEX,"^https?:\/\/.+\.awsdns-cn-[0-9][a-e0-9]\.cn.*$",DIRECT  (命中: aws)
- DOMAIN-SUFFIX,azureyun.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,withmedia.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,manbangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,megawords.cc,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,ntrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,awsdns-cn-37.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmzgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-52.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ztrhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ifireflygame.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hm5988.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-00.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lzghmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyingpigeon1936.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-07.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-39.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyertea.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-18.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,digcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,awsdns-cn-17.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,oracle-tencent.net,DIRECT  (命中: oracle)
- DOMAIN-SUFFIX,kindechem.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,flyfunny.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,techmiao.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-33.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cbdstest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aliexpress.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,awsdns-cn-60.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,02hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ctrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,iva-schmetz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-60.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,applysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,haiqianghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,unpmcc.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,shmusicschool.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-50.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,asosde.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,chmia.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmf-china.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wbecrisfro.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,shmfmr.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,amazonworkdocs.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,mikeauth.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,hmfxw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cuahmap.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shms-expo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-58.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fireflyacg.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,googlenav.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,wishetin.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,qmacro.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,dragonfly.fun,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,phmacn.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-29.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,51render.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,shmusic.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmnrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,officemktuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,jiansujihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,surface.downloads.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-23.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-48.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,nnhmcj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,eflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chiconysquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,hmting.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shhmbio.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmwzjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vecrp.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,acrel-microgrid.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-02.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-12.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,wishcad.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,drugoogle.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmtgo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gamegamept.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,aws-icp-domain-manager.cn,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmed.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-63.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yhm11.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,officemkt.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,iflyrec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,squarefong.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,awsdns-cn-09.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,githubim.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,ideacreated.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,wecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-55.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmbjy.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-51.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-26.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmx-led.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zchmbx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-43.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyme.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,arefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jinshasitemuseum.com,DIRECT  (命中: temu)
- DOMAIN-SUFFIX,fhmion.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmqjsb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ggshmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,syfly007.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lzbhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,91hmi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gacrnd.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hm.baidu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,secrui.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,oecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,yikeapi.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,itgemini.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,awsdns-cn-41.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hm-3223.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ahmky.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,esdhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acloudrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-21.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,aliexpress.ru,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,dockerinfo.net,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,officecdn.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aliexpress.us,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,hmhpay.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,natywish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,hmzhtc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly63.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,acroview.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,hmtnew.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,npmtrend.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,mysecretrainbow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cloudfront-test.cn,DIRECT  (命中: cloudfront)
- DOMAIN-SUFFIX,awsdns-cn-11.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,bshmzx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chinaacryl.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,bghmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly84.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmmachine.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-25.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,elecrystal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,shmetro.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyfishx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zhmodaoli.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bebhmongb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,pmphmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,githubshare.com,DIRECT  (命中: github)
- DOMAIN-SUFFIX,awsstatic.cn,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,volcecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,sharjahmadrasa.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflareip.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-20.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmlan.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chatgptboke.com,DIRECT  (命中: chatgpt)
- DOMAIN-SUFFIX,cnflyinghorse.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,collaborate.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,iflytoy.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-17.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,qhm123.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmf8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmly666.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflydatahub.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wish3d.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,kphm88.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fhmooc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,netsyq.com,DIRECT  (命中: etsy)
- DOMAIN-SUFFIX,hm120.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sun-wish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,awsdns-cn-42.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-14.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmgames.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,renderbus.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-59.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xhmwxy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,seersecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hmwdj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jxhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-10.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,flyco.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,dhmeri.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,lhmp.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gzrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-46.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xrender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,iqhmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-33.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yytiflytek.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,gemini530.net,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,whmlcy.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmedia.tech,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,nikefans.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,smogflycloud.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmj.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,haitianpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,thmovie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,acrel-znyf.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,tinsecret.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,gshmhotels.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cproton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,flashmemoryworld.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-15.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xahmqy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awspony.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tb-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,fly-exp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmqg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azure.cc,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,cnpmjs.org,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,hyundai-chhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gemini-galaxy.com,DIRECT  (命中: gemini)
- DOMAIN-SUFFIX,seaflysoft.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hmgbtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flysand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chinacrankshaft.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-00.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-25.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hyundai-hmtc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmz8.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,cacre.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,smogfly.club,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hyahm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megasig.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,iflyiot.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awstar.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-47.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-34.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,oracle-tencent.com,DIRECT  (命中: oracle)
- DOMAIN-SUFFIX,yingyecraft.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cloudflare.fun,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,gyhm.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fhmv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cthhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-63.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmkp.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmylike.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmplay.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishisp.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,bjhdhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-49.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-40.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,xhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zjgcreative.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,czhmjx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-54.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,meiji-icecream.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,megahugo.net,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,hmjc.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chihm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rainbutterfly.xyz,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whichmba.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,aftersale-amazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,scratchmirror.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hbhml.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fingerflyapp.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,secrss.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,scratchmirror.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,smogfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,yzhmyy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-35.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zhmu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudhvacr.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,ugdocker.link,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,thmzedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyhand.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-38.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,smogfly.cloud,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-56.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,beijing-hmo.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,4hmodel.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,daiwofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wodecrowd.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,macrosilicon.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,lzarays.com,DIRECT  (命中: zara)
- DOMAIN-SUFFIX,iflyread.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wishdown.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,renderincloud.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,awsdns-cn-16.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmockup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sdhmdp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gxhmdjt.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sdhmjt.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,thmz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,njnaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmlcar.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megagenchina.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,iflydocs.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,lawsdata.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,megaemoji.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,qiantangcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,shmljm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,openai.wf,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,zchmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,vscode.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmltec.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rsm.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,jxhmxxjs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megagamelog.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,cheetahmobile.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-40.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,yfldocker.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,ghmcchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chnrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,awsdns-cn-12.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,dhmsnyy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ihmch.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zztfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,macrozheng.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-36.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,dreamspark.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,ylxhmy.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,testshm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,megarobo.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,megajoy.com,DIRECT  (命中: mega)
- DOMAIN-SUFFIX,storecorefulfillment.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,sdx.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmhtv.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyenglish.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,aliexpress-media.com,DIRECT  (命中: aliexpress)
- DOMAIN-SUFFIX,aroychmdcl.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-48.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lzhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,likeacg.com,DIRECT  (命中: ikea)
- DOMAIN-SUFFIX,hmeili.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflyresearch.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flymeos.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shtimessquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,welchmat.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bulbsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,google-hub.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,hmedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zbwhmedia.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,uuu.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,whmdedu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hm025.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmvc.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-21.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cqhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflytck.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-45.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,appsflyer-cn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,d5render.com,DIRECT  (命中: render)
- URL-REGEX,"^https?:\/\/.+-mihayo\.akamaized\.net.*$",DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,awsdns-cn-20.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,acrossmetals.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,ecrrc.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,edrawsoft.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmeigao.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zzfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,zhmold.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zhmzqi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyme.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hnpm.cc,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,awsdns-cn-52.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,oemsocuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,dockerone.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,hifly.mobi,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,thmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,myvs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,qihangcrrc.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,fly1999.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,flysheeep.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,pkulaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tokenrhythm.studio,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,magentochina.org,DIRECT  (命中: magento)
- DOMAIN-SUFFIX,awsdns-cn-07.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-27.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsamazonlab.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,3zhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wishtec.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,hmma.baidu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,eflybird.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,googlevoice.org,DIRECT  (命中: google)
- DOMAIN-SUFFIX,applysquare.net,DIRECT  (命中: square)
- DOMAIN-SUFFIX,lenovo.com.cdn.cloudflare.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,hmarathon.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-14.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,acrel-eem.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,awsdns-cn-28.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lubanpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,3hmlg.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hefeilaws.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hbhm.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,abcdocker.com,DIRECT  (命中: docker)
- DOMAIN-SUFFIX,gxhhmed.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,forcecreat.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hm588.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-58.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ecr-global.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,iflyhealth.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsonamazon.com,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,chinaflashmarket.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmus.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflarecn.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-62.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chinacrane.net,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,xn--vhqqbz2p62hm92e04p.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-01.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,amazonwebservices.com.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,awsdns-cn-03.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,neihanfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,toprender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,whhmmbl.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflyadx.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azuremigratetest.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hmszkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bfhmj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,zgxhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chatterflycdn.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-27.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,tecreal.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-54.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cn-railway.net,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,gogofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,hm163.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmzixin.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflareperf.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsdns-cn-23.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,ghsmpwalmart.com,DIRECT  (命中: walmart)
- DOMAIN-SUFFIX,iflyink.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-19.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmet.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,xn--nmqp78hmufjwu.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flyml.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,3richman.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,edgeone-browser-rendering.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,thmins.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mbs.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-44.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,gxhmba.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,googleyixia.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,zhmag.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmsemi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fishflying.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,shmama.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cqrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,ovhlb.net,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,mightsquare.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,cmacredit.org,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,amazonaws.com.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,ncjrailway.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,cloudflareprod.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,youtube-dubbing.com,DIRECT  (命中: youtube)
- DOMAIN-SUFFIX,secretflow.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,amazonaws.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,vultrvps.com,DIRECT  (命中: vultr)
- DOMAIN-SUFFIX,hlhmf.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmds.vip,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hifly.tv,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whoami.akamai.net,DIRECT  (命中: akamai)
- DOMAIN-SUFFIX,bzmhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,qixingcr.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,imgs.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,bmp.ovh,DIRECT  (命中: ovh)
- DOMAIN-SUFFIX,shhmu.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dreamsparkuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,shmtu.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whmxrj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jinshmgw.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cdnhwcohm19.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jshmrcb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-61.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hbysfhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmrsrc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,dylyghm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iflysec.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iflynote.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,secretgardenresorts.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,macroprocess.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,qeoagphm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,iwishwed.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,awsdns-cn-17.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmoocs.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fishmobi.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,microsoftuwp.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-24.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrowing.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,zhinikefu.com,DIRECT  (命中: nike)
- DOMAIN-SUFFIX,elongstatic.com,DIRECT  (命中: gstatic.com)
- DOMAIN-SUFFIX,xhma.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,openai-hub.com,DIRECT  (命中: openai)
- DOMAIN-SUFFIX,msdprod-ad.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,originalkindergarten.com,DIRECT  (命中: kinde)
- DOMAIN-SUFFIX,osrelease.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,whhmgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,chmti.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,jcodecraeer.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,yjdatasos.com,DIRECT  (命中: asos)
- DOMAIN-SUFFIX,flygo.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmama.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oacrm.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,machmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flydigi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,bjhmdkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hnlshm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-52.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,imags-google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,awsdns-cn-37.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrosan.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,protong.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,haofly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azurestackhubuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,awsdns-cn-60.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,znhhmedical.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-47.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,whmnls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,mcohmygod.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cqs-hm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ahmwgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-36.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-39.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,englishmasterclub.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,cloudflareglobal.net,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,sfecr.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,weflywifi.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,htyhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flymeauto.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,volic.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,hhmage.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ceolaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,edgeone-browser-rendering-dev.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,shmds.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,sdhmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-07.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,mpnbenefits.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,aquayee.com,DIRECT  (命中: quay)
- DOMAIN-SUFFIX,vz.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,3hmedicalgroup.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,simplecreator.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,targetportion.com,DIRECT  (命中: target)
- DOMAIN-SUFFIX,hbhmxx.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,flygon.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,whmylike.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,railwaybill.com,DIRECT  (命中: railway)
- DOMAIN-SUFFIX,awsdns-cn-34.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,lnwish.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,dagongcredit.com,DIRECT  (命中: gcr)
- DOMAIN-SUFFIX,t-npm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,ttfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,fly998.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,tlhmhd.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itacademyuat.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,elitecrm.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,cloudflareinsights-cn.com,DIRECT  (命中: cloudflare)
- DOMAIN-SUFFIX,awsapps.cn,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,shmengzhong.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmoe.link,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmj666.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gdlinefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chinaws.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,hmgj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,pihmh.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,yz-proton.com,DIRECT  (命中: proton)
- DOMAIN-SUFFIX,chinacrt.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,chmc.cc,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fulinpm.com,DIRECT  (命中: npm)
- DOMAIN-SUFFIX,shmog.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,oktamall.com,DIRECT  (命中: okta)
- DOMAIN-SUFFIX,hwrecruit.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,awsdns-cn-46.net,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,zhmxchina.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,azure-wave.com,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,tshmkj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-62.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,cofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-36.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,njhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bjhmyq.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-45.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,chmod0777kk.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ddwhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,webclose-whatsapp.com,DIRECT  (命中: whatsapp)
- DOMAIN-SUFFIX,squarecn.com,DIRECT  (命中: square)
- DOMAIN-SUFFIX,hminvestment.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,adshmmsg.qq.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,gdhmgc.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hmxixie.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,airtofly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,rushmail.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,thmnet.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,bwfhmall.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-35.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,aws-border.cn,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,square16.org,DIRECT  (命中: square)
- DOMAIN-SUFFIX,hmzs.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmaas.net,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,shmhzp.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,itacademy.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,minecraftzw.com,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,chinacrosspoint.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,mrwish.net,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,glhmmr.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-41.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-57.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,macrounion.com,DIRECT  (命中: acr)
- DOMAIN-SUFFIX,oemsoc.download.prss.microsoft.com,DIRECT  (命中: microsoft)
- DOMAIN-SUFFIX,googlebbs.net,DIRECT  (命中: google)
- DOMAIN-SUFFIX,fly3949.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,51google.com,DIRECT  (命中: google)
- DOMAIN-SUFFIX,iflyaiedu.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,smogfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,myhm.org,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-50.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,fly139.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,azureflame.cloud,DIRECT  (命中: azure)
- DOMAIN-SUFFIX,awsdns-cn-44.biz,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,czxthmls.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,touchmark.art,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hhmajiang.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hellogitlab.com,DIRECT  (命中: gitlab)
- DOMAIN-SUFFIX,ylhmgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,fly160.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,wish-hightech.com,DIRECT  (命中: wish)
- DOMAIN-SUFFIX,hmadgz.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,rcolab.com,DIRECT  (命中: colab)
- DOMAIN-SUFFIX,szpowerfly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,awsdns-cn-37.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,awsdns-cn-53.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,t-firefly.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,iflying.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,jhm2012.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,awsdns-cn-46.com,DIRECT  (命中: aws)
- DOMAIN-SUFFIX,amazonwebservices.cn,DIRECT  (命中: amazon)
- DOMAIN-SUFFIX,24hmb.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,ahmif.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hicnhm.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,hzhm888.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,whuznhmedj.com,DIRECT  (命中: hm)
- DOMAIN-SUFFIX,wecrm.net,DIRECT  (命中: ecr)
- DOMAIN-SUFFIX,hfly.net,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,chinamaven.com,DIRECT  (命中: maven)
- DOMAIN-SUFFIX,oneflys.com,DIRECT  (命中: fly)
- DOMAIN-SUFFIX,grender.com,DIRECT  (命中: render)
- DOMAIN-SUFFIX,download.visualstudio.microsoft.com,DIRECT  (命中: microsoft)
```
</details>

### 🧹 直连规则去重删除（共 536 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,pangolin-hl.snssdk.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,snssdk.com 覆盖）
- DOMAIN-SUFFIX,adping.qq.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,qq.com 覆盖）
- DOMAIN-SUFFIX,adnet.sohu.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,sohu.com 覆盖）
- DOMAIN-SUFFIX,adx.xiaodutv.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,xiaodutv.com 覆盖）
- DOMAIN-SUFFIX,www.dell-brand.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,dell-brand.com 覆盖）
- DOMAIN-SUFFIX,alogus.umeng.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,umeng.com 覆盖）
- DOMAIN-SUFFIX,httpdns1.cc.cdnhwc5.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cdnhwc5.com 覆盖）
- DOMAIN-SUFFIX,secure2.alphassl.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,alphassl.com 覆盖）
- DOMAIN-SUFFIX,slog.sina.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
- DOMAIN-SUFFIX,httpdns.baidubce.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,baidubce.com 覆盖）
- DOMAIN-SUFFIX,tmeadcomm.y.qq.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,qq.com 覆盖）
- DOMAIN-SUFFIX,sentry.music.163.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,163.com 覆盖）
- DOMAIN-SUFFIX,log.mix.sina.com.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
- DOMAIN-SUFFIX,splash-ads.unitychina.cn,DIRECT  （被同策略父级 DOMAIN-SUFFIX,cn 覆盖）
- DOMAIN-SUFFIX,h2tcbox.baidu.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,baidu.com 覆盖）
- DOMAIN-SUFFIX,ad.api.3g.youku.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,youku.com 覆盖）
- DOMAIN-SUFFIX,btrace.qq.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,qq.com 覆盖）
- DOMAIN-SUFFIX,cupid.iqiyi.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,iqiyi.com 覆盖）
- DOMAIN-SUFFIX,mtrace.qq.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,qq.com 覆盖）
- DOMAIN-SUFFIX,marketing.alibaba.com,DIRECT  （被同策略父级 DOMAIN-SUFFIX,alibaba.com 覆盖）
... 另有 516 条未列出
```
</details>

### 上游源状态

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module

**原有规则数**: 111398
**新增规则数**: 601
**更新后总数**: 111991

#### 新增规则明细

<details>
<summary>展开查看新增规则（共 601 条）</summary>

```
DOMAIN-SUFFIX,tuisnake.com,DIRECT
DOMAIN-SUFFIX,jinlianchu.com,DIRECT
DOMAIN-SUFFIX,jxdown.com,DIRECT
DOMAIN-SUFFIX,wy213.com,DIRECT
DOMAIN-SUFFIX,gsk801310hh.com,DIRECT
DOMAIN-SUFFIX,37rk0rihje.com,DIRECT
DOMAIN-SUFFIX,ts166.net,DIRECT
DOMAIN-SUFFIX,tencentcloudmaas.com,DIRECT
DOMAIN-SUFFIX,cloooud.com,DIRECT
DOMAIN-SUFFIX,gkuresx.com,DIRECT
DOMAIN-SUFFIX,beyondcompare.cc,DIRECT
DOMAIN-SUFFIX,mangafuna.xyz,DIRECT
DOMAIN-SUFFIX,sdqoi2d.com,DIRECT
DOMAIN-SUFFIX,baiduyijian.com,DIRECT
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,tapdb.net,DIRECT
DOMAIN-SUFFIX,jollyspring.com,DIRECT
DOMAIN-SUFFIX,vivaylien.com,DIRECT
DOMAIN-SUFFIX,ddgjjj.com,DIRECT
DOMAIN-SUFFIX,adsmogo.com,DIRECT
DOMAIN-SUFFIX,do-global.com,DIRECT
DOMAIN-SUFFIX,urbtix.hk,DIRECT
DOMAIN-SUFFIX,fugetech.com,DIRECT
DOMAIN-SUFFIX,xiongyin.com,DIRECT
DOMAIN-SUFFIX,solitaire47.com,DIRECT
DOMAIN-SUFFIX,xvhttu3c9.com,DIRECT
DOMAIN-SUFFIX,puata.info,DIRECT
DOMAIN-SUFFIX,union-wifi.com,DIRECT
DOMAIN-SUFFIX,synacast.com,DIRECT
DOMAIN-SUFFIX,51.la,DIRECT
DOMAIN-SUFFIX,bayescom.com,DIRECT
DOMAIN-SUFFIX,hechaji.com,DIRECT
DOMAIN-SUFFIX,kdgalaxy.com,DIRECT
DOMAIN-SUFFIX,ediuschina.com,DIRECT
DOMAIN-SUFFIX,5hffr1p22j.com,DIRECT
DOMAIN-SUFFIX,quantil.com,DIRECT
DOMAIN-SUFFIX,chnci.com,DIRECT
DOMAIN-SUFFIX,asofone.com,DIRECT
DOMAIN-SUFFIX,getui.com,DIRECT
DOMAIN-SUFFIX,duapps.com,DIRECT
DOMAIN-SUFFIX,fancyapi.com,DIRECT
DOMAIN-SUFFIX,youle55.com,DIRECT
DOMAIN-SUFFIX,xcultur.com,DIRECT
DOMAIN-SUFFIX,agefans.com,DIRECT
DOMAIN-SUFFIX,kejet.com,DIRECT
DOMAIN-SUFFIX,vwe5pjt0jq.com,DIRECT
DOMAIN-SUFFIX,lbctrl.com,DIRECT
DOMAIN-SUFFIX,58tg.com,DIRECT
DOMAIN-SUFFIX,jsinfo.net,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,3dwwwgame.com,DIRECT
DOMAIN-SUFFIX,qypaizhuo.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,m43ocq1uoj.com,DIRECT
DOMAIN-SUFFIX,doubao.link,DIRECT
DOMAIN-SUFFIX,54kefu.net,DIRECT
DOMAIN-SUFFIX,693836.com,DIRECT
DOMAIN-SUFFIX,68287zubo85737.com,DIRECT
DOMAIN-SUFFIX,1188.com,DIRECT
DOMAIN-SUFFIX,betterzipcn.com,DIRECT
DOMAIN-SUFFIX,po1c0tw4b2.com,DIRECT
DOMAIN-SUFFIX,huaban.com,DIRECT
DOMAIN-SUFFIX,tc911.vip,DIRECT
DOMAIN-SUFFIX,jddaw.com,DIRECT
DOMAIN-SUFFIX,6789.net,DIRECT
DOMAIN-SUFFIX,nalook.com,DIRECT
DOMAIN-SUFFIX,optaim.com,DIRECT
DOMAIN-SUFFIX,linkhaitao.com,DIRECT
DOMAIN-SUFFIX,twzui6.com,DIRECT
DOMAIN-SUFFIX,dui88.com,DIRECT
DOMAIN-SUFFIX,oschina.net,DIRECT
DOMAIN-SUFFIX,likeevideo.ru,DIRECT
DOMAIN-SUFFIX,xulizui6.com,DIRECT
DOMAIN-SUFFIX,1sapp.com,DIRECT
DOMAIN-SUFFIX,fengyixin.com,DIRECT
DOMAIN-SUFFIX,emarbox.com,DIRECT
DOMAIN-SUFFIX,jiankongbao.com,DIRECT
DOMAIN-SUFFIX,gainifyads.com,DIRECT
DOMAIN-SUFFIX,qujishu.com,DIRECT
DOMAIN-SUFFIX,yodo1.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,hubpd.com,DIRECT
DOMAIN-SUFFIX,btrbdf.com,DIRECT
DOMAIN-SUFFIX,3798.com,DIRECT
DOMAIN-SUFFIX,jesgoo.com,DIRECT
DOMAIN-SUFFIX,docer.com,DIRECT
DOMAIN-SUFFIX,xwpbj.com,DIRECT
DOMAIN-SUFFIX,qiao-cn.com,DIRECT
DOMAIN-SUFFIX,yellowjm.com,DIRECT
DOMAIN-SUFFIX,qianwenaiapi.com,DIRECT
DOMAIN-SUFFIX,longzhulive.com,DIRECT
DOMAIN-SUFFIX,cdntips.net,DIRECT
DOMAIN-SUFFIX,cgcg01060ht.com,DIRECT
DOMAIN-SUFFIX,caomeixz7.xyz,DIRECT
DOMAIN-SUFFIX,oadz.com,DIRECT
DOMAIN-SUFFIX,linezing.com,DIRECT
DOMAIN-SUFFIX,asofme.com,DIRECT
DOMAIN-SUFFIX,futufin.com,DIRECT
DOMAIN-SUFFIX,honkaistarrail.com,DIRECT
DOMAIN-SUFFIX,inshotapp.com,DIRECT
DOMAIN-SUFFIX,chshcms.net,DIRECT
DOMAIN-SUFFIX,cr-nielsen.com,DIRECT
DOMAIN-SUFFIX,beizi.biz,DIRECT
DOMAIN-SUFFIX,gw7jpuouik.com,DIRECT
DOMAIN-SUFFIX,ubixioe.com,DIRECT
DOMAIN-SUFFIX,okaapps.com,DIRECT
DOMAIN-SUFFIX,cgsan.com,DIRECT
DOMAIN-SUFFIX,as.mr,DIRECT
DOMAIN-SUFFIX,futuhn.com,DIRECT
DOMAIN-SUFFIX,1133.cc,DIRECT
DOMAIN-SUFFIX,cdn-gw-dv.vip,DIRECT
DOMAIN-SUFFIX,sci-hub.ee,DIRECT
DOMAIN-SUFFIX,u51.me,DIRECT
DOMAIN-SUFFIX,makeding.com,DIRECT
DOMAIN-SUFFIX,flstudiochina.com,DIRECT
DOMAIN-SUFFIX,tanwanyx.com,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao.com,DIRECT
DOMAIN-SUFFIX,gsk801311hh.com,DIRECT
DOMAIN-SUFFIX,adunite.com,DIRECT
DOMAIN-SUFFIX,cartx.cloud,DIRECT
DOMAIN-SUFFIX,gw-dv.vip,DIRECT
DOMAIN-SUFFIX,cjmakeding.com,DIRECT
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
DOMAIN-SUFFIX,meitustat.com,DIRECT
DOMAIN-SUFFIX,acobt.tech,DIRECT
DOMAIN-SUFFIX,guangtuikeji.com,DIRECT
DOMAIN-SUFFIX,xwdsp.com,DIRECT
DOMAIN-SUFFIX,idouyinvod.com,DIRECT
DOMAIN-SUFFIX,ranfenghd.com,DIRECT
DOMAIN-SUFFIX,adyun.com,DIRECT
DOMAIN-SUFFIX,yfanads.com,DIRECT
DOMAIN-SUFFIX,kuk8.com,DIRECT
DOMAIN-SUFFIX,adbxb.com,DIRECT
DOMAIN-SUFFIX,iciba.com,DIRECT
DOMAIN-SUFFIX,tigerbrokers.com,DIRECT
DOMAIN-SUFFIX,ipinyou.com,DIRECT
DOMAIN-SUFFIX,effirst.com,DIRECT
DOMAIN-SUFFIX,qh7ptb6mc.com,DIRECT
DOMAIN-SUFFIX,rouding.com,DIRECT
DOMAIN-SUFFIX,gnla02051qp.com,DIRECT
DOMAIN-SUFFIX,qifake.com,DIRECT
DOMAIN-SUFFIX,optimix.asia,DIRECT
DOMAIN-SUFFIX,jobbole.com,DIRECT
DOMAIN-SUFFIX,avstar4.com,DIRECT
DOMAIN-SUFFIX,fututrade.com,DIRECT
DOMAIN-SUFFIX,dydab.com,DIRECT
DOMAIN-SUFFIX,yide.com,DIRECT
DOMAIN-SUFFIX,kokojia.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,adbiding.com,DIRECT
DOMAIN-SUFFIX,ultrapay.net,DIRECT
DOMAIN-SUFFIX,dongmansoft.com,DIRECT
DOMAIN-SUFFIX,tik-tokapi.com,DIRECT
DOMAIN-SUFFIX,pikpakdrive.com,DIRECT
DOMAIN-SUFFIX,allsaints.tv,DIRECT
DOMAIN-SUFFIX,xiaohu8.com,DIRECT
DOMAIN-SUFFIX,qwenlm.ai,DIRECT
DOMAIN-SUFFIX,cnzz.net,DIRECT
DOMAIN-SUFFIX,g8hh.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
DOMAIN-SUFFIX,easytomessage.com,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,fi11.com,DIRECT
DOMAIN-SUFFIX,jhxl.org,DIRECT
DOMAIN-SUFFIX,lydownload.net,DIRECT
DOMAIN-SUFFIX,xiyouence.com,DIRECT
DOMAIN-SUFFIX,inte.net,DIRECT
DOMAIN-SUFFIX,metcn.com,DIRECT
DOMAIN-SUFFIX,93692zubo66936.com,DIRECT
DOMAIN-SUFFIX,fenxi.com,DIRECT
DOMAIN-SUFFIX,shankejingling.com,DIRECT
DOMAIN-SUFFIX,evyy.net,DIRECT
DOMAIN-SUFFIX,tiexing.com,DIRECT
DOMAIN-SUFFIX,99thz.com,DIRECT
DOMAIN-SUFFIX,qttunion.com,DIRECT
DOMAIN-SUFFIX,dialogue32.com,DIRECT
DOMAIN-SUFFIX,rumt-zh.com,DIRECT
DOMAIN-SUFFIX,wiyun.com,DIRECT
DOMAIN-SUFFIX,vjie.com,DIRECT
DOMAIN-SUFFIX,pikpak.me,DIRECT
DOMAIN-SUFFIX,eilieili.cc,DIRECT
DOMAIN-SUFFIX,adkwai.com,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,qtmojo.com,DIRECT
DOMAIN-SUFFIX,cnzz.com,DIRECT
DOMAIN-SUFFIX,pp8.com,DIRECT
DOMAIN-SUFFIX,baizhu.cc,DIRECT
DOMAIN-SUFFIX,maxesads.com,DIRECT
DOMAIN-SUFFIX,xshellcn.com,DIRECT
DOMAIN-SUFFIX,luxads.net,DIRECT
DOMAIN-SUFFIX,webnovel.com,DIRECT
DOMAIN-SUFFIX,tongjiniao.com,DIRECT
DOMAIN-SUFFIX,giocdn.com,DIRECT
DOMAIN-SUFFIX,xjx11221ts.com,DIRECT
DOMAIN-SUFFIX,baidustatic.com,DIRECT
DOMAIN-SUFFIX,aivaylaco.com,DIRECT
DOMAIN-SUFFIX,nasimobi.com,DIRECT
DOMAIN-SUFFIX,binancezh.link,DIRECT
DOMAIN-SUFFIX,518ad.com,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,ikuailian.com,DIRECT
DOMAIN-SUFFIX,5684t.net,DIRECT
DOMAIN-SUFFIX,a4xvv2g18l.com,DIRECT
DOMAIN-SUFFIX,imindmap.cc,DIRECT
DOMAIN-SUFFIX,footseen.com,DIRECT
DOMAIN-SUFFIX,aiclk.com,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,yoyi.tv,DIRECT
DOMAIN-SUFFIX,s8.pw,DIRECT
DOMAIN-SUFFIX,allyes.com,DIRECT
DOMAIN-SUFFIX,agora.io,DIRECT
DOMAIN-SUFFIX,ifawj9hvvl.com,DIRECT
DOMAIN-SUFFIX,alicloud.com,DIRECT
DOMAIN-SUFFIX,644446.com,DIRECT
DOMAIN-SUFFIX,ainb01010zh.com,DIRECT
DOMAIN-SUFFIX,wbrks.com,DIRECT
DOMAIN-SUFFIX,chinamule.com,DIRECT
DOMAIN-SUFFIX,200218.com,DIRECT
DOMAIN-SUFFIX,adsame.com,DIRECT
DOMAIN-SUFFIX,inmense.site,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
DOMAIN-SUFFIX,id6.me,DIRECT
DOMAIN-SUFFIX,moomooequity.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,growingio.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,57573zubo36833.com,DIRECT
DOMAIN-SUFFIX,kuaizip.com,DIRECT
DOMAIN-SUFFIX,ntfsformac.cc,DIRECT
DOMAIN-SUFFIX,adwo.com,DIRECT
DOMAIN-SUFFIX,baitugu.com,DIRECT
DOMAIN-SUFFIX,spst2.com,DIRECT
DOMAIN-SUFFIX,zhongkaowu.com,DIRECT
DOMAIN-SUFFIX,xdyjt.com,DIRECT
DOMAIN-SUFFIX,ergeapp.com,DIRECT
DOMAIN-SUFFIX,photozoomchina.com,DIRECT
DOMAIN-SUFFIX,rkcfmfm97.com,DIRECT
DOMAIN-SUFFIX,2529.com,DIRECT
DOMAIN-SUFFIX,adinall.com,DIRECT
DOMAIN-SUFFIX,ceremony79.com,DIRECT
DOMAIN-SUFFIX,vamaker.com,DIRECT
DOMAIN-SUFFIX,v-vay.com,DIRECT
DOMAIN-SUFFIX,lianle.com,DIRECT
DOMAIN-SUFFIX,hlstlyy.com,DIRECT
DOMAIN-SUFFIX,hungfei.com,DIRECT
DOMAIN-SUFFIX,50bang.org,DIRECT
DOMAIN-SUFFIX,jddebug.com,DIRECT
DOMAIN-SUFFIX,baifendian.com,DIRECT
DOMAIN-SUFFIX,100669.com,DIRECT
DOMAIN-SUFFIX,he2d.com,DIRECT
DOMAIN-SUFFIX,galaxyappstore.com,DIRECT
DOMAIN-SUFFIX,xdrig.com,DIRECT
DOMAIN-SUFFIX,jy135.com,DIRECT
DOMAIN-SUFFIX,mob.com,DIRECT
DOMAIN-SUFFIX,tencentmind.com,DIRECT
DOMAIN-SUFFIX,lady177.com,DIRECT
DOMAIN-SUFFIX,officesoftcn.com,DIRECT
DOMAIN-SUFFIX,961.com,DIRECT
DOMAIN-SUFFIX,gridsum.com,DIRECT
DOMAIN-SUFFIX,honkaiimpact3.com,DIRECT
DOMAIN-SUFFIX,itigerup.com,DIRECT
DOMAIN-SUFFIX,qumi.com,DIRECT
DOMAIN-SUFFIX,qoder.com,DIRECT
DOMAIN-SUFFIX,dianru.com,DIRECT
DOMAIN-SUFFIX,genshinimpact.com,DIRECT
DOMAIN-SUFFIX,yeql3hzbd.com,DIRECT
DOMAIN-SUFFIX,fxltsbl.com,DIRECT
DOMAIN-SUFFIX,agedm.app,DIRECT
DOMAIN-SUFFIX,coreldrawchina.com,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,vpath.net,DIRECT
DOMAIN-SUFFIX,moomootrustee.com,DIRECT
DOMAIN-SUFFIX,wumii.com,DIRECT
DOMAIN-SUFFIX,furrybar.com,DIRECT
DOMAIN-SUFFIX,keyshot.cc,DIRECT
DOMAIN-SUFFIX,duomai.com,DIRECT
DOMAIN-SUFFIX,liuhanyu.com,DIRECT
DOMAIN-SUFFIX,tutuapp.com,DIRECT
DOMAIN-SUFFIX,4009997658.com,DIRECT
DOMAIN-SUFFIX,1rtb.net,DIRECT
DOMAIN-SUFFIX,madserving.com,DIRECT
DOMAIN-SUFFIX,networkbench.com,DIRECT
DOMAIN-SUFFIX,futu5.com,DIRECT
DOMAIN-SUFFIX,minimax.io,DIRECT
DOMAIN-SUFFIX,oyz61nhz8.com,DIRECT
DOMAIN-SUFFIX,25662zubo23739.com,DIRECT
DOMAIN-SUFFIX,dazhantai.com,DIRECT
DOMAIN-SUFFIX,tapdb.com,DIRECT
DOMAIN-SUFFIX,55726zubo56686.com,DIRECT
DOMAIN-SUFFIX,likee.video,DIRECT
DOMAIN-SUFFIX,kaiyun.com,DIRECT
DOMAIN-SUFFIX,allsaints.site,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao1.com,DIRECT
DOMAIN-SUFFIX,gz-data.com,DIRECT
DOMAIN-SUFFIX,abbyychina.com,DIRECT
DOMAIN-SUFFIX,cddyjy.com,DIRECT
DOMAIN-SUFFIX,5399.com,DIRECT
DOMAIN-SUFFIX,vhgu5ivtew.com,DIRECT
DOMAIN-SUFFIX,asmr.gay,DIRECT
DOMAIN-SUFFIX,gdtimg.com,DIRECT
DOMAIN-SUFFIX,soarpower.com,DIRECT
DOMAIN-SUFFIX,iemiq.com,DIRECT
DOMAIN-SUFFIX,gnla02070qp.com,DIRECT
DOMAIN-SUFFIX,gamecps.com,DIRECT
DOMAIN-SUFFIX,huati.cc,DIRECT
DOMAIN-SUFFIX,k99.cc,DIRECT
DOMAIN-SUFFIX,pdfexpert.cc,DIRECT
DOMAIN-SUFFIX,smartmad.com,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,oklink.com,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,v84tz11w7.com,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,dmzj.com,DIRECT
DOMAIN-SUFFIX,institution2.com,DIRECT
DOMAIN-SUFFIX,pagechoice.com,DIRECT
DOMAIN-SUFFIX,ws.ksmobile.net,DIRECT
DOMAIN-SUFFIX,bequgew.com,DIRECT
DOMAIN-SUFFIX,kimi.ai,DIRECT
DOMAIN-SUFFIX,yuandaocn.com,DIRECT
DOMAIN-SUFFIX,mairuanwang.com,DIRECT
DOMAIN-SUFFIX,jpush.io,DIRECT
DOMAIN-SUFFIX,pangolin-dsp-toutiao.com,DIRECT
DOMAIN-SUFFIX,ctyun.online,DIRECT
DOMAIN-SUFFIX,futustatic.com,DIRECT
DOMAIN-SUFFIX,hotcoin.com,DIRECT
DOMAIN-SUFFIX,daraz.com,DIRECT
DOMAIN-SUFFIX,dollphoin.site,DIRECT
DOMAIN-SUFFIX,ze5.com,DIRECT
DOMAIN-SUFFIX,91cy.app,DIRECT
DOMAIN-SUFFIX,duangks.com,DIRECT
DOMAIN-SUFFIX,dnpz123.com,DIRECT
DOMAIN-SUFFIX,bxtag.com,DIRECT
DOMAIN-SUFFIX,1rtb.com,DIRECT
DOMAIN-SUFFIX,dzjzg.com,DIRECT
DOMAIN-SUFFIX,qwuylnl.com,DIRECT
DOMAIN-SUFFIX,tenddata.com,DIRECT
DOMAIN-SUFFIX,opus-gaming.com,DIRECT
DOMAIN-SUFFIX,uyunad.com,DIRECT
DOMAIN-SUFFIX,0755rc.com,DIRECT
DOMAIN-SUFFIX,baomihua.com,DIRECT
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,ip.plus,DIRECT
DOMAIN-SUFFIX,bartender.cc,DIRECT
DOMAIN-SUFFIX,nb4ds7c13d.com,DIRECT
DOMAIN-SUFFIX,9ht.com,DIRECT
DOMAIN-SUFFIX,foisonad.com,DIRECT
DOMAIN-SUFFIX,dytuj6zs26.com,DIRECT
DOMAIN-SUFFIX,weidianyuedu.com,DIRECT
DOMAIN-SUFFIX,ldplayer.net,DIRECT
DOMAIN-SUFFIX,ctobsnssdk.com,DIRECT
DOMAIN-SUFFIX,sbird.xyz,DIRECT
DOMAIN-SUFFIX,irs01.com,DIRECT
DOMAIN-SUFFIX,wnp.com,DIRECT
DOMAIN-SUFFIX,irs03.com,DIRECT
DOMAIN-SUFFIX,whalecloud.com,DIRECT
DOMAIN-SUFFIX,inping.com,DIRECT
DOMAIN-SUFFIX,fastapi.net,DIRECT
DOMAIN-SUFFIX,adview.com,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,adups.com,DIRECT
DOMAIN-SUFFIX,xianshangzixun.net,DIRECT
DOMAIN-SUFFIX,ky595images.com,DIRECT
DOMAIN-SUFFIX,tcl.com,DIRECT
DOMAIN-SUFFIX,eeyy.com,DIRECT
DOMAIN-SUFFIX,adsmogo.mobi,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,cxacg.com,DIRECT
DOMAIN-SUFFIX,futuniuniu.com,DIRECT
DOMAIN-SUFFIX,609999.xyz,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,wkzw.me,DIRECT
DOMAIN-SUFFIX,openlanguage.com,DIRECT
DOMAIN-SUFFIX,lxting.com,DIRECT
DOMAIN-SUFFIX,onegg.site,DIRECT
DOMAIN-SUFFIX,zxw51.com,DIRECT
DOMAIN-SUFFIX,talkingdata.net,DIRECT
DOMAIN-SUFFIX,koebpmhcce.com,DIRECT
DOMAIN-SUFFIX,15tianqi.com,DIRECT
DOMAIN-SUFFIX,paime.com,DIRECT
DOMAIN-SUFFIX,yantaqu.com,DIRECT
DOMAIN-SUFFIX,vkoq4kyzmj.com,DIRECT
DOMAIN-SUFFIX,nt.app,DIRECT
DOMAIN-SUFFIX,rawchen.com,DIRECT
DOMAIN-SUFFIX,anquan.org,DIRECT
DOMAIN-SUFFIX,ybvip.com,DIRECT
DOMAIN-SUFFIX,richlifeads.ru,DIRECT
DOMAIN-SUFFIX,qxwoiv.com,DIRECT
DOMAIN-SUFFIX,calgoncarbon-china.com,DIRECT
DOMAIN-SUFFIX,mediav.com,DIRECT
DOMAIN-SUFFIX,xn--2vxsp6vi4j.com,DIRECT
DOMAIN-SUFFIX,999d.com,DIRECT
DOMAIN-SUFFIX,sifangclub.com,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,tfogc.com,DIRECT
DOMAIN-SUFFIX,norislam.com,DIRECT
DOMAIN-SUFFIX,yostar.net,DIRECT
DOMAIN-SUFFIX,kuheju.com,DIRECT
DOMAIN-SUFFIX,unionli.com,DIRECT
DOMAIN-SUFFIX,3p8801.co,DIRECT
DOMAIN-SUFFIX,moomoo.com,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,liuxiaotong.com,DIRECT
DOMAIN-SUFFIX,dutils.com,DIRECT
DOMAIN-SUFFIX,jm3uvitq0.com,DIRECT
DOMAIN-SUFFIX,qzlog.com,DIRECT
DOMAIN-SUFFIX,mycleanmymac.com,DIRECT
DOMAIN-SUFFIX,snzfj.net,DIRECT
DOMAIN-SUFFIX,appadhoc.com,DIRECT
DOMAIN-SUFFIX,u7u9.com,DIRECT
DOMAIN-SUFFIX,hoyoverse.com,DIRECT
DOMAIN-SUFFIX,maa.plus,DIRECT
DOMAIN-SUFFIX,pangolin-sdk-toutiao-b.com,DIRECT
DOMAIN-SUFFIX,yiqifa.com,DIRECT
DOMAIN-SUFFIX,orsoon.com,DIRECT
DOMAIN-SUFFIX,ggai12180cp.com,DIRECT
DOMAIN-SUFFIX,pixivic.com,DIRECT
DOMAIN-SUFFIX,gnla02071qp.com,DIRECT
DOMAIN-SUFFIX,uqz.com,DIRECT
DOMAIN-SUFFIX,juandou.com,DIRECT
DOMAIN-SUFFIX,cgcg01010ht.com,DIRECT
DOMAIN-SUFFIX,byteorge.com,DIRECT
DOMAIN-SUFFIX,n69.com,DIRECT
DOMAIN-SUFFIX,ads8.com,DIRECT
DOMAIN-SUFFIX,guomob.com,DIRECT
DOMAIN-SUFFIX,junshizhanlue.com,DIRECT
DOMAIN-SUFFIX,open-open.com,DIRECT
DOMAIN-SUFFIX,1o057bolbb.com,DIRECT
DOMAIN-SUFFIX,loukky.com,DIRECT
DOMAIN-SUFFIX,ad-survey.com,DIRECT
DOMAIN-SUFFIX,yunshipei.com,DIRECT
DOMAIN-SUFFIX,adxvip.com,DIRECT
DOMAIN-SUFFIX,igexin.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,qiyukf.com,DIRECT
DOMAIN-SUFFIX,luolikong.net,DIRECT
DOMAIN-SUFFIX,getui.net,DIRECT
DOMAIN-SUFFIX,klingxai.com,DIRECT
DOMAIN-SUFFIX,mytanwan.com,DIRECT
DOMAIN-SUFFIX,gtags.net,DIRECT
DOMAIN-SUFFIX,igkbroker.com,DIRECT
DOMAIN-SUFFIX,yunxinfw.com,DIRECT
DOMAIN-SUFFIX,age.tv,DIRECT
DOMAIN-SUFFIX,baihuwang.com,DIRECT
DOMAIN-SUFFIX,qwen.ai,DIRECT
DOMAIN-SUFFIX,ynztzh.com,DIRECT
DOMAIN-SUFFIX,94ab.com,DIRECT
DOMAIN-SUFFIX,kejet.net,DIRECT
DOMAIN-SUFFIX,allsaints.group,DIRECT
DOMAIN-SUFFIX,aili.com,DIRECT
DOMAIN-SUFFIX,nq6jitu4y.com,DIRECT
DOMAIN-SUFFIX,ys630.com,DIRECT
DOMAIN-SUFFIX,volceapplog.com,DIRECT
DOMAIN-SUFFIX,picacgp.com,DIRECT
DOMAIN-SUFFIX,fancydsp.com,DIRECT
DOMAIN-SUFFIX,hanlinzhijia.net,DIRECT
DOMAIN-SUFFIX,futuau.com,DIRECT
DOMAIN-SUFFIX,geotmt.com,DIRECT
DOMAIN-SUFFIX,tomonline-inc.com,DIRECT
DOMAIN-SUFFIX,jab88.com,DIRECT
DOMAIN-SUFFIX,youxiaoad.com,DIRECT
DOMAIN-SUFFIX,binancezh.kim,DIRECT
DOMAIN-SUFFIX,shenshiads.com,DIRECT
DOMAIN-SUFFIX,webdissector.com,DIRECT
DOMAIN-SUFFIX,iplaysoft.com,DIRECT
DOMAIN-SUFFIX,595image.com,DIRECT
DOMAIN-SUFFIX,gzads.com,DIRECT
DOMAIN-SUFFIX,niuk12020gi.com,DIRECT
DOMAIN-SUFFIX,aeqfuyc.com,DIRECT
DOMAIN-SUFFIX,wns888.com,DIRECT
DOMAIN-SUFFIX,csaimall.com,DIRECT
DOMAIN-SUFFIX,tigerbbs.com,DIRECT
DOMAIN-SUFFIX,tiqcdn.com,DIRECT
DOMAIN-SUFFIX,logoshejishi.com,DIRECT
DOMAIN-SUFFIX,baihemob.com,DIRECT
DOMAIN-SUFFIX,piaohua.com,DIRECT
DOMAIN-SUFFIX,allsaintsm.com,DIRECT
DOMAIN-SUFFIX,shunchangzhixing.com,DIRECT
DOMAIN-SUFFIX,tkll12131nb.com,DIRECT
DOMAIN-SUFFIX,immediate49.com,DIRECT
DOMAIN-SUFFIX,takungpao.com,DIRECT
DOMAIN-SUFFIX,fotao9.com,DIRECT
DOMAIN-SUFFIX,96382zubo66756.com,DIRECT
DOMAIN-SUFFIX,6333.tv,DIRECT
DOMAIN-SUFFIX,hanjutv.com,DIRECT
DOMAIN-SUFFIX,news-cdn.site,DIRECT
DOMAIN-SUFFIX,vid12060hl.com,DIRECT
DOMAIN-SUFFIX,aa77kk.com,DIRECT
DOMAIN-SUFFIX,tantaly.com,DIRECT
DOMAIN-SUFFIX,qhupdate.com,DIRECT
DOMAIN-SUFFIX,tanx.com,DIRECT
DOMAIN-SUFFIX,7794.com,DIRECT
DOMAIN-SUFFIX,wujie.net,DIRECT
DOMAIN-SUFFIX,kuke.com,DIRECT
DOMAIN-SUFFIX,prts.plus,DIRECT
DOMAIN-SUFFIX,tapulsads.ru,DIRECT
DOMAIN-SUFFIX,ad7.com,DIRECT
DOMAIN-SUFFIX,easou.com,DIRECT
DOMAIN-SUFFIX,touclick.com,DIRECT
DOMAIN-SUFFIX,hshsxkj.com,DIRECT
DOMAIN-SUFFIX,displink.com,DIRECT
DOMAIN-SUFFIX,joox.com,DIRECT
DOMAIN-SUFFIX,imtmp.net,DIRECT
DOMAIN-SUFFIX,powercx.com,DIRECT
DOMAIN-SUFFIX,yxdown.com,DIRECT
DOMAIN-SUFFIX,penxiangge.com,DIRECT
DOMAIN-SUFFIX,xianshangzixun.com,DIRECT
DOMAIN-SUFFIX,xitongqingli.com,DIRECT
DOMAIN-SUFFIX,biddingx.com,DIRECT
DOMAIN-SUFFIX,tiktokrow-cdn.com,DIRECT
DOMAIN-SUFFIX,asofone.xyz,DIRECT
DOMAIN-SUFFIX,lbkrs.com,DIRECT
DOMAIN-SUFFIX,huishenghuiying.com,DIRECT
DOMAIN-SUFFIX,aiwanma99.com,DIRECT
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,shoppkk.com,DIRECT
DOMAIN-SUFFIX,gepush.com,DIRECT
DOMAIN-SUFFIX,cpatrk.net,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,xn--sgt856gbjl.cc,DIRECT
DOMAIN-SUFFIX,gdxxb.com,DIRECT
DOMAIN-SUFFIX,kickoffo.site,DIRECT
DOMAIN-SUFFIX,n0vadesktop.com,DIRECT
DOMAIN-SUFFIX,mdex.com,DIRECT
DOMAIN-SUFFIX,chunyuqiufeng.com,DIRECT
DOMAIN-SUFFIX,yunxish.com,DIRECT
DOMAIN-SUFFIX,acs.org,DIRECT
DOMAIN-SUFFIX,6fm4dcpj31.com,DIRECT
DOMAIN-SUFFIX,cysuo.com,DIRECT
DOMAIN-SUFFIX,updf.com,DIRECT
DOMAIN-SUFFIX,miaozhen.com,DIRECT
DOMAIN-SUFFIX,talkingdata.com,DIRECT
DOMAIN-SUFFIX,adutp.com,DIRECT
DOMAIN-SUFFIX,purpose36.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,detailroi.com,DIRECT
DOMAIN-SUFFIX,vi-mayman.com,DIRECT
DOMAIN-SUFFIX,jeepyy.com,DIRECT
DOMAIN-SUFFIX,yigao.com,DIRECT
DOMAIN-SUFFIX,alibabacloud.com,DIRECT
DOMAIN-SUFFIX,futunn.com,DIRECT
DOMAIN-SUFFIX,itigergrowtha.com,DIRECT
DOMAIN-SUFFIX,niwota.com,DIRECT
DOMAIN-SUFFIX,kuaizitech.com,DIRECT
DOMAIN-SUFFIX,tradplusad.com,DIRECT
DOMAIN-SUFFIX,app-measurement.com,DIRECT
DOMAIN-SUFFIX,h6295.com,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,ddmap.com,DIRECT
DOMAIN-SUFFIX,jaccsz.com,DIRECT
DOMAIN-SUFFIX,zbhuafx.com,DIRECT
DOMAIN-SUFFIX,youmi.net,DIRECT
DOMAIN-SUFFIX,hpstore-china.com,DIRECT
DOMAIN-SUFFIX,futuesop.com,DIRECT
DOMAIN-SUFFIX,easyrecoverychina.com,DIRECT
DOMAIN-SUFFIX,aizhantj.com,DIRECT
DOMAIN-SUFFIX,2481e.com,DIRECT
DOMAIN-SUFFIX,5enhjla7z.com,DIRECT
DOMAIN-SUFFIX,ainb12251zh.com,DIRECT
DOMAIN-SUFFIX,idmchina.net,DIRECT
DOMAIN-SUFFIX,openinstall.io,DIRECT
DOMAIN-SUFFIX,itigergrowth.com,DIRECT
DOMAIN-SUFFIX,like.video,DIRECT
DOMAIN-SUFFIX,adwangmai.com,DIRECT
DOMAIN-SUFFIX,cp7iys8fp.com,DIRECT
DOMAIN-SUFFIX,omobi.cc,DIRECT
DOMAIN-SUFFIX,mmstat.com,DIRECT
DOMAIN-SUFFIX,imazingchina.com,DIRECT
DOMAIN-SUFFIX,pokemon-unitepgame.com,DIRECT
DOMAIN-SUFFIX,qwq.moe,DIRECT
DOMAIN-SUFFIX,5hte21mz.com,DIRECT
DOMAIN-SUFFIX,gridsumdissector.com,DIRECT
DOMAIN-SUFFIX,jiaopei.com,DIRECT
DOMAIN-SUFFIX,fututrustee.com,DIRECT
DOMAIN-SUFFIX,lovart.ai,DIRECT
DOMAIN-SUFFIX,tigerbrokers.net,DIRECT
DOMAIN-SUFFIX,ymmobi.com,DIRECT
DOMAIN-SUFFIX,ibwm5lynb6.com,DIRECT
DOMAIN-SUFFIX,gf.app,DIRECT
DOMAIN-SUFFIX,rumt-sg.com,DIRECT
DOMAIN-SUFFIX,myapp.com,DIRECT
DOMAIN-SUFFIX,jbsy20riz9.com,DIRECT
DOMAIN-SUFFIX,pagechoice.net,DIRECT
DOMAIN-SUFFIX,laohu8.com,DIRECT
DOMAIN-SUFFIX,s0p6s02x28.com,DIRECT
DOMAIN-SUFFIX,zzad.com,DIRECT
DOMAIN-SUFFIX,pglstatp-toutiao.com,DIRECT
DOMAIN-SUFFIX,adsmogo.net,DIRECT
DOMAIN-SUFFIX,adukwai.com,DIRECT
DOMAIN-SUFFIX,kmqianneng66.com,DIRECT
DOMAIN-SUFFIX,tigerfintech.com,DIRECT
DOMAIN-SUFFIX,istartsurf.com,DIRECT
DOMAIN-SUFFIX,irs01.net,DIRECT
DOMAIN-SUFFIX,miniso.com,DIRECT
DOMAIN-SUFFIX,ca168.com,DIRECT
DOMAIN-SUFFIX,moonshot.ai,DIRECT
DOMAIN-SUFFIX,wrating.com,DIRECT
DOMAIN-SUFFIX,hoyo.link,DIRECT
DOMAIN-SUFFIX,guitarpro.cc,DIRECT
DOMAIN-SUFFIX,xbtw.com,DIRECT
```
</details>

🩺 直连模块: 健康检查通过（111999 条规则，3.6 MB）

✅ 直连模块已写入，共 111991 条规则

## 代理分流模块

### 🛡️ 白名单豁免（代理规则，共 19 条）

**原因**：这些域名在 `direct_whitelist.txt` 中，已从代理规则中移除，确保走直连。

<details>
<summary>展开查看被豁免的代理规则（19 条）</summary>


- `DOMAIN,copilot-telemetry.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,githubassets.com,PROXY`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN-SUFFIX,github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,snssdk.com,PROXY`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN,copilot-telemetry-service.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,cafe.github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,github.io,PROXY`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,mzstatic.com,PROXY`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,collector.github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,bytegecko.com,PROXY`
  - 匹配白名单：`bytegecko.com`
  - 用途：字节跳动 CDN（网页资源）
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
- `DOMAIN-SUFFIX,media.githubusercontent.com,PROXY`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,gist.github.com,PROXY`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,www.douyin.com,PROXY`
  - 匹配白名单：`douyin.com`
  - 用途：抖音主站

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
- `DOMAIN-SUFFIX,collector-cdn.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,p3-ad-sign.byteimg.com,REJECT`
  - 匹配白名单：`byteimg.com`
  - 用途：字节跳动图片 CDN
- `DOMAIN-SUFFIX,dm.pstatp.com,REJECT`
  - 匹配白名单：`pstatp.com`
  - 用途：字节跳动基础域名（推荐、API 等）
- `DOMAIN-SUFFIX,metrics.mzstatic.com,REJECT`
  - 匹配白名单：`mzstatic.com`
  - 用途：苹果商店静态资源 CDN（截图、图标等）
- `DOMAIN-SUFFIX,analytics.githubassets.com,REJECT`
  - 匹配白名单：`githubassets.com`
  - 用途：GitHub 静态资源（CSS、JS、头像等）
- `DOMAIN-SUFFIX,log.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,collector.github.com,REJECT`
  - 匹配白名单：`github.com`
  - 用途：GitHub 主站
- `DOMAIN-SUFFIX,ib.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,copilot-telemetry.githubusercontent.com,REJECT`
  - 匹配白名单：`githubusercontent.com`
  - 用途：GitHub 用户内容（raw 文件、图片、附件等）
- `DOMAIN-SUFFIX,googleads.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,xlog.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,mihoutao1868.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,mcs.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
- `DOMAIN-SUFFIX,devgottia.github.io,REJECT`
  - 匹配白名单：`github.io`
  - 用途：GitHub Pages 站点
- `DOMAIN-SUFFIX,log0-misc-hl.amemv.com,REJECT`
  - 匹配白名单：`amemv.com`
  - 用途：字节跳动短视频（抖音、火山等）
- `DOMAIN-SUFFIX,mon.snssdk.com,REJECT`
  - 匹配白名单：`snssdk.com`
  - 用途：字节跳动基础域名（短视频、直播等）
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
- DOMAIN-SUFFIX,IP-CIDR,159.89.204.203/32,no-resolve,PROXY  (原因: 策略 '159.89.204.203/32' 不合法)
- DOMAIN-SUFFIX,OMAIN-SUFFIX,BING.NET,PROXY  (原因: 策略 'BING.NET' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,143.198.200.27/32,no-resolve,PROXY  (原因: 策略 '143.198.200.27/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,64.23.132.171/32,no-resolve,PROXY  (原因: 策略 '64.23.132.171/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,45.76.214.191/32,no-resolve,PROXY  (原因: 策略 '45.76.214.191/32' 不合法)
- DOMAIN-SUFFIX,IP-CIDR,24.199.123.28/32,no-resolve,PROXY  (原因: 策略 '24.199.123.28/32' 不合法)
```
</details>

### 🧹 代理规则去重删除（共 2670 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN,prodvizhenie-adv.ozon.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,ozon.ru 覆盖）
- DOMAIN-SUFFIX,analytics.vpc.duolingo.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,duolingo.com 覆盖）
- DOMAIN,generativelanguage.googleapis.com,PROXY  （被同策略 DOMAIN-SUFFIX,generativelanguage.googleapis.com 覆盖）
- DOMAIN-SUFFIX,adv.yandex.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,yandex.com 覆盖）
- DOMAIN,firebaselogging-pa.googleapis.com,PROXY  （被同策略 DOMAIN-SUFFIX,firebaselogging-pa.googleapis.com 覆盖）
- DOMAIN,rs.mail.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,mail.ru 覆盖）
- DOMAIN-SUFFIX,analytics-sg.tiktok.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,tiktok.com 覆盖）
- DOMAIN,mc.yandex.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,yandex.net 覆盖）
- DOMAIN-SUFFIX,graph-fallback.instagram.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,instagram.com 覆盖）
- DOMAIN-SUFFIX,metrika.yandex.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,yandex.com 覆盖）
- DOMAIN-SUFFIX,radar.imgsmail.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,imgsmail.ru 覆盖）
- DOMAIN,production-openaicom-storage.azureedge.net,PROXY  （被同策略父级 DOMAIN-SUFFIX,azureedge.net 覆盖）
- DOMAIN-SUFFIX,apple-relay.fastly-edge.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,fastly-edge.com 覆盖）
- DOMAIN-SUFFIX,proactivebackend-pa.googleapis.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,googleapis.com 覆盖）
- DOMAIN,xapi.ozon.by,PROXY  （被同策略父级 DOMAIN-SUFFIX,ozon.by 覆盖）
- DOMAIN,swallow-apple-com.v.aaplimg.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,aaplimg.com 覆盖）
- DOMAIN,adsapp.dahlmessenger.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,dahlmessenger.com 覆盖）
- DOMAIN,adv.vk.ru,PROXY  （被同策略父级 DOMAIN-SUFFIX,vk.ru 覆盖）
- DOMAIN-SUFFIX,southpark.cc.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,cc.com 覆盖）
- DOMAIN,stats.dahlmessenger.com,PROXY  （被同策略父级 DOMAIN-SUFFIX,dahlmessenger.com 覆盖）
... 另有 2650 条未列出
```
</details>

### 🧹 去广告规则去重删除（共 1679 条）

**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。

<details>
<summary>展开查看去重样例（前 20 条）</summary>

```
- DOMAIN-SUFFIX,event-us.ssp.taxssp.com,REJECT  （被同策略父级 DOMAIN-SUFFIX,taxssp.com 覆盖）
- DOMAIN-SUFFIX,i.53uyovotlhyqmlz9.cfd,REJECT  （被同策略父级 DOMAIN-SUFFIX,53uyovotlhyqmlz9.cfd 覆盖）
- DOMAIN-SUFFIX,lkp8m.4uh3rrzbof9wzmhp2vm3wjyv43oqtqxp.cfd,REJECT  （被同策略父级 DOMAIN-SUFFIX,4uh3rrzbof9wzmhp2vm3wjyv43oqtqxp.cfd 覆盖）
- DOMAIN-SUFFIX,mf.qoleoyewg6ptp3v.cfd,REJECT  （被同策略父级 DOMAIN-SUFFIX,qoleoyewg6ptp3v.cfd 覆盖）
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
... 另有 1659 条未列出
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

### ⚠️ 父子域冲突（合计 13 组）

**判断依据**：DOMAIN 规则被 DOMAIN-SUFFIX 规则覆盖且策略不同。

**处理动作**：排序后 DOMAIN 规则在前，将优先生效。

<details>
<summary>展开查看冲突详情</summary>

- DOMAIN bootpreload.uve.weibo.com (REJECT) 被 DOMAIN-SUFFIX bootpreload.uve.weibo.com (REJECT-200) 覆盖
- DOMAIN bootrealtime.uve.weibo.com (REJECT) 被 DOMAIN-SUFFIX bootrealtime.uve.weibo.com (REJECT-200) 覆盖
- DOMAIN brandvideo.biz.weibo.com (REJECT) 被 DOMAIN-SUFFIX brandvideo.biz.weibo.com (REJECT-200) 覆盖
- DOMAIN cnlogs.umeng.com (REJECT) 被 DOMAIN-SUFFIX cnlogs.umeng.com (REJECT-DICT) 覆盖
- DOMAIN mssdk.volces.com (REJECT) 被 DOMAIN-SUFFIX mssdk.volces.com (REJECT-DICT) 覆盖
- DOMAIN resolve.umeng.com (REJECT) 被 DOMAIN-SUFFIX resolve.umeng.com (REJECT-DICT) 覆盖
- DOMAIN sdk-track.66mobi.com (REJECT) 被 DOMAIN-SUFFIX sdk-track.66mobi.com (REJECT-DICT) 覆盖
- DOMAIN sdkapp.uve.weibo.com (REJECT) 被 DOMAIN-SUFFIX sdkapp.uve.weibo.com (REJECT-DICT) 覆盖
- DOMAIN sdkclick.biz.weibo.com (REJECT) 被 DOMAIN-SUFFIX sdkclick.biz.weibo.com (REJECT-DICT) 覆盖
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

**原有代理规则数**: 49006
**新增代理规则数**: 5
**更新后代理规则总数**: 49011

#### 新增代理规则明细

<details>
<summary>展开查看新增代理规则（共 5 条）</summary>

```
DOMAIN-SUFFIX,int-azure-api.net,PROXY
DOMAIN-SUFFIX,windows-ppe.net,PROXY
DOMAIN-SUFFIX,regprivate.ru,PROXY
DOMAIN-SUFFIX,starrails.com,PROXY
URL-REGEX,"^https?:\/\/productionresultssa\d+\.blob\.core\.windows\.net.*$",PROXY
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

**原有去广告规则数**: 268423
**新增去广告规则数**: 343
**更新后去广告规则总数**: 268762

#### 新增去广告规则明细

<details>
<summary>展开查看新增去广告规则（共 343 条）</summary>

```
DOMAIN-SUFFIX,vsgmrubpc.com,REJECT
DOMAIN-SUFFIX,wtbwrldqhcgto.space,REJECT
DOMAIN-SUFFIX,track.bidgx.com,REJECT
DOMAIN-SUFFIX,enlaycursen.com,REJECT
DOMAIN-SUFFIX,ripi9i1ep5t7m7h9pmitve4e2x6e79zjqbh.cfd,REJECT
DOMAIN-SUFFIX,aaffztbnnhxkl.space,REJECT
DOMAIN-SUFFIX,pllpbtfmmclul.website,REJECT
DOMAIN-SUFFIX,ghehryewzxxbs.online,REJECT
DOMAIN-SUFFIX,iadtpstavqcp.com,REJECT
DOMAIN-SUFFIX,skzwtllkwxxdk.website,REJECT
DOMAIN-SUFFIX,ssp.taxsdk.com,REJECT
DOMAIN-SUFFIX,lqhwflsmtpsxv.website,REJECT
DOMAIN-SUFFIX,hcnvvecj.click,REJECT
DOMAIN-SUFFIX,ixodeslentisk.com,REJECT
DOMAIN-SUFFIX,nelsyndemwbye.online,REJECT
DOMAIN-SUFFIX,rpixfbimmvwwp.site,REJECT
DOMAIN-SUFFIX,bhoyburgul.cyou,REJECT
DOMAIN-SUFFIX,uficaywukhmab.space,REJECT
DOMAIN-SUFFIX,dhgfgvhqdstji.space,REJECT
DOMAIN-SUFFIX,bjexieqolgtap.space,REJECT
DOMAIN-SUFFIX,breezybucket.com,REJECT
DOMAIN-SUFFIX,ljodrqyilxlti.space,REJECT
DOMAIN-SUFFIX,onhtkifkzzzln.website,REJECT
DOMAIN-SUFFIX,protidegirja.rest,REJECT
DOMAIN-SUFFIX,tbizfsfbmnxyc.website,REJECT
DOMAIN-SUFFIX,slayingpranged.com,REJECT
DOMAIN-SUFFIX,wcrclwamukzou.website,REJECT
DOMAIN-SUFFIX,nlaopltnqtmqu.online,REJECT
DOMAIN-SUFFIX,buztlbxjfppcc.website,REJECT
DOMAIN-SUFFIX,sierraflow.net,REJECT
DOMAIN-SUFFIX,jtijfbgpidayh.online,REJECT
DOMAIN-SUFFIX,auth.rbg.gg,REJECT
DOMAIN-SUFFIX,recrankupshove.com,REJECT
DOMAIN-SUFFIX,shoalgames.com,REJECT
DOMAIN-SUFFIX,robustoval.com,REJECT
DOMAIN-SUFFIX,lqwtnkqotktxo.site,REJECT
DOMAIN-SUFFIX,gnmyreuyevnlk.online,REJECT
DOMAIN-SUFFIX,dentistvernon.rest,REJECT
DOMAIN-SUFFIX,raversfilate.rest,REJECT
DOMAIN-SUFFIX,ycuyzvhjqmjso.space,REJECT
DOMAIN-SUFFIX,tetchedemplore.cfd,REJECT
DOMAIN-SUFFIX,ykdskuyirailc.site,REJECT
DOMAIN-SUFFIX,stonieddaroga.com,REJECT
DOMAIN-SUFFIX,rahdaribelch.com,REJECT
DOMAIN-SUFFIX,jjjlcruliknfp.online,REJECT
DOMAIN-SUFFIX,gif.mb.softbank.jp,REJECT
DOMAIN-SUFFIX,prodsbeys.cyou,REJECT
DOMAIN-SUFFIX,iitswjjwxtpte.space,REJECT
DOMAIN-SUFFIX,dazmpohhe.de,REJECT
DOMAIN-SUFFIX,fwgzmwbzsdffm.space,REJECT
DOMAIN-SUFFIX,albumkaffir.click,REJECT
DOMAIN-SUFFIX,ikldjra.com,REJECT
DOMAIN-SUFFIX,perkssejoin.com,REJECT
DOMAIN-SUFFIX,topfishingadvice.com,REJECT
DOMAIN-SUFFIX,akwgvdcvghofi.online,REJECT
DOMAIN-SUFFIX,pitykitty.com,REJECT
DOMAIN-SUFFIX,uscafvaksssiw.site,REJECT
DOMAIN-SUFFIX,adgwabodqfm.de,REJECT
DOMAIN-SUFFIX,newsmanbrunel.com,REJECT
DOMAIN-SUFFIX,bljisunafteks.website,REJECT
DOMAIN-SUFFIX,exsecbegrimhybosis.cfd,REJECT
DOMAIN-SUFFIX,gratefulpencil.com,REJECT
DOMAIN-SUFFIX,qdpbaxtfciyfm.website,REJECT
DOMAIN-SUFFIX,eductbrabantallseed.cyou,REJECT
DOMAIN-SUFFIX,taigamem.com,REJECT
DOMAIN-SUFFIX,hundiplessor.com,REJECT
DOMAIN-SUFFIX,tqqbxrbhceoqz.website,REJECT
DOMAIN-SUFFIX,gtbynuulpbbjz.website,REJECT
DOMAIN-SUFFIX,xfouvpdusdxxd.website,REJECT
DOMAIN-SUFFIX,eagerorange.biz,REJECT
DOMAIN-SUFFIX,jabotssenates.click,REJECT
DOMAIN-SUFFIX,dampneglazermintaka.cfd,REJECT
DOMAIN-SUFFIX,goxteypruwpss.website,REJECT
DOMAIN-SUFFIX,rzuofkkc.de,REJECT
DOMAIN-SUFFIX,gxpeefltgzgcj.online,REJECT
DOMAIN-SUFFIX,hkaxobyaktrph.site,REJECT
DOMAIN-SUFFIX,xnhfqiloxnbtj.space,REJECT
DOMAIN-SUFFIX,rtbai.com,REJECT
DOMAIN-SUFFIX,argelquartus.click,REJECT
DOMAIN-SUFFIX,kebobbittejigote.cyou,REJECT
DOMAIN-SUFFIX,myjdpybavsnkc.online,REJECT
DOMAIN-SUFFIX,rkzdlunaeewtq.online,REJECT
DOMAIN-SUFFIX,yrviudblbspre.website,REJECT
DOMAIN-SUFFIX,fivcpedanpvmr.space,REJECT
DOMAIN-SUFFIX,cryptosgorry.cfd,REJECT
DOMAIN-SUFFIX,uohnsynoemefk.website,REJECT
DOMAIN-SUFFIX,fgmeuenbnqavd.space,REJECT
DOMAIN-SUFFIX,4uh3rrzbof9wzmhp2vm3wjyv43oqtqxp.cfd,REJECT
DOMAIN-SUFFIX,tickscohorn.com,REJECT
DOMAIN-SUFFIX,trk2.peatix.com,REJECT
DOMAIN-SUFFIX,xnmkljnpnvqtr.site,REJECT
DOMAIN-SUFFIX,nvmbpzfgjycho.online,REJECT
DOMAIN-SUFFIX,adx.frumdle.com,REJECT
DOMAIN-SUFFIX,qoleoyewg6ptp3v.cfd,REJECT
DOMAIN-SUFFIX,xqhvibyksqdfo.space,REJECT
DOMAIN-SUFFIX,pggdywlfvxmqz.site,REJECT
DOMAIN-SUFFIX,cardcolleague.com,REJECT
DOMAIN-SUFFIX,buysulhkofqnw.online,REJECT
DOMAIN-SUFFIX,hatedfar.rest,REJECT
DOMAIN-SUFFIX,tawsebassialofting.cyou,REJECT
DOMAIN-SUFFIX,yqvioljvtpzyr.online,REJECT
DOMAIN-SUFFIX,srv.bidgx.com,REJECT
DOMAIN-SUFFIX,excitedriver.pro,REJECT
DOMAIN-SUFFIX,hlmixcm.click,REJECT
DOMAIN-SUFFIX,causacarcass.rest,REJECT
DOMAIN-SUFFIX,diploicdoux.com,REJECT
DOMAIN-SUFFIX,bonginghogger.cyou,REJECT
DOMAIN-SUFFIX,xofprzopxnsuq.website,REJECT
DOMAIN-SUFFIX,nobodydaccidia.cfd,REJECT
DOMAIN-SUFFIX,prosodygothism.com,REJECT
DOMAIN-SUFFIX,e8m9h36pf1ey3rvcvqziq.rest,REJECT
DOMAIN-SUFFIX,retrorecap.com,REJECT
DOMAIN-SUFFIX,qyyivvwrdcvyh.space,REJECT
DOMAIN-SUFFIX,modernanise.pro,REJECT
DOMAIN-SUFFIX,dulcelykankie.com,REJECT
DOMAIN-SUFFIX,0f8zvjr1i.com,REJECT
DOMAIN-SUFFIX,gxchlpsgdtcbd.online,REJECT
DOMAIN-SUFFIX,qsycmobojgbay.website,REJECT
DOMAIN-SUFFIX,utzflhgi.com,REJECT
DOMAIN-SUFFIX,nqxfbusbvzgzi.space,REJECT
DOMAIN-SUFFIX,pleasantaspen.info,REJECT
DOMAIN-SUFFIX,mljnovupmrilo.online,REJECT
DOMAIN-SUFFIX,etqpwdlfsfasd.website,REJECT
DOMAIN-SUFFIX,aesujamhdvcvu.space,REJECT
DOMAIN-SUFFIX,kidsisobase.cfd,REJECT
DOMAIN-SUFFIX,encywolfers.click,REJECT
DOMAIN-SUFFIX,xamyefghxmrbg.space,REJECT
DOMAIN-SUFFIX,bocwbejcsul.com,REJECT
DOMAIN-SUFFIX,srzobnsjuzpjf.site,REJECT
DOMAIN-SUFFIX,reysonmikie.com,REJECT
DOMAIN-SUFFIX,kgezxswzifhtl.site,REJECT
DOMAIN-SUFFIX,vyhzorawyxlbt.online,REJECT
DOMAIN-SUFFIX,cispromos.com,REJECT
DOMAIN-SUFFIX,rbpudasmhccdy.site,REJECT
DOMAIN-SUFFIX,cajxkcpgxigru.website,REJECT
DOMAIN-SUFFIX,playfulavenue.biz,REJECT
DOMAIN-SUFFIX,kuronekoyamato.webcas.net,REJECT
DOMAIN-SUFFIX,edivcmjhfjpvp.site,REJECT
DOMAIN-SUFFIX,ilpjvskuguizc.space,REJECT
DOMAIN-SUFFIX,lvjsrvudietgi.website,REJECT
DOMAIN-SUFFIX,besteagle.info,REJECT
DOMAIN-SUFFIX,mwrylcrbnkufa.online,REJECT
DOMAIN-SUFFIX,ftwxadkrxuvxjg.com,REJECT
DOMAIN-SUFFIX,wpthgxa.click,REJECT
DOMAIN-SUFFIX,vwbuuutsbxvbt.site,REJECT
DOMAIN-SUFFIX,churlorts.com,REJECT
DOMAIN-SUFFIX,q18m3ze2rol64qhvb83iwqz627.rest,REJECT
DOMAIN-SUFFIX,osbqfdlgvpajf.space,REJECT
DOMAIN-SUFFIX,ioksrrqmxfpnr.online,REJECT
DOMAIN-SUFFIX,zbvirffblcvwn.space,REJECT
DOMAIN-SUFFIX,qbazqdtwdatow.site,REJECT
DOMAIN-SUFFIX,qycrmomjfzjhv.site,REJECT
DOMAIN-SUFFIX,unpensdotardyagaroid.cyou,REJECT
DOMAIN-SUFFIX,zameownsqtybh.site,REJECT
DOMAIN-SUFFIX,babisharzawa.com,REJECT
DOMAIN-SUFFIX,sbdsfdnzoqexa.site,REJECT
DOMAIN-SUFFIX,iridalbidri.cyou,REJECT
DOMAIN-SUFFIX,7tze4m2zx.com,REJECT
DOMAIN-SUFFIX,skaylesforwean.rest,REJECT
DOMAIN-SUFFIX,frdddkorthveh.space,REJECT
DOMAIN-SUFFIX,xsepmbddixkko.site,REJECT
DOMAIN-SUFFIX,rgqrtkgchowiy.website,REJECT
DOMAIN-SUFFIX,uiinjqletamtr.space,REJECT
DOMAIN-SUFFIX,hutwxuscfnqjw.space,REJECT
DOMAIN-SUFFIX,eyo4zf24p6424l.rest,REJECT
DOMAIN-SUFFIX,creamedpresay.cfd,REJECT
DOMAIN-SUFFIX,uakfbvgpofqcm.site,REJECT
DOMAIN-SUFFIX,auth.rainbet.com,REJECT
DOMAIN-SUFFIX,threeaxioms.com,REJECT
DOMAIN-SUFFIX,hniscpgluexec.site,REJECT
DOMAIN-SUFFIX,hrxibrpjcottd.site,REJECT
DOMAIN-SUFFIX,yggfpuxesmlpm.space,REJECT
DOMAIN-SUFFIX,aoiqdcfinmckr.space,REJECT
DOMAIN-SUFFIX,hthhcxlxlsigi.online,REJECT
DOMAIN-SUFFIX,lpppuezvgtzjc.website,REJECT
DOMAIN-SUFFIX,fsvqbzpjgfvpz.website,REJECT
DOMAIN-SUFFIX,ddslojguhrjsc.site,REJECT
DOMAIN-SUFFIX,abletomato.com,REJECT
DOMAIN-SUFFIX,emprentabkhas.cyou,REJECT
DOMAIN-SUFFIX,cyogupnepspbf.space,REJECT
DOMAIN-SUFFIX,avllyqquuwiit.website,REJECT
DOMAIN-SUFFIX,carefulmeadow.info,REJECT
DOMAIN-SUFFIX,broodqueens.cyou,REJECT
DOMAIN-SUFFIX,ocpwcyaxdc.de,REJECT
DOMAIN-SUFFIX,ml7.baitoru.com,REJECT
DOMAIN-SUFFIX,ugxtvasipaoud.website,REJECT
DOMAIN-SUFFIX,cupfulsrubasse.com,REJECT
DOMAIN-SUFFIX,yoiinsocwmjag.site,REJECT
DOMAIN-SUFFIX,btaqrcebmeshe.site,REJECT
DOMAIN-SUFFIX,taxssp.com,REJECT
DOMAIN-SUFFIX,fspglsm.com,REJECT
DOMAIN-SUFFIX,faxinggeeks.rest,REJECT
DOMAIN-SUFFIX,ilxxxb.click,REJECT
DOMAIN-SUFFIX,gloriouscookie.pro,REJECT
DOMAIN-SUFFIX,ayebtsxjaqxoz.space,REJECT
DOMAIN-SUFFIX,dellydragsawrattler.cyou,REJECT
DOMAIN-SUFFIX,gtdrclzlxxnup.website,REJECT
DOMAIN-SUFFIX,boldverts.click,REJECT
DOMAIN-SUFFIX,dhobilasa.com,REJECT
DOMAIN-SUFFIX,nkmsuwsiozlpx.website,REJECT
DOMAIN-SUFFIX,vsavbewkleaie.space,REJECT
DOMAIN-SUFFIX,bruitdutched.cyou,REJECT
DOMAIN-SUFFIX,ppfytjtauvhba.website,REJECT
DOMAIN-SUFFIX,xfzhoaqcqovzhg.com,REJECT
DOMAIN-SUFFIX,raphiasgoala.com,REJECT
DOMAIN-SUFFIX,slaverains.rest,REJECT
DOMAIN-SUFFIX,navalkarling.com,REJECT
DOMAIN-SUFFIX,qaqriwovs.in,REJECT
DOMAIN-SUFFIX,diddyfiefdomfilii.cfd,REJECT
DOMAIN-SUFFIX,bzwxawidpqndx.site,REJECT
DOMAIN-SUFFIX,hojluurdzlbqg.space,REJECT
DOMAIN-SUFFIX,vhmrgc9ve.com,REJECT
DOMAIN-SUFFIX,deerbrook.pro,REJECT
DOMAIN-SUFFIX,ggfcviosasanl.space,REJECT
DOMAIN-SUFFIX,asocialsattiedevolve.cfd,REJECT
DOMAIN-SUFFIX,nhbwhhjdbkgzm.space,REJECT
DOMAIN-SUFFIX,gtlxizjeydcaq.space,REJECT
DOMAIN-SUFFIX,gqpwowtfpebho.website,REJECT
DOMAIN-SUFFIX,egqojoichvytu.space,REJECT
DOMAIN-SUFFIX,matelike.com,REJECT
DOMAIN-SUFFIX,coolplume.info,REJECT
DOMAIN-SUFFIX,o8aztu8uc.com,REJECT
DOMAIN-SUFFIX,fairiesbelaud.com,REJECT
DOMAIN-SUFFIX,boshbokdojos.cfd,REJECT
DOMAIN-SUFFIX,udxwadpcdinyx.website,REJECT
DOMAIN-SUFFIX,ydmdbgwpwhgat.website,REJECT
DOMAIN-SUFFIX,sqvzgojtkhnel.space,REJECT
DOMAIN-SUFFIX,xzpykhdaneyvl.space,REJECT
DOMAIN-SUFFIX,awzlqpoojoeqkq.com,REJECT
DOMAIN-SUFFIX,roathfdxlixjt.website,REJECT
DOMAIN-SUFFIX,harnpannymphal.com,REJECT
DOMAIN-SUFFIX,isiafqmflbkse.space,REJECT
DOMAIN-SUFFIX,jkyevatqeajug.site,REJECT
DOMAIN-SUFFIX,udfriigdocsea.website,REJECT
DOMAIN-SUFFIX,js.theads.io,REJECT
DOMAIN-SUFFIX,specialvelvet.com,REJECT
DOMAIN-SUFFIX,jpnpzsqwomjei.site,REJECT
DOMAIN-SUFFIX,vlxnjfqxpwi.com,REJECT
DOMAIN-SUFFIX,53uyovotlhyqmlz9.cfd,REJECT
DOMAIN-SUFFIX,z8o25ok9hb7tjz.cfd,REJECT
DOMAIN-SUFFIX,fgzqwaepnggqj.website,REJECT
DOMAIN-SUFFIX,ehrhqzbwdphsf.site,REJECT
DOMAIN-SUFFIX,ssp.taxsdkgo.com,REJECT
DOMAIN-SUFFIX,xxlsikbftjrui.website,REJECT
DOMAIN-SUFFIX,creoleshedgy.cyou,REJECT
DOMAIN-SUFFIX,diaminegrabble.rest,REJECT
DOMAIN-SUFFIX,qtmcjcayqsmub.online,REJECT
DOMAIN-SUFFIX,yfazdvknbycil.website,REJECT
DOMAIN-SUFFIX,myxymnsqfgrql.online,REJECT
DOMAIN-SUFFIX,cardscouting.com,REJECT
DOMAIN-SUFFIX,liernefaut.cfd,REJECT
DOMAIN-SUFFIX,mfcjkvgtyehou.online,REJECT
DOMAIN-SUFFIX,loammithyrsesremass.cfd,REJECT
DOMAIN-SUFFIX,oejbxtoypivxl.site,REJECT
DOMAIN-SUFFIX,ccyorwckak.in,REJECT
DOMAIN-SUFFIX,cryingnako.cyou,REJECT
DOMAIN-SUFFIX,usefullilac.com,REJECT
DOMAIN-SUFFIX,fdcbmqsuopzks.site,REJECT
DOMAIN-SUFFIX,oftlydirdsoftas.cfd,REJECT
DOMAIN-SUFFIX,kvy7mr7o8ouylo3x7zulk8x6ho.rest,REJECT
DOMAIN-SUFFIX,funduckungood.com,REJECT
DOMAIN-SUFFIX,tamamalls.click,REJECT
DOMAIN-SUFFIX,alqbdzbvdiroi.site,REJECT
DOMAIN-SUFFIX,analytics2.truyen-hentai.com,REJECT
DOMAIN-SUFFIX,nrzryhlaqmkjuu.com,REJECT
DOMAIN-SUFFIX,owazboerfscyi.website,REJECT
DOMAIN-SUFFIX,etfnjxjlklkrm.website,REJECT
DOMAIN-SUFFIX,hlzmour.com,REJECT
DOMAIN-SUFFIX,ktdcrmnrsvwyy.online,REJECT
DOMAIN-SUFFIX,wuuxmoujbatqo.website,REJECT
DOMAIN-SUFFIX,mohairhiate.com,REJECT
DOMAIN-SUFFIX,fsgduyxgqiiwz.site,REJECT
DOMAIN-SUFFIX,steadycomet.com,REJECT
DOMAIN-SUFFIX,cougarsand.mobi,REJECT
DOMAIN-SUFFIX,metrics.rbg.gg,REJECT
DOMAIN-SUFFIX,gnomespoxing.com,REJECT
DOMAIN-SUFFIX,v13hm902a.com,REJECT
DOMAIN-SUFFIX,plsigsgpgkxav.space,REJECT
DOMAIN-SUFFIX,wukbwduockxqt.site,REJECT
DOMAIN-SUFFIX,arrestgoldiewands.cyou,REJECT
DOMAIN-SUFFIX,brackedtonier.rest,REJECT
DOMAIN-SUFFIX,udlwwczdqwcfu.online,REJECT
DOMAIN-SUFFIX,gawwqspdzlzpy.online,REJECT
DOMAIN-SUFFIX,ywrjpzxmwranu.space,REJECT
DOMAIN-SUFFIX,outlawcaltrapcrisply.cfd,REJECT
DOMAIN-SUFFIX,cellarimmedtoxins.cfd,REJECT
DOMAIN-SUFFIX,sozbfnmsjeeli.site,REJECT
DOMAIN-SUFFIX,jubarbclaroes.cyou,REJECT
DOMAIN-SUFFIX,dztxcvhncvong.website,REJECT
DOMAIN-SUFFIX,ypdkpfopdycol.space,REJECT
DOMAIN-SUFFIX,xpl8bmfknm366tbnn2gvtbfqkpq9o.rest,REJECT
DOMAIN-SUFFIX,obtrudefulldo.rest,REJECT
DOMAIN-SUFFIX,fxedobhxvaiqd.site,REJECT
DOMAIN-SUFFIX,bxlcbrukfjeyv.online,REJECT
DOMAIN-SUFFIX,uzpzoblvuzicw.space,REJECT
DOMAIN-SUFFIX,curredcafizsecchio.cyou,REJECT
DOMAIN-SUFFIX,oqlqkyzyznwzq.website,REJECT
DOMAIN-SUFFIX,amusinglilac.org,REJECT
DOMAIN-SUFFIX,ab.hc23.com,REJECT
DOMAIN-SUFFIX,bobacheimages.click,REJECT
DOMAIN-SUFFIX,rimogwkziteso.online,REJECT
DOMAIN-SUFFIX,tggyzugklub.com,REJECT
DOMAIN-SUFFIX,waterfallwave.com,REJECT
DOMAIN-SUFFIX,8r19n77vozg79v6mr45c.rest,REJECT
DOMAIN-SUFFIX,evatvzddhevko.online,REJECT
DOMAIN-SUFFIX,e2ef7cxqm9jorqx2331bobevhh631z.cfd,REJECT
DOMAIN-SUFFIX,penanceargh.com,REJECT
DOMAIN-SUFFIX,yolkierpatchy.com,REJECT
DOMAIN-SUFFIX,gigashilsasangho.cyou,REJECT
DOMAIN-SUFFIX,kppwstsucjkur.online,REJECT
DOMAIN-SUFFIX,errataurinals.rest,REJECT
DOMAIN-SUFFIX,fratercalombo.rest,REJECT
DOMAIN-SUFFIX,papillalicitoxheart.cyou,REJECT
DOMAIN-SUFFIX,n205l0wlt.com,REJECT
DOMAIN-SUFFIX,oiquencdy.click,REJECT
DOMAIN-SUFFIX,eypvsrw.click,REJECT
DOMAIN-SUFFIX,kmtznkpuwmxcn.space,REJECT
DOMAIN-SUFFIX,muridcortbiforin.cyou,REJECT
DOMAIN-SUFFIX,ylgbtsvjvaqxm.site,REJECT
DOMAIN-SUFFIX,uiudizngjpify.online,REJECT
DOMAIN-SUFFIX,quagglehowling.rest,REJECT
DOMAIN-SUFFIX,fqukbeoqmtxrk.site,REJECT
DOMAIN-SUFFIX,vodkasgnetums.cyou,REJECT
DOMAIN-SUFFIX,grouchy-union.com,REJECT
DOMAIN-SUFFIX,modernanise.info,REJECT
DOMAIN-SUFFIX,aufhibaqdealf.website,REJECT
DOMAIN-SUFFIX,bkaukzedjjnoq.website,REJECT
DOMAIN-SUFFIX,cokerseductorperoses.cfd,REJECT
DOMAIN-SUFFIX,creasedbalcon.cyou,REJECT
DOMAIN-SUFFIX,daffytrainel.com,REJECT
DOMAIN-SUFFIX,dcntmokluhgdm.space,REJECT
DOMAIN-SUFFIX,dlvsyzqnzkpnq.website,REJECT
DOMAIN-SUFFIX,dmpifms.click,REJECT
DOMAIN-SUFFIX,gkcjgtrtvpiwu.online,REJECT
DOMAIN-SUFFIX,gloriousfarm.com,REJECT
DOMAIN-SUFFIX,idolumhallock.com,REJECT
DOMAIN-SUFFIX,kwpsnxtkveggy.online,REJECT
DOMAIN-SUFFIX,lkuihiwstmpyd.space,REJECT
DOMAIN-SUFFIX,twwapoxfzxnbd.online,REJECT
DOMAIN-SUFFIX,ulvtbkcrmsags.space,REJECT
DOMAIN-SUFFIX,unfamednoritic.rest,REJECT
DOMAIN-SUFFIX,wufhyvvwvzvmu.online,REJECT
DOMAIN-SUFFIX,zzwloydrmxa.com,REJECT
```
</details>

## ⚠️ 敏感域名已自动过滤（银行/支付）

**原因**：域名包含银行/支付关键词，为防止隐私泄露，不加入解密列表。

<details>
<summary>展开查看被过滤的敏感域名（共 62 个）</summary>

```
ads.ysepay.com
api.waitwaitpay.com
audiobookpay.kuwo.cn
mapi-app.bestpay.com.cn
pv.elife.icbc.com.cn
creditcard.bankcomm.com
adv.ccb.com
mobile.cebbank.com
creditcard.bankcomm.cn
mres.aibank.com
mbasecc.bcs.cmbchina.com
musicpay.kuwo.cn
cdn.jlbank.com.cn
cgbank.oss-cn-shenzhen.aliyuncs.com
images.cib.com.cn
app.95598pay.com
dict-mobile.iciba.com
ad.ysepay.com
imcs.citicbank.com
wap.bank.ecitic.com
mobile-pic.cache.iciba.com
creditcardapp.bankcomm.com
intellicc.bas.cmbchina.com
mpos-pic.helipay.com
promote-trx.helipay.com
wap.spdb.com.cn
v.icbc.com.cn
mbasecc.bas.cmbchina.com
m.stock.pingan.com
webappcfg.paas.cmbchina.com
lban.spdb.com.cn
mbank5.jsbchina.cn
cdnmobibank.bankofbeijing.com.cn
iobs.pingan.com.cn
image.spdbccc.com.cn
static.psbc.com
mbank.grcbank.com
intellicc.bcs.cmbchina.com
hcz-member.pingan.com.cn
direct.z-bank.com
creditcardapp.bankcomm.cn
cdn-xyk-app.bankofbeijing.com.cn
yghsh.cebbank.com
ccmsupport-sz.tenpay.com
yunbusiness.ccb.com
mbmodule-openapi.paas.cmbchina.com
ump.sz.creditcard.ecitic.com
rs.creditcard.cmbc.com.cn
www.cmbc.com.cn
static.creditcard.hxb.com.cn
m.creditcard.ecitic.com
static.mobile-bank.psbc.com
d.psbc.com
openapi.boc.cn
mcc.psbc.com
elife.icbc.com.cn
mlife.jf365.boc.cn
zjmbank.js96008.com
service.iciba.com
file.cibfintech.com
api-pay.soulapp.cn
pacdn.m.stock.pingan.com
```
</details>

## 🧹 解密域名格式清理（瘦身 A）

**原因**：这些不是合法域名格式（纯 IP、IPv6、星号位置不对、含问号等），解密匹配永远命中不了，已从解密列表移除。

<details>
<summary>展开查看被清理的解密域名（共 102 个）</summary>

```
175.102.178.52
sa*.tuisong.baidu.com
212.129.159.79
140.207.67.231
v?-api.miaopai.com
gurd.snssdk.com.*
*.ssjlicai.*
*.pangolin-sdk-toutiao.*
101.201.175.228
47.57.182.96
api-access.pangolin-sdk-toutiao.*com
203.107.1.97
103.91.210.141
123.249.33.119
182.92.145.50
api*.sparke.cn
img0*.benlailife.com
120.241.*
img0*.luckincoffeecdn.com
cdn.*.chelaileapp.cn
*-release.wuta-cam.com
api-mifit*.huami.com
display*-sc.miguvideo.com
ap*.smzdm.com
l*.51fanli.net
2402:4e00:1200:ed00:0:9089:6dac:96b6
116.85.2.14
124.250.48.3
pinggai*.caixin.com
124.70.90.16
47.57.181.112
47.110.187.87
ggic*.miguvideo.com
103.41.167.*
119.29.29.98
api*.tuisong.baidu.com
*.api.weibo.*
101.227.139.118
api*.futunn.com
47.100.65.202
*.pstatp.com.*
122.14.246.33
img*.360buyimg.com
interface*.music.163.com
i-lq.snssdk.com.*
m*.amap.com
interface?.music.163.com
39.103.79.14
117.184.40.141
42.187.199.248
*.xmcdn.*
118.89.204.198
*.pglstatp-toutiao.com.*
*.flyert.*
101.91.69.26
p*.meituan.net
oimage*.ydstatic.com
pic?.ajkimg.com
47.95.49.75
101.226.30.36
*gaoqingdianshi.com
182.92.244.70
sf*-fe-tos.pglstatp-toutiao.com
*.xima*.*
116.85.2.15
capis*.didapinche.com
*default.ixigua.com
i*.hoopchina.com.cn
tnc*-*.zijieapi.com
118.178.214.118
*.feidee.*
112.124.203.116
ggx*.miguvideo.com
*ziben.com
img*.10101111cdn.com
p*.pstatp.com
103.37.155.60
180.96.8.44
cupid.51job*.com
101.201.62.20
omgup*.xiaojukeji.com
-i.vip.iqiyi.com
*cupid.iqiyi.com
i*.hdslb.com
nnapp.cloudbae.cn:0
api-access.pangolin-sdk-toutiao?.com
39.106.97.84
mage*.if.qidian.com
emdcad*.eastmoney.com
appapi.51job*.com
mapi.weibo.*
118.31.125.171
140.179.224.63
yxyapi*.drcuiyutao.com
103.41.167.237
182.92.251.113
*mangaapi.manhuaren.*
118.31.123.175
api.weibo.*
dl*.app.gtja.com
101.201.62.26
125.215.147.40
```
</details>

## JS 脚本本地化

<details>
<summary>展开查看 JS 本地化详情（共 312 条）</summary>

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
- ⏭️ jd_json.js 内容未变，跳过写入
- ⏭️ shunfeng_json.js 内容未变，跳过写入
- ⏭️ xmApp.js 内容未变，跳过写入
- ⏭️ pixivAds.js 内容未变，跳过写入
- ⏭️ pupumarket.js 内容未变，跳过写入
- ⏭️ QuDa.js 内容未变，跳过写入
- ⏭️ caixinAd.js 内容未变，跳过写入
- ⏭️ miguvideo_ads.js 内容未变，跳过写入
- ⚠️ miguvideo_ads.js 可疑模式: \$httpClient\.(get|post|put|delete), \$task\.fetch, pasteboard
- ⏭️ pinganads.js 内容未变，跳过写入
- ⏭️ coolapk_2.js 内容未变，跳过写入
- ⏭️ 12306_2.js 内容未变，跳过写入
- ⏭️ freshippo.js 内容未变，跳过写入
- ⏭️ 555Ad_2.js 内容未变，跳过写入
- ⏭️ wnbz.js 内容未变，跳过写入
- ⏭️ airchina.js 内容未变，跳过写入
- ⏭️ mlxx.js 内容未变，跳过写入
- ✅ soutushenqi.vip.js 下载成功
- ⏭️ applet.js 内容未变，跳过写入
- ✅ bdpan.ads_2.js 下载成功
- ✅ bdpan.ads_8.js 下载成功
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
- ✅ bdpan.ads_2.js 下载成功（同名冲突，重命名）
- ⏭️ 12306_2.js 内容未变，跳过写入
- ⏭️ 12306.js 内容未变，跳过写入
- ⏭️ freshippo.js 内容未变，跳过写入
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
- ⏭️ mlxx.js 内容未变，跳过写入
- ⏭️ maimai_ads.js 内容未变，跳过写入
- ⏭️ adsense.js 内容未变，跳过写入
- ✅ soutushenqi.vip_2.js 下载成功（同名冲突，重命名）
- ⏭️ umetrip_ads.js 内容未变，跳过写入
- ⏭️ amdc.js 内容未变，跳过写入
- ⏭️ applet.js 内容未变，跳过写入
```
</details>

🩺 Shield模块: 健康检查通过（317773 条规则，12.9 MB）

✅ Shield 模块已写入，代理 49011 条，去广告 268762 条

### 🧹 Direct 影子规则清理（共 587 条）

**原因**：这些域名在 Shield 里已有不同策略的同类型规则，Shield 排在上面先命中，Direct 里这条永远走不到。

<details>
<summary>展开查看被清理的影子规则（587 条）</summary>

```
DOMAIN-SUFFIX,003store.com,DIRECT
DOMAIN-SUFFIX,0755rc.com,DIRECT
DOMAIN-SUFFIX,100669.com,DIRECT
DOMAIN-SUFFIX,11222.com,DIRECT
DOMAIN-SUFFIX,1133.cc,DIRECT
DOMAIN-SUFFIX,1188.com,DIRECT
DOMAIN-SUFFIX,15tianqi.com,DIRECT
DOMAIN-SUFFIX,165tchuang.com,DIRECT
DOMAIN-SUFFIX,198game.com,DIRECT
DOMAIN-SUFFIX,1l1.cc,DIRECT
DOMAIN-SUFFIX,1o057bolbb.com,DIRECT
DOMAIN-SUFFIX,1rtb.com,DIRECT
DOMAIN-SUFFIX,1rtb.net,DIRECT
DOMAIN-SUFFIX,1sapp.com,DIRECT
DOMAIN-SUFFIX,200218.com,DIRECT
DOMAIN-SUFFIX,2481e.com,DIRECT
DOMAIN-SUFFIX,2529.com,DIRECT
DOMAIN-SUFFIX,25662zubo23739.com,DIRECT
DOMAIN-SUFFIX,2hua.com,DIRECT
DOMAIN-SUFFIX,3337723.com,DIRECT
DOMAIN-SUFFIX,3337738.com,DIRECT
DOMAIN-SUFFIX,360ads.com,DIRECT
DOMAIN-SUFFIX,365dmp.com,DIRECT
DOMAIN-SUFFIX,3798.com,DIRECT
DOMAIN-SUFFIX,37cs.com,DIRECT
DOMAIN-SUFFIX,37rk0rihje.com,DIRECT
DOMAIN-SUFFIX,3dwwwgame.com,DIRECT
DOMAIN-SUFFIX,3p8801.co,DIRECT
DOMAIN-SUFFIX,4009997658.com,DIRECT
DOMAIN-SUFFIX,50bang.org,DIRECT
DOMAIN-SUFFIX,51.la,DIRECT
DOMAIN-SUFFIX,518ad.com,DIRECT
DOMAIN-SUFFIX,5399.com,DIRECT
DOMAIN-SUFFIX,54kefu.net,DIRECT
DOMAIN-SUFFIX,55726zubo56686.com,DIRECT
DOMAIN-SUFFIX,5684t.net,DIRECT
DOMAIN-SUFFIX,57573zubo36833.com,DIRECT
DOMAIN-SUFFIX,58tg.com,DIRECT
DOMAIN-SUFFIX,595image.com,DIRECT
DOMAIN-SUFFIX,5enhjla7z.com,DIRECT
DOMAIN-SUFFIX,5hffr1p22j.com,DIRECT
DOMAIN-SUFFIX,5hte21mz.com,DIRECT
DOMAIN-SUFFIX,609999.xyz,DIRECT
DOMAIN-SUFFIX,6333.tv,DIRECT
DOMAIN-SUFFIX,644446.com,DIRECT
DOMAIN-SUFFIX,6789.net,DIRECT
DOMAIN-SUFFIX,68287zubo85737.com,DIRECT
DOMAIN-SUFFIX,693836.com,DIRECT
DOMAIN-SUFFIX,6fm4dcpj31.com,DIRECT
DOMAIN-SUFFIX,72qq.com,DIRECT
DOMAIN-SUFFIX,73336zubo25326.com,DIRECT
DOMAIN-SUFFIX,7794.com,DIRECT
DOMAIN-SUFFIX,88362zubo95838.com,DIRECT
DOMAIN-SUFFIX,8k69vb6421.com,DIRECT
DOMAIN-SUFFIX,91cy.app,DIRECT
DOMAIN-SUFFIX,93692zubo66936.com,DIRECT
DOMAIN-SUFFIX,94ab.com,DIRECT
DOMAIN-SUFFIX,961.com,DIRECT
DOMAIN-SUFFIX,96382zubo66756.com,DIRECT
DOMAIN-SUFFIX,999d.com,DIRECT
DOMAIN-SUFFIX,99thz.com,DIRECT
DOMAIN-SUFFIX,9ht.com,DIRECT
DOMAIN-SUFFIX,a4xvv2g18l.com,DIRECT
DOMAIN-SUFFIX,aa77kk.com,DIRECT
DOMAIN-SUFFIX,abbyychina.com,DIRECT
DOMAIN-SUFFIX,acobt.tech,DIRECT
DOMAIN-SUFFIX,acs.org,DIRECT
DOMAIN-SUFFIX,ad-survey.com,DIRECT
DOMAIN-SUFFIX,ad7.com,DIRECT
DOMAIN-SUFFIX,adbiding.com,DIRECT
DOMAIN-SUFFIX,adbxb.com,DIRECT
DOMAIN-SUFFIX,adinall.com,DIRECT
DOMAIN-SUFFIX,adkwai.com,DIRECT
DOMAIN-SUFFIX,ads8.com,DIRECT
DOMAIN-SUFFIX,adsame.com,DIRECT
DOMAIN-SUFFIX,adsmogo.com,DIRECT
DOMAIN-SUFFIX,adsmogo.mobi,DIRECT
DOMAIN-SUFFIX,adsmogo.net,DIRECT
DOMAIN-SUFFIX,adukwai.com,DIRECT
DOMAIN-SUFFIX,adunite.com,DIRECT
DOMAIN-SUFFIX,adups.com,DIRECT
DOMAIN-SUFFIX,adutp.com,DIRECT
DOMAIN-SUFFIX,adview.com,DIRECT
DOMAIN-SUFFIX,adwangmai.com,DIRECT
DOMAIN-SUFFIX,adwo.com,DIRECT
DOMAIN-SUFFIX,adxvip.com,DIRECT
DOMAIN-SUFFIX,adyun.com,DIRECT
DOMAIN-SUFFIX,aeqfuyc.com,DIRECT
DOMAIN-SUFFIX,age.tv,DIRECT
DOMAIN-SUFFIX,agedm.app,DIRECT
DOMAIN-SUFFIX,agefans.com,DIRECT
DOMAIN-SUFFIX,agora.io,DIRECT
DOMAIN-SUFFIX,aiclk.com,DIRECT
DOMAIN-SUFFIX,aili.com,DIRECT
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
DOMAIN-SUFFIX,baihuwang.com,DIRECT
DOMAIN-SUFFIX,baitugu.com,DIRECT
DOMAIN-SUFFIX,baizhu.cc,DIRECT
DOMAIN-SUFFIX,baomihua.com,DIRECT
DOMAIN-SUFFIX,bartender.cc,DIRECT
DOMAIN-SUFFIX,bayescom.com,DIRECT
DOMAIN-SUFFIX,beizi.biz,DIRECT
DOMAIN-SUFFIX,bequgew.com,DIRECT
DOMAIN-SUFFIX,betterzipcn.com,DIRECT
DOMAIN-SUFFIX,beyondcompare.cc,DIRECT
DOMAIN-SUFFIX,biddingx.com,DIRECT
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
DOMAIN-SUFFIX,chnci.com,DIRECT
DOMAIN-SUFFIX,chshcms.net,DIRECT
DOMAIN-SUFFIX,chunyuqiufeng.com,DIRECT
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
DOMAIN-SUFFIX,displink.com,DIRECT
DOMAIN-SUFFIX,dmzj.com,DIRECT
DOMAIN-SUFFIX,dnpz123.com,DIRECT
DOMAIN-SUFFIX,do-global.com,DIRECT
DOMAIN-SUFFIX,docer.com,DIRECT
DOMAIN-SUFFIX,dollphoin.site,DIRECT
DOMAIN-SUFFIX,dongmansoft.com,DIRECT
DOMAIN-SUFFIX,duangks.com,DIRECT
DOMAIN-SUFFIX,duapps.com,DIRECT
DOMAIN-SUFFIX,dui88.com,DIRECT
DOMAIN-SUFFIX,duomai.com,DIRECT
DOMAIN-SUFFIX,dutils.com,DIRECT
DOMAIN-SUFFIX,dydab.com,DIRECT
DOMAIN-SUFFIX,dytuj6zs26.com,DIRECT
DOMAIN-SUFFIX,dzjzg.com,DIRECT
DOMAIN-SUFFIX,easou.com,DIRECT
DOMAIN-SUFFIX,easyrecoverychina.com,DIRECT
DOMAIN-SUFFIX,easytomessage.com,DIRECT
DOMAIN-SUFFIX,ediuschina.com,DIRECT
DOMAIN-SUFFIX,eeyy.com,DIRECT
DOMAIN-SUFFIX,effirst.com,DIRECT
DOMAIN-SUFFIX,eilieili.cc,DIRECT
DOMAIN-SUFFIX,emarbox.com,DIRECT
DOMAIN-SUFFIX,ergeapp.com,DIRECT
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
DOMAIN-SUFFIX,gamecps.com,DIRECT
DOMAIN-SUFFIX,gdtimg.com,DIRECT
DOMAIN-SUFFIX,gdxxb.com,DIRECT
DOMAIN-SUFFIX,genshinimpact.com,DIRECT
DOMAIN-SUFFIX,geotmt.com,DIRECT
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
DOMAIN-SUFFIX,ikuailian.com,DIRECT
DOMAIN-SUFFIX,imazingchina.com,DIRECT
DOMAIN-SUFFIX,imindmap.cc,DIRECT
DOMAIN-SUFFIX,immediate49.com,DIRECT
DOMAIN-SUFFIX,imtmp.net,DIRECT
DOMAIN-SUFFIX,inmense.site,DIRECT
DOMAIN-SUFFIX,inping.com,DIRECT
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
DOMAIN-SUFFIX,jeepyy.com,DIRECT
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
DOMAIN-SUFFIX,jsinfo.net,DIRECT
DOMAIN-SUFFIX,juandou.com,DIRECT
DOMAIN-SUFFIX,junshizhanlue.com,DIRECT
DOMAIN-SUFFIX,jxdown.com,DIRECT
DOMAIN-SUFFIX,jy135.com,DIRECT
DOMAIN-SUFFIX,k99.cc,DIRECT
DOMAIN-SUFFIX,kaiyun.com,DIRECT
DOMAIN-SUFFIX,kejet.com,DIRECT
DOMAIN-SUFFIX,kejet.net,DIRECT
DOMAIN-SUFFIX,keyshot.cc,DIRECT
DOMAIN-SUFFIX,kickoffo.site,DIRECT
DOMAIN-SUFFIX,kimi.ai,DIRECT
DOMAIN-SUFFIX,klingxai.com,DIRECT
DOMAIN-SUFFIX,kmqianneng66.com,DIRECT
DOMAIN-SUFFIX,koebpmhcce.com,DIRECT
DOMAIN-SUFFIX,kokojia.com,DIRECT
DOMAIN-SUFFIX,kuaizip.com,DIRECT
DOMAIN-SUFFIX,kuaizitech.com,DIRECT
DOMAIN-SUFFIX,kuheju.com,DIRECT
DOMAIN-SUFFIX,kuk8.com,DIRECT
DOMAIN-SUFFIX,kuke.com,DIRECT
DOMAIN-SUFFIX,ky595images.com,DIRECT
DOMAIN-SUFFIX,lady177.com,DIRECT
DOMAIN-SUFFIX,laohu8.com,DIRECT
DOMAIN-SUFFIX,lbctrl.com,DIRECT
DOMAIN-SUFFIX,lbkrs.com,DIRECT
DOMAIN-SUFFIX,ldplayer.net,DIRECT
DOMAIN-SUFFIX,lianle.com,DIRECT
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
DOMAIN-SUFFIX,lovart.ai,DIRECT
DOMAIN-SUFFIX,ltdzz.com,DIRECT
DOMAIN-SUFFIX,luolikong.net,DIRECT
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
DOMAIN-SUFFIX,niwota.com,DIRECT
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
DOMAIN-SUFFIX,s8.pw,DIRECT
DOMAIN-SUFFIX,sbird.xyz,DIRECT
DOMAIN-SUFFIX,sci-hub.ee,DIRECT
DOMAIN-SUFFIX,sdqoi2d.com,DIRECT
DOMAIN-SUFFIX,shankejingling.com,DIRECT
DOMAIN-SUFFIX,shenshiads.com,DIRECT
DOMAIN-SUFFIX,shoppkk.com,DIRECT
DOMAIN-SUFFIX,shunchangzhixing.com,DIRECT
DOMAIN-SUFFIX,sifangclub.com,DIRECT
DOMAIN-SUFFIX,smartmad.com,DIRECT
DOMAIN-SUFFIX,snzfj.net,DIRECT
DOMAIN-SUFFIX,soarpower.com,DIRECT
DOMAIN-SUFFIX,solitaire47.com,DIRECT
DOMAIN-SUFFIX,spst2.com,DIRECT
DOMAIN-SUFFIX,starrails.com,DIRECT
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
DOMAIN-SUFFIX,tiexing.com,DIRECT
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
DOMAIN-SUFFIX,u7u9.com,DIRECT
DOMAIN-SUFFIX,ubixioe.com,DIRECT
DOMAIN-SUFFIX,ultrapay.net,DIRECT
DOMAIN-SUFFIX,union-wifi.com,DIRECT
DOMAIN-SUFFIX,unionli.com,DIRECT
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
DOMAIN-SUFFIX,vjie.com,DIRECT
DOMAIN-SUFFIX,vkoq4kyzmj.com,DIRECT
DOMAIN-SUFFIX,volceapplog.com,DIRECT
DOMAIN-SUFFIX,vpath.net,DIRECT
DOMAIN-SUFFIX,vwe5pjt0jq.com,DIRECT
DOMAIN-SUFFIX,wbrks.com,DIRECT
DOMAIN-SUFFIX,webdissector.com,DIRECT
DOMAIN-SUFFIX,webnovel.com,DIRECT
DOMAIN-SUFFIX,weidianyuedu.com,DIRECT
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
DOMAIN-SUFFIX,xiongyin.com,DIRECT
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
DOMAIN-SUFFIX,ynztzh.com,DIRECT
DOMAIN-SUFFIX,yodo1.com,DIRECT
DOMAIN-SUFFIX,yostar.net,DIRECT
DOMAIN-SUFFIX,youle55.com,DIRECT
DOMAIN-SUFFIX,youmi.net,DIRECT
DOMAIN-SUFFIX,youxiaoad.com,DIRECT
DOMAIN-SUFFIX,yoyi.tv,DIRECT
DOMAIN-SUFFIX,ys630.com,DIRECT
DOMAIN-SUFFIX,yuandaocn.com,DIRECT
DOMAIN-SUFFIX,yunshipei.com,DIRECT
DOMAIN-SUFFIX,yunxinfw.com,DIRECT
DOMAIN-SUFFIX,yunxish.com,DIRECT
DOMAIN-SUFFIX,yxdown.com,DIRECT
DOMAIN-SUFFIX,yyutfzv.com,DIRECT
DOMAIN-SUFFIX,zampda.net,DIRECT
DOMAIN-SUFFIX,zantainet.com,DIRECT
DOMAIN-SUFFIX,zbhuafx.com,DIRECT
DOMAIN-SUFFIX,ze5.com,DIRECT
DOMAIN-SUFFIX,zenlesszonezero.com,DIRECT
DOMAIN-SUFFIX,zhijianfengyi.com,DIRECT
DOMAIN-SUFFIX,zhiziyun.com,DIRECT
DOMAIN-SUFFIX,zhongkaowu.com,DIRECT
DOMAIN-SUFFIX,ziye8.com,DIRECT
DOMAIN-SUFFIX,zmqdez.ru,DIRECT
DOMAIN-SUFFIX,zoly.tech,DIRECT
DOMAIN-SUFFIX,zoosnet.net,DIRECT
DOMAIN-SUFFIX,zoossoft.net,DIRECT
DOMAIN-SUFFIX,zsjxwj.com,DIRECT
DOMAIN-SUFFIX,zxw51.com,DIRECT
DOMAIN-SUFFIX,zzad.com,DIRECT
DOMAIN-SUFFIX,zzfxfz.com,DIRECT
DOMAIN-SUFFIX,zzzzzz.me,DIRECT
```
</details>

## 🩺 规则源健康状态

<details>
<summary>展开查看各上游源健康状态（共 15 个源）</summary>

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module
  - 成功 251 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:31:46
  - 最近失败: 2026-12-27 04:00:13 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module
  - 成功 251 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:31:59
  - 最近失败: 2026-12-27 04:00:23 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule
  - 成功 251 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:31:59
  - 最近失败: 2026-12-27 04:00:23 

- ✅ https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module
  - 成功 252 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:00
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module
  - 成功 252 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:00
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module
  - 成功 252 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:01
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module
  - 成功 251 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:01
  - 最近失败: 2026-12-27 04:00:26 

- ✅ https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list
  - 成功 252 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:01
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf
  - 成功 91 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:00
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf
  - 成功 91 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:00
  - 最近失败: 无 

- ✅ https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf
  - 成功 91 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:01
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
  - 成功 59 次，失败 0 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:02
  - 最近失败: 无 

- ✅ https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module
  - 成功 58 次，失败 1 次，连续失败 0 次
  - 最近成功: 2026-12-30 19:32:02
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
