// Shared visual playback speed; functional timers keep real-world timing.
window.TFX_MOTION_RATE = 0.5;
// TharwaFX public site: navigation, banners, toggles, forms, calculators,
// glossary and search. No dependencies; every feature checks for its markup.
(function () {
  "use strict";
  var doc = document.documentElement;
  var AR = doc.lang === "ar";
  var page = document.body.getAttribute("data-page") || "";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var L = AR ? {
    soon: "قريباً. سيُضاف هذا الرابط قبل الإطلاق.",
    thanks: "شكراً على ملاحظتك.",
    required: "هذا الحقل مطلوب.",
    email: "أدخل بريداً إلكترونياً كاملاً.",
    demoDone: "تم استلام طلبك. ستصلك تفاصيل الدخول إلى الحساب التجريبي على بريدك الإلكتروني.",
    contactDone: "وصلت رسالتك. سيرد عليك فريقنا قريباً.",
    margin: "الهامش", pip: "قيمة النقطة", swap: "التبييت", profit: "الربح", currency: "العملات",
    marginReq: "الهامش المطلوب", contract: "قيمة العقد", pipValue: "قيمة النقطة", swapCost: "تكلفة التبييت",
    result: "الربح أو الخسارة", converted: "المبلغ المحوّل", note: "التقديرات تستخدم أسعاراً نموذجية وقد تختلف القيم الفعلية.",
    acc: "عملة الحساب", inst: "الأداة", lots: "اللوتات", lev: "الرافعة", nights: "عدد الليالي", side: "الاتجاه",
    buy: "شراء", sell: "بيع", open: "سعر الفتح", close: "سعر الإغلاق", amount: "المبلغ", from: "من", to: "إلى", calc: "احسب",
    perNight: "لكل ليلة", none: "لا توجد نتائج لـ", results: "نتيجة", resultsFor: "نتائج البحث عن"
  } : {
    soon: "Coming soon. This link will be added before launch.",
    thanks: "Thanks for your feedback.",
    required: "This field is required.",
    email: "Enter a full email address.",
    demoDone: "Request received. Your demo login details will arrive by email.",
    contactDone: "Message received. Our team will reply soon.",
    margin: "Margin", pip: "Pip value", swap: "Swap", profit: "Profit", currency: "Currency",
    marginReq: "Margin required", contract: "Contract value", pipValue: "Pip value", swapCost: "Swap cost",
    result: "Profit or loss", converted: "Converted amount", note: "Estimates use sample prices. Live values can differ.",
    acc: "Account currency", inst: "Instrument", lots: "Lots", lev: "Leverage", nights: "Nights held", side: "Direction",
    buy: "Buy", sell: "Sell", open: "Open price", close: "Close price", amount: "Amount", from: "From", to: "To", calc: "Calculate",
    perNight: "per night", none: "No results for", results: "results", resultsFor: "Results for"
  };

  // ---------------------------------------------------------------- toast
  var toastEl = $("#toast"), toastTimer;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.hidden = true; }, 3200);
  }
  document.addEventListener("click", function (e) {
    var soon = e.target.closest("[data-soon]");
    if (soon) { e.preventDefault(); toast(L.soon); }
    var fb = e.target.closest("[data-feedback]");
    if (fb) { fb.parentNode.innerHTML = '<span class="sm mut">' + L.thanks + "</span>"; }
  });

  // ---------------------------------------------------------------- header
  var triggers = $$(".nav-t");
  function closeMega(except) {
    triggers.forEach(function (t) {
      if (t === except) return;
      t.setAttribute("aria-expanded", "false");
      var p = document.getElementById(t.getAttribute("aria-controls"));
      if (p) p.hidden = true;
    });
  }
  function openMega(t) {
    closeMega(t);
    t.setAttribute("aria-expanded", "true");
    document.getElementById(t.getAttribute("aria-controls")).hidden = false;
  }
  var hoverTimer;
  triggers.forEach(function (t) {
    t.addEventListener("click", function () {
      t.getAttribute("aria-expanded") === "true" ? closeMega() : openMega(t);
    });
    t.parentNode.addEventListener("mouseenter", function () {
      if (!matchMedia("(hover:hover)").matches) return;
      clearTimeout(hoverTimer);
      hoverTimer = setTimeout(function () { openMega(t); }, 90);
    });
  });
  var nav = $("#nav");
  if (nav) {
    nav.addEventListener("mouseleave", function () { clearTimeout(hoverTimer); if (matchMedia("(hover:hover)").matches) closeMega(); });
    $$(".mega").forEach(function (m) { m.addEventListener("mouseenter", function () { clearTimeout(hoverTimer); }); });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var open = triggers.filter(function (t) { return t.getAttribute("aria-expanded") === "true"; })[0];
    closeMega();
    if (open) open.focus();
    setDrawer(false);
  });
  document.addEventListener("click", function (e) { if (!e.target.closest("#nav")) closeMega(); });

  var burger = $(".burger:not(.app-burger)"), drawer = $("#drawer");
  function setDrawer(on) {
    if (!burger || !drawer) return;
    burger.setAttribute("aria-expanded", on ? "true" : "false");
    drawer.hidden = !on;
    document.body.classList.toggle("lock", on);
  }
  if (burger && drawer) burger.addEventListener("click", function () { setDrawer(drawer.hidden); });

  // ---------------------------------------------------------------- cookies
  var cookie = $("#cookie"), consent = null;
  try { consent = localStorage.getItem("tfx-consent"); } catch (e) {}
  if (cookie && !consent) cookie.hidden = false;
  $$("[data-cookie]").forEach(function (b) {
    b.addEventListener("click", function () {
      try { localStorage.setItem("tfx-consent", b.getAttribute("data-cookie")); } catch (e) {}
      cookie.hidden = true;
    });
  });

  // ---------------------------------------------------------------- toggles
  function group(selector, onChange) {
    $$(selector).forEach(function (wrap) {
      var btns = $$(":scope > button:not([type=submit]):not([data-act])", wrap);
      btns.forEach(function (b) {
        b.addEventListener("click", function () {
          btns.forEach(function (x) { x.classList.toggle("on", x === b); x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
          if (onChange) onChange(b, wrap);
        });
      });
    });
  }
  // Spreads page: filter rows by asset class.
  var CAT = { EURUSD: "Forex", GBPUSD: "Forex", USDJPY: "Forex", AUDUSD: "Forex", USDCHF: "Forex", USDAED: "Forex",
    XAUUSD: "Metals", XAGUSD: "Metals", US30: "Indices", US500: "Indices", NAS100: "Indices", USOIL: "Energy", UKOIL: "Energy", BTCUSD: "Crypto", ETHUSD: "Crypto" };
  group(".row:not([data-letters])", function (b, wrap) {
    if (page !== "P12" || !b.classList.contains("pill")) return;
    var want = b.textContent.trim();
    var table = wrap.closest(".wrap").querySelector("table");
    $$("tr", table).slice(1).forEach(function (tr) {
      var sym = tr.querySelector("b.mono");
      tr.hidden = want !== "All" && sym && CAT[sym.textContent.trim()] !== want;
    });
  });
  group(".seg");
  group(".tabs");

  // ---------------------------------------------------------------- forms
  function validate(form) {
    var ok = true;
    $$(".err-t", form).forEach(function (n) { n.remove(); });
    $$("[required]", form).forEach(function (f) {
      var bad = !f.value.trim() || (f.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.value.trim()));
      f.setAttribute("aria-invalid", bad ? "true" : "false");
      if (bad) {
        var msg = document.createElement("span");
        msg.className = "err-t";
        msg.id = f.id + "-err";
        msg.textContent = f.value.trim() ? L.email : L.required;
        f.setAttribute("aria-describedby", msg.id);
        f.parentNode.appendChild(msg);
        if (ok) f.focus();
        ok = false;
      }
    });
    return ok;
  }
  $$("form[data-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate(form)) return;
      // No backend yet: the client area (phase B) will receive these submissions.
      var kind = form.getAttribute("data-form");
      form.innerHTML = '<div class="done"><div class="ok" aria-hidden="true">✓</div><h3>' +
        (kind === "demo" ? (AR ? "تم" : "You are all set") : (AR ? "شكراً لك" : "Thank you")) +
        '</h3><p class="mut sm mt8">' + (kind === "demo" ? L.demoDone : L.contactDone) + "</p></div>";
    });
  });

  // ---------------------------------------------------------------- calculators
  var calcForm = $("form[data-calc]");
  if (calcForm) {
    fetch("/assets/instruments.json").then(function (r) { return r.json(); }).then(function (D) { calculators(calcForm, D); });
  }
  var FX = { USD: 1, EUR: 1 / 1.16695, GBP: 1 / 1.32588, AED: 3.6725, JPY: 152.418, CHF: 0.88341, AUD: 1 / 0.65912 };
  function num(v) { return parseFloat(String(v).replace(/[^0-9.\-]/g, "")) || 0; }
  function money(v, cur) {
    var sign = v < 0 ? "−" : "";
    var s = Math.abs(v).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    return sign + (cur === "USD" ? "$" + s : s + " " + cur);
  }
  function toUSD(amount, quote, price) {
    // Quote-currency amount to USD using sample rates.
    if (quote === "USD") return amount;
    return amount / (FX[quote] || price);
  }
  function contractUSD(sym, d, lots, price) {
    if (d.q === "USD") return price * d.c * lots;
    if (sym.indexOf("USD") === 0) return d.c * lots;
    return toUSD(price * d.c * lots, d.q, price);
  }
  function calculators(form, D) {
    var syms = Object.keys(D);
    if (page === "P13") {
      var go13 = function () {
        var s = form.querySelector("select[name=instrument]").value;
        var lots = num(form.querySelector("input[name=lots]").value);
        var lev = num(form.querySelector("select[name=leverage]").value.split(":")[1]);
        var d = D[s] || D.EURUSD;
        var cv = contractUSD(s, d, lots, s === "EURUSD" ? 1.16692 : d.p);
        form.querySelector("[data-calc-margin]").textContent = money(cv / lev, "USD");
      };
      form.addEventListener("input", go13);
      form.addEventListener("change", go13);
      form.addEventListener("submit", function (e) { e.preventDefault(); go13(); });
      return;
    }
    var out = $("[data-calc-out]");
    var tabs = $$(".tabs button");
    var modes = ["margin", "pip", "swap", "profit", "currency"];
    var mode = "margin";
    var state = { acc: "USD", sym: "XAUUSD", lots: "0.50", lev: "1:200", nights: "1", side: "buy", open: "", close: "", amount: "1000", from: "USD", to: "AED" };
    function sel(name, label, opts, val) {
      return '<div class="f"><label for="c-' + name + '">' + label + '</label><select class="i" id="c-' + name + '" name="' + name + '">' +
        opts.map(function (o) { var v = o[0] || o, t = o[1] || o; return "<option value=\"" + v + "\"" + (v === val ? " selected" : "") + ">" + t + "</option>"; }).join("") + "</select></div>";
    }
    function inp(name, label, val) {
      return '<div class="f"><label for="c-' + name + '">' + label + '</label><input class="i" id="c-' + name + '" name="' + name + '" inputmode="decimal" value="' + val + '" dir="ltr"></div>';
    }
    var curs = ["USD", "EUR", "AED", "GBP"];
    var levs = ["1:500", "1:400", "1:200", "1:100", "1:50", "1:30"];
    function render() {
      var d = D[state.sym];
      if (!state.open) state.open = String(d.p);
      if (!state.close) state.close = String(+(d.p * 1.005).toPrecision(6));
      var h = "";
      if (mode === "currency") {
        h = inp("amount", L.amount, state.amount) + '<div class="g2">' + sel("from", L.from, Object.keys(FX), state.from) + sel("to", L.to, Object.keys(FX), state.to) + "</div>";
      } else {
        h = sel("acc", L.acc, curs, state.acc) + sel("sym", L.inst, syms, state.sym) + '<div class="g2">' + inp("lots", L.lots, state.lots);
        if (mode === "margin") h += sel("lev", L.lev, levs, state.lev);
        if (mode === "swap") h += inp("nights", L.nights, state.nights);
        if (mode === "profit") h += sel("side", L.side, [["buy", L.buy], ["sell", L.sell]], state.side);
        h += "</div>";
        if (mode === "swap") h += sel("side", L.side, [["buy", L.buy], ["sell", L.sell]], state.side);
        if (mode === "profit") h += '<div class="g2">' + inp("open", L.open, state.open) + inp("close", L.close, state.close) + "</div>";
      }
      h += '<button type="submit" class="b p w">' + L.calc + "</button>";
      form.innerHTML = h;
      compute();
    }
    function read() {
      $$("[name]", form).forEach(function (f) {
        var k = f.name;
        if (k === "sym" && f.value !== state.sym) { state.open = ""; state.close = ""; }
        state[k] = f.value;
      });
    }
    function rows(list) {
      return list.map(function (r) { return '<div class="row sb"><span class="mut">' + r[0] + '</span><span class="mono">' + r[1] + "</span></div>"; }).join("");
    }
    function compute() {
      var d = D[state.sym], lots = num(state.lots), acc = state.acc, conv = FX[acc] || 1;
      var pipUSD = toUSD(d.pip * d.c * lots, d.q, d.p);
      var cvUSD = contractUSD(state.sym, d, lots, d.p);
      var big, label, extra = [];
      if (mode === "margin") {
        var lev = num(state.lev.split(":")[1]) || 1;
        label = L.marginReq; big = cvUSD / lev * conv;
        extra = [[L.contract, money(cvUSD * conv, acc)], [L.pipValue, money(pipUSD * conv, acc)]];
      } else if (mode === "pip") {
        label = L.pipValue; big = pipUSD * conv;
        extra = [[L.contract, money(cvUSD * conv, acc)]];
      } else if (mode === "swap") {
        var rate = state.side === "buy" ? d.sl : d.ss;
        label = L.swapCost; big = rate * lots * num(state.nights) * conv;
        extra = [[L.swap + ", " + L.perNight, money(rate * lots * conv, acc)]];
      } else if (mode === "profit") {
        var diff = (num(state.close) - num(state.open)) * (state.side === "buy" ? 1 : -1);
        label = L.result; big = toUSD(diff * d.c * lots, d.q, num(state.close) || d.p) * conv;
        extra = [[L.contract, money(cvUSD * conv, acc)]];
      } else {
        label = L.converted; acc = state.to;
        big = num(state.amount) / (FX[state.from] || 1) * (FX[state.to] || 1);
        extra = [["1 " + state.from, (FX[state.to] / FX[state.from]).toFixed(4) + " " + state.to]];
      }
      out.innerHTML = '<div class="sm mut">' + label + '</div><div class="stat mono ' + (big < 0 ? "red" : "grn") + ' mt8" style="font-size:52px">' + money(big, acc) + "</div>" +
        '<div class="col gap8 mt24 sm">' + rows(extra) + '</div><p class="xs mut3 mt24">' + L.note + "</p>";
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { read(); mode = modes[i]; render(); });
    });
    form.addEventListener("submit", function (e) { e.preventDefault(); read(); compute(); });
    form.addEventListener("change", function (e) { read(); if (e.target.name === "sym") render(); else compute(); });
    form.addEventListener("input", function () { read(); compute(); });
    render();
  }

  // ---------------------------------------------------------------- access pages
  // Front-end only: nothing is sent; each step moves on to the next screen.
  var authForm = $("form[data-auth]");
  function base() { return AR ? "/ar" : "/en"; }
  function go(path) { location.href = base() + path + "/"; }
  function remember(key, val) { try { sessionStorage.setItem(key, val); } catch (e) {} }
  function recall(key) { try { return sessionStorage.getItem(key); } catch (e) { return null; } }
  function fieldError(f, msg) {
    var e = document.createElement("span");
    e.className = "err-t"; e.id = (f.id || f.name) + "-err"; e.textContent = msg;
    f.setAttribute("aria-invalid", "true");
    f.setAttribute("aria-describedby", e.id);
    (f.closest(".f") || f.closest(".chk").parentNode).appendChild(e);
  }
  // One-digit code boxes: type, paste, backspace.
  function otp(scope) {
    var digits = $$(".otp input", scope);
    digits.forEach(function (d, i) {
      d.addEventListener("input", function () {
        d.value = d.value.replace(/\D/g, "").slice(-1);
        if (d.value && digits[i + 1]) digits[i + 1].focus();
      });
      d.addEventListener("keydown", function (e) {
        if (e.key === "Backspace" && !d.value && digits[i - 1]) digits[i - 1].focus();
      });
      d.addEventListener("paste", function (e) {
        var t = (e.clipboardData || window.clipboardData).getData("text").replace(/\D/g, "").slice(0, 6);
        if (!t) return;
        e.preventDefault();
        t.split("").forEach(function (c, k) { if (digits[k]) digits[k].value = c; });
        digits[Math.min(t.length, 5)].focus();
      });
    });
    if (digits.length) digits[0].focus();
    return digits;
  }
  function access(form, kind) {
    var A = AR ? {
      pass: "استخدم 10 أحرف على الأقل، مع رقم ورمز.", terms: "يجب الموافقة على اتفاقية العميل وإفصاح المخاطر.",
      code: "أدخل الرمز المكوّن من 6 أرقام.", show: "إظهار كلمة المرور", hide: "إخفاء كلمة المرور", resend: "أعد الإرسال", resendIn: "أعد الإرسال خلال ",
      sent: "أرسلنا رمزاً جديداً.", verified: "تم التحقق من بريدك", signed: "تم تسجيل الدخول"
    } : {
      pass: "Use at least 10 characters, with a number and a symbol.", terms: "Please accept the client agreement and risk disclosure.",
      code: "Enter the 6-digit code.", show: "Show password", hide: "Hide password", resend: "Resend code", resendIn: "Resend in ",
      sent: "We sent a new code.", verified: "Email verified", signed: "You are signed in"
    };
    // Password visibility.
    $$(".pw-t", form).forEach(function (b) {
      b.addEventListener("click", function () {
        var i = b.parentNode.querySelector("input"), show = i.type === "password";
        i.type = show ? "text" : "password";
        b.setAttribute("aria-pressed", show ? "true" : "false");
        b.setAttribute("aria-label", show ? A.hide : A.show);
      });
    });
    // Live or demo on the register page: demo has its own sign-up form.
    $$(".seg button", form).forEach(function (b, i) {
      b.addEventListener("click", function () { if (i === 1) location.href = "/en/demo/"; });
    });
    var digits = otp(form);
    var shown = $("[data-email]", form), email = recall("tfx-email");
    if (shown && email) shown.textContent = email.replace(/^(.)(.*)(.@.*)$/, function (m, a, mid, b) { return a + mid.replace(/./g, "•") + b; });
    // Resend countdown.
    var resend = $("[data-resend]", form), timer;
    function countdown() {
      var left = 45;
      resend.disabled = true;
      clearInterval(timer);
      timer = setInterval(function () {
        left--;
        resend.innerHTML = A.resendIn + '<span class="mono">0:' + String(left).padStart(2, "0") + "</span>";
        if (left <= 0) { clearInterval(timer); resend.disabled = false; resend.textContent = A.resend; }
      }, 1000);
    }
    if (resend) {
      countdown();
      resend.addEventListener("click", function () { toast(A.sent); countdown(); });
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      $$(".err-t", form).forEach(function (n) { n.remove(); });
      $$("[aria-invalid]", form).forEach(function (n) { n.removeAttribute("aria-invalid"); });
      var bad = [];
      $$("input[type=email]", form).forEach(function (f) {
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.value.trim())) { fieldError(f, f.value.trim() ? L.email : L.required); bad.push(f); }
      });
      $$("input[name=password]", form).forEach(function (f) {
        var weak = kind === "register" && !(f.value.length >= 10 && /\d/.test(f.value) && /[^A-Za-z0-9]/.test(f.value));
        if (!f.value || weak) { fieldError(f, f.value ? A.pass : L.required); bad.push(f); }
      });
      $$("input[name=terms]", form).forEach(function (f) { if (!f.checked) { fieldError(f, A.terms); bad.push(f); } });
      if (digits.length && !/^\d{6}$/.test(digits.map(function (d) { return d.value; }).join(""))) {
        var otp = $(".otp", form), m = document.createElement("span");
        otp.setAttribute("aria-invalid", "true");
        m.className = "err-t"; m.textContent = A.code;
        otp.parentNode.insertBefore(m, otp.nextSibling);
        bad.push(digits.filter(function (d) { return !d.value; })[0] || digits[0]);
      }
      if (bad.length) { bad[0].focus(); return; }
      var em = $("input[type=email]", form);
      if (em) remember("tfx-email", em.value.trim());
      if (kind === "register") go("/verify-email");
      else if (kind === "login") go("/login/2fa");
      else if (kind === "verify") { remember("tfx-flash", A.verified); location.href = base() + "/client/onboarding/details/"; }
      else if (kind === "2fa") { remember("tfx-flash", A.signed); location.href = base() + "/client/home/"; }
      else if (kind === "recover") $("[data-sent]", form).hidden = false;
    });
  }
  if (authForm) access(authForm, authForm.getAttribute("data-auth"));

  // ---------------------------------------------------------------- live sample board
  var board = $$(".qt tr").slice(1);
  if (board.length && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    setInterval(function () {
      if (document.hidden) return;
      var tr = board[Math.floor(Math.random() * board.length)];
      var cells = $$("td.num", tr);
      if (cells.length < 2) return;
      var bid = cells[0].textContent.replace(/,/g, ""), dec = (bid.split(".")[1] || "").length;
      var step = Math.pow(10, -dec) * (1 + Math.floor(Math.random() * 4)) * (Math.random() < 0.5 ? -1 : 1);
      [0, 1].forEach(function (i) {
        var v = parseFloat(cells[i].textContent.replace(/,/g, "")) + step;
        cells[i].textContent = v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
        cells[i].classList.remove("up", "dn");
        void cells[i].offsetWidth;
        cells[i].classList.add(step > 0 ? "up" : "dn");
      });
    }, 1400 / window.TFX_MOTION_RATE);
  }

  // ---------------------------------------------------------------- glossary
  var gform = $("form[data-filter=glossary]");
  if (gform) {
    var terms = $$("[data-terms] .term"), empty = $("[data-empty]"), chips = $$("[data-letters] .chip");
    var filter = function (q, letter) {
      var n = 0;
      terms.forEach(function (t) {
        var txt = t.textContent.toLowerCase(), term = t.querySelector("b").textContent;
        var show = letter ? term.charAt(0) === letter : txt.indexOf(q) > -1;
        t.hidden = !show; if (show) n++;
      });
      empty.hidden = n > 0;
    };
    var input = gform.querySelector("input");
    gform.addEventListener("submit", function (e) { e.preventDefault(); });
    input.addEventListener("input", function () {
      chips.forEach(function (c) { c.classList.remove("on"); });
      filter(input.value.trim().toLowerCase());
    });
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        var on = !c.classList.contains("on");
        chips.forEach(function (x) { x.classList.toggle("on", on && x === c); });
        input.value = "";
        filter("", on ? c.getAttribute("data-letter") : "");
      });
    });
  }

  // ---------------------------------------------------------------- search
  var results = $("[data-results]");
  var q = new URLSearchParams(location.search).get("q");
  if (results && !q) {
    var sh1 = $(".hero h1"), slead = $(".hero .lead");
    if (sh1) sh1.textContent = AR ? "ابحث في الموقع" : "Search the site";
    if (slead) slead.textContent = AR ? "ابحث في الحسابات والأسواق والمساعدة." : "Find accounts, markets, pricing and help.";
    results.innerHTML = "";
  }
  if (results && q) {
    var esc = function (s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    fetch("/assets/search.json").then(function (r) { return r.json(); }).then(function (idx) {
      var words = q.toLowerCase().split(/\s+/).filter(Boolean);
      var hits = idx.filter(function (p) {
        var hay = (p.t + " " + p.d + " " + p.u).toLowerCase();
        return p.l === (AR ? "ar" : "en") || p.l === "en" ? words.every(function (w) { return hay.indexOf(w) > -1; }) : false;
      }).slice(0, 30);
      var h1 = $(".hero h1"), lead = $(".hero .lead");
      if (h1) h1.textContent = L.resultsFor + " “" + q + "”";
      if (lead) lead.textContent = hits.length + " " + L.results;
      results.innerHTML = hits.length ? hits.map(function (p) {
        return '<a href="' + p.u + '" style="display:block;padding:18px 0;border-bottom:1px solid var(--gr)"><div class="xs grn">' +
          esc(p.u.replace(/^.*?\/(en|ar)\//, "").split("/")[0] || "home") +'</div><b class="mt8" style="display:block">' + esc(p.t) + '</b><p class="sm mut mt8">' + esc(p.d) + "</p></a>";
      }).join("") : '<p class="mut">' + L.none + " “" + esc(q) + "”.</p>";
      $$("form[role=search] input").forEach(function (i) { i.value = q; });
    });
  }

  // ---------------------------------------------------------------- client area
  // Front-end only, with the book's sample client. Each form validates, then moves to the next
  // screen or confirms in place; nothing is stored or sent.
  var app = $(".app"), flowForm = $("form[data-flow]");
  var C = AR ? {
    required: "هذا الحقل مطلوب.", choose: "اختر خياراً.", file: "أرفق ملفاً.", code: "أدخل الرمز المكوّن من 6 أرقام.",
    amount: "أدخل مبلغاً صحيحاً.", min: "الحد الأدنى ", max: "الحد الأقصى ", avail: "المبلغ أكبر من الرصيد المتاح.",
    transferred: "تم التحويل بين حساباتك.", saved: "تم حفظ التغييرات.", created: "تم فتح الحساب الجديد.", added: "أضفنا الحساب البنكي، وسنراجعه خلال يوم عمل.",
    confirmed: "تم تأكيد طلب السحب.", read: "تم تعليم الكل كمقروء.", reset: "أرسلنا رابط إعادة تعيين كلمة مرور المنصة إلى بريدك.",
    signedOut: "تم تسجيل خروج الجهاز.", signedOutAll: "تم تسجيل الخروج من الأجهزة الأخرى.", uploaded: "استلمنا الملف وسنراجعه.",
    twofa: "تم تفعيل التحقق بخطوتين.", submitted: "استلمنا وثائقك.", you: "أنت، الآن", pay: "ادفع "
  } : {
    required: "This field is required.", choose: "Choose an option.", file: "Attach a file.", code: "Enter the 6-digit code.",
    amount: "Enter a valid amount.", min: "The minimum is ", max: "The maximum is ", avail: "That is more than your available balance.",
    transferred: "Transfer done between your accounts.", saved: "Changes saved.", created: "Your new account is open.", added: "Bank account added. We check it within 1 business day.",
    confirmed: "Withdrawal confirmed.", read: "All marked as read.", reset: "We emailed you a link to reset the platform password.",
    signedOut: "That device is signed out.", signedOutAll: "Other devices are signed out.", uploaded: "File received. We will review it.",
    twofa: "Two-step login is on.", submitted: "Documents received.", you: "You, just now", pay: "Pay "
  };
  function clientUrl(path) { return (AR ? "/ar" : "/en") + path + "/"; }
  function flash(msg, path) { try { sessionStorage.setItem("tfx-flash", msg); } catch (e) {} location.href = clientUrl(path); }
  try {
    var waiting = sessionStorage.getItem("tfx-flash");
    if (waiting) { sessionStorage.removeItem("tfx-flash"); setTimeout(function () { toast(waiting); }, 300); }
  } catch (e) {}

  if (app) {
    // Sidebar becomes a drawer on small screens.
    var sd = $("#sd"), veil = $(".sd-veil"), sideBtn = $(".app-burger");
    var setSide = function (open) {
      sd.classList.toggle("open", open);
      veil.hidden = !open;
      sideBtn.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    };
    sideBtn.addEventListener("click", function () { setSide(!sd.classList.contains("open")); });
    veil.addEventListener("click", function () { setSide(false); });
    // Avatar menu.
    var meB = $(".me-b"), meM = $("#me-m");
    meB.addEventListener("click", function (e) {
      e.stopPropagation();
      meM.hidden = !meM.hidden;
      meB.setAttribute("aria-expanded", meM.hidden ? "false" : "true");
    });
    doc.addEventListener("click", function (e) { if (!meM.hidden && !e.target.closest(".me")) { meM.hidden = true; meB.setAttribute("aria-expanded", "false"); } });
    doc.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      if (!meM.hidden) { meM.hidden = true; meB.focus(); }
      if (sd.classList.contains("open")) { setSide(false); sideBtn.focus(); }
    });
    $$("[data-signout]").forEach(function (a) {
      a.addEventListener("click", function () { try { sessionStorage.removeItem("tfx-email"); } catch (e) {} });
    });
    // Table rows that open a detail screen.
    $$("tr[data-href]").forEach(function (tr) {
      tr.addEventListener("click", function () { location.href = tr.getAttribute("data-href"); });
      tr.addEventListener("keydown", function (e) { if (e.key === "Enter") location.href = tr.getAttribute("data-href"); });
    });
  }

  // Deposit result: one outcome at a time (?status=pending or failed shows the others).
  var states = $$("[data-state]");
  if (states.length) {
    var want = new URLSearchParams(location.search).get("status") || "completed";
    states.forEach(function (c) { c.hidden = c.getAttribute("data-state") !== want; });
    states[0].parentNode.classList.add("one");
  }

  function amountOf(input) { return parseFloat(String(input.value).replace(/[^0-9.]/g, "")); }
  function money(n) { return "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }

  function clientFlow(form, sid) {
    // Radios keep the book's .on styling in step with the real input.
    $$(".rad input", form).forEach(function (r) {
      r.addEventListener("change", function () {
        $$('input[name="' + r.name + '"]', form).forEach(function (x) { x.closest(".rad").classList.toggle("on", x.checked); });
      });
    });
    var digits = $(".otp", form) ? otp(form) : [];
    $$("input[type=file]", form).forEach(function (f) {
      f.addEventListener("change", function () {
        var out = $("[data-file]", f.closest("label"));
        if (out) out.textContent = f.files.length ? "✓ " + f.files[0].name : "";
      });
    });
    var amount = $("input.amt", form);
    // Quick amounts and the live "Pay" label on the deposit amount screen.
    var pay = $$("button[type=submit]", form).filter(function (b) { return /^(Pay|ادفع) /.test(b.textContent); })[0];
    var syncPay = function () { if (pay) { var n = amountOf(amount); pay.textContent = C.pay + money(n > 0 ? n : 0); } };
    if (amount) {
      $$(".pill", form).forEach(function (p) {
        if (!/^\$[\d,]+$/.test(p.textContent.trim())) return;
        p.addEventListener("click", function () { amount.value = p.textContent.replace(/[^0-9]/g, "") + ".00"; syncPay(); });
      });
      amount.addEventListener("input", syncPay);
    }
    // Transactions: filter by type.
    if (sid === "A13") {
      $$(".pill", form).slice(0, 4).forEach(function (p, i) {
        p.addEventListener("click", function () {
          var type = ["", "deposit", "withdrawal", "transfer"][i];
          $$("tr[data-href]", form).forEach(function (tr) { tr.hidden = !!type && tr.getAttribute("data-type") !== type; });
        });
      });
    }
    // Buttons that act in place.
    form.addEventListener("click", function (e) {
      var b = e.target.closest("[data-act]");
      if (!b) return;
      var act = b.getAttribute("data-act");
      if (act === "cancel") location.href = clientUrl("/client/withdraw");
      else if (act === "reset") toast(C.reset);
      else if (act === "sign-out") { b.closest("tr").remove(); toast(C.signedOut); }
      else if (act === "sign-out-everywhere") { $$("[data-act=sign-out]", form).forEach(function (x) { x.closest("tr").remove(); }); toast(C.signedOutAll); }
      else if (act === "mark-all-as-read") { $$(".card .row.sb b", form).forEach(function (x) { x.style.fontWeight = "500"; }); toast(C.read); }
      else if (act === "download-receipt") window.print();
      else if (act === "upload-again") {
        var pick = document.createElement("input");
        pick.type = "file"; pick.accept = ".jpg,.jpeg,.png,.pdf";
        pick.addEventListener("change", function () { if (pick.files.length) toast(C.uploaded); });
        pick.click();
      } else if (act === "export-csv") {
        var csv = $$("tr", form).filter(function (tr) { return !tr.hidden; }).map(function (tr) {
          return $$("th,td", tr).map(function (c) { return '"' + c.textContent.trim().replace(/"/g, '""') + '"'; }).join(",");
        }).join("\r\n");
        var a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv" }));
        a.download = "tharwafx-transactions.csv";
        a.click();
      }
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      $$(".err-t", form).forEach(function (n) { n.remove(); });
      $$("[aria-invalid]", form).forEach(function (n) { n.removeAttribute("aria-invalid"); });
      var bad = [];
      function err(f, msg, after) {
        var m = document.createElement("span");
        m.className = "err-t"; m.textContent = msg;
        if (f.id) { m.id = f.id + "-err"; f.setAttribute("aria-describedby", m.id); }
        f.setAttribute("aria-invalid", "true");
        (after || f.closest(".f") || f.parentNode).appendChild(m);
        bad.push(f);
      }
      $$("input.i, select.i, textarea.i", form).forEach(function (f) {
        if (!f.value.trim()) err(f, C.required);
        else if (f.name.indexOf("code") > -1 && !/^\d{6}$/.test(f.value.replace(/\s/g, ""))) err(f, C.code);
      });
      var seen = {};
      $$(".rad input", form).forEach(function (r) {
        if (seen[r.name]) return;
        seen[r.name] = true;
        if (!$('input[name="' + r.name + '"]:checked', form)) err(r, C.choose, r.closest(".rad").parentNode);
      });
      $$(".chk input[required]", form).forEach(function (c) { if (!c.checked) err(c, C.required, c.closest(".chk").parentNode); });
      $$("input[type=file][required]", form).forEach(function (f) { if (!f.files.length) err(f, C.file, f.closest("label")); });
      if (digits.length && !/^\d{6}$/.test(digits.map(function (d) { return d.value; }).join(""))) {
        var box = $(".otp", form), m = document.createElement("span");
        box.setAttribute("aria-invalid", "true");
        m.className = "err-t"; m.textContent = C.code;
        box.parentNode.insertBefore(m, box.nextSibling);
        bad.push(digits.filter(function (d) { return !d.value; })[0] || digits[0]);
      }
      if (amount && amount.value.trim()) {
        var n = amountOf(amount), limit = { A07: [50, 10000], A09: [1, 11902.10], A12: [1, 11902.10] }[sid];
        if (!(n > 0)) err(amount, C.amount);
        else if (limit && n < limit[0]) err(amount, C.min + money(limit[0]) + ".");
        else if (limit && n > limit[1]) err(amount, sid === "A07" ? C.max + money(limit[1]) + "." : C.avail);
      }
      if (bad.length) { bad[0].focus(); return; }
      var next = { C06: "/client/onboarding/suitability", C07: "/client/onboarding/documents", A06: "/client/deposit/amount", A09: "/client/withdraw/wd-20391" }[sid];
      if (next) location.href = clientUrl(next);
      else if (sid === "C08") flash(C.submitted, "/client/welcome");
      else if (sid === "C09") flash(C.twofa, "/client/security");
      else if (sid === "A04") flash(C.created, "/client/accounts");
      else if (sid === "A07") location.href = clientUrl("/client/deposit/result") + "?status=completed";
      else if (sid === "A10") { toast(C.added); form.reset(); }
      else if (sid === "A12") toast(C.transferred + " " + money(amountOf(amount)));
      else if (sid === "A18") toast(C.saved);
      else if (sid === "A11") {
        var card = $("[name=email-code]", form).closest(".card"), ok = document.createElement("p");
        $$(".f, .row", card).forEach(function (x) { x.remove(); });
        ok.className = "grn"; ok.setAttribute("role", "status"); ok.textContent = "✓ " + C.confirmed;
        card.appendChild(ok);
      } else if (sid === "A21") {
        var reply = $("textarea", form), msg = document.createElement("div");
        msg.className = "card s";
        msg.style.cssText = "padding:14px 16px;margin-inline-start:auto;max-width:80%;background:var(--gs)";
        msg.innerHTML = '<p></p><div class="xs mut3 mt8"></div>';
        msg.querySelector("p").textContent = reply.value.trim();
        msg.querySelector("div").textContent = C.you;
        var lab = reply.previousElementSibling;
        reply.parentNode.insertBefore(msg, lab && lab.tagName === "LABEL" ? lab : reply);
        reply.value = "";
      }
    });
  }
  if (flowForm) clientFlow(flowForm, flowForm.getAttribute("data-flow"));

  // ---------------------------------------------------------------- ambient video
  // Decorative Higgsfield loops play only while on screen, and never with reduced motion.
  var clips = $$("video[data-ambient]");
  if (clips.length && !matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
    var start = function (v) {
      if (document.hidden || v.closest('.hero-panel:not(.is-active)')) { v.pause(); return; }
      v.preload = "auto";
      v.playbackRate = 1;
      var p = v.play();
      // A play() at page load can be refused before the clip is ready; try again once it can play.
      if (p) p.catch(function () { v.addEventListener("canplay", function () { if (v.inView && !document.hidden && !v.closest('.hero-panel:not(.is-active)')) v.play().catch(function () {}); }, { once: true }); });
    };
    var watch = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        e.target.inView = e.isIntersecting;
        if (e.isIntersecting) start(e.target); else e.target.pause();
      });
    }, { rootMargin: "100px" });
    clips.forEach(function (v) {
      watch.observe(v);
      // Start what is already on screen without waiting for the first observer callback.
      var r = v.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) { v.inView = true; start(v); }
    });
    document.addEventListener("visibilitychange", function () {
      if (document.visibilityState === "visible") clips.forEach(function (v) { if (v.inView && v.paused) start(v); });
      else clips.forEach(function (v) { v.pause(); });
    });
    document.addEventListener('tfx:herochange', function () {
      clips.forEach(function (v) { if (v.inView) start(v); });
    });
  }

  // ---------------------------------------------------------------- trade with AI
  // Sample console: a rolling feed of the lines in the page, one new line every couple of seconds.
  var feed = $("[data-log]");
  if (feed) {
    var lines = $$("li", feed).map(function (li) { return { tag: li.getAttribute("data-tag"), text: li.textContent }; });
    var still = matchMedia("(prefers-reduced-motion: reduce)").matches, n = 0;
    var stamp = function () { var d = new Date(); return [d.getHours(), d.getMinutes(), d.getSeconds()].map(function (x) { return String(x).padStart(2, "0"); }).join(":"); };
    var add = function (animate) {
      var l = lines[n++ % lines.length], li = document.createElement("li");
      li.setAttribute("data-tag", l.tag);
      li.innerHTML = '<span class="ts mono"></span><span class="tag mono"></span><span class="tx"></span>';
      li.querySelector(".ts").textContent = stamp();
      li.querySelector(".tag").textContent = l.tag;
      feed.appendChild(li);
      while (feed.children.length > 6) feed.removeChild(feed.firstChild);
      var tx = li.querySelector(".tx");
      if (!animate) { tx.textContent = l.text; return; }
      li.classList.add("new");
      var i = 0, typing = setInterval(function () { i += 2; tx.textContent = l.text.slice(0, i); if (i >= l.text.length) clearInterval(typing); }, 18 / window.TFX_MOTION_RATE);
    };
    feed.innerHTML = "";
    for (var k = 0; k < 5; k++) add(false);
    if (!still) {
      setInterval(function () { if (document.visibilityState === "visible") add(true); }, 2200 / window.TFX_MOTION_RATE);
      setInterval(function () { $$("[data-meter]").forEach(function (m) { m.style.setProperty("--m", (0.35 + Math.random() * 0.5).toFixed(2)); }); }, 1600 / window.TFX_MOTION_RATE);
    }
  }

  // Scenario simulator: 1,000 monthly paths with a drawdown stop. The returns are made-up
  // illustration figures, stated on the page, never a forecast.
  var sim = $("[data-sim]");
  if (sim) {
    var PROFILES = [{ mu: 0.25, sigma: 2.5 }, { mu: 0.45, sigma: 4.5 }, { mu: 0.6, sigma: 7.5 }]; // % per month at 1% risk per trade
    var style = 1, seed = 7;
    var field = function (n) { return sim.querySelector('[name="' + n + '"]'); };
    var out = function (n, v) { sim.querySelector('[data-out="' + n + '"]').textContent = v; };
    var amountOf = function () { var v = 100 * Math.pow(1000, field("amount").value / 100), p = Math.pow(10, Math.floor(Math.log10(v)) - 1); return Math.round(v / p) * p; };
    var usd = function (x) { return "$" + Math.round(x).toLocaleString("en-US"); };
    var rng = function (s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; var t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    var NS = "http://www.w3.org/2000/svg", chart = sim.querySelector("[data-chart]");
    var el = function (tag, attrs) { var e = document.createElementNS(NS, tag); for (var a in attrs) e.setAttribute(a, attrs[a]); return e; };

    var run = function () {
      var amount = amountOf(), risk = +field("risk").value, months = +field("months").value, stop = +field("stop").value / 100, news = field("news").checked;
      var p = PROFILES[style], mu = (p.mu - 0.1) * risk / 100, sigma = p.sigma * risk / 100;
      if (news) { sigma *= 0.9; mu *= 0.97; }
      out("amount", usd(amount)); out("risk", risk.toFixed(2) + "%"); out("stop", Math.round(stop * 100) + "%");
      out("months", months + " " + (months === 1 ? sim.getAttribute("data-unit-m1") : sim.getAttribute("data-unit-m")));
      var rand = rng(seed), N = 1000, paths = [], hits = 0;
      var normal = function () { var u = 1 - rand(), v = rand(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
      for (var i = 0; i < N; i++) {
        var eq = amount, peak = amount, halted = false, row = [amount];
        for (var m = 1; m <= months; m++) {
          if (!halted) {
            eq *= Math.exp(mu - sigma * sigma / 2 + sigma * normal());
            peak = Math.max(peak, eq);
            if (eq <= peak * (1 - stop)) { eq = peak * (1 - stop); halted = true; hits++; }
          }
          row.push(eq);
        }
        paths.push(row);
      }
      var pct = function (arr, q) { var s = arr.slice().sort(function (a, b) { return a - b; }); return s[Math.min(s.length - 1, Math.floor(q * s.length))]; };
      var bands = [];
      for (var t = 0; t <= months; t++) { var col = paths.map(function (r) { return r[t]; }); bands.push([pct(col, 0.1), pct(col, 0.5), pct(col, 0.9)]); }
      var last = bands[months];
      [["bad", last[0]], ["mid", last[1]], ["good", last[2]]].forEach(function (k) {
        var d = k[1] - amount;
        sim.querySelector('[data-k="' + k[0] + '"]').textContent = usd(k[1]);
        var dd = sim.querySelector('[data-d="' + k[0] + '"]');
        dd.textContent = (d >= 0 ? "+" : "−") + usd(Math.abs(d)).replace("$", "$") + " (" + (d >= 0 ? "+" : "−") + Math.abs(d / amount * 100).toFixed(1) + "%)";
        dd.className = "xs mono " + (d >= 0 ? "grn" : "red");
      });
      sim.querySelector('[data-k="max"]').textContent = usd(amount * stop);
      sim.querySelector('[data-k="hit"]').textContent = (hits / N * 100).toFixed(1) + "%";
      sim.querySelector("[data-assume-out]").textContent = sim.getAttribute("data-assume")
        .replace("{mu}", (mu * 100).toFixed(2) + "%").replace("{sigma}", (sigma * 100).toFixed(1) + "%");

      // Chart: band of the middle 80%, the median, one sample path, the stop level and the start line.
      var W = 640, H = 260, pad = 8, floor = amount * (1 - stop);
      var pick = paths[Math.floor(rand() * N)];
      var lo = Math.min(floor, Math.min.apply(null, pick), bands.reduce(function (a, b) { return Math.min(a, b[0]); }, Infinity)) * 0.96;
      var hi = Math.max(Math.max.apply(null, pick), Math.max.apply(null, bands.map(function (b) { return b[2]; }))) * 1.03;
      var X = function (t) { return pad + (W - 2 * pad) * t / months; }, Y = function (v) { return H - pad - (H - 2 * pad) * (v - lo) / (hi - lo); };
      var line = function (vals) { return vals.map(function (v, t) { return (t ? "L" : "M") + X(t).toFixed(1) + " " + Y(v).toFixed(1); }).join(" "); };
      chart.innerHTML = "";
      for (var g = 1; g < 4; g++) chart.appendChild(el("line", { x1: 0, x2: W, y1: H * g / 4, y2: H * g / 4, class: "grid" }));
      chart.appendChild(el("line", { x1: 0, x2: W, y1: Y(amount), y2: Y(amount), class: "base" }));
      chart.appendChild(el("line", { x1: 0, x2: W, y1: Y(floor), y2: Y(floor), class: "stopl" }));
      var top = bands.map(function (b, t) { return X(t).toFixed(1) + " " + Y(b[2]).toFixed(1); }), bot = bands.map(function (b, t) { return X(t).toFixed(1) + " " + Y(b[0]).toFixed(1); }).reverse();
      chart.appendChild(el("path", { d: "M" + top.join(" L") + " L" + bot.join(" L") + " Z", class: "band" }));
      chart.appendChild(el("path", { d: line(bands.map(function (b) { return b[1]; })), class: "med" }));
      // The sample path draws in from the left behind a widening clip (dashes would break with non-scaling strokes).
      var clip = el("clipPath", { id: "sim-clip" }), wipe = el("rect", { x: 0, y: 0, width: W, height: H });
      clip.appendChild(wipe); chart.appendChild(clip);
      chart.appendChild(el("path", { d: line(pick), class: "one", "clip-path": "url(#sim-clip)" }));
      if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
        var t0 = performance.now();
        wipe.setAttribute("width", 0);
        requestAnimationFrame(function grow(now) { var k = Math.max(0, Math.min(1, (now - t0) / (1200 / window.TFX_MOTION_RATE))); wipe.setAttribute("width", W * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(grow); });
      }
    };
    $$("input", sim).forEach(function (i) { i.addEventListener("input", run); });
    $$("[data-style]", sim).forEach(function (b) { b.addEventListener("click", function () { style = +b.getAttribute("data-style"); run(); }); });
    sim.querySelector("[data-rerun]").addEventListener("click", function () { seed = Math.floor(Math.random() * 1e9); run(); });
    run();
  }
  // ---------------------------------------------------------------- live hero candles
  // The decorative candles under the home hero rise in, then scroll like a live chart:
  // every tick the chart slides one candle left and a new random candle is printed on the right.
  var ill = $(".hero-img") && $(".hero-img").parentNode.querySelector("svg.ill");
  if (ill && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var SVGNS = "http://www.w3.org/2000/svg", GREEN = "#34E834", RED = "#F65144";
    var rects = $$("rect", ill), track = document.createElementNS(SVGNS, "g");
    track.setAttribute("class", "track");
    ill.appendChild(track);
    var candles = [];
    for (var ci = 0; ci + 1 < rects.length; ci += 2) {
      var wick = rects[ci], bod = rects[ci + 1], g = document.createElementNS(SVGNS, "g");
      g.setAttribute("class", "cdl");
      g.style.setProperty("--i", candles.length);
      g.appendChild(wick); g.appendChild(bod); track.appendChild(g);
      candles.push(g);
    }
    ill.classList.add("ticking");
    var num = function (el, a) { return parseFloat(el.getAttribute(a)); };
    var step = candles.length > 1 ? num(candles[1].lastChild, "x") - num(candles[0].lastChild, "x") : 13;
    var closeOf = function (g) { var b = g.lastChild, y = num(b, "y"), h = num(b, "height"); return b.getAttribute("fill") === GREEN ? y : y + h; };
    var ys = candles.map(function (g) { return num(g.lastChild, "y"); });
    var lo = Math.min.apply(null, ys), hi = Math.max.apply(null, ys) + 20, mid = (lo + hi) / 2;
    var offset = 0, last = closeOf(candles[candles.length - 1]);
    var print = function () {
      var prev = candles[candles.length - 1], x = num(prev.lastChild, "x") + step;
      var open = last, close = open + (Math.random() - 0.5) * 16 + (mid - open) * 0.06;
      close = Math.max(lo, Math.min(hi, close));
      var top = Math.min(open, close), h = Math.max(1.5, Math.abs(close - open));
      var wTop = top - Math.random() * 7, wH = h + (top - wTop) + Math.random() * 7;
      var g = document.createElementNS(SVGNS, "g"), w = document.createElementNS(SVGNS, "rect"), b = document.createElementNS(SVGNS, "rect");
      var fill = close <= open ? GREEN : RED;
      w.setAttribute("x", (x + 3).toFixed(1)); w.setAttribute("y", wTop.toFixed(1)); w.setAttribute("width", "1.2"); w.setAttribute("height", wH.toFixed(1)); w.setAttribute("fill", fill);
      b.setAttribute("x", x.toFixed(1)); b.setAttribute("y", top.toFixed(1)); b.setAttribute("width", "7.2"); b.setAttribute("height", h.toFixed(1)); b.setAttribute("fill", fill);
      g.setAttribute("class", "cdl new");
      g.appendChild(w); g.appendChild(b); track.appendChild(g);
      candles.push(g);
      last = close;
      // Drop candles that have scrolled off the left edge.
      while (candles.length && num(candles[0].lastChild, "x") + 10 < offset) track.removeChild(candles.shift());
    };
    // The svg spans the full hero, so on screens wider than the 1440 artwork the viewBox widens to match
    // and extra candles are printed out to the right edge.
    var VB_H = 300, vbW = 1440;
    var fillRight = function () { while (num(candles[candles.length - 1].lastChild, "x") < offset + vbW - step) print(); };
    var fit = function () {
      var r = ill.getBoundingClientRect();
      if (!r.height) return;
      vbW = Math.max(1440, Math.round(VB_H * r.width / r.height));
      ill.setAttribute("viewBox", "0 0 " + vbW + " " + VB_H);
      fillRight();
    };
    fit();
    addEventListener("resize", fit);
    var tick = function () {
      if (document.visibilityState !== "visible") return;
      offset += step;
      track.style.transform = "translateX(" + (-offset) + "px)";
      print();
      fillRight();
    };
    setTimeout(function () { setInterval(tick, 1400 / window.TFX_MOTION_RATE); }, 2200 / window.TFX_MOTION_RATE);
  }
  // ---------------------------------------------------------------- home roadmap
  // The rail fills and the steps light up one by one the first time the roadmap scrolls into view.
  $$("[data-road]").forEach(function (road) {
    if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) { road.classList.add("in"); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { road.classList.add("in"); io.disconnect(); } }); }, { threshold: 0.35 });
    io.observe(road);
  });
})();

// Hero carousel: measured autoplay, with pause, focus and reduced-motion safeguards.
(function () {
  const deck = document.querySelector('[data-hero-deck]');
  if (!deck) return;
  const panels = Array.from(deck.querySelectorAll('.hero-panel'));
  const buttons = Array.from(deck.querySelectorAll('[data-hero-go]'));
  const status = deck.querySelector('[data-hero-status]');
  const rtl = document.documentElement.dir === 'rtl';
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, touch, timer, paused = motion.matches, onscreen = true, transitions = [], transitionId = 0;
  deck.classList.add('has-slide-motion');
  function clearTransition() {
    transitionId++;
    transitions.forEach(animation => animation.cancel());
    transitions = [];
    panels.forEach(panel => panel.classList.remove('is-leaving'));
  }
  function schedule() {
    clearTimeout(timer);
    if (!paused && onscreen && !document.hidden)
      // No wrap-around: autoplay heads back the way it came once it reaches the last slide.
      timer = setTimeout(() => show(index === panels.length - 1 ? index - 1 : index + 1, false), 10000);
  }
  const prevArrow = deck.querySelector('[data-hero-prev]'), nextArrow = deck.querySelector('[data-hero-next]');
  function show(next, announce = true) {
    if (next < 0 || next >= panels.length) return;
    const previous = panels[index];
    const direction = (next > index ? 1 : -1) * (rtl ? -1 : 1);
    clearTransition();
    index = next;
    // Only the arrow that leads somewhere stays live (and carries the light sweep).
    prevArrow.disabled = index === 0;
    nextArrow.disabled = index === panels.length - 1;
    panels.forEach((panel, i) => {
      const selected = i === index;
      panel.hidden = false;
      panel.classList.toggle('is-active', selected);
      panel.setAttribute('aria-hidden', String(!selected));
      panel.toggleAttribute('inert', !selected);
      if (!selected) panel.querySelectorAll('video').forEach(video => video.pause());
    });
    buttons.forEach((button, i) => button.setAttribute('aria-current', String(i === index)));
    const current = panels[index];
    if (previous !== current && !motion.matches && current.animate) {
      const id = transitionId;
      previous.classList.add('is-leaving');
      const options = {duration:650 / window.TFX_MOTION_RATE, easing:'cubic-bezier(.45,0,.2,1)'};
      transitions = [
        previous.animate([{translate:'0 0'}, {translate:`${-direction * 100}% 0`}], options),
        current.animate([{translate:`${direction * 100}% 0`}, {translate:'0 0'}], options)
      ];
      Promise.allSettled(transitions.map(animation => animation.finished)).then(() => {
        if (id !== transitionId) return;
        previous.classList.remove('is-leaving');
        transitions = [];
      });
    }
    document.dispatchEvent(new Event('tfx:herochange'));
    if (announce) status.textContent = panels[index].getAttribute('aria-label');
    schedule();
  }
  deck.querySelector('[data-hero-controls]').hidden = false;
  deck.querySelector('[data-hero-arrows]').hidden = false;
  deck.addEventListener('focusin', event => {
    if (!event.target.matches(':focus-visible')) return;
    paused = true; schedule();
  });
  deck.addEventListener('focusout', event => {
    if (!deck.contains(event.relatedTarget)) {paused = motion.matches; schedule();}
  });
  document.addEventListener('visibilitychange', schedule);
  motion.addEventListener('change', () => {clearTransition(); paused=motion.matches; schedule();});
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(entries => {onscreen = entries[0].isIntersecting; schedule();}, {threshold:.25}).observe(deck);
  }
  addEventListener('pagehide', () => {clearTimeout(timer); clearTransition();});
  addEventListener('pageshow', schedule);
  buttons.forEach(button => button.addEventListener('click', () => show(Number(button.dataset.heroGo))));
  // Keep focus on a live arrow when the clicked one becomes disabled at the end of the deck.
  const step = by => { show(index + by); if (deck.contains(document.activeElement) || document.activeElement === document.body) (nextArrow.disabled ? prevArrow : nextArrow).focus({preventScroll:true}); };
  prevArrow.addEventListener('click', () => step(-1));
  nextArrow.addEventListener('click', () => step(1));
  deck.addEventListener('keydown', event => {
    if (!event.target.closest('.hero-controls,.hero-arrows') || !['ArrowLeft','ArrowRight','Home','End'].includes(event.key)) return;
    event.preventDefault();
    if (event.key === 'Home') show(0);
    else if (event.key === 'End') show(panels.length - 1);
    else show(index + ((event.key === 'ArrowRight') !== rtl ? 1 : -1));
    (buttons[index] || (nextArrow.disabled ? prevArrow : nextArrow)).focus({preventScroll:true});
  });
  deck.addEventListener('pointerdown', event => {
    if (event.pointerType !== 'touch' || event.target.closest('a,button,input,select,textarea')) return;
    touch = {x:event.clientX,y:event.clientY,id:event.pointerId};
  }, {passive:true});
  deck.addEventListener('pointerup', event => {
    if (!touch || touch.id !== event.pointerId) return;
    const dx=event.clientX-touch.x,dy=event.clientY-touch.y;
    touch = null;
    if (Math.abs(dx)>55 && Math.abs(dx)>Math.abs(dy)*1.3) show(index + ((dx<0)!==rtl ? 1 : -1));
  }, {passive:true});
  deck.addEventListener('pointercancel', () => {touch=null;});
  show(0, false);
  schedule();
})();

// Arm below-the-fold entrances before scrolling; never replay already visible text.
(function () {
  'use strict';
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const active = new Set(), visited = new WeakSet();
  const pending = new Set();
  let observer;
  const easing = 'cubic-bezier(.25,.8,.25,1)';
  function reveal(element, delay = 0) {
    const show = () => {element.classList.remove('motion-pending'); pending.delete(element);};
    if (preference.matches || visited.has(element) || !element.animate) {show(); return;}
    visited.add(element);
    // Never move focused controls or the contents of an open interactive panel.
    if (element.contains(document.activeElement)) {show(); return;}
    const animation = element.animate(
      [{opacity:0, translate:'0 12px'}, {opacity:1, translate:'0 0'}],
      {duration:520 / window.TFX_MOTION_RATE, delay, easing, fill:'backwards'}
    );
    show();
    active.add(animation);
    const clear = () => active.delete(animation);
    animation.finished.then(clear, clear);
  }
  function setup() {
    if (preference.matches || !('IntersectionObserver' in window)) return;
    // Small editorial units only; keep prices, charts, forms and dashboards steady.
    const selectors = [
      'main h1', 'main section h2', '.hero .lead', '.hero .ai-pill',
      '.stats .g5 > div', '.card.mkt', 'a.home-link', '.editorial-card',
      '.vault-card', '.payment-logo', '.platform-copy', '.ai-card',
      '.band-img', '.thumb.feat', '.ft .grid > div'
    ];
    const candidates = Array.from(document.querySelectorAll(selectors.join(',')))
      .filter(element => !element.closest('.app, .auth, [data-terminal], .road-track, .hero-deck, .hero, .ai-hero') &&
        !(element.matches('h2') && element.closest('.platform-copy')));
    observer = new IntersectionObserver(entries => {
      const entering = entries.filter(entry => entry.isIntersecting);
      // Cap staggering, so a large grid never feels like a loading sequence.
      entering.forEach((entry, index) => {
        reveal(entry.target, Math.min(index % 4, 3) * 55 / window.TFX_MOTION_RATE);
        observer.unobserve(entry.target);
      });
    }, {threshold:.08, rootMargin:'0px 0px -24px 0px'});
    candidates.forEach(element => {
      // Visible content is already painted. Animating it now causes a visible flash.
      if (element.getBoundingClientRect().top < innerHeight) visited.add(element);
      else if (!visited.has(element)) {
        element.classList.add('motion-pending');
        pending.add(element);
        observer.observe(element);
      }
    });
  }
  const nav = document.querySelector('.nav');
  let scheduled = false;
  function updateHeader() {
    if (scheduled || !nav) return;
    scheduled = true;
    requestAnimationFrame(() => {
      nav.classList.toggle('is-scrolled', scrollY > 24);
      scheduled = false;
    });
  }
  addEventListener('scroll', updateHeader, {passive:true});
  updateHeader(); setup();
  // A keyboard jump must show its target immediately, even during a staggered reveal.
  document.addEventListener('focusin', event => {
    pending.forEach(element => {
      if (element.contains(event.target)) {
        element.classList.remove('motion-pending'); pending.delete(element); visited.add(element);
      }
    });
    active.forEach(animation => {
      const target = animation.effect && animation.effect.target;
      if (target && target.contains(event.target)) animation.cancel();
    });
  });
  preference.addEventListener('change', () => {
    if (observer) observer.disconnect();
    active.forEach(animation => animation.cancel());
    active.clear();
    pending.forEach(element => element.classList.remove('motion-pending'));
    pending.clear();
    if (!preference.matches) setup();
  });
  addEventListener('pagehide', () => {
    active.forEach(animation => animation.cancel());
    active.clear();
    pending.forEach(element => element.classList.remove('motion-pending'));
    pending.clear();
  });
})();

/* Light and dark themes: the choice is kept per browser (the <head> applies it before paint). */
(function () {
  var root = document.documentElement;
  function label() {
    var light = root.dataset.site === 'light';
    document.querySelectorAll('[data-theme-toggle]').forEach(function (b) { b.setAttribute('aria-pressed', light ? 'true' : 'false'); });
    var m = document.querySelector('meta[name=theme-color]'); if (m) m.content = light ? '#FFFFFF' : '#0A0D12';
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-theme-toggle]'); if (!b) return;
    var next = root.dataset.site === 'light' ? 'dark' : 'light';
    if (next === 'light') root.dataset.site = 'light'; else delete root.dataset.site;
    try { localStorage.setItem('tfx-theme', next); } catch (err) {}
    label();
  });
  label();
})();

/* Home hero: centred headlines that slide every 6 s; the dots pick one. */
(function () {
  var box = document.querySelector('[data-h3-slides]'); if (!box) return;
  var slides = [].slice.call(box.children), dots = [].slice.call(document.querySelectorAll('[data-h3-dots] button'));
  var cur = 0, timer, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function show(i) {
    cur = i;
    slides.forEach(function (s, j) { if (j === i) { s.removeAttribute('aria-hidden'); s.inert = false; } else { s.setAttribute('aria-hidden', 'true'); s.inert = true; } });
    dots.forEach(function (d, j) { if (j === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
  }
  function restart() { clearInterval(timer); if (!reduce) timer = setInterval(function () { show((cur + 1) % slides.length); }, 6000); }
  dots.forEach(function (d, i) { d.addEventListener('click', function () { show(i); restart(); }); });
  box.addEventListener('mouseenter', function () { clearInterval(timer); });
  box.addEventListener('mouseleave', restart);
  restart();
})();

/* Home live markets: tabs and sample quotes that tick. */
(function () {
  var src = document.querySelector('[data-mk-data]'), rows = document.querySelector('[data-mk-rows]'), tabs = document.querySelector('[data-mk-tabs]');
  if (!src || !rows || !tabs) return;
  var cfg = JSON.parse(src.textContent), DATA = cfg.data, cat = 'fx', seed = 7, state = {};
  function rnd() { seed = seed * 16807 % 2147483647; return seed / 2147483647; }
  Object.keys(DATA).forEach(function (k) { DATA[k].forEach(function (r) { state[r[0]] = { open: r[3], px: r[3] * (1 + (rnd() - .5) * .012) }; }); });
  var UNIT = { fx: null, metals: .01, indices: 1, comm: .01, crypto: 1 }, SU = {};
  Object.keys(DATA).forEach(function (k) { DATA[k].forEach(function (r) { SU[r[0]] = UNIT[k] != null ? UNIT[k] : (r[4] === 5 ? 1e-4 : .01); }); });
  function fmt(v, d) { return v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function draw() {
    rows.innerHTML = DATA[cat].map(function (r) {
      var s = state[r[0]], sp = r[5] * SU[r[0]], ch = (s.px / s.open - 1) * 100;
      return '<tr data-s="' + r[0] + '"><td><div class="sym3"><i>' + r[0].slice(0, 2) + '</i><span>' + r[0] + '<small>' + (cfg.ar ? r[2] : r[1]) + '</small></span></div></td>' +
        '<td class="num" data-k="bid">' + fmt(s.px, r[4]) + '</td><td class="num" data-k="ask">' + fmt(s.px + sp, r[4]) + '</td>' +
        '<td class="num hide-sm">' + r[5] + '</td><td class="num ' + (ch >= 0 ? 'up' : 'dn') + '" data-k="ch">' + (ch >= 0 ? '+' : '') + ch.toFixed(2) + '%</td>' +
        '<td class="hide-sm" style="text-align:end"><a class="btn btn-o trade" href="' + cfg.href + '">' + cfg.trade + '</a></td></tr>';
    }).join('');
  }
  tabs.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; cat = b.dataset.c;
    [].forEach.call(tabs.children, function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
    draw();
  });
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function tick() {
    DATA[cat].forEach(function (r) {
      if (rnd() < .45) return;
      var s = state[r[0]], d = (rnd() - .5) * r[3] * .0004; s.px += d;
      var row = rows.querySelector('[data-s="' + r[0] + '"]'); if (!row) return;
      var sp = r[5] * SU[r[0]], ch = (s.px / s.open - 1) * 100;
      var bid = row.querySelector('[data-k=bid]'), ask = row.querySelector('[data-k=ask]'), c = row.querySelector('[data-k=ch]');
      bid.textContent = fmt(s.px, r[4]); ask.textContent = fmt(s.px + sp, r[4]);
      c.textContent = (ch >= 0 ? '+' : '') + ch.toFixed(2) + '%'; c.className = 'num ' + (ch >= 0 ? 'up' : 'dn');
      if (!reduce) [bid, ask].forEach(function (x) { x.classList.remove('flash-up', 'flash-dn'); void x.offsetWidth; x.classList.add(d >= 0 ? 'flash-up' : 'flash-dn'); });
    });
  }
  draw(); setInterval(tick, 1400);
})();

/* See-through header over the hero: measure the top bar and header so the hero slides exactly under them. */
(function () {
  var body = document.body; if (!body.classList.contains('over-hero')) return;
  var top = document.querySelector('.top'), nav = document.getElementById('nav');
  function fit() { body.style.setProperty('--chrome-h', ((top ? top.offsetHeight : 0) + (nav ? nav.offsetHeight : 0)) + 'px'); }
  fit(); addEventListener('resize', fit);
})();

/* Home quote cards: sample prices that tick, a live line of the last moves, and the change since the line began.
   Green for gains, red for losses (brand UI kit). */
(function () {
  var grid = document.querySelector('[data-q4]'); if (!grid) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, N = 30;
  var cards = [].slice.call(grid.querySelectorAll('.qc4')).map(function (c, i) {
    var p = +c.dataset.p, hist = [], v = p, seed = 11 + i * 97;
    for (var k = 0; k < N; k++) { seed = seed * 16807 % 2147483647; v += (seed / 2147483647 - .5) * p * .0005; hist.unshift(v); }
    hist[hist.length - 1] = p;
    return { el: c, d: +c.dataset.d, sp: +c.dataset.sp, px: p, hist: hist };
  });
  function quiet(v) { return v.slice(0, -2) + '<span>' + v.slice(-2) + '</span>'; }
  function draw(q) {
    var h = q.hist, lo = Math.min.apply(null, h), hi = Math.max.apply(null, h), r = (hi - lo) || 1;
    var pts = h.map(function (v, i) { return (i * 120 / (h.length - 1)).toFixed(1) + ',' + (36 - (v - lo) / r * 32).toFixed(1); });
    q.el.querySelector('.qc4-sp .l').setAttribute('d', 'M' + pts.join(' L'));
    q.el.querySelector('.qc4-sp .a').setAttribute('d', 'M' + pts.join(' L') + ' L120,40 L0,40Z');
    var c = +((h[h.length - 1] / h[0] - 1) * 100).toFixed(2) || 0, up = c >= 0;
    var ch = q.el.querySelector('[data-k=ch]');
    ch.textContent = (up ? '+' : '') + c.toFixed(2) + '%'; ch.className = 'chg ' + (up ? 'up' : 'dn');
    q.el.classList.toggle('is-dn', !up);
    q.el.querySelector('[data-k=bid]').textContent = q.px.toFixed(q.d);
    q.el.querySelector('[data-k=ask]').textContent = (q.px + q.sp).toFixed(q.d);
    q.el.querySelector('[data-k=mid]').innerHTML = quiet((q.px + q.sp / 2).toFixed(q.d));
  }
  cards.forEach(draw);
  setInterval(function () {
    cards.forEach(function (q) {
      if (Math.random() < .35) return;
      var d = (Math.random() - .5) * q.px * .0004; q.px += d;
      q.hist.push(q.px); if (q.hist.length > N) q.hist.shift();
      draw(q);
      if (!reduce) q.el.querySelectorAll('.px').forEach(function (x) { x.classList.remove('flash-up'); void x.offsetWidth; x.classList.add('flash-up'); });
    });
  }, 1600);
})();

/* Landing: platform tabs and the content-by-experience switch. */
(function () {
  document.querySelectorAll('[data-tabs5]').forEach(function (box) {
    var tabs = [].slice.call(box.querySelectorAll('[role=tab]'));
    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        tabs.forEach(function (x) {
          var on = x === t; x.setAttribute('aria-selected', on ? 'true' : 'false');
          var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
        });
      });
    });
  });
  var ps = document.querySelector('[data-ps5]'); if (!ps) return;
  ps.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    [].forEach.call(ps.children, function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
    document.querySelectorAll('.ps5-l').forEach(function (l) { l.hidden = l.dataset.i !== b.dataset.i; });
  });
})();
