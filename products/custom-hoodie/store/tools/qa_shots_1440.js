async (page) => {
  const qa = '/Users/aashischalise/Desktop/Ai organic dropshipping/products/custom-hoodie/store/qa/cmp/';
  const W = 1440;
  const sets = {
    cm: { url: 'https://clingmates.com/products/heated-robe-for-two', hide: '.sticky-atc,#scroll-to-top-btn,[class*=scroll-to-top],.shopify-section-scroll-to-top-btn,#shopify-pc__banner,.promo-popup{display:none!important}',
      a: ['body', '.rapi-bundles', '.product-form__submit', '.review-items-container', '.product__accordion', '#shopify-section-template--29018415333549__div_a', '#shopify-section-template--29018415333549__pas_1', '#shopify-section-template--29018415333549__faq_tp', '#shopify-section-template--29018415333549__trust_tp', '#shopify-section-template--29018415333549__pas_3', '#looxReviews', '#shopify-section-sections--29018415792301__footer_divider'] },
    our: { url: 'https://doorcoverusa.shop/products/robe-for-two-theme-test?preview_theme_id=192396001429', hide: '.cm-sticky,.cm-top,#preview-bar-iframe,#PBarNextFrameWrapper,#shopify-pc__banner{display:none!important}',
      a: ['body', '.cm-offer-head', '.cm-atc', '.cm-quotes', '.cm-acc--buybox', '.cm-section-div_a, [id$="__div_a"]', '[id$="__story_1"]', '[id$="__faq"]', '[id$="__trust"]', '[id$="__story_3"]', '#reviews', '[id$="__footer_divider"]'] } };
  await page.setViewportSize({ width: W, height: W < 800 ? 844 : 900 });
  const out = {};
  for (const k of ['cm', 'our']) {
    const s = sets[k];
    await page.goto(s.url); await page.waitForTimeout(2500);
    for (let y = 0; y < 14000; y += 700) { await page.evaluate(yy => window.scrollTo(0, yy), y); await page.waitForTimeout(100); }
    await page.addStyleTag({ content: s.hide });
    out[k] = [];
    for (let i = 0; i < s.a.length; i++) {
      const ok = await page.evaluate((sel) => { const e = document.querySelector(sel); if (!e) return false; if (sel === 'body') { window.scrollTo(0, 0); return true; } const hdr = document.querySelector('.cm-header-wrap, sticky-header'); const off = hdr ? hdr.getBoundingClientRect().height : 0; window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - off - 10); return true; }, s.a[i]);
      await page.waitForTimeout(700);
      await page.screenshot({ path: `${qa}${W}-${String(i).padStart(2, '0')}-${k}.png` });
      out[k].push(ok);
    }
  }
  return out;
}
