/* Code Wafra: consent-gated analytics and limited YouTube attribution. */
(function () {
  "use strict";
  var TAG_ID = "G-2K5VH08D0T";
  var KEY = "cw-consent-v2";
  var disabled = "ga-disable-" + TAG_ID;
  var started = false;
  var choice = null;
  var isEN = /^\/en(\/|$)/.test(location.pathname);

  var T = isEN ? {
    text: "We use Google Analytics cookies to understand visits (pages viewed, visit length, device type, approximate country). Accept or reject, your choice applies to the whole site.",
    accept: "Accept",
    reject: "Reject",
    more: "Privacy"
  } : {
    text: "نستخدم كوكيز Google Analytics لفهم الزيارات (الصفحات المعروضة ومدة الزيارة ونوع الجهاز والبلد التقريبي). يمكنك القبول أو الرفض، ويسري اختيارك على الموقع كله.",
    accept: "أوافق",
    reject: "أرفض",
    more: "الخصوصية"
  };

  // Allow only our own YouTube link labels, never arbitrary URL values.
  function videoCampaign(params) {
    function once(key) {
      var values = params.getAll(key);
      return values.length === 1 ? values[0] : "";
    }
    var campaign = once("utm_campaign");
    var video = once("utm_content");
    if (once("utm_source") !== "youtube" || once("utm_medium") !== "video" ||
        !/^(wafra-ar|wafra-en)$/.test(campaign) || !/^v[0-9]{3}$/.test(video)) return {};
    return { campaign_source: "youtube", campaign_medium: "video",
      campaign_name: campaign, campaign_content: video };
  }
  var initialURL = new URL(location.href);
  var campaign = videoCampaign(initialURL.searchParams);

  function read() {
    try {
      var saved = JSON.parse(localStorage.getItem(KEY) || "null");
      return saved && (saved.choice === "accepted" || saved.choice === "rejected") ? saved.choice : null;
    } catch (e) { return null; }
  }
  function write(value) {
    choice = value;
    try { localStorage.setItem(KEY, JSON.stringify({ choice: value })); return true; }
    catch (e) { return false; }
  }
  function deleteAnalyticsCookies() {
    document.cookie.split(";").forEach(function (part) {
      var name = part.split("=")[0].trim();
      if (!/^_ga(?:_[A-Za-z0-9]+)?$/.test(name)) return;
      ["", "; domain=" + location.hostname, "; domain=." + location.hostname].forEach(function (domain) {
        document.cookie = name + "=; Max-Age=0; path=/" + domain;
      });
    });
  }
  function referrerOrigin() {
    try {
      var referrer = new URL(document.referrer);
      return /^(https?):$/.test(referrer.protocol) ? referrer.origin + "/" : "";
    } catch (e) { return ""; }
  }
  function start() {
    if (started || choice !== "accepted") return;
    // Clean the document URL for the tag, even if it uses values outside the page view.
    // Keep only real section IDs from this page, never arbitrary fragments.
    var fragment = location.hash;
    try { if (!document.getElementById(decodeURIComponent(fragment.slice(1)))) fragment = ""; }
    catch (e) { fragment = ""; }
    var cleanURL = location.pathname + fragment;
    try {
      if (location.search || location.hash !== fragment) history.replaceState(history.state, "", cleanURL);
    } catch (e) { return; } // do not send the original URL as a fallback
    started = true;
    window[disabled] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", {
      ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied",
      analytics_storage: "granted"
    });
    window.gtag("js", new Date());
    window.gtag("config", TAG_ID, Object.assign({
      page_location: location.origin + location.pathname,
      page_referrer: referrerOrigin(),
      allow_google_signals: false,
      allow_ad_personalization_signals: false
    }, campaign));
    var script = document.createElement("script");
    script.async = true;
    script.referrerPolicy = "no-referrer";
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + TAG_ID;
    document.head.appendChild(script);
  }
  function dismissBanner() {
    var box = document.getElementById("cwConsent");
    if (box) box.remove();
  }
  function stop() {
    // Use the GA opt-out switch, not a consent-update ping.
    window[disabled] = true;
    deleteAnalyticsCookies();
  }
  window.cwConsentWithdraw = function () {
    stop();
    var saved = write("rejected");
    dismissBanner();
    if (started && saved) location.reload();
    return saved;
  };
  window.cwConsentAccept = function () {
    var saved = write("accepted");
    start();
    dismissBanner();
    return saved;
  };
  window.addEventListener("pageshow", function (event) {
    if (event.persisted && started && read() !== "accepted") {
      stop();
      location.reload();
    }
  });
  window.addEventListener("storage", function (event) {
    if (event.key !== KEY && event.key !== null) return;
    if (read() !== "accepted") {
      choice = read();
      stop();
      if (started) location.reload();
      else if (!choice && document.readyState !== "loading") banner();
      else if (choice) dismissBanner();
    } else {
      choice = "accepted";
      dismissBanner();
      // Another tab can suppress the banner, but only this tab's visit or choice starts its tag.
    }
  });

  function banner() {
    if (choice || document.getElementById("cwConsent")) return;
    var css = document.createElement("style");
    css.textContent =
      "#cwConsent{position:fixed;inset-inline:0;bottom:0;z-index:9999;background:#15181c;color:#eee;" +
      "padding:14px 16px;font-size:14px;line-height:1.6;box-shadow:0 -2px 12px rgba(0,0,0,.4)}" +
      "#cwConsent .row{max-width:900px;margin:auto;display:flex;flex-wrap:wrap;gap:10px;align-items:center}" +
      "#cwConsent p{margin:0;flex:1 1 320px}" +
      "#cwConsent button{flex:0 0 auto;padding:10px 26px;border-radius:8px;border:1px solid #8a8f98;" +
      "background:transparent;color:#fff;font-size:15px;cursor:pointer;min-width:110px}" +
      "#cwConsent a{color:#ffd666}";
    document.head.appendChild(css);
    var box = document.createElement("div");
    box.id = "cwConsent";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-label", isEN ? "Measurement consent" : "إذن القياس");
    var row = document.createElement("div");
    row.className = "row";
    var p = document.createElement("p");
    p.textContent = T.text + " ";
    var a = document.createElement("a");
    a.href = isEN ? "/en/privacy/" : "/privacy/";
    a.textContent = T.more;
    p.appendChild(a);
    var ok = document.createElement("button");
    ok.type = "button";
    ok.textContent = T.accept;
    var no = document.createElement("button");
    no.type = "button";
    no.textContent = T.reject;
    ok.addEventListener("click", window.cwConsentAccept);
    no.addEventListener("click", window.cwConsentWithdraw);
    row.appendChild(p); row.appendChild(no); row.appendChild(ok);
    box.appendChild(row);
    document.body.appendChild(box);
  }

  choice = read();
  if (choice === "accepted") start();
  else stop();
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", banner);
  } else { banner(); }
})();
