/* Master PDP theme script: countdown, menu, gallery, sliders, offer tiers + gifts, add to cart, sticky bar, cart drawer, reviews. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const shop = window.cmShop || { moneyFormat: '${{amount}}', routes: { cartAdd: '/cart/add', cartChange: '/cart/change', cart: '/cart', root: '/' } };
  const root = (shop.routes.root || '/').replace(/\/$/, '');

  /* ---------- money ---------- */
  function money(cents) {
    const fmt = shop.moneyFormat || '${{amount}}';
    const n = (cents || 0) / 100;
    const fix = (v, d, ts, ds) => { const [i, f] = v.toFixed(d).split('.'); return i.replace(/\B(?=(\d{3})+(?!\d))/g, ts) + (f ? ds + f : ''); };
    return fmt.replace(/\{\{\s*(\w+)\s*\}\}/, (_, k) => ({
      amount: fix(n, 2, ',', '.'), amount_no_decimals: fix(n, 0, ',', '.'),
      amount_with_comma_separator: fix(n, 2, '.', ','), amount_no_decimals_with_comma_separator: fix(n, 0, '.', ','),
      amount_with_apostrophe_separator: fix(n, 2, "'", '.'), amount_with_space_separator: fix(n, 2, ' ', ',')
    }[k] || fix(n, 2, ',', '.')));
  }
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* ---------- countdown (real end date) ---------- */
  $$('[data-cm-countdown]').forEach((el) => {
    const end = new Date(el.dataset.end.replace(' ', 'T')).getTime();
    if (isNaN(end)) return;
    const d = $('[data-d]', el), ds = $('[data-ds]', el), h = $('[data-h]', el), m = $('[data-m]', el), s = $('[data-s]', el), timer = $('.cm-countdown__timer', el);
    const pad = (x) => String(x).padStart(2, '0');
    const tick = () => {
      let left = Math.max(0, Math.floor((end - Date.now()) / 1000));
      if (left === 0 && el.dataset.hide === 'true') { el.hidden = true; return; }
      const dd = Math.floor(left / 86400); left %= 86400;
      d.hidden = ds.hidden = dd === 0; timer.classList.toggle('has-days', dd > 0);
      d.textContent = pad(dd); h.textContent = pad(Math.floor(left / 3600)); m.textContent = pad(Math.floor((left % 3600) / 60)); s.textContent = pad(left % 60);
    };
    tick(); setInterval(tick, 1000);
  });

  /* ---------- urgency line timer = same end date as the countdown bar ---------- */
  (() => {
    const bar = $('[data-cm-countdown]'); const spans = $$('[data-cm-urgency-timer]');
    if (!spans.length) return;
    const end = bar ? new Date(bar.dataset.end.replace(' ', 'T')).getTime() : NaN;
    const line = (el) => el.closest('.cm-urgency');
    if (isNaN(end)) { spans.forEach((x) => { line(x) && (line(x).hidden = true); }); return; }
    const pad = (x) => String(x).padStart(2, '0');
    const tick = () => {
      const left = Math.max(0, Math.floor((end - Date.now()) / 1000));
      if (!left) { spans.forEach((x) => { line(x) && (line(x).hidden = true); }); return; }
      const d = Math.floor(left / 86400), h = Math.floor((left % 86400) / 3600);
      const t = (d ? d + ((window.cmShop && cmShop.days) || 'd') + ' ' : '') + pad(h) + ':' + pad(Math.floor((left % 3600) / 60)) + ':' + pad(left % 60);
      spans.forEach((x) => { x.textContent = t; });
    };
    tick(); setInterval(tick, 1000);
  })();

  /* ---------- announcement: one message at a time ---------- */
  document.querySelectorAll('[data-cm-ann]').forEach((el) => {
    const track = el.querySelector('.cm-ann__track'); const n = track.children.length; if (n < 2) return;
    let i = 0; const ms = (+el.dataset.speed || 5) * 1000;
    setInterval(() => { i = (i + 1) % n; track.style.transform = 'translateX(' + (-100 * i) + '%)'; }, ms);
  });

  /* ---------- overlays: menu + cart ---------- */
  const menu = $('[data-cm-menu]'), menuOv = $('[data-cm-overlay]');
  const lock = (on) => { document.documentElement.style.overflow = on ? 'hidden' : ''; };
  const openMenu = (on) => { if (!menu) return; menu.classList.toggle('is-open', on); menuOv && menuOv.classList.toggle('is-open', on); menu.setAttribute('aria-hidden', !on); lock(on); };
  $$('[data-cm-menu-open]').forEach((b) => b.addEventListener('click', () => openMenu(true)));
  $$('[data-cm-menu-close]').forEach((b) => b.addEventListener('click', () => openMenu(false)));
  menuOv && menuOv.addEventListener('click', () => openMenu(false));

  /* ---------- generic slider (testimonials, video wall) ---------- */
  function slider(box) {
    const track = $('[data-cm-track]', box); if (!track) return;
    const slides = $$(':scope > .cm-slider__slide', track);
    const dots = $('[data-cm-dots]', box);
    const perView = () => Math.max(1, Math.round(track.clientWidth / (slides[0] ? slides[0].getBoundingClientRect().width : 1)));
    const pages = () => Math.max(1, slides.length - perView() + 1);
    const current = () => { const w = slides[0] ? slides[0].getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 0) : 1; return Math.round(track.scrollLeft / w); };
    const go = (i) => { const n = pages(); i = box.dataset.loop ? (i + n) % n : Math.max(0, Math.min(n - 1, i)); const sl = slides[i]; if (sl) track.scrollTo({ left: sl.offsetLeft - track.firstElementChild.offsetLeft, behavior: 'smooth' }); };
    const renderDots = () => {
      if (!dots) return; const n = pages(); dots.innerHTML = '';
      if (n < 2) return;
      for (let i = 0; i < n; i++) { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Slide ' + (i + 1)); b.addEventListener('click', () => go(i)); dots.appendChild(b); }
      sync();
    };
    const sync = () => { if (!dots) return; const c = current(); $$('button', dots).forEach((b, i) => b.setAttribute('aria-current', i === c ? 'true' : 'false')); };
    track.addEventListener('scroll', () => requestAnimationFrame(sync), { passive: true });
    const prev = $('[data-cm-prev]', box), next = $('[data-cm-next]', box);
    prev && prev.addEventListener('click', () => go(current() - 1));
    next && next.addEventListener('click', () => go(current() + 1));
    renderDots(); window.addEventListener('resize', renderDots);
  }
  $$('[data-cm-slider]').forEach(slider);

  /* ---------- product ---------- */
  $$('[data-cm-product]').forEach((sec) => {
    /* gallery */
    const slidesEl = $('[data-cm-slides]', sec), thumbs = $('[data-cm-thumbs]', sec);
    if (slidesEl) {
      const slides = $$('.cm-gallery__slide', slidesEl);
      const tbtn = thumbs ? $$('.cm-gallery__thumb', thumbs) : [];
      const setActive = (i) => { tbtn.forEach((b, k) => b.setAttribute('aria-current', k === i ? 'true' : 'false')); const t = tbtn[i]; if (t && thumbs) { const l = t.offsetLeft - thumbs.offsetLeft - (thumbs.clientWidth - t.clientWidth) / 2; thumbs.scrollTo({ left: l, behavior: 'smooth' }); } };
      const goTo = (i) => { const s = slides[i]; if (s) slidesEl.scrollTo({ left: s.offsetLeft - slidesEl.offsetLeft, behavior: 'smooth' }); setActive(i); };
      let ticking = false;
      slidesEl.addEventListener('scroll', () => { if (ticking) return; ticking = true; requestAnimationFrame(() => { ticking = false; setActive(Math.round(slidesEl.scrollLeft / slidesEl.clientWidth)); }); }, { passive: true });
      tbtn.forEach((b) => b.addEventListener('click', () => goTo(+b.dataset.index)));
      const cur = () => Math.round(slidesEl.scrollLeft / slidesEl.clientWidth);
      const p = $('[data-cm-thumb-prev]', sec), n = $('[data-cm-thumb-next]', sec);
      p && p.addEventListener('click', () => goTo(Math.max(0, cur() - 1)));
      n && n.addEventListener('click', () => goTo(Math.min(slides.length - 1, cur() + 1)));
    }

    /* tiers + gifts */
    const tiers = $$('[data-cm-tier]', sec), gifts = $$('[data-cm-gift]', sec);
    const selected = () => tiers.find((t) => t.classList.contains('is-selected')) || tiers[0];
    const picker = $('[data-cm-picker]', sec);
    const applyGifts = () => {
      const t = selected(); const n = t ? +t.dataset.gifts || 0 : gifts.length;
      gifts.forEach((g, i) => g.classList.toggle('is-locked', i >= n));
      if (picker) picker.hidden = !(t && t.dataset.picker === 'true');
    };
    if (picker) {
      const btns = $$('.cm-picker__item', picker), name = $('[data-cm-picker-name]', picker);
      const choose = (b) => {
        btns.forEach((x) => { const on = x === b; x.classList.toggle('is-on', on); x.setAttribute('aria-checked', on); });
        name.textContent = b.dataset.name;
      };
      /* big viewer: tap a design -> near full-screen, swipe between designs, "Choose this design" */
      const pv = $('[data-cm-pv]', picker);
      if (pv) {
        const track = $('[data-cm-pv-track]', pv), title = $('[data-cm-pv-title]', pv), price = $('[data-cm-pv-price]', pv), cmp = $('[data-cm-pv-compare]', pv);
        const count = $('[data-cm-pv-count]', pv), chooseBtn = $('[data-cm-pv-choose]', pv);
        const chooseText = chooseBtn.textContent, chosenText = $('.cm-picker__head', picker).dataset.chosen || 'Chosen';
        track.innerHTML = btns.map((b) => `<div class="cm-pv__slide"><img src="${b.dataset.full}" alt="${esc(b.dataset.title)}" loading="lazy"></div>`).join('');
        const slides = $$('.cm-pv__slide', track);
        let cur = 0;
        const sync = () => {
          const b = btns[cur]; title.textContent = b.dataset.title; price.textContent = b.dataset.price; cmp.textContent = b.dataset.compare || '';
          count.textContent = (cur + 1) + ' / ' + btns.length;
          const chosen = b.classList.contains('is-on');
          chooseBtn.classList.toggle('is-chosen', chosen); chooseBtn.textContent = chosen ? chosenText : chooseText;
          slides.forEach((sl, i) => sl.classList.toggle('is-chosen', btns[i].classList.contains('is-on')));
        };
        const go = (i, smooth) => { cur = Math.max(0, Math.min(btns.length - 1, i)); track.scrollTo({ left: cur * track.clientWidth, behavior: smooth ? 'smooth' : 'auto' }); sync(); };
        const open = (i) => { pv.hidden = false; lock(true); requestAnimationFrame(() => go(i, false)); };
        const close = () => { pv.hidden = true; lock(false); };
        track.addEventListener('scroll', () => { const i = Math.round(track.scrollLeft / track.clientWidth); if (i !== cur && btns[i]) { cur = i; sync(); } }, { passive: true });
        /* one tap = select right away (green border + check) AND open the big view */
        btns.forEach((b, i) => b.addEventListener('click', () => { choose(b); open(i); }));
        const ch = $('[data-cm-picker-change]', picker);
        if (ch) ch.addEventListener('click', () => open(Math.max(0, btns.findIndex((x) => x.classList.contains('is-on')))));
        $('[data-cm-pv-close]', pv).addEventListener('click', close);
        $('[data-cm-pv-prev]', pv).addEventListener('click', () => go(cur - 1, true));
        $('[data-cm-pv-next]', pv).addEventListener('click', () => go(cur + 1, true));
        chooseBtn.addEventListener('click', () => { choose(btns[cur]); sync(); setTimeout(close, 300); });
        document.addEventListener('keydown', (e) => { if (pv.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') go(cur - 1, true); if (e.key === 'ArrowRight') go(cur + 1, true); });
      } else {
        btns.forEach((b) => b.addEventListener('click', () => choose(b)));
      }
    }
    tiers.forEach((t) => {
      const input = $('input', t);
      const pick = () => { tiers.forEach((x) => { x.classList.toggle('is-selected', x === t); $('input', x).checked = x === t; }); applyGifts(); };
      t.addEventListener('click', (e) => { e.preventDefault(); pick(); });
      input.addEventListener('change', pick);
    });
    applyGifts();

    /* add to cart */
    const form = $('[data-cm-form]', sec), btn = $('[data-cm-atc]', sec), err = $('[data-cm-error]', sec);
    const items = () => {
      const t = selected();
      const list = [];
      const mainId = t ? +t.dataset.variant : +$('[data-cm-main-id]', sec).value;
      const qty = t ? +t.dataset.qty || 1 : 1;
      const on = picker && !picker.hidden ? $('.cm-picker__item.is-on', picker) : null;
      const other = on ? +on.dataset.variant : mainId;
      if (qty > 1 && other !== mainId) { list.push({ id: mainId, quantity: qty - 1 }); list.push({ id: other, quantity: 1 }); }
      else list.push({ id: mainId, quantity: qty });
      const n = t ? +t.dataset.gifts || 0 : 0;
      const free = gifts.slice(0, n);
      const notes = [], info = [];
      free.forEach((g) => {
        if (g.dataset.variant) list.push({ id: +g.dataset.variant, quantity: 1, properties: { _gift: 'free' } });
        else { notes.push(g.dataset.note); info.push({ n: g.dataset.name, v: +g.dataset.value || 0, i: g.dataset.img || '' }); }
      });
      if (notes.length) list[0].properties = Object.assign({}, list[0].properties, { 'Free gifts': notes.join(' + '), _gifts: JSON.stringify(info) });
      return list;
    };
    const add = async (b) => {
      const buttons = [btn, sticky && $('[data-cm-sticky-btn]', sticky)].filter(Boolean);
      buttons.forEach((x) => x.setAttribute('aria-busy', 'true'));
      if (err) err.hidden = true;
      try {
        const r = await fetch(shop.routes.cartAdd + '.js', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ items: items() }) });
        const d = await r.json();
        if (!r.ok) throw new Error(d.description || d.message || 'Error');
        await Cart.open();
      } catch (e) { if (err) { err.textContent = e.message; err.hidden = false; } }
      buttons.forEach((x) => x.removeAttribute('aria-busy'));
    };
    form && form.addEventListener('submit', (e) => { e.preventDefault(); add(); });

    /* sticky bar: visible once the main button has scrolled above the viewport */
    const sticky = $('[data-cm-sticky]', sec);
    if (sticky && btn) {
      $('[data-cm-sticky-btn]', sticky).addEventListener('click', () => add());
      const upd = () => { const show = btn.getBoundingClientRect().bottom < 0; sticky.classList.toggle('is-visible', show); sticky.setAttribute('aria-hidden', !show); };
      window.addEventListener('scroll', () => requestAnimationFrame(upd), { passive: true }); upd();
    }
  });

  /* ---------- cart drawer ---------- */
  const Cart = (() => {
    const el = $('[data-cm-cart]'), ov = $('[data-cm-cart-overlay]');
    if (!el) return { open: async () => { location.href = shop.routes.cart; }, refresh: async () => {} };
    const body = $('[data-cm-cart-body]', el), foot = $('[data-cm-cart-foot]', el), trash = $('[data-cm-trash]', el).innerHTML;
    const T = el.dataset;
    const show = (on) => { el.classList.toggle('is-open', on); ov && ov.classList.toggle('is-open', on); el.setAttribute('aria-hidden', !on); lock(on); };
    const count = (n) => $$('[data-cm-cart-count]').forEach((c) => { c.textContent = n; c.hidden = n === 0; });
    const render = (cart) => {
      count(cart.item_count);
      let giftLines = cart.items.filter((i) => i.properties && i.properties._gift);
      const propGifts = [];
      cart.items.forEach((i) => { const g = i.properties && i.properties._gifts; if (g) { try { JSON.parse(g).forEach((x) => propGifts.push(x)); } catch (e) {} } });
      const lines = cart.items.filter((i) => !(i.properties && i.properties._gift));
      if (!cart.items.length) {
        body.innerHTML = `<div class="cm-cart__empty"><p>${esc(T.emptyText)}</p><a class="cm-btn" href="${root}/collections/all" data-cm-cart-close>${esc(T.continueText)}</a></div>`;
        foot.hidden = true; return;
      }
      foot.hidden = false;
      let saving = 0;
      let html = lines.map((it) => {
        const cmp = (it.variant_compare_at_price || it.compare_at_price || 0) * it.quantity; // cents
        const save = cmp > it.final_line_price ? cmp - it.final_line_price : 0; saving += save;
        const img = it.image ? it.image.replace(/(\.[a-z]+)(\?|$)/i, '_200x$1$2') : '';
        const variant = it.variant_title && !/Default Title/i.test(it.variant_title) ? `<div class="cm-line__variant">${esc(it.variant_title)}</div>` : '';
        const disc = it.original_line_price > it.final_line_price ? it.original_line_price - it.final_line_price : 0; // automatic bundle discount
        return `<div class="cm-line" data-key="${it.key}">
          <a class="cm-line__img" href="${it.url}">${img ? `<img src="${img}" alt="" loading="lazy">` : ''}</a>
          <div><a class="cm-line__title" href="${it.url}">${esc(it.product_title)}</a>${variant}
            <div class="cm-qty"><button type="button" data-q="-1" aria-label="-">&minus;</button><span>${it.quantity}</span><button type="button" data-q="1" aria-label="+">+</button></div></div>
          <div class="cm-line__right"><button type="button" class="cm-line__remove" data-remove aria-label="Remove">${trash}</button>
            <div class="cm-line__prices">${save ? `<span class="cm-line__compare">${money(cmp)}</span>` : ''}<span class="cm-line__price">${money(it.final_line_price)}</span></div>
            ${save ? `<div class="cm-line__save">${esc(T.saveText.replace('[amount]', money(save)))}</div>` : ''}</div></div>`;
      }).join('');
      const gl = giftLines.map((g) => ({ n: g.product_title, v: (g.variant_compare_at_price || 0) * g.quantity, i: g.image ? g.image.replace(/(\.[a-z]+)(\?|$)/i, '_200x$1$2') : '' })).concat(propGifts);
      if (gl.length) {
        const val = gl.reduce((a, g) => a + (g.v || 0), 0);
        saving += val;
        const img = (gl.find((g) => g.i) || {}).i || '';
        html += `<div class="cm-gifts-card">${img ? `<img class="cm-gifts-card__img" src="${img}" alt="">` : '<span></span>'}
          <div><div class="cm-gifts-card__title">${esc(T.giftsText.replace('[count]', gl.length))}</div><div class="cm-gifts-card__names">${gl.map((g) => esc(g.n)).join(', ')}</div></div>
          <div class="cm-gifts-card__right">${val ? `<s>${money(val)}</s>` : ''}<b>${esc(T.freeText)}</b></div></div>`;
      }
      body.innerHTML = html;
      $('[data-cm-cart-save]', el).textContent = '-' + money(saving);
      $('[data-cm-cart-saverow]', el).hidden = !saving;
      $('[data-cm-cart-total]', el).textContent = money(cart.total_price);
    };
    const cmpCache = {};
    const loadCompare = async (cart) => {
      const handles = [...new Set(cart.items.map((i) => i.handle))].filter((h) => !(h in cmpCache));
      await Promise.all(handles.map(async (h) => { try { const p = await (await fetch(root + '/products/' + h + '.js')).json(); cmpCache[h] = {}; p.variants.forEach((v) => { cmpCache[h][v.id] = v.compare_at_price || 0; }); } catch (e) { cmpCache[h] = {}; } }));
      cart.items.forEach((i) => { i.variant_compare_at_price = (cmpCache[i.handle] || {})[i.variant_id] || 0; });
    };
    const refresh = async () => { const c = await (await fetch(shop.routes.cart + '.js', { headers: { Accept: 'application/json' } })).json(); await loadCompare(c); render(c); return c; };
    const change = async (key, quantity) => {
      el.setAttribute('aria-busy', 'true');
      const c = await (await fetch(shop.routes.cartChange + '.js', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ id: key, quantity }) })).json();
      // no main product left -> remove free gifts too
      const main = c.items.filter((i) => !(i.properties && i.properties._gift));
      if (!main.length && c.items.length) { await fetch(root + '/cart/clear.js', { method: 'POST' }); }
      await refresh(); el.removeAttribute('aria-busy');
    };
    body.addEventListener('click', (e) => {
      const line = e.target.closest('.cm-line'); if (!line) return;
      const q = e.target.closest('[data-q]'), rm = e.target.closest('[data-remove]');
      const now = +$('.cm-qty span', line).textContent;
      if (q) change(line.dataset.key, Math.max(0, now + +q.dataset.q));
      if (rm) change(line.dataset.key, 0);
    });
    el.addEventListener('click', (e) => { if (e.target.closest('[data-cm-cart-close]')) { e.preventDefault(); show(false); } });
    ov && ov.addEventListener('click', () => show(false));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { show(false); openMenu(false); } });
    $$('[data-cm-cart-open]').forEach((a) => a.addEventListener('click', async (e) => { e.preventDefault(); await refresh(); show(true); }));
    return { open: async () => { await refresh(); show(true); }, refresh };
  })();
  window.cmCart = Cart;

  /* ---------- reviews: star filter, sort, photos only, show more, masonry, lightbox ---------- */
  $$('[data-cm-reviews]').forEach((sec) => {
    const box = $('[data-cm-masonry]', sec), cards = $$('.cm-review', box);
    const per = +sec.dataset.per || 20, step = +sec.dataset.step || 10;
    const moreWrap = $('[data-cm-rv-morewrap]', sec), more = $('[data-cm-more]', sec);
    const status = $('[data-cm-rv-status]', sec), statusText = $('[data-cm-rv-status-text]', sec);
    const st = { star: 0, sort: sec.dataset.sort || 'photos', photos: false, shown: per };
    let cols = 0;
    const list = () => {
      let l = cards.filter((c) => (!st.star || +c.dataset.rating === st.star) && (!st.photos || c.dataset.photo === '1'));
      const by = {
        recent: (a, b) => (+b.dataset.date - +a.dataset.date) || (+a.dataset.i - +b.dataset.i),
        high: (a, b) => (+b.dataset.rating - +a.dataset.rating) || (+a.dataset.i - +b.dataset.i),
        low: (a, b) => (+a.dataset.rating - +b.dataset.rating) || (+a.dataset.i - +b.dataset.i),
        photos: (a, b) => (+b.dataset.photo - +a.dataset.photo) || (+a.dataset.i - +b.dataset.i)
      }[st.sort];
      return l.slice().sort(by);
    };
    let visible = [];
    const render = () => {
      const l = list();
      visible = l.slice(0, st.shown);
      const n = window.innerWidth >= 750 ? 4 : 2; cols = n;
      box.innerHTML = ''; box.classList.add('is-ready');
      const cs = Array.from({ length: n }, () => { const c = document.createElement('div'); c.className = 'cm-masonry__col'; box.appendChild(c); return c; });
      visible.forEach((c) => { const h = cs.map((x) => x.offsetHeight); cs[h.indexOf(Math.min(...h))].appendChild(c); });
      moreWrap.hidden = l.length <= st.shown;
      const filtered = st.star || st.photos;
      status.hidden = !filtered;
      if (filtered) statusText.textContent = (sec.dataset.showing || 'Showing [n] reviews').replace('[n]', l.length) + (st.star ? ' · ' + st.star + '★' : '');
    };
    $$('[data-cm-rv-sort]', sec).forEach((x) => { const on = x.dataset.cmRvSort === st.sort; x.classList.toggle('is-on', on); x.setAttribute('aria-checked', on); });
    render();
    window.addEventListener('resize', () => { if ((window.innerWidth >= 750 ? 4 : 2) !== cols) render(); });
    more.addEventListener('click', () => { st.shown += step; render(); });

    /* panels */
    const panels = $$('[data-cm-rv-panel]', sec), toggles = $$('[data-cm-rv-toggle]', sec);
    toggles.forEach((t) => t.addEventListener('click', () => {
      const name = t.dataset.cmRvToggle; const p = panels.find((x) => x.dataset.cmRvPanel === name); const open = p.hidden;
      panels.forEach((x) => { x.hidden = true; }); toggles.forEach((x) => x.setAttribute('aria-expanded', 'false'));
      p.hidden = !open; t.setAttribute('aria-expanded', open ? 'true' : 'false');
    }));
    $$('[data-cm-rv-star]', sec).forEach((b) => b.addEventListener('click', () => {
      st.star = +b.dataset.cmRvStar; st.shown = per;
      $$('[data-cm-rv-star]', sec).forEach((x) => x.classList.toggle('is-on', +x.dataset.cmRvStar === st.star && st.star > 0));
      render();
    }));
    $$('[data-cm-rv-sort]', sec).forEach((b) => b.addEventListener('click', () => {
      st.sort = b.dataset.cmRvSort; st.shown = per;
      $$('[data-cm-rv-sort]', sec).forEach((x) => { const on = x === b; x.classList.toggle('is-on', on); x.setAttribute('aria-checked', on); });
      render();
    }));
    const ph = $('[data-cm-rv-photos]', sec);
    ph.addEventListener('change', () => { st.photos = ph.checked; st.shown = per; render(); });
    $('[data-cm-rv-reset]', sec).addEventListener('click', () => {
      st.star = 0; st.photos = false; ph.checked = false; st.shown = per;
      $$('[data-cm-rv-star]', sec).forEach((x) => x.classList.remove('is-on')); render();
    });

    /* lightbox */
    const lb = $('[data-cm-lightbox]', sec), lbMedia = $('[data-cm-lb-media]', sec), lbBody = $('[data-cm-lb-body]', sec);
    let cur = -1;
    const show = (i) => {
      if (i < 0 || i >= visible.length) return; cur = i; const c = visible[i];
      lbMedia.innerHTML = c.dataset.full ? `<img src="${c.dataset.full}" alt="">` : '';
      lb.classList.toggle('has-media', !!c.dataset.full);
      lbBody.innerHTML = $('.cm-review__body', c).innerHTML;
      $('[data-cm-lb-prev]', lb).disabled = i === 0; $('[data-cm-lb-next]', lb).disabled = i === visible.length - 1;
      if (lb.hidden) { lb.hidden = false; lock(true); }
    };
    const close = () => { lb.hidden = true; lock(false); };
    box.addEventListener('click', (e) => { const c = e.target.closest('.cm-review'); if (c) show(visible.indexOf(c)); });
    box.addEventListener('keydown', (e) => { const c = e.target.closest('.cm-review'); if (c && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); show(visible.indexOf(c)); } });
    $('[data-cm-lb-close]', lb).addEventListener('click', close);
    $('[data-cm-lb-prev]', lb).addEventListener('click', () => show(cur - 1));
    $('[data-cm-lb-next]', lb).addEventListener('click', () => show(cur + 1));
    lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
    document.addEventListener('keydown', (e) => { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
  });

  /* ---------- photo row lightbox ---------- */
  $$('[data-cm-rooms]').forEach((sec) => {
    const btns = $$('.cm-rooms__btn', sec), lb = $('[data-cm-rooms-lb]', sec), im = $('[data-cm-rl-img]', sec);
    let cur = 0;
    const show = (i) => { cur = (i + btns.length) % btns.length; im.src = btns[cur].dataset.full; im.alt = (btns[cur].querySelector('img') || {}).alt || ''; if (lb.hidden) { lb.hidden = false; lock(true); } };
    const close = () => { lb.hidden = true; lock(false); };
    btns.forEach((b, i) => b.addEventListener('click', () => show(i)));
    $('[data-cm-rl-close]', lb).addEventListener('click', close);
    $('[data-cm-rl-prev]', lb).addEventListener('click', () => show(cur - 1));
    $('[data-cm-rl-next]', lb).addEventListener('click', () => show(cur + 1));
    lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
    document.addEventListener('keydown', (e) => { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
  });

  /* ---------- back to top ---------- */
  const top = $('[data-cm-top]');
  if (top) {
    window.addEventListener('scroll', () => top.classList.toggle('is-visible', window.scrollY > 1200), { passive: true });
    top.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  }
})();
