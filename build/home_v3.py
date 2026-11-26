"""Home page (P01), built to the TharwaFX_Website.html reference and the brand book (TharwaFX_Logo_Brand_UI.pdf):
a full-bleed 3D hero with centred sliding headlines and a stats bar, live markets with tabs, why TharwaFX, platforms,
accounts, the app, three steps and a closing band. English and Arabic copy live side by side here."""
import json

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
    mo_btn="Payment methods", mo_note="Your bank or wallet may charge its own fees.", mo_alt="A phone and a green card",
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
    mo_btn="طرق الدفع", mo_note="قد يفرض بنكك أو محفظتك رسوماً خاصة.", mo_alt="هاتف وبطاقة خضراء",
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


def render(lang):
    t, L = T[lang], (lambda p: p if p.startswith("#") else B.localize(p, lang))
    old = render_v3(lang)
    hero, rest = old.split('<section class="band" id="markets">', 1)
    markets = '<section class="band" id="markets">' + rest.split('<section class="band" id="why"', 1)[0]
    accounts = '<section class="band" id="accounts"' + rest.split('<section class="band" id="accounts"', 1)[1].split(
        '<section class="band" style="padding-top:0"><div class="wrap"><div class="app3', 1)[0]
    price = {r[0]: r[3] for k in DATA for r in DATA[k]}
    btns = (f'<div class="btns3"><a class="btn btn-g" href="{L("/register")}">{t["start"]}</a>'
            f'<a class="btn btn-o" href="{L("/demo")}">{t["demo"]}</a></div>')

    cards = ""
    for sym, d, sp in QUOTES:
        unit = .01 if d == 2 else 1e-4
        bid, ask = f"{price[sym]:.{d}f}", f"{price[sym] + sp * unit:.{d}f}"
        cards += (f'<div class="qc4" data-q="{sym}" data-d="{d}" data-p="{price[sym]}" data-sp="{sp * unit}">'
                  f'<div class="qc4-h"><b>{sym}</b><span class="up" data-k="ch">+0.00%</span></div>'
                  f'<div class="qc4-p"><div><small>{t["q_bid"]}</small><div class="px" data-k="bid">{big(bid)}</div></div>'
                  f'<div><small>{t["q_ask"]}</small><div class="px" data-k="ask">{big(ask)}</div></div></div>'
                  f'<div class="qc4-s"><small>{t["q_sp"]}</small><b>{sp}</b></div>'
                  f'<div class="qc4-b"><a class="sell" href="{L("/register")}">{t["sell"]}</a><a class="buy" href="{L("/register")}">{t["buy"]}</a></div></div>')
    raw = (f'<section class="band4 dark-island q4" id="raw"><div class="wrap q4-in"><div class="qc4-grid" data-q4>{cards}</div>'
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
    mo = "".join(f'<div class="mo4"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["mo"])
    pays = "".join(f'<span class="pay4"><img src="/assets/img/payments/{n}.svg" alt="{n}" loading="lazy"></span>' for n in PAY)
    money = (f'<section class="band4" id="funding"><div class="wrap split4-in"><div><h2>{t["mo_h"]}</h2><div class="mos4">{mo}</div>'
             f'<div class="pays4">{pays}</div><a class="btn btn-g" href="{L("/funding/deposits")}">{t["mo_btn"]}</a><div class="note3">{t["mo_note"]}</div></div>'
             f'<div class="pic4">{img("video-deposit", t["mo_alt"])}</div></div></section>')
    accounts = accounts.replace('<section class="band" id="accounts" style="padding-top:0">', '<section class="band4 alt4" id="accounts">', 1)
    steps = "".join(f'<div class="st4"><div class="n">{i + 1}</div><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(t["steps4"]))
    start = (f'<section class="band4" id="start"><div class="wrap"><h2 class="c4">{t["st4_h"]}</h2><div class="steps4">{steps}</div>'
             f'<div class="c4"><a class="btn btn-g btn-lg" href="{L("/register")}">{t["open"]}</a><div class="note3">{t["risk"]}</div></div></div></section>')
    close = (f'<section class="close4 dark-island" style="--bg:url({B.img_url("band-close")})"><div class="wrap c4"><h2>{t["cl4_h"]}</h2><p class="lead3">{t["cl4_p"]}</p>'
             f'<div class="btns3"><a class="btn btn-g btn-lg" href="{L("/register")}">{t["get"]}</a><a class="btn btn-o btn-lg" href="{L("/demo")}">{t["demo"]}</a></div></div></section>')
    return hero + raw + spreads + execution + platforms + markets + money + accounts + start + close
