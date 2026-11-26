"""Home page (P01), built to the TharwaFX_Website.html reference and the brand book (TharwaFX_Logo_Brand_UI.pdf):
a full-bleed 3D hero with centred sliding headlines and a stats bar, live markets with tabs, why TharwaFX, platforms,
accounts, the app, three steps and a closing band. English and Arabic copy live side by side here."""
import json
import re

import build as B

ICO = {
    "spread": '<path d="M4 26l8-9 6 5 12-14"/><path d="M22 8h8v8"/>',
    "fast": '<path d="M19 3L7 19h9l-2 12 13-17h-9z"/>',
    "safe": '<path d="M17 3l11 4v9c0 8-5 12-11 15C11 28 6 24 6 16V7z"/><path d="M12 17l4 4 7-8"/>',
    "chat": '<path d="M5 8h24v14H14l-7 6v-6H5z"/><path d="M11 15h12"/>',
}
APPLE = ('<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M16.4 12.6c0-2.5 2-3.7 2.1-3.8-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.8.9s-2-.9-3.3-.9c-1.7 0-3.3 1-4.2 2.5-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8s2 .8 3.3.8c1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.8-1.1-2.8-4.1zM14 5.2c.7-.8 1.2-2 1-3.2-1 .1-2.2.7-2.9 1.5-.6.7-1.2 1.9-1 3.1 1.1.1 2.2-.6 2.9-1.4z"/></svg>')
PLAY = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2.5l10.5 9.5L4 21.5c-.4-.2-.6-.6-.6-1.1V3.6c0-.5.2-.9.6-1.1z" fill="#34E834"/>'
        '<path d="M17.8 8.9L14.5 12 4 2.5c.2-.1.5-.1.8 0z" fill="#9ef59e"/><path d="M17.8 15.1L4.8 21.5c-.3.1-.6.1-.8 0L14.5 12z" fill="#1C9E2A"/>'
        '<path d="M21 10.8c.8.5.8 1.9 0 2.4l-3.2 1.9-3.3-3.1 3.3-3.1z" fill="#fff"/></svg>')

T = {
    "en": dict(
        slides=[("Double Your First Deposit", "Plus 50% extra every time you top up*.", "Learn more", "/funding/deposits", "*Terms and conditions apply."),
                ("Raw Spreads From 0.0 Pips", "Institutional pricing on 2,000+ instruments, executed in milliseconds.", "See live prices", "#markets", "Spreads are variable and may widen in fast markets."),
                ("Swap-Free Islamic Accounts", "Trade forex, gold and indices with no overnight interest.", "Open an account", "/accounts/islamic", "Available on every account type."),
                ("Trade With AI", "AI-assisted analysis, news sentiment and strategy testing. Your decisions, your limits.", "Discover TharwaFX AI", "/ai", "Tools in development. Preview only.")],
        stats=[("0.0", "Pip spreads*"), ("1:500", "Leverage"), ("0.01", "Micro lot trading"), ("2,000+", "Tradable instruments"), ("24/7", "Arabic support")],
        slide="Slide",
        mk_k="Live markets", mk_h="Trade the world's markets from one account",
        th=("Instrument", "Sell", "Buy", "Spread", "Change"), trade="Trade",
        mk_note="Sample prices for illustration; live quotes appear in the client area.",
        cats=[("fx", "Forex"), ("metals", "Metals"), ("indices", "Indices"), ("comm", "Commodities"), ("crypto", "Crypto")],
        w_k="Why TharwaFX", w_h="Built in the UAE for traders who move fast",
        w_p="Tight pricing, fast execution and a team that speaks your language, around the clock.",
        w_alt="The TharwaFX mark as a steel and green sculpture",
        feats=[("spread", "Raw spreads", "From 0.0 pips on major pairs, with transparent commission."),
               ("fast", "Fast execution", "Orders filled in about 30 ms through Equinix LD4 and DX1."),
               ("safe", "Segregated funds", "Client money held apart from company funds at tier-1 banks."),
               ("chat", "Arabic support 24/7", "Real people on chat, phone and WhatsApp, in Arabic and English.")],
        p_k="Platforms", p_h="Your desk, on every screen",
        p_p="MetaTrader 5, our WebTrader and the TharwaFX app share one login, one balance and the same prices.",
        chips=[("MetaTrader 5", "/platforms/mt5"), ("WebTrader", "/platforms/webtrader"), ("TharwaFX app", "/platforms"), ("Copy trading", "/platforms"), ("AI insights", "/ai")],
        p_btn="Explore platforms",
        a_k="Accounts", a_h="Pick the account that fits your trading", pop="Most popular",
        accts=[("Standard", "0.8", "pips", "Spreads from, no commission", [("Minimum deposit", "$100"), ("Leverage", "1:500"), ("Platforms", "MT5 · Web · App"), ("Swap-free option", "Yes")], "/accounts/standard", False),
               ("Raw Spread", "0.0", "pips", "Spreads from, $3.50 per lot per side", [("Minimum deposit", "$200"), ("Leverage", "1:500"), ("Platforms", "MT5 · Web · App"), ("Swap-free option", "Yes")], "/accounts/raw-spread", True),
               ("Islamic", "0", "swap", "No overnight interest, Sharia-compliant", [("Minimum deposit", "$100"), ("Leverage", "1:500"), ("Platforms", "MT5 · Web · App"), ("Spreads from", "0.8")], "/accounts/islamic", False)],
        open="Open an account", compare="Compare accounts",
        ap_k="TharwaFX app", ap_h="Trade from anywhere in two taps",
        ap_p="Quick trade, price alerts, copy trading and instant deposits, with Face ID and the same account as your desktop.",
        dl="Download on the", gp="Get it on",
        st_k="Get started", st_h="Start trading in three steps",
        steps=[("Register", "Sign up in two minutes with your email or UAE Pass and verify your ID in the app."),
               ("Fund", "Deposit by card, bank transfer, Apple Pay or local UAE transfer with no fees from us."),
               ("Trade", "Open your first position on MT5, WebTrader or the app, or copy a top strategy.")],
        cl_h="Your wealth, in motion", cl_p="Open a live account or practise first with $100,000 in virtual funds.",
        start="Start Trading", demo="Try a Free Demo"),
    "ar": dict(
        slides=[("ضاعف إيداعك الأول", "واحصل على 50% إضافية في كل مرة تشحن فيها حسابك*.", "اعرف المزيد", "/funding/deposits", "*تطبق الشروط والأحكام."),
                ("سبريد خام يبدأ من 0.0 نقطة", "تسعير مؤسسي على أكثر من 2,000 أداة، وتنفيذ خلال أجزاء من الثانية.", "شاهد الأسعار المباشرة", "#markets", "السبريد متغير وقد يتسع في الأسواق السريعة."),
                ("حسابات إسلامية بلا فوائد تبييت", "تداول العملات والذهب والمؤشرات دون أي فوائد ليلية.", "افتح حساباً", "/accounts/islamic", "متاحة على جميع أنواع الحسابات."),
                ("تداول بمساعدة الذكاء الاصطناعي", "تحليل الأسواق وقراءة الأخبار واختبار الاستراتيجيات، مع بقاء القرار وحدود المخاطر بين يديك.", "اكتشف ذكاء ثروة", "/ai", "أدوات قيد التطوير. معاينة فقط.")],
        stats=[("0.0", "سبريد من 0.0 نقطة*"), ("1:500", "رافعة مالية"), ("0.01", "تداول بعقود صغيرة"), ("2,000+", "أداة قابلة للتداول"), ("24/7", "دعم باللغة العربية")],
        slide="الشريحة",
        mk_k="الأسواق المباشرة", mk_h="تداول أسواق العالم من حساب واحد",
        th=("الأداة", "بيع", "شراء", "السبريد", "التغير"), trade="تداول",
        mk_note="أسعار توضيحية؛ تظهر الأسعار المباشرة داخل منطقة العملاء.",
        cats=[("fx", "العملات"), ("metals", "المعادن"), ("indices", "المؤشرات"), ("comm", "السلع"), ("crypto", "الرقمية")],
        w_k="لماذا ثروة", w_h="صُممت في الإمارات لمن يتحرك بسرعة",
        w_p="تسعير تنافسي وتنفيذ سريع وفريق يتحدث لغتك على مدار الساعة.",
        w_alt="شعار ثروة كمجسم من الفولاذ والأخضر",
        feats=[("spread", "سبريد خام", "يبدأ من 0.0 نقطة على الأزواج الرئيسية مع عمولة واضحة."),
               ("fast", "تنفيذ سريع", "تنفيذ الأوامر خلال نحو 30 جزءاً من الثانية عبر خوادم Equinix LD4 وDX1."),
               ("safe", "أموال منفصلة", "أموال العملاء محفوظة بشكل منفصل لدى بنوك من الدرجة الأولى."),
               ("chat", "دعم عربي على مدار الساعة", "فريق حقيقي عبر الدردشة والهاتف وواتساب، بالعربية والإنجليزية.")],
        p_k="المنصات", p_h="مكتب تداولك على كل شاشة",
        p_p="ميتاتريدر 5 ومنصة الويب وتطبيق ثروة بحساب واحد ورصيد واحد وأسعار واحدة.",
        chips=[("MetaTrader 5", "/platforms/mt5"), ("WebTrader", "/platforms/webtrader"), ("تطبيق ثروة", "/platforms"), ("نسخ الصفقات", "/platforms"), ("رؤى الذكاء الاصطناعي", "/ai")],
        p_btn="استكشف المنصات",
        a_k="الحسابات", a_h="اختر الحساب الذي يناسب أسلوبك", pop="الأكثر طلباً",
        accts=[("القياسي", "0.8", "نقطة", "سبريد يبدأ من، بدون عمولة", [("الحد الأدنى للإيداع", "$100"), ("الرافعة المالية", "1:500"), ("المنصات", "MT5 · Web · App"), ("خيار بدون فوائد", "نعم")], "/accounts/standard", False),
               ("الخام", "0.0", "نقطة", "سبريد يبدأ من، 3.50$ لكل لوت لكل جهة", [("الحد الأدنى للإيداع", "$200"), ("الرافعة المالية", "1:500"), ("المنصات", "MT5 · Web · App"), ("خيار بدون فوائد", "نعم")], "/accounts/raw-spread", True),
               ("الإسلامي", "0", "فوائد", "بدون فوائد تبييت ومتوافق مع الشريعة", [("الحد الأدنى للإيداع", "$100"), ("الرافعة المالية", "1:500"), ("المنصات", "MT5 · Web · App"), ("سبريد يبدأ من", "0.8")], "/accounts/islamic", False)],
        open="افتح حساباً", compare="قارن الحسابات",
        ap_k="تطبيق ثروة", ap_h="تداول من أي مكان بلمستين",
        ap_p="تداول سريع وتنبيهات أسعار ونسخ صفقات وإيداع فوري، مع Face ID ونفس حسابك على الكمبيوتر.",
        dl="حمّله من", gp="احصل عليه من",
        st_k="ابدأ الآن", st_h="ابدأ التداول في ثلاث خطوات",
        steps=[("سجّل", "أنشئ حسابك في دقيقتين بالبريد الإلكتروني أو الهوية الرقمية وتحقق من هويتك عبر التطبيق."),
               ("موّل", "أودع بالبطاقة أو التحويل البنكي أو Apple Pay أو التحويل المحلي دون رسوم منا."),
               ("تداول", "افتح صفقتك الأولى على ميتاتريدر 5 أو منصة الويب أو التطبيق، أو انسخ أفضل الاستراتيجيات.")],
        cl_h="ثروتك في حركة", cl_p="افتح حساباً حقيقياً أو تدرّب أولاً بمبلغ 100,000$ افتراضي.",
        start="ابدأ التداول", demo="جرّب حساباً تجريبياً"),
}

# Sample quotes: symbol, English name, Arabic name, price, decimals, spread in points.
DATA = {
    "fx": [["EUR/USD", "Euro / US Dollar", "يورو / دولار", 1.08423, 5, .1], ["GBP/USD", "Pound / US Dollar", "جنيه / دولار", 1.27184, 5, .3],
           ["USD/JPY", "US Dollar / Yen", "دولار / ين", 151.427, 3, .2], ["AUD/USD", "Aussie / US Dollar", "أسترالي / دولار", .65841, 5, .2],
           ["USD/CAD", "US Dollar / Loonie", "دولار / كندي", 1.37122, 5, .4], ["USD/CHF", "US Dollar / Franc", "دولار / فرنك", .88364, 5, .3]],
    "metals": [["XAU/USD", "Gold", "الذهب", 2398.28, 2, 12], ["XAG/USD", "Silver", "الفضة", 28.421, 3, 2.1], ["XPT/USD", "Platinum", "البلاتين", 982.4, 2, 180]],
    "indices": [["US30", "Dow Jones", "داو جونز", 39120.5, 1, 1.2], ["US500", "S&P 500", "إس آند بي 500", 5241.3, 1, .4],
                ["NAS100", "Nasdaq 100", "ناسداك 100", 18310.8, 1, 1], ["GER40", "DAX 40", "داكس 40", 18420.2, 1, 1]],
    "comm": [["USOIL", "WTI Crude", "نفط خام أمريكي", 78.42, 2, 3], ["UKOIL", "Brent Crude", "نفط برنت", 82.65, 2, 3], ["NGAS", "Natural Gas", "الغاز الطبيعي", 2.184, 3, 4]],
    "crypto": [["BTC/USD", "Bitcoin", "بيتكوين", 67420.5, 1, 25], ["ETH/USD", "Ethereum", "إيثريوم", 3480.25, 2, 1.5], ["SOL/USD", "Solana", "سولانا", 152.34, 2, .3]],
}


def ico(name):
    return f'<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true">{ICO[name]}</svg>'


def render_v3(lang):
    t, L = T[lang], (lambda p: p if p.startswith("#") else B.localize(p, lang))
    ar = lang == "ar"
    arrow = "←" if ar else "→"
    slides = "".join(
        f'<div class="h3-slide"{"" if i == 0 else " aria-hidden=\"true\" inert"}>'
        f'{"<h1>" if i == 0 else "<h2 class=\"h3-h\">"}{h}{"</h1>" if i == 0 else "</h2>"}<p>{p}</p>'
        f'<a class="btn btn-g btn-lg" href="{L(href)}">{cta}</a><div class="tc">{tc}</div></div>'
        for i, (h, p, cta, href, tc) in enumerate(t["slides"]))
    dots = "".join(f'<button type="button" aria-label="{t["slide"]} {i + 1}"{" aria-current=\"true\"" if i == 0 else ""}></button>'
                   for i in range(len(t["slides"])))
    stats = "".join(f'<div class="h3-stat"><b>{v}</b><span>{k}</span></div>' for v, k in t["stats"])
    hero = (f'<section class="h3-hero" id="top"><div class="wrap h3-slides" data-h3-slides>{slides}</div>'
            f'<div class="h3-dots" data-h3-dots>{dots}</div>'
            f'<div class="h3-stats"><div class="wrap">{stats}</div></div></section>')

    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-c="{c}">{n}</button>'
                   for i, (c, n) in enumerate(t["cats"]))
    th = t["th"]
    markets = (f'<section class="band" id="markets"><div class="wrap"><div class="mk-head"><div><div class="k3">{t["mk_k"]}</div><h2>{t["mk_h"]}</h2></div>'
               f'<div class="tabs3" role="tablist" data-mk-tabs>{tabs}</div></div>'
               f'<div class="table-box"><table class="mk3"><thead><tr><th>{th[0]}</th><th class="num">{th[1]}</th><th class="num">{th[2]}</th>'
               f'<th class="num hide-sm">{th[3]}</th><th class="num">{th[4]}</th><th class="hide-sm"></th></tr></thead><tbody data-mk-rows></tbody></table></div>'
               f'<div class="note3">{t["mk_note"]}</div>'
               f'<script type="application/json" data-mk-data>{json.dumps({"data": DATA, "ar": ar, "trade": t["trade"], "href": B.localize("/register", lang)}, ensure_ascii=False)}</script>'
               '</div></section>')

    feats = "".join(f'<div class="feat3">{ico(k)}<h3>{h}</h3><p>{p}</p></div>' for k, h, p in t["feats"])
    why = (f'<section class="band" id="why" style="padding-top:0"><div class="wrap why3">'
           f'<div class="why-img"><img src="{B.img_url("why-sculpture")}" alt="{t["w_alt"]}" loading="lazy" decoding="async"></div>'
           f'<div><div class="k3">{t["w_k"]}</div><h2>{t["w_h"]}</h2><p class="lead3">{t["w_p"]}</p><div class="feats3">{feats}</div></div></div></section>')

    chips = "".join(f'<a class="chip3" href="{L(h)}">{n}</a>' for n, h in t["chips"])
    plat = (f'<section class="band" id="platforms" style="padding-top:0"><div class="wrap"><div class="plat3 dark-island" style="--bg:url({B.img_url("band-platforms")})">'
            f'<div class="plat3-in"><div><div class="k3">{t["p_k"]}</div><h2>{t["p_h"]}</h2><p class="lead3">{t["p_p"]}</p><div class="chips3">{chips}</div></div>'
            f'<a class="btn btn-g" href="{L("/platforms")}">{t["p_btn"]}</a></div></div></div></section>')

    def acct(name, big, unit, sub, rows, href, best):
        lis = "".join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in rows)
        tag = f'<span class="tag3">{t["pop"]}</span>' if best else ""
        return (f'<div class="acct3{" best" if best else ""}"><h3><span>{name}</span>{tag}</h3><div class="big">{big} <small>{unit}</small></div>'
                f'<div class="sub">{sub}</div><ul>{lis}</ul><a class="btn {"btn-g" if best else "btn-o"}" href="{L(href)}">{t["open"]}</a></div>')
    accts = "".join(acct(*a) for a in t["accts"])
    accounts = (f'<section class="band" id="accounts" style="padding-top:0"><div class="wrap"><div class="mk-head"><div><div class="k3">{t["a_k"]}</div><h2>{t["a_h"]}</h2></div>'
                f'<a class="lk3" href="{L("/accounts/compare")}">{t["compare"]} <span aria-hidden="true">{arrow}</span></a></div><div class="accts3">{accts}</div></div></section>')

    app = (f'<section class="band" style="padding-top:0"><div class="wrap"><div class="app3 dark-island" style="--bg:url({B.img_url("band-app")})"><div class="app3-in">'
           f'<div class="k3">{t["ap_k"]}</div><h2>{t["ap_h"]}</h2><p class="lead3">{t["ap_p"]}</p><div class="stores3">'
           f'<a class="store3" href="{L("/platforms")}">{APPLE}<span><small>{t["dl"]}</small><b>App Store</b></span></a>'
           f'<a class="store3" href="{L("/platforms")}">{PLAY}<span><small>{t["gp"]}</small><b>Google Play</b></span></a></div></div></div></div></section>')

    steps = "".join(f'<div class="step3"><div class="n">{i + 1}</div><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(t["steps"]))
    start = (f'<section class="band" id="start" style="padding-top:0"><div class="wrap"><div class="k3">{t["st_k"]}</div><h2>{t["st_h"]}</h2>'
             f'<div class="steps3">{steps}</div>'
             f'<div class="close3 dark-island" style="--bg:url({B.img_url("band-close")})"><div class="close3-in"><h2>{t["cl_h"]}</h2><p class="lead3">{t["cl_p"]}</p>'
             f'<div class="btns3"><a class="btn btn-g btn-lg" href="{L("/register")}">{t["start"]}</a><a class="btn btn-o btn-lg" href="{L("/demo")}">{t["demo"]}</a></div></div></div>'
             '</div></section>')
    return hero + markets + why + plat + accounts + app + start


# Sections modelled on the icmarkets.eu home page order, written for TharwaFX with its own figures.
T["en"].update(
    q_k="Raw Spread", q_h="Trade with raw spreads",
    q_p="Pricing straight from our liquidity providers, with spreads from 0.0 pips, no requotes and no dealing desk in the way. Made for active traders, scalpers and automated strategies.",
    q_bid="Bid", q_ask="Ask", q_sp="Spread", buy="Buy", sell="Sell",
    sp_h="Spreads from 0.0 pips",
    sp_li=["Raw pricing with the commission shown up front, never hidden in the spread.",
           "A mix of tier-1 bank and non-bank liquidity keeps prices tight around the clock, five days a week."],
    sp_btn="Pricing overview", sp_alt="The TharwaFX mark as a steel and green sculpture",
    ex=[("Fast order execution", ["Orders filled in about 30 ms on average.", "Servers in Equinix LD4 and DX1, next to our price feeds."]),
        ("Deep, real liquidity", ["Quotes from several tier-1 providers, never recycled.", "Less slippage when the market moves fast."])],
    ex_btn="Raw pricing benefits",
    pl_h="Powerful trading platforms", pl_p="One login and one balance across MetaTrader 5, our WebTrader and the TharwaFX app.",
    pl_names=["MetaTrader 5", "WebTrader", "TharwaFX app"], pl_dev=["Windows", "Mac", "Web browser", "iPhone and iPad", "Android"],
    pl_btn="Platforms", pl_alt="TharwaFX on a laptop, tablet and phone",
    gm_h="Global markets at your fingertips", gm_p="Trade 2,000+ instruments as CFDs from one account.",
    gm=[("Forex", "/markets/forex"), ("Metals", "/markets/metals"), ("Indices", "/markets/indices"), ("Commodities", "/markets/commodities"), ("Shares", "/markets/stocks"), ("Crypto", "/markets/crypto")],
    mo_h="Your money, your way",
    mo=[("Instant deposits", "Cards, Apple Pay and Google Pay land in seconds."), ("Fast withdrawals", "Most requests processed the same working day."), ("No fees from us", "We charge nothing to deposit or withdraw.")],
    mo_btn="Payment methods", mo_note="Your bank or wallet may charge its own fees.", mo_alt="A phone showing a completed deposit, with a card and coins",
    mo_k="Funding", mo_p="Fund your account the way you already pay, and get your money back just as easily.",
    chip1=("Deposit received", "+$2,500.00 · just now"), chip2=("Withdrawal approved", "Sent to your bank · today"),
    st4_h="Open an account in 4 steps",
    steps4=[("Register", "Choose an account type and fill in the short application."),
            ("Verify", "Confirm your identity online in a few minutes."),
            ("Fund", "Deposit with a card, bank transfer or e-wallet."),
            ("Trade", "Go live and access 2,000+ instruments.")],
    risk="Your capital is at risk.",
    cl4_h="Start trading", cl4_p="with raw spreads, fast execution and Arabic support around the clock.", get="Get started")
T["ar"].update(
    q_k="السبريد الخام", q_h="تداول بسبريد خام",
    q_p="أسعار مباشرة من مزودي السيولة لدينا، بسبريد يبدأ من 0.0 نقطة، دون إعادة تسعير ودون مكتب تداول وسيط. مصمم للمتداولين النشطين والمضاربين السريعين والاستراتيجيات الآلية.",
    q_bid="عرض", q_ask="طلب", q_sp="السبريد", buy="شراء", sell="بيع",
    sp_h="سبريد يبدأ من 0.0 نقطة",
    sp_li=["تسعير خام مع عمولة واضحة من البداية، لا تختبئ داخل السبريد.",
           "مزيج من سيولة البنوك الكبرى ومزودين آخرين يحافظ على أسعار ضيقة على مدار الساعة، خمسة أيام في الأسبوع."],
    sp_btn="نظرة على التسعير", sp_alt="شعار ثروة كمجسم من الفولاذ والأخضر",
    ex=[("تنفيذ سريع للأوامر", ["تنفيذ الأوامر خلال نحو 30 جزءاً من الثانية في المتوسط.", "خوادم في Equinix LD4 وDX1 بجوار مصادر الأسعار."]),
        ("سيولة عميقة وحقيقية", ["أسعار من عدة مزودين من الدرجة الأولى، دون إعادة تدوير.", "انزلاق سعري أقل عندما يتحرك السوق بسرعة."])],
    ex_btn="مزايا التسعير الخام",
    pl_h="منصات تداول قوية", pl_p="دخول واحد ورصيد واحد عبر ميتاتريدر 5 ومنصة الويب وتطبيق ثروة.",
    pl_names=["ميتاتريدر 5", "منصة الويب", "تطبيق ثروة"], pl_dev=["ويندوز", "ماك", "المتصفح", "آيفون وآيباد", "أندرويد"],
    pl_btn="المنصات", pl_alt="ثروة على حاسوب محمول وجهاز لوحي وهاتف",
    gm_h="أسواق العالم بين يديك", gm_p="تداول أكثر من 2,000 أداة كعقود فروقات من حساب واحد.",
    gm=[("العملات", "/markets/forex"), ("المعادن", "/markets/metals"), ("المؤشرات", "/markets/indices"), ("السلع", "/markets/commodities"), ("الأسهم", "/markets/stocks"), ("العملات الرقمية", "/markets/crypto")],
    mo_h="أموالك، بطريقتك",
    mo=[("إيداع فوري", "البطاقات وApple Pay وGoogle Pay تصل خلال ثوانٍ."), ("سحب سريع", "معظم الطلبات تُعالج في نفس يوم العمل."), ("بدون رسوم منا", "لا نفرض أي رسوم على الإيداع أو السحب.")],
    mo_btn="طرق الدفع", mo_note="قد يفرض بنكك أو محفظتك رسوماً خاصة.", mo_alt="هاتف يعرض إيداعاً مكتملاً مع بطاقة وعملات",
    mo_k="التمويل", mo_p="موّل حسابك بالطريقة التي تدفع بها عادةً، واسترد أموالك بنفس السهولة.",
    chip1=("تم استلام الإيداع", "+2,500.00$ · الآن"), chip2=("تمت الموافقة على السحب", "أُرسل إلى بنكك · اليوم"),
    st4_h="افتح حسابك في 4 خطوات",
    steps4=[("سجّل", "اختر نوع الحساب واملأ الطلب القصير."),
            ("تحقق", "أكّد هويتك عبر الإنترنت في دقائق."),
            ("موّل", "أودع بالبطاقة أو التحويل البنكي أو المحفظة الإلكترونية."),
            ("تداول", "ابدأ حسابك الحقيقي مع أكثر من 2,000 أداة.")],
    risk="رأس مالك معرض للخطر.",
    cl4_h="ابدأ التداول", cl4_p="بسبريد خام وتنفيذ سريع ودعم عربي على مدار الساعة.", get="ابدأ الآن")

QUOTES = [("EUR/USD", 5, .1), ("GBP/USD", 5, .3), ("AUD/USD", 5, .2), ("XAU/USD", 2, 12)]
PAY = ["visa", "mastercard", "applepay", "googlepay", "skrill", "neteller", "tether"]
CHECK = ('<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="var(--g)"/>'
         '<path d="M6 10.4l2.6 2.6L14.2 7.6" fill="none" stroke="#06130A" stroke-width="2"/></svg>')


def li(items):
    return '<ul class="ck4">' + "".join(f"<li>{CHECK}<span>{x}</span></li>" for x in items) + "</ul>"


def big(v):
    """A quote with the pips large, like a dealing screen: 1.08|42|3."""
    return f'{v[:-3]}<b>{v[-3:-1]}</b><sup>{v[-1]}</sup>'


def render_v4(lang):
    t, L = T[lang], (lambda p: p if p.startswith("#") else B.localize(p, lang))
    old = render_v3(lang)
    hero, rest = old.split('<section class="band" id="markets">', 1)
    markets = '<section class="band" id="markets">' + rest.split('<section class="band" id="why"', 1)[0]
    accounts = '<section class="band" id="accounts"' + rest.split('<section class="band" id="accounts"', 1)[1].split(
        '<section class="band" style="padding-top:0"><div class="wrap"><div class="app3', 1)[0]
    price = {r[0]: r[3] for k in DATA for r in DATA[k]}
    btns = (f'<div class="btns3"><a class="btn btn-g" href="{L("/register")}">{t["start"]}</a>'
            f'<a class="btn btn-o" href="{L("/demo")}">{t["demo"]}</a></div>')

    names = {r[0]: (r[2] if lang == "ar" else r[1]) for k in DATA for r in DATA[k]}
    cards = ""
    for sym, d, sp in QUOTES:
        unit = .01 if d == 2 else 1e-4
        bid, ask = f"{price[sym]:.{d}f}", f"{price[sym] + sp * unit:.{d}f}"
        mid = f"{price[sym] + sp * unit / 2:.{d}f}"
        cards += (f'<div class="qc4" data-q="{sym}" data-d="{d}" data-p="{price[sym]}" data-sp="{sp * unit}">'
                  f'<div class="qc4-h"><i class="qc4-ic" aria-hidden="true">{sym[:2].title()}</i><div class="qc4-n"><b>{sym}</b><small>{names[sym]}</small></div>'
                  f'<span class="chg up" data-k="ch">+0.00%</span></div>'
                  f'<div class="qc4-mid" data-k="mid">{mid[:-2]}<span>{mid[-2:]}</span></div>'
                  '<svg class="qc4-sp" viewBox="0 0 120 40" preserveAspectRatio="none" aria-hidden="true"><path class="a"/><path class="l"/></svg>'
                  f'<div class="qc4-t"><a class="sell" href="{L("/register")}"><small>{t["sell"]}</small><span class="px" data-k="bid">{bid}</span></a>'
                  f'<span class="qc4-spr"><small>{t["q_sp"]}</small><b>{sp}</b></span>'
                  f'<a class="buy" href="{L("/register")}"><small>{t["buy"]}</small><span class="px" data-k="ask">{ask}</span></a></div></div>')
    raw = (f'<section class="band4 q4" id="raw"><div class="wrap q4-in"><div class="qc4-grid" data-q4>{cards}</div>'
           f'<div><div class="k3">{t["q_k"]}</div><h2>{t["q_h"]}</h2><p class="lead3">{t["q_p"]}</p>{btns}'
           f'<div class="note3">{t["mk_note"]}</div></div></div></section>')

    def img(n, alt):
        return f'<img src="{B.img_url(n)}" alt="{alt}" loading="lazy" decoding="async">'
    spreads = (f'<section class="band4"><div class="wrap split4-in"><div><h2>{t["sp_h"]}</h2>{li(t["sp_li"])}'
               f'<a class="btn btn-g" href="{L("/accounts/raw-spread")}">{t["sp_btn"]}</a></div>'
               f'<div class="pic4">{img("why-sculpture", t["sp_alt"])}</div></div></section>')
    cols = "".join(f'<div class="ex4"><h2>{h}</h2>{li(x)}</div>' for h, x in t["ex"])
    execution = (f'<section class="band4 alt4"><div class="wrap"><div class="ex4-grid">{cols}</div>'
                 f'<a class="btn btn-g" href="{L("/accounts/raw-spread")}">{t["ex_btn"]}</a></div></section>')
    names = "".join(f'<span class="pn4">{n}</span>' for n in t["pl_names"])
    platforms = (f'<section class="band4" id="platforms"><div class="wrap split4-in rev4"><div class="pic4">{img("platform-showcase", t["pl_alt"])}</div>'
                 f'<div><h2>{t["pl_h"]}</h2><p class="lead3">{t["pl_p"]}</p><div class="pns4">{names}</div>{li(t["pl_dev"])}'
                 f'<a class="btn btn-g" href="{L("/platforms")}">{t["pl_btn"]}</a></div></div></section>')
    arrow = "←" if lang == "ar" else "→"
    gm = "".join(f'<a class="gm4" href="{L(h)}"><span>{n}</span><i aria-hidden="true">{arrow}</i></a>' for n, h in t["gm"])
    markets = markets.replace('<section class="band" id="markets">', '<section class="band4 alt4" id="markets">', 1)
    markets = markets.replace(f'<div class="k3">{t["mk_k"]}</div><h2>{t["mk_h"]}</h2>',
                              f'<div class="k3">{t["mk_k"]}</div><h2>{t["gm_h"]}</h2><p class="lead3">{t["gm_p"]}</p>', 1)
    mo_ico = [ICO["fast"], '<circle cx="17" cy="17" r="12"/><path d="M17 10v7l5 3"/>', '<circle cx="17" cy="17" r="12"/><path d="M12 22l10-10"/><circle cx="12.5" cy="12.5" r="1.6"/><circle cx="21.5" cy="21.5" r="1.6"/>']
    mo = "".join(f'<div class="mo4"><i><svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true">{ic}</svg></i>'
                 f'<div><h3>{h}</h3><p>{p}</p></div></div>' for ic, (h, p) in zip(mo_ico, t["mo"]))
    one = "".join(f'<span class="pay4"><img src="/assets/img/payments/{n}.svg" alt="{n}" loading="lazy"></span>' for n in PAY)
    rep = "".join(f'<span class="pay4" aria-hidden="true"><img src="/assets/img/payments/{n}.svg" alt="" loading="lazy"></span>' for n in PAY)
    pays = f'<div class="pays4"><div class="pays4-t">{one}{rep}</div></div>'
    ok = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 10.4l3.2 3.2L15 6.8" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>'
    chips = (f'<div class="chip4 c1"><i>{ok}</i><div><b>{t["chip1"][0]}</b><small>{t["chip1"][1]}</small></div></div>'
             f'<div class="chip4 c2"><i>{ok}</i><div><b>{t["chip2"][0]}</b><small>{t["chip2"][1]}</small></div></div>')
    money = (f'<section class="band4 money4" id="funding"><div class="wrap split4-in"><div><div class="k3">{t["mo_k"]}</div><h2>{t["mo_h"]}</h2>'
             f'<p class="lead3">{t["mo_p"]}</p><div class="mos4">{mo}</div>'
             f'<a class="btn btn-g" href="{L("/funding/deposits")}">{t["mo_btn"]}</a><div class="note3">{t["mo_note"]}</div></div>'
             f'<div class="pic4 money4-pic"><img class="img-d" src="{B.img_url("money-dark")}" alt="{t["mo_alt"]}" loading="lazy" decoding="async">'
             f'<img class="img-l" src="{B.img_url("money-light")}" alt="" loading="lazy" decoding="async">{chips}</div></div>'
             f'<div class="wrap">{pays}</div></section>')
    accounts = accounts.replace('<section class="band" id="accounts" style="padding-top:0">', '<section class="band4 alt4" id="accounts">', 1)
    steps = "".join(f'<div class="st4"><div class="n">{i + 1}</div><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(t["steps4"]))
    start = (f'<section class="band4" id="start"><div class="wrap"><h2 class="c4">{t["st4_h"]}</h2><div class="steps4">{steps}</div>'
             f'<div class="c4"><a class="btn btn-g btn-lg" href="{L("/register")}">{t["open"]}</a><div class="note3">{t["risk"]}</div></div></div></section>')
    close = (f'<section class="close4" style="--bg:url({B.img_url("band-close")})"><div class="wrap c4"><h2>{t["cl4_h"]}</h2><p class="lead3">{t["cl4_p"]}</p>'
             f'<div class="btns3"><a class="btn btn-g btn-lg" href="{L("/register")}">{t["get"]}</a><a class="btn btn-o btn-lg" href="{L("/demo")}">{t["demo"]}</a></div></div></section>')
    return hero + raw + spreads + execution + platforms + markets + money + accounts + start + close


# ---------------------------------------------------------------------------------------------------------------
# Landing page v5: the section order and UX of ar.forex.com (markets, why us, welcome offer, next-gen pricing,
# platforms, TradingView, content by experience, articles, trust), written for TharwaFX with its own figures.
T["en"].update(
    hero0=("Every market, every hour that matters", "Trade forex, gold, indices, shares and crypto from one account, in Arabic or English.", "Start Trading", "/register", "Your capital is at risk."),
    m6_k="Markets", m6_h="More markets, one account", m6_p="CFDs on 2,000+ instruments, with the same login, balance and support.",
    m6=[("Forex", "Raw pricing on 60+ pairs", "Tight spreads on majors, minors and exotics such as EUR/USD and USD/AED, with a low, clear commission.", "/markets/forex", "market-forex", ["EUR/USD", "GBP/USD", "USD/JPY", "USD/AED"]),
        ("Metals", "Spot gold and silver", "Gold and silver on raw spreads from 0.0.", "/markets/metals", "market-metals", ["XAU/USD", "XAG/USD"]),
        ("Shares", "Global shares", "Leading US companies, long or short.", "/markets/stocks", "market-stocks", ["NVDA", "TSLA", "AAPL"]),
        ("Indices", "Key indices", "The world's benchmark indices in one place.", "/markets/indices", "market-indices", ["NAS100", "US30", "GER40"]),
        ("Commodities", "Energy", "From crude oil to natural gas.", "/markets/commodities", "market-commodities", ["USOIL", "UKOIL", "NATGAS"])],
    m6_all="All markets", explore="Explore",
    w5_k="Why TharwaFX", w5_h="Built around the trader", w5_p="Tight pricing, fast execution and a team that speaks your language, around the clock.",
    w5=[("MetaTrader 5", "Trade 2,000+ instruments on MT5 with one-click trading, expert advisors and depth of market.", "/platforms/mt5", "Discover MT5"),
        ("Competitive pricing", "Pick Standard with no commission, or Raw Spread from 0.0 pips with $3.50 per lot per side.", "/trading/spreads", "See our pricing"),
        ("Arabic support 24/7", "Real people on chat, phone and WhatsApp, in Arabic and English.", "/contact", "Contact us"),
        ("Made for the region", "Local AED bank transfers and swap-free Islamic accounts on every account type.", "/accounts/islamic", "Islamic accounts")],
    w7_pips="pips from", w7_lot="+ $3.50 per lot per side on Raw Spread", w7_live="Live",
    w7_q=("هل أقدر أودع بالدرهم؟", "Can I fund in AED?"), w7_a="Yes, by local bank transfer.", w7_chips=["AED", "Swap-free", "Local bank transfer", "Every account type"],
    of_k="Welcome offer", of_h="Double your first deposit", of_p="Open an account, fund it and trade to get a 100% bonus on your first deposit, plus 50% extra every time you top up*.",
    of_big="100%", of_sub="on your first deposit", of_plus="+50% on every top-up",
    of_steps=[("Apply", "Upload your documents and complete the short application."),
              ("Fund", "Choose from fast, secure payment methods."),
              ("Get your bonus", "Opt in from your client area and start trading.")],
    of_btn="Claim your bonus", of_note="*Terms and conditions apply.",
    pr_k="Next-generation pricing", pr_h="Raw spreads from 0.0",
    pr_p="Spreads from 0.0 pips on major pairs with a $3.50 commission per lot per side, so you see every cost before you trade.",
    pr_from="Spreads from", pr_btn="Open a Raw Spread account", pr_more="How raw pricing works",
    pr_note="Spreads are variable and may be wider than shown in fast markets.",
    pl5_k="Platforms", pl5_h="Trade without compromise", pl5_p="Flexibility, speed and the tools you need, on every screen.",
    pl5=[("TharwaFX app", "Quick trade, TradingView charts, price alerts and instant deposits, on iPhone and Android.", "/platforms/app", "phone-mock",
          "iPhone and Android", ["One-tap trades with stop loss and take profit", "TradingView charts and price alerts", "Deposit and withdraw inside the app"], "Get the app"),
         ("WebTrader", "TradingView charts and indicators, one-click trading and your whole account, in any browser.", "/platforms/webtrader", "band-platforms",
          "Any browser", ["Nothing to download or install", "TradingView charts with 100+ indicators", "Funding, history and support in one place"], "Open WebTrader"),
         ("MetaTrader 5", "Advanced charts, expert advisors and depth of market, with VPS hosting close to our servers.", "/platforms/mt5", "platform-showcase",
          "Windows, Mac and mobile", ["Expert advisors and algorithmic trading", "Depth of market and 21 timeframes", "VPS hosting close to our servers"], "Download MT5")],
    learn="Learn more",
    pl5_btn="Choose your platform",
    tv_k="TradingView", tv_h="See the market through TradingView",
    tv_p="Connect your TharwaFX account to TradingView and trade straight from the chart, with its drawing tools, alerts and community ideas.",
    tv_btn="Explore TradingView",
    ps_k="Made for you", ps_h="Content for your level", ps_me="I am",
    ps=[("New to trading", [("What is forex?", "/academy/forex-basics/3"), ("Courses for beginners", "/academy"), ("Trading glossary", "/tools/glossary"), ("Practise on a free demo", "/demo")]),
        ("An experienced trader", [("Spreads and commissions", "/trading/spreads"), ("Leverage and margin", "/trading/leverage"), ("Pip, margin and swap calculators", "/tools/calculators"), ("Economic calendar", "/tools/calendar")])],
    ar5_k="Stay ahead", ar5_h="Latest insights", ar5_p="Markets always move. Read the latest analysis from the Tharwa team.",
    ar5=[("Market analysis", "What a stronger dollar means for gold this week", "blog-gold-dollar"),
         ("Forex", "Five sessions, one calendar: planning your trading week", "market-forex"),
         ("Education", "Why position size matters more than entry", "market-indices")],
    ar5_btn="News and analysis", read="Read",
    tr_k="Trust", tr_h="A trading partner you can trust",
    tr=[("Segregated client money", "Client funds are held apart from company funds at tier-1 banks."),
        ("Quality execution", "Orders filled in about 30 ms through Equinix LD4 and DX1."),
        ("Transparent pricing", "Every spread, commission and swap is published. Nothing hidden."),
        ("Check our licence", "See our regulatory details and verify them on the public register.")],
    tr_btn="Regulation")
T["ar"].update(
    hero0=("كل الأسواق، في كل ساعة تهمّك", "تداول العملات والذهب والمؤشرات والأسهم والعملات الرقمية من حساب واحد، بالعربية أو الإنجليزية.", "ابدأ التداول", "/register", "رأس مالك معرض للخطر."),
    m6_k="الأسواق", m6_h="أسواق أكثر، بحساب واحد", m6_p="عقود فروقات على أكثر من 2,000 أداة، بنفس الدخول والرصيد والدعم.",
    m6=[("العملات", "تسعير خام على أكثر من 60 زوجاً", "سبريد ضيق على الأزواج الرئيسية والثانوية والنادرة مثل EUR/USD وUSD/AED، مع عمولة منخفضة وواضحة.", "/markets/forex", "market-forex", ["EUR/USD", "GBP/USD", "USD/JPY", "USD/AED"]),
        ("المعادن", "الذهب والفضة الفورية", "الذهب والفضة بسبريد خام يبدأ من 0.0.", "/markets/metals", "market-metals", ["XAU/USD", "XAG/USD"]),
        ("الأسهم", "أسهم عالمية", "كبرى الشركات الأمريكية، شراءً أو بيعاً.", "/markets/stocks", "market-stocks", ["NVDA", "TSLA", "AAPL"]),
        ("المؤشرات", "أبرز المؤشرات", "المؤشرات المرجعية العالمية في مكان واحد.", "/markets/indices", "market-indices", ["NAS100", "US30", "GER40"]),
        ("السلع", "الطاقة", "من النفط الخام إلى الغاز الطبيعي.", "/markets/commodities", "market-commodities", ["USOIL", "UKOIL", "NATGAS"])],
    m6_all="كل الأسواق", explore="استكشف",
    w5_k="لماذا ثروة", w5_h="صُممت حول المتداول", w5_p="تسعير تنافسي وتنفيذ سريع وفريق يتحدث لغتك على مدار الساعة.",
    w5=[("ميتاتريدر 5", "تداول أكثر من 2,000 أداة على MT5 بنقرة واحدة، مع المستشارين الخبراء وعمق السوق.", "/platforms/mt5", "اكتشف MT5"),
        ("أسعار تنافسية", "اختر الحساب القياسي بدون عمولة، أو الحساب الخام من 0.0 نقطة مع 3.50$ لكل لوت لكل جهة.", "/trading/spreads", "اطّلع على أسعارنا"),
        ("دعم عربي على مدار الساعة", "فريق حقيقي عبر الدردشة والهاتف وواتساب، بالعربية والإنجليزية.", "/contact", "تواصل معنا"),
        ("مصممة للمنطقة", "تحويلات بنكية محلية بالدرهم وحسابات إسلامية بدون فوائد على جميع أنواع الحسابات.", "/accounts/islamic", "الحسابات الإسلامية")],
    w7_pips="نقطة من", w7_lot="+ 3.50$ لكل لوت لكل جهة على الحساب الخام", w7_live="مباشر",
    w7_q=("Can I fund in AED?", "هل أقدر أودع بالدرهم؟"), w7_a="أكيد، عبر تحويل بنكي محلي.", w7_chips=["درهم", "بدون فوائد", "تحويل بنكي محلي", "كل أنواع الحسابات"],
    of_k="عرض الترحيب", of_h="ضاعف إيداعك الأول", of_p="افتح حساباً وموّله وتداول لتحصل على مكافأة 100% على إيداعك الأول، و50% إضافية في كل مرة تشحن فيها حسابك*.",
    of_big="100%", of_sub="على إيداعك الأول", of_plus="+50% على كل شحن",
    of_steps=[("قدّم طلبك", "ارفع مستنداتك وأكمل الطلب القصير."),
              ("موّل حسابك", "اختر من بين طرق دفع سريعة وآمنة."),
              ("احصل على مكافأتك", "فعّلها من منطقة العملاء وابدأ التداول.")],
    of_btn="احصل على مكافأتك", of_note="*تطبق الشروط والأحكام.",
    pr_k="تسعير من الجيل التالي", pr_h="سبريد خام يبدأ من 0.0",
    pr_p="سبريد يبدأ من 0.0 نقطة على الأزواج الرئيسية مع عمولة 3.50$ لكل لوت لكل جهة، لترى كل تكلفة قبل أن تتداول.",
    pr_from="سبريد يبدأ من", pr_btn="افتح حساباً خاماً", pr_more="كيف يعمل التسعير الخام",
    pr_note="السبريد متغير وقد يكون أوسع مما هو معروض في الأسواق السريعة.",
    pl5_k="المنصات", pl5_h="تداول بلا تنازلات", pl5_p="مرونة وسرعة والأدوات التي تحتاجها، على كل شاشة.",
    pl5=[("تطبيق ثروة", "تداول سريع ورسوم TradingView وتنبيهات الأسعار وإيداع فوري، على آيفون وأندرويد.", "/platforms/app", "phone-mock-ar",
          "آيفون وأندرويد", ["صفقات بلمسة واحدة مع وقف الخسارة وجني الأرباح", "رسوم TradingView وتنبيهات الأسعار", "الإيداع والسحب من داخل التطبيق"], "حمّل التطبيق"),
         ("منصة الويب", "رسوم ومؤشرات TradingView وتداول بنقرة واحدة وحسابك كاملاً، من أي متصفح.", "/platforms/webtrader", "band-platforms",
          "أي متصفح", ["لا شيء لتحميله أو تثبيته", "رسوم TradingView مع أكثر من 100 مؤشر", "التمويل والسجل والدعم في مكان واحد"], "افتح منصة الويب"),
         ("ميتاتريدر 5", "رسوم متقدمة ومستشارون خبراء وعمق السوق، مع استضافة VPS قرب خوادمنا.", "/platforms/mt5", "platform-showcase",
          "ويندوز وماك والجوال", ["المستشارون الخبراء والتداول الآلي", "عمق السوق و21 إطاراً زمنياً", "استضافة VPS قرب خوادمنا"], "حمّل MT5")],
    learn="اعرف المزيد",
    pl5_btn="اختر منصتك",
    tv_k="TradingView", tv_h="شاهد السوق عبر TradingView",
    tv_p="اربط حسابك في ثروة بمنصة TradingView وتداول مباشرة من الرسم البياني، مع أدوات الرسم والتنبيهات وأفكار المجتمع.",
    tv_btn="استكشف TradingView",
    ps_k="مخصص لك", ps_h="محتوى يناسب مستواك", ps_me="أنا",
    ps=[("جديد في التداول", [("ما هو الفوركس؟", "/academy/forex-basics/3"), ("دورات للمبتدئين", "/academy"), ("قاموس التداول", "/tools/glossary"), ("تدرّب على حساب تجريبي مجاني", "/demo")]),
        ("متداول متمرس", [("السبريد والعمولات", "/trading/spreads"), ("الرافعة المالية والهامش", "/trading/leverage"), ("حاسبات النقطة والهامش والتبييت", "/tools/calculators"), ("المفكرة الاقتصادية", "/tools/calendar")])],
    ar5_k="ابقَ في المقدمة", ar5_h="أحدث التحليلات", ar5_p="الأسواق تتحرك دائماً. اقرأ أحدث تحليلات فريق ثروة.",
    ar5=[("تحليل السوق", "ماذا يعني الدولار القوي للذهب هذا الأسبوع", "blog-gold-dollar"),
         ("الفوركس", "خمس جلسات وتقويم واحد: خطط لأسبوع تداولك", "market-forex"),
         ("تعليم", "لماذا حجم الصفقة أهم من نقطة الدخول", "market-indices")],
    ar5_btn="الأخبار والتحليلات", read="اقرأ",
    tr_k="الثقة", tr_h="شريك تداول يمكنك الوثوق به",
    tr=[("أموال العملاء منفصلة", "أموال العملاء محفوظة بشكل منفصل عن أموال الشركة لدى بنوك من الدرجة الأولى."),
        ("تنفيذ عالي الجودة", "تنفيذ الأوامر خلال نحو 30 جزءاً من الثانية عبر Equinix LD4 وDX1."),
        ("تسعير شفاف", "كل سبريد وعمولة وفائدة تبييت منشورة. لا شيء مخفي."),
        ("تحقق من ترخيصنا", "اطّلع على تفاصيلنا التنظيمية وتحقق منها في السجل العام.")],
    tr_btn="التنظيم")

ICO5 = {
    "mt5": '<rect x="4" y="6" width="26" height="18" rx="2"/><path d="M9 19l5-5 4 3 7-7"/><path d="M12 29h10"/>',
    "price": '<circle cx="17" cy="17" r="12"/><path d="M21 12.5c-1-1.2-2.4-1.8-4-1.8-2.2 0-3.8 1.1-3.8 2.8 0 4 8 2.1 8 6 0 1.8-1.7 3-4 3-1.8 0-3.3-.7-4.3-2M17 8v3M17 23v3"/>',
    "chat": ICO["chat"],
    "region": '<circle cx="17" cy="17" r="12"/><path d="M5 17h24M17 5c3.5 3.4 5 7.4 5 12s-1.5 8.6-5 12c-3.5-3.4-5-7.4-5-12s1.5-8.6 5-12z"/>',
    "safe": ICO["safe"], "fast": ICO["fast"], "spread": ICO["spread"],
    "check": '<rect x="6" y="4" width="22" height="26" rx="2"/><path d="M11 17l4 4 8-8"/>',
}


def ic5(name):
    return f'<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO5[name]}</svg>'


def render(lang):
    t, L = T[lang], (lambda p: p if p.startswith("#") else B.localize(p, lang))
    ar = lang == "ar"
    arrow = "←" if ar else "→"
    v4 = render_v4(lang)
    cut = lambda html, start, end=None: html[html.index(start):(html.index(end, html.index(start)) if end else None)]
    hero = v4[:v4.index('<section class="band4 q4"')]
    h, p, cta, href, tc = t["hero0"]
    first = (f'<div class="h3-slide"><h1>{h}</h1><p>{p}</p><a class="btn btn-g btn-lg" href="{L(href)}">{cta}</a><div class="tc">{tc}</div></div>')
    hero = hero.replace('<div class="h3-slide"><h1>', '<div class="h3-slide" aria-hidden="true" inert><h2 class="h3-h">', 1)
    hero = re.sub(r'(<div class="h3-slide" aria-hidden="true" inert><h2 class="h3-h">[^<]*)</h1>', r'\g<1></h2>', hero, 1)
    hero = hero.replace('data-h3-slides>', 'data-h3-slides>' + first, 1)
    dots = hero[hero.index('data-h3-dots>') + len('data-h3-dots>'):hero.index('</div>', hero.index('data-h3-dots>'))]
    n = dots.count("<button")
    new_dots = "".join(f'<button type="button" aria-label="{t["slide"]} {i + 1}"{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(n + 1))
    hero = hero.replace(dots, new_dots, 1)

    q4 = cut(v4, '<section class="band4 q4"', '<section class="band4">')
    money = cut(v4, '<section class="band4 money4"', '<section class="band4 alt4" id="accounts">')
    accounts = cut(v4, '<section class="band4 alt4" id="accounts">', '<section class="band4" id="start">')
    close = cut(v4, '<section class="close4"')

    def img(name, alt="", cls=""):
        return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{B.img_url(name)}" alt="{alt}" loading="lazy" decoding="async">'

    # markets: a bento of five, forex large
    def chips(sy):
        return "".join(f'<em dir="ltr">{x}</em>' for x in sy)
    cards = "".join(f'<a class="m7 m7-{i}" href="{L(u)}"><span class="m7-pic">{img(im)}</span><span class="m7-b"><small>{c}</small><b>{a}</b>'
                    f'<span class="m7-d">{b}</span><span class="m7-sy">{chips(sy)}</span></span><i class="m7-go" aria-hidden="true">{arrow}</i></a>'
                    for i, (c, a, b, u, im, sy) in enumerate(t["m6"]))
    markets = (f'<section class="band4" id="markets"><div class="wrap"><div class="hd7"><div><div class="k3">{t["m6_k"]}</div><h2>{t["m6_h"]}</h2>'
               f'<p class="lead3">{t["m6_p"]}</p></div><a class="btn btn-o" href="{L("/markets")}">{t["m6_all"]}</a></div><div class="m7s">{cards}</div></div></section>')
    # why: four cards, each with a small product visual
    spark = ('<svg class="w7-sp" viewBox="0 0 200 48" preserveAspectRatio="none" aria-hidden="true"><path class="a" d="M0 40 L18 36 L34 38 L52 28 L70 31 L88 22 L106 25 L124 15 L142 19 L160 10 L178 13 L200 4 V48 H0Z"/>'
             '<path class="l" d="M0 40 L18 36 L34 38 L52 28 L70 31 L88 22 L106 25 L124 15 L142 19 L160 10 L178 13 L200 4"/></svg>')
    vis = [
        (f'<div class="w7-tk"><div class="w7-tk-h"><b dir="ltr">EUR/USD</b><span class="w7-live">{t["w7_live"]}</span></div>{spark}'
         f'<div class="w7-tk-b"><span class="s"><small>{t["sell"]}</small><b dir="ltr">1.08<em>41</em>2</b></span><span class="b"><small>{t["buy"]}</small><b dir="ltr">1.08<em>41</em>9</b></span></div></div>'),
        f'<div class="w7-pr"><small>{t["w7_pips"]}</small><b dir="ltr">0.0</b><span>{t["w7_lot"]}</span></div>',
        (f'<div class="w7-chat"><p class="q" dir="auto">{t["w7_q"][0]}</p><p class="q" dir="auto">{t["w7_q"][1]}</p>'
         f'<p class="a" dir="auto"><i>{B.ICON}</i>{t["w7_a"]}</p></div>'),
        '<div class="w7-ch">' + "".join(f'<span>{x}</span>' for x in t["w7_chips"]) + '</div>',
    ]
    keys = ["mt5", "price", "chat", "region"]
    why = "".join(f'<div class="w7 w7-{i}"><div class="w7-t"><i>{ic5(k)}</i><h3>{a}</h3><p>{b}</p><a class="lk5" href="{L(u)}">{c} <span aria-hidden="true">{arrow}</span></a></div>'
                  f'<div class="w7-v">{v}</div></div>'
                  for i, (k, (a, b, u, c), v) in enumerate(zip(keys, t["w5"], vis)))
    why = (f'<section class="band4 alt4" id="why"><div class="wrap"><div class="hd7"><div><div class="k3">{t["w5_k"]}</div><h2>{t["w5_h"]}</h2>'
           f'<p class="lead3">{t["w5_p"]}</p></div><a class="btn btn-g" href="{L("/register")}">{t["start"]}</a></div><div class="w7s">{why}</div></div></section>')
    # offer
    steps = "".join(f'<li><b>{i + 1}</b><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(t["of_steps"]))
    offer = (f'<section class="band4" id="offer"><div class="wrap"><div class="of7">'
             f'<div class="of7-pic">{img("offer-gift")}<div class="of7-badge"><small>{t["of_k"]}</small><b dir="ltr">{t["of_big"]}</b>'
             f'<span>{t["of_sub"]}</span><em>{t["of_plus"]}</em></div></div>'
             f'<div class="of7-c"><div class="k3">{t["of_k"]}</div><h2>{t["of_h"]}</h2><p class="lead3">{t["of_p"]}</p><ol class="of7-steps">{steps}</ol>'
             f'<div class="of7-a"><a class="btn btn-g" href="{L("/register")}">{t["of_btn"]}</a><span class="note3">{t["of_note"]}</span></div></div></div></div></section>')
    # pricing: the quote cards beside a big 0.0
    start_g = q4.index('<div class="qc4-grid"')
    end_g = q4.index('<div><div class="k3">', start_g)
    grid = q4[start_g:end_g]
    pricing = (f'<section class="band4 q4" id="raw"><div class="wrap q4-in"><div>{grid}</div>'
               f'<div><div class="k3">{t["pr_k"]}</div><h2>{t["pr_h"]}</h2><p class="lead3">{t["pr_p"]}</p>'
               f'<div class="pr5"><small>{t["pr_from"]}</small><b>0.0</b><span>pips</span></div>'
               f'<div class="btns3"><a class="btn btn-g" href="{L("/accounts/raw-spread")}">{t["pr_btn"]}</a><a class="btn btn-o" href="{L("/trading/spreads")}">{t["pr_more"]}</a></div>'
               f'<div class="note3">{t["pr_note"]}</div></div></div></section>')
    # platforms tabs: one stage per platform, copy and features beside a picture
    tick = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 10.5l3.2 3.2L15 7"/></svg>'
    tabs = "".join(f'<button type="button" role="tab" id="pl5-t{i}" aria-controls="pl5-p{i}" aria-selected="{"true" if i == 0 else "false"}">{p[0]}</button>'
                   for i, p in enumerate(t["pl5"]))
    panes = "".join(f'<div class="pl5-p pl7" role="tabpanel" id="pl5-p{i}" aria-labelledby="pl5-t{i}"{"" if i == 0 else " hidden"}>'
                    f'<div class="pl7-c"><span class="pl7-tag">{tag}</span><h3>{a}</h3><p>{b}</p>'
                    f'<ul class="pl7-f">{"".join(f"<li><i>{tick}</i>{x}</li>" for x in feats)}</ul>'
                    f'<div class="pl7-a"><a class="btn btn-g" href="{L(u)}">{cta}</a><a class="lk5" href="{L(u)}">{t["learn"]} <span aria-hidden="true">{arrow}</span></a></div></div>'
                    f'<div class="pl7-pic pl7-{im.split("-")[0]}">{img(im)}</div></div>'
                    for i, (a, b, u, im, tag, feats, cta) in enumerate(t["pl5"]))
    platforms = (f'<section class="band4 alt4" id="platforms"><div class="wrap"><div class="hd5 c4"><div class="k3">{t["pl5_k"]}</div><h2>{t["pl5_h"]}</h2>'
                 f'<p class="lead3">{t["pl5_p"]}</p></div><div class="pl5" data-tabs5><div class="seg5" role="tablist">{tabs}</div>{panes}</div>'
                 f'<div class="c4 pl7-all"><a class="lk5" href="{L("/platforms")}">{t["pl5_btn"]} <span aria-hidden="true">{arrow}</span></a></div></div></section>')
    tv = (f'<section class="band4" id="tradingview"><div class="wrap"><div class="tv5"><div><div class="k3">{t["tv_k"]}</div><h2>{t["tv_h"]}</h2>'
          f'<p class="lead3">{t["tv_p"]}</p><a class="btn btn-o" href="{L("/platforms/tradingview")}">{t["tv_btn"]}</a></div>'
          '<svg class="tv5-c" viewBox="0 0 400 180" preserveAspectRatio="none" aria-hidden="true">'
          + "".join(f'<g class="{"up" if (i * 7) % 3 else "dn"}"><line x1="{14 + i * 19}" x2="{14 + i * 19}" y1="{60 + (i * 37) % 60 - i * 2}" y2="{120 + (i * 23) % 40 - i * 2}"/>'
                    f'<rect x="{9 + i * 19}" y="{75 + (i * 37) % 50 - i * 2}" width="10" height="{18 + (i * 13) % 26}"/></g>' for i in range(20))
          + '<path class="ma" d="M0,140 C60,130 110,120 160,104 S260,80 300,70 S370,52 400,44"/></svg></div></div></section>')
    # content by experience
    who = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{a}</button>' for i, (a, _) in enumerate(t["ps"]))
    lists = "".join(f'<ul class="ps5-l"{"" if i == 0 else " hidden"} data-i="{i}">' + "".join(
        f'<li><a href="{L(u)}"><span>{x}</span><i aria-hidden="true">{arrow}</i></a></li>' for x, u in items) + '</ul>' for i, (_, items) in enumerate(t["ps"]))
    personal = (f'<section class="band4 alt4" id="learn"><div class="wrap ps5"><div><div class="k3">{t["ps_k"]}</div><h2>{t["ps_h"]}</h2>'
                f'<div class="ps5-me"><span>{t["ps_me"]}</span><div class="seg5" role="tablist" data-ps5>{who}</div></div></div><div>{lists}</div></div></section>')
    # trust
    tk = ["safe", "fast", "spread", "check"]
    trust = "".join(f'<div class="t5"><i>{ic5(k)}</i><h3>{a}</h3><p>{b}</p></div>' for k, (a, b) in zip(tk, t["tr"]))
    trust = (f'<section class="band4" id="trust"><div class="wrap"><div class="hd5 c4"><div class="k3">{t["tr_k"]}</div><h2>{t["tr_h"]}</h2></div>'
             f'<div class="t5s">{trust}</div><div class="c4"><a class="btn btn-o" href="{L("/regulation")}">{t["tr_btn"]}</a></div></div></section>')
    # articles
    arts = "".join(f'<a class="a5" href="{L("/blog/article")}"><span class="a5-pic">{img(im)}</span><small>{k}</small><h3>{h}</h3>'
                   f'<i>{t["read"]} <span aria-hidden="true">{arrow}</span></i></a>' for k, h, im in t["ar5"])
    articles = (f'<section class="band4 alt4" id="insights"><div class="wrap"><div class="mk-head"><div><div class="k3">{t["ar5_k"]}</div><h2>{t["ar5_h"]}</h2>'
                f'<p class="lead3">{t["ar5_p"]}</p></div><a class="btn btn-o" href="{L("/blog")}">{t["ar5_btn"]}</a></div><div class="a5s">{arts}</div></div></section>')
    money = money.replace('<section class="band4 money4"', '<section class="band4 alt4 money4"', 1)
    accounts = accounts.replace('<section class="band4 alt4" id="accounts">', '<section class="band4" id="accounts">', 1)
    return hero + markets + why + offer + pricing + platforms + tv + personal + money + accounts + trust + articles + close
