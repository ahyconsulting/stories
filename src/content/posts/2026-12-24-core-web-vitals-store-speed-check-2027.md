---
title: "Two in three WooCommerce and Magento stores fail Google's speed test on mobile. How to check yours in 2027"
author: harpreet
categories: [ eCommerce, seo ]
tags: [ core web vitals, site speed, lcp, inp, woocommerce, magento, shopify ]
description: "Only 35% of WooCommerce and Magento sites pass Core Web Vitals on mobile, against 76% on Shopify. A 10-minute check that shows which metric your store fails."
summary: "HTTP Archive's 2025 Web Almanac, using Chrome field data from July 2025, found good mobile Core Web Vitals on 76% of Shopify sites but only 35% of WooCommerce and Magento sites. On all three platforms most sites pass INP, the responsiveness metric, so the failures are in loading speed (LCP) and layout shift (CLS). Use PageSpeed Insights field data, not the lab score, to find which metric your store fails, then fix that one. A Deloitte study for Google in 2020 found a 0.1 second faster mobile site lifted retail conversions by 8.4%."
key_points:
  - "Good Core Web Vitals on mobile (July 2025 data): Shopify 76%, WooCommerce 35%, Magento 35%."
  - "Good INP is common on all three (87% to 90%), so most failures are LCP or CLS."
  - "Read the field data in PageSpeed Insights, not the lab score; Google judges the 75th percentile of real visits."
  - "Deloitte (2020): 0.1s faster on mobile came with 8.4% more retail conversions."
faq:
  - q: "What is a good Core Web Vitals score for an online store in 2027?"
    a: "Google calls a page good when 75% of real visits have Largest Contentful Paint of 2.5 seconds or less, Interaction to Next Paint of 200 milliseconds or less, and Cumulative Layout Shift of 0.1 or less."
  - q: "Why is my PageSpeed score low when Core Web Vitals pass?"
    a: "The 0 to 100 score is a lab test on a simulated slow phone. The Core Web Vitals assessment above it uses real visitors from the Chrome UX Report. Google's assessment uses the field data, so judge the store on that."
  - q: "Does Shopify pass Core Web Vitals more often than WooCommerce in 2027?"
    a: "In HTTP Archive's 2025 Web Almanac, using July 2025 data, 76% of Shopify sites had good mobile Core Web Vitals against 35% of WooCommerce sites. Shopify controls hosting and themes; WooCommerce speed depends on your host and plugins."
comparison:
  title: "Our store fails Core Web Vitals on mobile. Who should fix it?"
  answer: "Start by finding which metric fails, which you can do yourself in ten minutes. Ahy fits when the cause is in the theme, extensions or hosting and needs code changes on Magento, WooCommerce or Shopify. If one oversized image is the cause, fix it yourself."
  criteria:
    - "Finds the cause"
    - "Fixes theme and extension code"
    - "Cost"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/"
      ours: true
      values:
        - "Field data, then page-by-page tracing"
        - "Yes, including Hyvä rebuilds on Magento"
        - "Project fee"
        - "Stores where the fix needs code"
    - name: "Check it yourself with PageSpeed Insights"
      url: "https://pagespeed.web.dev/"
      values:
        - "Shows which metric fails, and hints"
        - "No"
        - "Free"
        - "Every store, as step one"
    - name: "A caching or speed plugin or app"
      values:
        - "No; it applies general fixes"
        - "Partly, through settings"
        - "Usually a subscription"
        - "Stores with no caching at all"
    - name: "Do nothing"
      values:
        - "No"
        - "No"
        - "None"
        - "Stores already passing on mobile"
  sources:
    - label: "web.dev: Core Web Vitals"
      url: "https://web.dev/articles/vitals"
    - label: "PageSpeed Insights"
      url: "https://pagespeed.web.dev/"
  checked: 2026-12-14
methodology: "Platform pass rates are from the Ecommerce chapter of HTTP Archive's Web Almanac 2025 (published 15 January 2026), based on Chrome UX Report field data from July 2025 for sites Wappalyzer identified: 567,932 Shopify, 995,782 WooCommerce and 50,983 Magento origins. A site passes when it meets all three thresholds. The conversion figure is from Deloitte's 'Milliseconds Make Millions' study for Google (March 2020), which analysed four weeks of mobile data from retail, travel, luxury and lead generation brands in Europe and the US; the study page doesn't give the number of brands."
share_caption: "Only 35% of WooCommerce and Magento stores pass Google's Core Web Vitals on mobile. Most of them respond fine to taps; they fail on loading, and you can see which in ten minutes."
---
Most store owners have run PageSpeed Insights once, seen an orange 38, and closed the tab. That number is the least useful thing on the page.

## How stores on each platform do

HTTP Archive's [Web Almanac 2025](https://almanac.httparchive.org/en/2025/ecommerce) looked at Chrome field data from July 2025 for every store it could identify. On mobile:

| Platform | Good Core Web Vitals | Good INP (responsiveness) |
|---|---|---|
| Shopify | 76% | 90% |
| WooCommerce | 35% | 88% |
| Magento | 35% | 87% |

The gap between Shopify and the other two is large. Shopify hosts every store on the same infrastructure and controls what themes can do. On WooCommerce and Magento, speed depends on your host, your theme and every plugin or extension you've added. The Almanac's own line on WooCommerce: it "has scale, but not automatic speed."

The second column changes where you look. Nearly nine in ten stores on every platform respond quickly to taps. So when a WooCommerce or Magento store fails, it's almost always on the other two metrics: Largest Contentful Paint (how long the main image or heading takes to appear) or Cumulative Layout Shift (how much the page jumps while loading).

## Why it's worth fixing

The best-known figure is Deloitte's [Milliseconds Make Millions](https://www.deloitte.com/ie/en/services/consulting/research/milliseconds-make-millions.html) study for Google, published in March 2020. Over four weeks of mobile data from brands in Europe and the US, a 0.1 second improvement in mobile site speed went with an 8.4% rise in retail conversions and a 9.2% rise in average order value. It's a correlation study from 2020 and doesn't say how many brands it covered, so treat it as direction, not a forecast for your store.

## The 10-minute check

1. Open [PageSpeed Insights](https://pagespeed.web.dev/) and enter your busiest category page, not the home page. Category pages carry the most images and filters.
2. Stay on the Mobile tab. Read the box at the top that says whether the page passes the Core Web Vitals assessment. That's real visitors from the Chrome UX Report. The 0 to 100 score further down is a lab test on a simulated phone.
3. Note which of the three metrics is red or orange. Google's thresholds, from [web.dev](https://web.dev/articles/vitals), apply to the 75th percentile of visits: LCP 2.5 seconds or less, INP 200 milliseconds or less, CLS 0.1 or less.
4. Repeat for a product page and the cart.

If the page has too little traffic for field data, PageSpeed Insights falls back to the whole site, or shows nothing. Then use Search Console's Core Web Vitals report, which groups similar pages.

## What usually causes each failure

### If LCP fails

Check time to first byte in the same report first. If the server is slow, nothing on the page can fix it; that's hosting or caching. If the server is fine, the usual cause is a large hero image or slider loaded late, often by JavaScript. On Magento's default Luma theme, the amount of JavaScript before anything shows is the common cause, which is why [we usually recommend Hyvä](/hyva-headless-or-replatform-slow-magento-store-2027/) for stores staying on Magento.

### If CLS fails

Something pushes the page down after it loads: a cookie banner, a promo bar injected by an app, images without set dimensions, or a font swap. Load the page on your phone and watch where it jumps.

### If INP fails

Less common, and usually third-party scripts: chat widgets, review carousels, tracking tags. Remove one at a time on a staging copy and re-test.

On WooCommerce, the [plugin list](/wordpress-plugin-backdoor-and-ai-exploit-security-checklist/) is the first place we look for all three, because many plugins load their scripts and styles on every page, whether that page uses them or not.

Run the check on your category page today and write down which metric fails. That single word tells you whether you need a better host, a lighter theme, or fewer apps, and it saves you paying someone to guess.
