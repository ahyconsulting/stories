---
title: "Hyvä, headless or replatform? What to do with a slow Magento store in 2027"
author: harpreet
categories: [ magento, eCommerce ]
tags: [ magento, hyva, headless, adobe commerce, core web vitals, replatforming ]
description: "Only 35% of Magento stores pass Core Web Vitals on mobile. Hyvä's theme is now free. How to decide between Hyvä, headless and a replatform in 2027."
summary: "In HTTP Archive's 2025 Web Almanac, only 35% of Magento sites had good Core Web Vitals on mobile, against 76% of Shopify sites. Since November 2025 the Hyvä theme has been free and open source, with Hyvä Checkout at a one-off EUR 1,000 plus EUR 250 a year for updates. If the slowness is in the frontend and you plan to stay on Magento for two or more years, Hyvä is the cheapest fix. Go headless only if you have a frontend team to run a second application. Replatform if the problem is the backend or the cost of running Magento, not the pages."
key_points:
  - "HTTP Archive's 2025 Web Almanac (July 2025 data): 35% of Magento sites have good Core Web Vitals on mobile, 76% of Shopify sites."
  - "The Hyvä theme became free and open source (OSL 3.0 and AFL 3.0) on 10 November 2025."
  - "Hyvä Checkout is EUR 1,000 one-off plus EUR 250 a year from year two; Hyvä Commerce is EUR 3,000 a year."
  - "Check time to first byte before you pick: if the server is slow, a new frontend won't fix it."
faq:
  - q: "Is Hyvä free in 2027?"
    a: "The Hyvä theme has been free and open source under OSL 3.0 and AFL 3.0 since 10 November 2025. Hyvä Checkout, Hyvä UI, Hyvä Commerce and Hyvä Enterprise are still paid products, per Hyvä's announcement."
  - q: "Is Hyvä better than headless for Magento in 2027?"
    a: "For most stores, yes. Hyvä replaces the Luma theme inside Magento, so you keep one application to host and maintain. Headless adds a second application and a team to run it, which pays off only when you need several frontends or already have that team."
  - q: "When should a slow Magento store replatform instead?"
    a: "When the slowness comes from the server, extensions or hosting and not from the pages, or when the cost of running Magento is the real complaint. A new theme fixes slow pages. It doesn't fix a slow backend or a high hosting bill."
comparison:
  title: "Our Magento store is slow. Should we move to Hyvä, go headless, or leave Magento?"
  answer: "If the pages are slow and you're staying on Magento, move to Hyvä. Ahy fits if you want the diagnosis and the Hyvä build done together. If your server is the bottleneck, or you've already decided to leave Magento, a Hyvä project is the wrong spend."
  criteria:
    - "What it fixes"
    - "Licence cost"
    - "What you run afterwards"
    - "Who maintains it"
    - "Best for"
  options:
    - name: "Ahy Consulting: diagnose, then rebuild on Hyvä"
      url: "https://www.ahyconsulting.com/hyva"
      ours: true
      values:
        - "Slow pages, after checking the server first"
        - "Theme free; Checkout or Commerce if you need them"
        - "One Magento application"
        - "We build and support Magento on Hyvä"
        - "Stores staying on Magento for two or more years"
    - name: "Hyvä with your own developers"
      url: "https://hyva.io/hyva-theme-license.html"
      values:
        - "Slow pages"
        - "Theme free; Checkout EUR 1,000 plus EUR 250 a year"
        - "One Magento application"
        - "Your team, with Hyvä's docs and community"
        - "Teams with Magento frontend skills in house"
    - name: "Headless (PWA Studio or a custom React frontend)"
      url: "https://developer.adobe.com/commerce/pwa-studio/"
      values:
        - "Slow pages, if built well"
        - "No licence for PWA Studio; build cost is higher"
        - "Magento plus a separate frontend app"
        - "A frontend team that knows React and GraphQL"
        - "Stores with several frontends or an app"
    - name: "Stay on Luma"
      values:
        - "Nothing"
        - "None"
        - "What you run now"
        - "Your current team"
        - "Stores leaving Magento within a year"
  sources:
    - label: "Hyvä: Hyvä Theme is now open source and free (6 Nov 2025)"
      url: "https://hyva.io/blog/news/hyva-is-free-open-source.html"
    - label: "Hyvä theme licence"
      url: "https://hyva.io/hyva-theme-license.html"
    - label: "Adobe: PWA Studio"
      url: "https://developer.adobe.com/commerce/pwa-studio/"
    - label: "HTTP Archive Web Almanac 2025: Ecommerce"
      url: "https://almanac.httparchive.org/en/2025/ecommerce"
  checked: 2026-12-14
methodology: "Core Web Vitals pass rates are from the Ecommerce chapter of HTTP Archive's Web Almanac 2025 (published 15 January 2026), which uses Chrome UX Report field data from July 2025 for 50,983 Magento and 567,932 Shopify origins detected by Wappalyzer. Hyvä prices are from Hyvä's own announcement page, checked 14 December 2026. The five-year licence totals are our arithmetic from those prices."
share_caption: "Only 35% of Magento sites pass Core Web Vitals on mobile. Hyvä's theme is free now, so the fix is cheaper than it was, as long as the server isn't the real problem."
---
A Magento store owner gets the same report every year: the site is slow on mobile. They hear three answers. Rebuild the theme on Hyvä. Go headless. Or leave Magento for Shopify.

Each answer fixes a different problem, and picking the wrong one is how a store pays for a rebuild and stays slow.

## How slow Magento stores are

HTTP Archive's [Web Almanac 2025](https://almanac.httparchive.org/en/2025/ecommerce) (published January 2026, using Chrome field data from July 2025) measured how many sites on each platform have good Core Web Vitals on mobile:

| Platform | Sites measured | Good Core Web Vitals (mobile) | Good INP (mobile) |
|---|---|---|---|
| Shopify | 567,932 | 76% | 90% |
| WooCommerce | 995,782 | 35% | 88% |
| Magento | 50,983 | 35% | 87% |

Look at the last column. Magento stores mostly respond fine once loaded: 87% have good INP, Google's measure of how quickly a page reacts to a tap. They fail on the other two metrics, how fast the main content appears and how much the layout jumps around. That's a loading problem, and a loading problem has two possible sources: the theme or the server.

## Check the server before you choose

Open [PageSpeed Insights](https://pagespeed.web.dev/), enter your category page, and read the field data at the top, not the lab score. Look at time to first byte. Google's [guidance on TTFB](https://web.dev/articles/ttfb) treats 0.8 seconds or less as good.

If time to first byte is well above that, the server is slow before the theme has done anything. That points at hosting, caching (is Varnish or full-page cache working?), or extensions that run heavy code on every request. A new frontend sits on top of the same slow server. Fix that first.

If time to first byte is fine and the page still takes four seconds to show the product grid, the theme is the problem. On most Magento 2 stores that means Luma, Magento's default theme, which ships a lot of JavaScript (RequireJS and Knockout) before anything useful shows.

## Why Hyvä is the default answer now

[Hyvä](https://hyva.io/blog/news/hyva-is-free-open-source.html) replaces Luma's frontend with a much lighter one built on Alpine.js and Tailwind CSS. It runs inside Magento, so you still host and maintain one application.

The old objection was the licence. That went away in November 2025, when Hyvä relicensed the theme under OSL 3.0 and AFL 3.0 and made it free from 10 November. Some parts are still paid. From Hyvä's announcement page, checked 14 December 2026:

| Product | Price | Five-year licence cost (our arithmetic) |
|---|---|---|
| Hyvä Theme | Free | EUR 0 |
| Hyvä UI (component library) | EUR 250 per store | EUR 250 |
| Hyvä Checkout | EUR 1,000, then EUR 250 a year | EUR 1,000 + 4 x 250 = EUR 2,000 |
| Hyvä Commerce (theme, Checkout and UI) | EUR 3,000 a year | EUR 15,000, or EUR 12,000 paid upfront |

So for a typical store, the licence is EUR 0 to EUR 2,000 over five years. The real cost is the build: every extension with a frontend part needs a Hyvä-compatible version or a rewrite. Count your frontend extensions before you ask anyone for a quote, because that number drives the estimate more than anything else.

## When headless makes sense

Headless means Magento runs the catalogue, cart and orders, and a separate React application draws the pages. Adobe's [PWA Studio](https://developer.adobe.com/commerce/pwa-studio/) is one way to build it; a custom Next.js frontend is another.

It can be fast. But now you run two applications, deploy two codebases, and need people who know React and GraphQL as well as people who know Magento. That's worth it when you serve several frontends from one catalogue (a website, a mobile app, in-store screens) or already employ that team. For a single website, it's more cost for the same result Hyvä gives you.

## When to leave instead

If the real complaint is Magento itself (hosting bills, upgrade cost, the effort of keeping extensions patched), a faster theme doesn't answer it. Our post on [whether Magento is becoming a legacy platform](/is-magento-becoming-a-legacy-platform/) covers Adobe's support dates, and our [Shopify vs Magento vs WooCommerce comparison](/shopify-vs-magento-vs-woocommerce-2027/) covers where each fits.

Our rule of thumb: if you expect to stay on Magento for two years or more, we'd do Hyvä. If you expect to leave within a year, we'd put the money into the move.

Go back to that yearly report. Before anyone quotes you for Hyvä, headless or Shopify, ask them for one number: your time to first byte. Their answer tells you whether they've looked.
