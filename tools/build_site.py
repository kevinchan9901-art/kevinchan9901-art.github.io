# Generates index.html, privacy.html, terms.html for hipigomall.com
import re, json
from pathlib import Path
V = "20261203d"
SITE = "https://hipigomall.com"
TT_SHOP = "https://vt.tiktok.com/ZSsXry2QW/"
TT_PROFILE = "https://www.tiktok.com/@malaysia.sim.card"
EMAIL = "hello@hipigomall.com"
TEL = "+60149646018"; TEL_SHOW = "+60 14-964 6018"
WA = "https://wa.me/60149646018"
ADDR = "No.426-A, Jalan Pudu, 55100 Kuala Lumpur, Malaysia"
LEGAL = "HIPI GOMALL SDN. BHD."
REG = "202301025435 (1519358-V)"
MAPS = "https://www.google.com/maps/search/?api=1&query=No.426+Jalan+Pudu+55100+Kuala+Lumpur"
MAP_EMBED = "https://maps.google.com/maps?q=No.426%2C%20Jalan%20Pudu%2C%2055100%20Kuala%20Lumpur%2C%20Malaysia&z=17&output=embed"

# Chinese terms that must never split across lines
NW = ["中国移动 CMLink","TikTok Shop","授权代理","电话卡","直播电商","直播间","主播团队","合作机构","店铺运营",
      "联盟带货","达人管理","通信服务","马来西亚","吉隆坡","品牌与商家","品牌和商家","服务条款","隐私政策",
      "个人资料","第三方","店铺","董事陈楷","注册成立","2023 年 7 月 5 日","2023 年 7 月",
      "家居日用百货与家用电器","家用电器","日用百货","扫码进店","@malaysia.sim.card"]
def zh(t):
    # protect existing tags, then wrap terms once each occurrence
    parts = re.split(r'(<[^>]+>)', t)
    out=[]
    for p in parts:
        if p.startswith('<'): out.append(p); continue
        for term in sorted(NW, key=len, reverse=True):
            p = p.replace(term, '\x00%d\x00' % NW.index(term))
        p = re.sub(r'\x00(\d+)\x00', lambda m: '<span class="nw">%s</span>' % NW[int(m.group(1))], p)
        out.append(p)
    res = ''.join(out)
    # bind the last 4 characters of a sentence so no line ends with 1-2 lone characters
    m = re.search(r'([^\s<>]{4}[。！？])$', res)
    if m and '>' not in m.group(1):
        res = res[:m.start()] + '<span class="nw">' + m.group(1) + '</span>'
    else:
        m = re.search(r'(<span class="nw">[^<]+</span>[^<\s]{1,4}[。！？])$', res)
        if m: res = res[:m.start()] + '<span class="nw">' + m.group(1) + '</span>'
    return res
def L(z, e, tag="span", cls=None):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag} lang="zh"{c}>{zh(z)}</{tag}><{tag} lang="en"{c}>{e}</{tag}>'

LOCKUP = '<img class="lockup-mark" src="assets/hg-mark.svg" width="46" height="34" alt=""><span class="lockup-word">HIPI GOMALL</span>'

def head(title_zh, desc_zh, path, extra=""):
    url = SITE + path
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_zh}</title>
  <meta name="description" content="{desc_zh}">
  <meta name="theme-color" content="#0a0a0a">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="zh-Hans" href="{url}">
  <link rel="alternate" hreflang="en" href="{url}?lang=en">
  <link rel="alternate" hreflang="x-default" href="{url}">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HIPI GOMALL">
  <meta property="og:title" content="{title_zh}">
  <meta property="og:description" content="{desc_zh}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="HIPI GOMALL — TikTok live commerce and CMLink connectivity, Kuala Lumpur">
  <meta property="og:locale" content="zh_CN">
  <meta property="og:locale:alternate" content="en_MY">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap">
  <link rel="stylesheet" href="css/styles.css?v={V}">
  <script>
    (function () {{
      var lang = "zh";
      try {{
        var q = new URLSearchParams(location.search).get("lang");
        if (q === "en" || q === "zh") lang = q;
        else if (localStorage.getItem("hipi-lang") === "en") lang = "en";
      }} catch (e) {{}}
      document.documentElement.lang = lang === "en" ? "en" : "zh-CN";
    }})();
  </script>
{extra}</head>'''

def header(page_nav=True):
    nav = ""
    if page_nav:
        nav = f'''      <nav id="site-nav" class="site-nav" aria-label="Primary">
        <a href="#about">{L("公司","Company")}</a>
        <a href="#business">{L("业务","Services")}</a>
        <a href="#why">{L("合作方式","Why us")}</a>
        <a href="#contact">{L("联系","Contact")}</a>
      </nav>'''
    else:
        nav = f'''      <nav id="site-nav" class="site-nav" aria-label="Primary">
        <a href="/">{L("返回首页","Back to home")}</a>
      </nav>'''
    toggle = '''        <button type="button" class="menu-toggle" aria-expanded="false" aria-controls="site-nav" data-label-open="打开菜单 / Open menu" data-label-close="关闭菜单 / Close menu" aria-label="打开菜单 / Open menu"><span></span></button>''' if page_nav else ''
    return f'''<body>
  <a class="skip-link" href="#main">{L("跳到主要内容","Skip to main content")}</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="lockup" href="/" aria-label="HIPI GOMALL">{LOCKUP}</a>
{nav}
      <div class="header-tools">
        <div class="lang-switch" role="group" aria-label="Language / 语言">
          <button type="button" data-set-lang="zh" aria-pressed="true">中文</button>
          <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
        </div>
{toggle}
      </div>
    </div>
  </header>
'''

def footer(home=True):
    p = "" if home else "/"
    return f'''  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-top">
        <div class="footer-brand">
          <a class="lockup lockup-lg" href="/" aria-label="HIPI GOMALL">{LOCKUP}</a>
          <p class="footer-tagline">{L("扎根马来西亚的 TikTok 直播电商与通信服务伙伴。","A Malaysia-based partner for TikTok live commerce and connectivity.")}</p>
        </div>
        <div class="footer-cols">
          <div>
            <h3>{L("页面","Explore")}</h3>
            <a href="{p}#about">{L("公司","Company")}</a>
            <a href="{p}#business">{L("业务","Services")}</a>
            <a href="{p}#why">{L("合作方式","Why us")}</a>
            <a href="{p}#contact">{L("联系","Contact")}</a>
          </div>
          <div>
            <h3>{L("联系","Contact")}</h3>
            <a href="mailto:{EMAIL}">{EMAIL}</a>
            <a href="tel:{TEL}">{TEL_SHOW}</a>
            <a href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp</a>
          </div>
        </div>
      </div>
      <div class="footer-legal">
        <p class="footer-entity"><strong>{LEGAL}</strong> <span class="reg">{L("公司注册号","Company No.")} <span class="nw">{REG}</span></span></p>
        <p class="footer-addr">{ADDR}</p>
        <p class="footer-links"><a href="/privacy.html">{L("隐私政策","Privacy Policy")}</a><a href="/terms.html">{L("服务条款","Terms of Use")}</a><span>© 2026 {LEGAL}</span></p>
      </div>
    </div>
  </footer>
'''

WA_FAB = f'''  <a class="wa-fab" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp {TEL_SHOW}">
    <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12.04 2c-5.46 0-9.91 4.44-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.44 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm.01 1.8a8.1 8.1 0 0 1 8.09 8.11c0 4.47-3.63 8.1-8.1 8.1-1.4 0-2.78-.36-4-1.04l-.28-.16-3.11.82.83-3.04-.18-.3a8.07 8.07 0 0 1-1.24-4.38 8.1 8.1 0 0 1 8-8.11zm-2.67 4.36c-.15 0-.39.05-.59.28-.2.23-.77.75-.77 1.83s.79 2.12.9 2.27c.11.14 1.54 2.47 3.8 3.36 1.88.75 2.26.6 2.67.56.41-.04 1.32-.54 1.5-1.06.19-.52.19-.97.13-1.06-.06-.09-.23-.14-.48-.25s-1.32-.65-1.53-.73c-.2-.07-.35-.11-.5.11-.15.23-.57.73-.7.88-.13.15-.26.17-.48.06-.23-.11-.95-.35-1.81-1.12-.67-.6-1.12-1.33-1.25-1.56-.13-.23-.01-.35.1-.46.1-.1.23-.26.34-.39.11-.13.15-.23.23-.39.07-.15.04-.29-.02-.4-.06-.11-.5-1.22-.7-1.67-.18-.43-.36-.37-.5-.38z"/></svg>
  </a>
'''
SCRIPT = f'  <script src="js/main.js?v={V}"></script>\n</body>\n</html>\n'

ICON = {
 "pin":'<svg viewBox="0 0 24 24"><path d="M12 21s7-5.4 7-11a7 7 0 1 0-14 0c0 5.6 7 11 7 11z"/><circle cx="12" cy="10" r="2.2"/></svg>',
 "phone":'<svg viewBox="0 0 24 24"><path d="M6.5 3.8h3.2l1 4.2-2 1.4a12 12 0 0 0 6 6l1.4-2 4.2 1v3.2c0 .9-.8 1.7-1.7 1.7C9.8 19.3 4.7 14.2 4.7 5.5c0-.9.8-1.7 1.8-1.7z"/></svg>',
 "mail":'<svg viewBox="0 0 24 24"><rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4.5 7.5 7.5 6 7.5-6"/></svg>',
 "chat":'<svg viewBox="0 0 24 24"><path d="M4.5 19.5l1.2-3.6A7.5 7.5 0 1 1 9 19l-4.5.5z"/></svg>',
 "arrow":'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>',
}

ORG = {
  "@context":"https://schema.org","@type":"Organization",
  "name":"HIPI GOMALL","legalName":LEGAL,"url":SITE+"/",
  "logo":SITE+"/assets/logo-512.png","image":SITE+"/assets/og-image.png",
  "email":EMAIL,"telephone":TEL,"foundingDate":"2023-07-05",
  "identifier":{"@type":"PropertyValue","propertyID":"SSM Company Registration No.","value":REG},
  "founder":{"@type":"Person","name":"Chan Kevin","alternateName":"陈楷","jobTitle":"Director"},
  "address":{"@type":"PostalAddress","streetAddress":"No.426-A, Jalan Pudu","postalCode":"55100","addressLocality":"Kuala Lumpur","addressRegion":"Wilayah Persekutuan Kuala Lumpur","addressCountry":"MY"},
  "contactPoint":{"@type":"ContactPoint","contactType":"customer service","email":EMAIL,"telephone":TEL,"availableLanguage":["zh","en"]},
}
JSONLD = '  <script type="application/ld+json">\n' + json.dumps(ORG, ensure_ascii=False, indent=2) + '\n  </script>\n'

BRANDS = ["HUAWEI","ANKER","HELLO WATCH","YISHENG","MAGPIE","GOOJODOQ","GOOD LUCK"]
brand_items = "\n".join(f'            <li class="wordmark {"u-red" if i%2==0 else "u-cyan"}">{b}</li>' for i,b in enumerate(BRANDS))

index = head("HIPI GOMALL｜马来西亚 TikTok 直播电商与 CMLink 通信服务",
  "HIPI GOMALL SDN. BHD.（公司注册号 202301025435）是位于吉隆坡的 TikTok Shop 官方合作机构（MCN、TSP、TAP），同时是中国移动 CMLink 马来西亚电话卡授权代理。", "/", JSONLD) + "\n" + header() + f'''
  <main id="main">
    <section class="hero" id="top">
      <div class="hero-content">
        <p class="hero-eyebrow">{L("TikTok Shop 官方合作机构 · MCN / TSP / TAP","Official TikTok Shop partner · MCN / TSP / TAP")}</p>
        <h1 class="hero-title">
          <span lang="zh">扎根马来西亚，<br>专注 TikTok 直播电商<br class="br-m">与通信服务</span>
          <span lang="en">Rooted in Malaysia. Built for TikTok live commerce and connectivity.</span>
        </h1>
        <p class="hero-lead">{L("我们为品牌与商家提供 TikTok 直播电商服务，同时是中国移动 CMLink 马来西亚电话卡的授权代理。","We run TikTok live commerce for brands and merchants, and we are an authorized agent for China Mobile CMLink SIM cards in Malaysia.")}</p>
        <div class="hero-actions">
          <a class="btn btn-red" href="#contact">{L("品牌合作洽谈","Partner with us")}</a>
          <a class="btn btn-ghost" href="#cmlink">{L("选购 CMLink 电话卡","Buy a CMLink SIM")}</a>
        </div>
      </div>
      <dl class="hero-facts wrap">
        <div><dt>{L("注册成立","Incorporated")}</dt><dd>{L("2023 年 · 马来西亚","2023 · Malaysia")}</dd></div>
        <div><dt>{L("公司注册号","Company No.")}</dt><dd>{REG}</dd></div>
        <div><dt>{L("办公地址","Office")}</dt><dd>Jalan Pudu, Kuala Lumpur</dd></div>
      </dl>
    </section>

    <section class="section" id="about">
      <div class="wrap about-grid">
        <div class="about-text">
          <p class="eyebrow">{L("公司","Company")}</p>
          <h2>{L("一家在吉隆坡注册、在吉隆坡办公的公司","Registered and based in Kuala Lumpur")}</h2>
          <p lang="zh">{zh("HIPI GOMALL SDN. BHD. 于 2023 年 7 月在马来西亚注册成立，由董事陈楷（Chan Kevin）创办，办公室位于吉隆坡 Jalan Pudu。")}</p>
          <p lang="en">HIPI GOMALL SDN. BHD. was incorporated in Malaysia in July 2023 by its director, Chan Kevin. Our office is on Jalan Pudu, Kuala Lumpur.</p>
          <p lang="zh">{zh("我们有两条业务线：一是 TikTok 直播电商，以自有直播间和主播团队为品牌和商家提供达人管理、店铺运营与联盟带货；二是中国移动 CMLink 马来西亚电话卡的授权代理与销售。")}</p>
          <p lang="en">We work in two areas. In TikTok live commerce, our own live rooms and host team handle creator management, shop operations and affiliate sales for brands and merchants. We are also an authorized agent selling China Mobile CMLink SIM cards in Malaysia.</p>
        </div>
        <dl class="info-panel">
          <div><dt>{L("公司名称","Company name")}</dt><dd>{LEGAL}</dd></div>
          <div><dt>{L("公司注册号（SSM）","Registration No. (SSM)")}</dt><dd>{REG}</dd></div>
          <div><dt>{L("注册成立日期","Date of incorporation")}</dt><dd>{L("2023 年 7 月 5 日","5 July 2023")}</dd></div>
          <div><dt>{L("董事","Director")}</dt><dd>{L("陈楷（Chan Kevin）","Chan Kevin")}</dd></div>
          <div><dt>{L("办公地址","Office address")}</dt><dd>No.426-A, Jalan Pudu,<br>55100 Kuala Lumpur, Malaysia</dd></div>
        </dl>
      </div>
      <div class="wrap">
        <div class="team-gallery">
          <figure class="team-shot team-shot--dinner" hidden>
            <picture>
              <source srcset="assets/team.webp?v={V}" type="image/webp">
              <img src="assets/team.jpg?v={V}" width="1248" height="648" alt="HIPI GOMALL 团队聚餐 / HIPI GOMALL team dinner" decoding="async" onload="this.closest('figure').hidden=false">
            </picture>
            <figcaption>{L("团队聚餐","Team dinner")}</figcaption>
          </figure>
          <figure class="team-shot team-shot--office" hidden>
            <picture>
              <source srcset="assets/team2.webp?v={V}" type="image/webp">
              <img src="assets/team2.jpg?v={V}" width="625" height="593" alt="HIPI GOMALL 团队 / The HIPI GOMALL team" decoding="async" onload="this.closest('figure').hidden=false">
            </picture>
            <figcaption>{L("我们的团队","Our team")}</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="brands" aria-labelledby="brands-title">
      <div class="wrap">
        <h2 id="brands-title" class="brands-title">{L("部分合作品牌","Selected brand partners")}</h2>
        <ul class="brand-strip">
{brand_items}
        </ul>
        <p class="brands-note">{L("品牌名称及商标归各自权利人所有。","Brand names and trademarks belong to their respective owners.")}</p>
      </div>
    </section>

    <section class="section section-paper" id="business">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{L("业务","Services")}</p>
          <h2>{L("直播电商与通信服务，两条业务线","Two lines of business")}</h2>
        </div>

        <article class="biz-block" id="ecommerce">
          <div class="biz-head">
            <p class="biz-index">01</p>
            <h3>{L("TikTok 直播电商","TikTok live commerce")}</h3>
            <p class="biz-copy">{L("从达人与主播、店铺运营到联盟带货，由同一个团队在自有直播间里完成。","Creators and hosts, shop operations and affiliate sales, handled by one team in our own live rooms.")}</p>
          </div>
          <div class="partner-grid">
            <article class="partner-card">
              <p class="abbr">MCN</p>
              <strong>{L("达人与主播管理","Creator and host management")}</strong>
              <p>{L("孵化和管理达人与主播，覆盖直播与可购物短视频，持续产出内容并带货。","We develop and manage creators and hosts across livestreams and shoppable video, so they publish consistently and sell through content.")}</p>
            </article>
            <article class="partner-card">
              <p class="abbr">TSP</p>
              <strong>{L("店铺代运营","Shop operations")}</strong>
              <p>{L("为品牌和商家提供开店、内容制作、直播运营与广告投放。","Store setup, content production, live operations and advertising for brands and merchants.")}</p>
            </article>
            <article class="partner-card">
              <p class="abbr">TAP</p>
              <strong>{L("联盟带货","Affiliate partnerships")}</strong>
              <p>{L("连接品牌与达人，让商品通过创作者的内容触达更多买家。","We match brands with creators so products reach more buyers through creator content.")}</p>
            </article>
          </div>
          <p class="cats-label">{L("自有直播间在售品类","Categories in our live rooms")}</p>
          <div class="cats">
            <div class="cat"><h4>{L("数码配件","Digital accessories")}</h4><p>{L("智能穿戴与数码周边。","Wearables and everyday tech accessories.")}</p></div>
            <div class="cat"><h4>{L("食品","Food")}</h4><p>{L("面向马来西亚市场的食品与调味品。","Food and condiments for the Malaysian market.")}</p></div>
            <div class="cat"><h4>{L("家居日用百货与家用电器","Home Essentials &amp; Appliances")}</h4><p>{L("家居、日用百货与家用电器。","Home goods, daily essentials and household appliances.")}</p></div>
          </div>
        </article>

        <article class="biz-block cmlink-block" id="cmlink">
          <div class="biz-head">
            <p class="biz-index">02</p>
            <h3>{L("中国移动 CMLink 电话卡","China Mobile CMLink SIM cards")}</h3>
            <p class="biz-copy">{L("我们是中国移动 CMLink 马来西亚电话卡的授权代理，可在我们的 TikTok Shop 店铺直接选购。","We are an authorized agent for China Mobile CMLink SIM cards in Malaysia. You can buy them directly from our TikTok Shop store.")}</p>
            <div class="cmlink-actions">
              <a class="btn btn-red cmlink-shop" href="{TT_SHOP}" target="_blank" rel="noopener noreferrer">{L("前往 TikTok Shop 店铺","Shop on TikTok Shop")} {ICON["arrow"]}</a>
              <a class="btn btn-line cmlink-profile" href="{TT_PROFILE}" target="_blank" rel="noopener noreferrer">{L("TikTok 账号 @malaysia.sim.card","TikTok @malaysia.sim.card")}</a>
              <a class="btn btn-line" href="{WA}" target="_blank" rel="noopener noreferrer">{L("WhatsApp 咨询","Ask on WhatsApp")}</a>
            </div>
          </div>
          <div class="cmlink-aside">
            <div class="cmlink-logo">
              <img src="assets/cmlink-partner.svg" width="1024" height="180" alt="China Mobile | CMLink">
              <p>{L("中国移动 CMLink 马来西亚电话卡授权代理","Authorized agent for China Mobile CMLink, Malaysia")}</p>
            </div>
            <figure class="cmlink-qr">
              <img src="assets/cmlink-shop-qr.svg?v={V}" width="210" height="210" alt="TikTok Shop QR">
              <figcaption>{L("用手机 TikTok 扫码进店","Scan with TikTok on your phone to open the shop.")}</figcaption>
            </figure>
          </div>
        </article>
      </div>
    </section>

    <section class="section" id="why">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{L("合作方式","Why us")}</p>
          <h2>{L("本地注册，中文对接，策划与执行在同一个团队","Local, Chinese-speaking, and hands-on")}</h2>
        </div>
        <div class="why-grid">
          <article class="why-item"><p class="num">01</p><h3>{L("本地注册与办公","Registered and based locally")}</h3><p>{L("公司在马来西亚注册，办公室位于吉隆坡，熟悉本地平台环境与履约条件。","Incorporated in Malaysia with an office in Kuala Lumpur, and familiar with local platform rules and fulfilment.")}</p></article>
          <article class="why-item"><p class="num">02</p><h3>{L("中文对接","Chinese-speaking team")}</h3><p>{L("团队可用中文沟通，减少跨境合作中的理解偏差。","Our team works in Chinese, which keeps cross-border projects clear.")}</p></article>
          <article class="why-item"><p class="num">03</p><h3>{L("自有直播间与主播团队","Our own live rooms and hosts")}</h3><p>{L("策划与执行由同一个团队完成，不必分开找人。","Planning and execution stay with one team, so you do not need separate vendors.")}</p></article>
          <article class="why-item"><p class="num">04</p><h3>{L("线上店铺可直接下单","Order online")}</h3><p>{L("CMLink 电话卡可在我们的 TikTok Shop 店铺直接购买。","CMLink SIM cards can be ordered directly from our TikTok Shop store.")}</p></article>
        </div>
      </div>
    </section>

    <section class="section section-paper" id="contact">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">{L("联系","Contact")}</p>
          <h2>{L("与我们聊聊合作或采购","Talk to us about a partnership or an order")}</h2>
          <p>{L("电话与 WhatsApp 为同一号码，也欢迎发邮件。","Phone and WhatsApp use the same number. Email works too.")}</p>
        </div>
        <div class="contact-grid">
          <div>
            <div class="contact-cards">
              <a class="contact-card" href="{MAPS}" target="_blank" rel="noopener noreferrer"><span class="icon" aria-hidden="true">{ICON["pin"]}</span><span><strong>{L("地址","Address")}</strong><span>{ADDR}</span></span></a>
              <a class="contact-card" href="tel:{TEL}"><span class="icon" aria-hidden="true">{ICON["phone"]}</span><span><strong>{L("电话","Phone")}</strong><span>{TEL_SHOW}</span></span></a>
              <a class="contact-card" href="mailto:{EMAIL}"><span class="icon" aria-hidden="true">{ICON["mail"]}</span><span><strong>{L("邮箱","Email")}</strong><span>{EMAIL}</span></span></a>
              <a class="contact-card" href="{WA}" target="_blank" rel="noopener noreferrer"><span class="icon" aria-hidden="true">{ICON["chat"]}</span><span><strong>WhatsApp</strong><span>{TEL_SHOW}</span></span></a>
            </div>
            <div class="contact-actions">
              <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener noreferrer">{L("WhatsApp 联系","Chat on WhatsApp")}</a>
              <a class="btn btn-dark" href="mailto:{EMAIL}">{L("发送邮件","Send an email")}</a>
            </div>
          </div>
          <div class="map-frame">
            <iframe title="HIPI GOMALL — Jalan Pudu, Kuala Lumpur" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
            <p class="map-fallback"><a href="{MAPS}" target="_blank" rel="noopener noreferrer">{L("在 Google 地图中打开","Open in Google Maps")}</a></p>
          </div>
        </div>
      </div>
    </section>
  </main>

''' + footer() + WA_FAB + SCRIPT

Path("index.html").write_text(index)

def legal_page(fname, title_zh, title_en, desc, body_zh, body_en):
    html = head(f"{title_zh}｜HIPI GOMALL", desc, "/"+fname) + "\n" + header(page_nav=False) + f'''
  <main id="main" class="legal">
    <div class="wrap legal-wrap">
      <p class="eyebrow">{L("法律信息","Legal")}</p>
      <h1>{L(title_zh, title_en)}</h1>
      <p class="legal-updated">{L("最后更新：2026 年 12 月 3 日","Last updated: 3 December 2026")}</p>
      <div lang="zh" class="legal-body">
{body_zh}
      </div>
      <div lang="en" class="legal-body">
{body_en}
      </div>
    </div>
  </main>

''' + footer(home=False) + SCRIPT
    html = html.replace('<body>', f'<body data-title-en="{title_en} | HIPI GOMALL" data-desc-en="{title_en} of HIPI GOMALL SDN. BHD. (Company No. {REG}).">', 1)
    html = html.replace('href="css/', 'href="/css/').replace('src="js/', 'src="/js/').replace('src="assets/', 'src="/assets/')
    Path(fname).write_text(html)

ENTITY_ZH = f"{LEGAL}（公司注册号 {REG}），地址：{ADDR}，邮箱：{EMAIL}，电话：{TEL_SHOW}"
ENTITY_EN = f"{LEGAL} (Company No. {REG}), {ADDR}. Email: {EMAIL}. Phone: {TEL_SHOW}"
def sec(h, *ps): return f"        <h2>{h}</h2>\n" + "\n".join(f"        <p>{p}</p>" for p in ps)
def secz(h, *ps): return f"        <h2>{zh(h)}</h2>\n" + "\n".join(f"        <p>{zh(p)}</p>" for p in ps)

priv_zh = "\n".join([
 secz("1. 我们是谁", f"本网站 hipigomall.com 由 {ENTITY_ZH} 运营（下称“我们”）。本政策说明我们如何处理您通过本网站及相关联系渠道提供的个人资料。"),
 secz("2. 我们收集哪些资料", "本网站没有注册、登录或在线表单。只有当您主动通过 WhatsApp、电话或电子邮件联系我们时，我们才会获得您提供的资料，例如姓名、电话号码、电子邮件地址、公司名称以及您的留言内容。"),
 secz("3. 我们如何使用这些资料", "我们仅将这些资料用于回复您的咨询、洽谈与履行合作或订单、提供售后服务，以及遵守适用的法律义务。我们不会出售您的个人资料。"),
 secz("4. 第三方服务", "本网站嵌入了 Google 地图并使用 Google Fonts 字体服务，您的浏览器在加载这些内容时会向 Google 发送技术信息（例如 IP 地址）。通过 WhatsApp 联系、或在 TikTok Shop 店铺下单时，相关资料亦受 WhatsApp 与 TikTok 各自隐私政策的约束。"),
 secz("5. Cookie 与本地存储", "本网站本身不使用广告或追踪 Cookie。我们仅在您的浏览器本地保存语言偏好（中文或英文），以便下次访问时沿用。"),
 secz("6. 资料的保存与安全", "我们只在实现上述目的所需的期间内保存您的资料，并采取合理措施防止资料遗失、被误用或未经授权访问。"),
 secz("7. 您的权利", "依照马来西亚《2010 年个人资料保护法》（PDPA），您可以要求查阅或更正您的个人资料，或撤回同意。请发送邮件至 "+EMAIL+"，我们会在合理时间内回复。"),
 secz("8. 政策更新", "我们可能不时更新本政策，更新后的版本将发布于本页面，并注明更新日期。"),
])
priv_en = "\n".join([
 sec("1. Who we are", f"This website, hipigomall.com, is operated by {ENTITY_EN} (“we”, “us”). This policy explains how we handle personal data you share with us through this website and our contact channels."),
 sec("2. What we collect", "This website has no sign-up, login or online forms. We only receive personal data when you contact us by WhatsApp, phone or email, for example your name, phone number, email address, company name and the content of your message."),
 sec("3. How we use it", "We use this data only to reply to your enquiry, to discuss and carry out a partnership or order, to provide after-sales support, and to meet our legal obligations. We do not sell personal data."),
 sec("4. Third-party services", "This website embeds Google Maps and uses Google Fonts. When your browser loads them, it sends technical information such as your IP address to Google. If you contact us on WhatsApp or order from our TikTok Shop store, WhatsApp’s and TikTok’s own privacy policies also apply."),
 sec("5. Cookies and local storage", "This website does not use advertising or tracking cookies. It only stores your language preference (Chinese or English) in your browser so the site remembers it next time."),
 sec("6. Retention and security", "We keep your data only for as long as needed for the purposes above, and we take reasonable steps to protect it from loss, misuse or unauthorised access."),
 sec("7. Your rights", f"Under Malaysia’s Personal Data Protection Act 2010 (PDPA), you may ask to access or correct your personal data, or withdraw your consent. Email us at {EMAIL} and we will reply within a reasonable time."),
 sec("8. Changes", "We may update this policy from time to time. The latest version will always be on this page with its update date."),
])
terms_zh = "\n".join([
 secz("1. 适用范围", f"本条款适用于您对 hipigomall.com（下称“本网站”）的访问和使用。本网站由 {ENTITY_ZH} 运营。使用本网站即表示您同意本条款。"),
 secz("2. 网站内容", "本网站用于介绍我们的公司与业务。我们会尽力保持内容准确，但网站内容仅供一般参考，不构成要约。具体合作内容、价格与服务范围以双方书面确认为准。"),
 secz("3. 线上购买", "CMLink 电话卡等商品的购买在 TikTok Shop 平台完成，订单、付款、配送与退款适用 TikTok Shop 的相关规则。电话卡的通信服务由中国移动 CMLink 提供，并适用其服务条款。"),
 secz("4. 知识产权", "本网站的文字、版式及 HIPI GOMALL 标识归 HIPI GOMALL SDN. BHD. 所有。网站中出现的第三方品牌名称、商标及标识归各自权利人所有。未经许可，请勿复制或用于商业用途。"),
 secz("5. 第三方链接", "本网站包含指向第三方网站或服务（例如 TikTok Shop、WhatsApp、Google 地图）的链接。这些服务由第三方提供，我们不对其内容或做法负责。"),
 secz("6. 责任限制", "在法律允许的范围内，我们不对因使用或无法使用本网站而产生的任何间接损失承担责任。"),
 secz("7. 适用法律", "本条款受马来西亚法律管辖。"),
 secz("8. 联系我们", "如对本条款有任何疑问，请发送邮件至 "+EMAIL+"。"),
])
terms_en = "\n".join([
 sec("1. Scope", f"These terms apply to your use of hipigomall.com (the “website”), which is operated by {ENTITY_EN}. By using the website you agree to these terms."),
 sec("2. Website content", "The website introduces our company and services. We try to keep it accurate, but its content is general information and not an offer. The scope, pricing and terms of any partnership are those agreed in writing between the parties."),
 sec("3. Buying online", "Products such as CMLink SIM cards are sold on TikTok Shop, and orders, payment, delivery and refunds follow TikTok Shop’s rules. Mobile services on CMLink SIM cards are provided by China Mobile CMLink under its own terms of service."),
 sec("4. Intellectual property", "The text, layout and HIPI GOMALL marks on this website belong to HIPI GOMALL SDN. BHD. Third-party brand names, trademarks and logos shown on the website belong to their respective owners. Please do not copy or use them commercially without permission."),
 sec("5. Third-party links", "The website links to third-party websites and services such as TikTok Shop, WhatsApp and Google Maps. They are run by third parties, and we are not responsible for their content or practices."),
 sec("6. Limitation of liability", "To the extent permitted by law, we are not liable for any indirect loss arising from the use of, or inability to use, the website."),
 sec("7. Governing law", "These terms are governed by the laws of Malaysia."),
 sec("8. Contact", f"If you have any questions about these terms, email us at {EMAIL}."),
])
legal_page("privacy.html","隐私政策","Privacy Policy","HIPI GOMALL SDN. BHD. 隐私政策：我们如何处理您通过本网站及联系渠道提供的个人资料。",priv_zh,priv_en)
legal_page("terms.html","服务条款","Terms of Use","HIPI GOMALL SDN. BHD. 网站服务条款。",terms_zh,terms_en)
print("built", V)
