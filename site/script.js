/* =========================================================================
   GYMBRO.TREN0 — SITE SCRIPT
   Renders products/bundles/FAQ from config.js. No build step needed —
   just open index.html or host the folder as-is.
   ========================================================================= */
(function () {
  const CFG = window.SITE_CONFIG;
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));

  function money(n) {
    return "$" + Number(n).toFixed(n % 1 === 0 ? 0 : 2);
  }

  function toast(msg) {
    const el = $("#toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 2400);
  }

  function checkoutHref(url) {
    return url && url !== "#" ? url : "#";
  }

  function onCheckoutClick(e, url, name) {
    if (!url || url === "#") {
      e.preventDefault();
      toast(`Add a checkout link for "${name}" in config.js`);
    }
  }
  window.__gbCheckoutClick = onCheckoutClick;

  // ---------------- Brand ----------------
  function renderBrand() {
    $$("#nav-brand, #footer-brand, #footer-brand-2").forEach(el => el.textContent = CFG.brand.name);
    $("#hero-handle").textContent = CFG.brand.tiktokHandle;
    $("#year").textContent = new Date().getFullYear();
    const emailBtn = $("#contact-email-btn");
    emailBtn.href = `mailto:${CFG.contactEmail}`;
    emailBtn.textContent = `Email ${CFG.contactEmail}`;

    const social = $("#social-row");
    const pills = [];
    if (CFG.brand.tiktok) pills.push(`<a class="social-pill" href="${CFG.brand.tiktok}" target="_blank" rel="noopener">TikTok ${CFG.brand.tiktokHandle}</a>`);
    if (CFG.brand.instagram) pills.push(`<a class="social-pill" href="${CFG.brand.instagram}" target="_blank" rel="noopener">Instagram</a>`);
    social.innerHTML = pills.join("");
  }

  // ---------------- Program / meal cards ----------------
  function dayStripHTML(frequencyLabel) {
    // Purely decorative day indicator derived from frequency text, e.g. "3 days / week"
    const match = (frequencyLabel || "").match(/\d+/);
    const active = match ? parseInt(match[0], 10) : 0;
    const days = ["M", "T", "W", "T", "F", "S", "S"];
    return `<div class="day-strip">${days.map((d, i) =>
      `<span class="day-chip ${i < active ? "on" : ""}">${d}</span>`).join("")}</div>`;
  }

  function productCardHTML(p, kind) {
    const badge = p.badge ? `<div class="card-badge">${p.badge}</div>` : "";
    const metaTags = kind === "workout"
      ? `<div class="card-meta"><span class="tag">${p.level}</span><span class="tag">${p.length}</span></div>`
      : `<div class="card-meta"><span class="tag">${p.length}</span></div>`;
    const stripHTML = kind === "workout" ? dayStripHTML(p.frequency) : "";
    const includes = p.includes.slice(0, 6).map(i => `<li>${i}</li>`).join("");
    const price = `<div class="price">${p.compareAtPrice ? `<span class="was">${money(p.compareAtPrice)}</span>` : ""}${money(p.price)}</div>`;
    return `
    <article class="card">
      ${badge}
      ${metaTags}
      <h3>${p.name}</h3>
      <div class="card-tagline">${p.tagline}</div>
      ${stripHTML}
      <p class="card-desc">${p.description}</p>
      <ul class="card-includes">${includes}</ul>
      <div class="card-footer">${price}</div>
      <div class="card-actions">
        <a class="btn btn-ghost btn-sm" href="${p.previewFile}" target="_blank" rel="noopener">Preview</a>
        <a class="btn btn-primary btn-sm" href="${checkoutHref(p.checkoutUrl)}" target="_blank" rel="noopener"
           onclick="__gbCheckoutClick(event, '${p.checkoutUrl}', '${p.name.replace(/'/g, "\\'")}')">Buy ${money(p.price)}</a>
      </div>
    </article>`;
  }

  function renderRail(containerId, items, kind) {
    const el = $(containerId);
    el.innerHTML = items.map(p => `<div class="rail-item">${productCardHTML(p, kind)}</div>`).join("");
  }

  // ---------------- Bundles ----------------
  function bundleCardHTML(b) {
    const allProducts = [...CFG.workoutPrograms, ...CFG.mealPlans];
    const names = b.includes.map(id => {
      const found = allProducts.find(p => p.id === id);
      return found ? found.name : id;
    });
    const badge = b.badge ? `<div class="card-badge">${b.badge}</div>` : "";
    return `
    <div class="bundle-card ${b.badge ? "featured" : ""}">
      ${badge}
      <h3 style="font-family:var(--font-display);font-size:26px;text-transform:uppercase;margin:6px 0 4px;">${b.name}</h3>
      <div class="card-tagline">${b.tagline}</div>
      <p class="card-desc" style="margin-top:12px;">${b.description}</p>
      <div class="bundle-includes">${names.map(n => `<span class="tag">${n}</span>`).join("")}</div>
      <div class="card-footer">
        <div class="price">${b.compareAtPrice ? `<span class="was">${money(b.compareAtPrice)}</span>` : ""}${money(b.price)}</div>
      </div>
      <div class="card-actions">
        <a class="btn btn-primary btn-block" href="${checkoutHref(b.checkoutUrl)}" target="_blank" rel="noopener"
           onclick="__gbCheckoutClick(event, '${b.checkoutUrl}', '${b.name.replace(/'/g, "\\'")}')">Get the bundle</a>
      </div>
    </div>`;
  }

  function renderBundles() {
    const grid = $("#bundles-grid");
    if (!grid) return; // Bundles section not in use
    grid.innerHTML = CFG.bundles.map(bundleCardHTML).join("");
  }

  // ---------------- FAQ ----------------
  function renderFAQ() {
    const list = $("#faq-list");
    list.innerHTML = CFG.faq.map((item, i) => `
      <div class="faq-item" data-i="${i}">
        <button class="faq-q" aria-expanded="false">
          <span>${item.q}</span><span class="plus">+</span>
        </button>
        <div class="faq-a"><div class="faq-a-inner">${item.a}</div></div>
      </div>`).join("");

    $$(".faq-item").forEach(item => {
      const btn = $(".faq-q", item);
      const ans = $(".faq-a", item);
      btn.addEventListener("click", () => {
        const isOpen = item.classList.contains("open");
        $$(".faq-item.open").forEach(o => {
          if (o !== item) { o.classList.remove("open"); $(".faq-a", o).style.maxHeight = null; $(".faq-q", o).setAttribute("aria-expanded", "false"); }
        });
        item.classList.toggle("open", !isOpen);
        btn.setAttribute("aria-expanded", String(!isOpen));
        ans.style.maxHeight = !isOpen ? ans.scrollHeight + "px" : null;
      });
    });
  }

  // ---------------- Nav drawer ----------------
  function initNav() {
    const burger = $("#burger");
    const drawer = $("#drawer");
    burger.addEventListener("click", () => {
      const open = drawer.classList.toggle("open");
      burger.setAttribute("aria-expanded", String(open));
    });
    $$("#drawer a").forEach(a => a.addEventListener("click", () => {
      drawer.classList.remove("open");
      burger.setAttribute("aria-expanded", "false");
    }));
  }

  // ---------------- Scroll reveal ----------------
  function initReveal() {
    const els = $$(".reveal");
    if (!("IntersectionObserver" in window)) { els.forEach(e => e.classList.add("in")); return; }
    const io = new IntersectionObserver((entries) => {
      entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0.15 });
    els.forEach(e => io.observe(e));
  }

  // ---------------- Counter ----------------
  function initCounters() {
    $$(".stat-num").forEach(el => {
      const target = parseInt(el.dataset.count, 10);
      let start = null;
      const dur = 900;
      function step(ts) {
        if (!start) start = ts;
        const p = Math.min((ts - start) / dur, 1);
        el.textContent = Math.floor(p * target);
        if (p < 1) requestAnimationFrame(step);
        else el.textContent = target;
      }
      const io = new IntersectionObserver((entries) => {
        entries.forEach(en => { if (en.isIntersecting) { requestAnimationFrame(step); io.disconnect(); } });
      }, { threshold: 0.5 });
      io.observe(el);
    });
  }

  // ---------------- Init ----------------
  document.addEventListener("DOMContentLoaded", () => {
    renderBrand();
    renderRail("#programs-rail", CFG.workoutPrograms, "workout");
    renderRail("#meals-rail", CFG.mealPlans, "meal");
    renderBundles();
    renderFAQ();
    initNav();
    initReveal();
    initCounters();
  });
})();
