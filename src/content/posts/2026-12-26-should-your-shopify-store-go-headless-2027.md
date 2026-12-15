---
title: "Should your Shopify store go headless in 2027? Most stores are already fast enough"
author: harpreet
categories: [ shopify, eCommerce ]
tags: [ shopify, headless, hydrogen, oxygen, nextjs, core web vitals ]
description: "76% of Shopify sites already pass Core Web Vitals on mobile. When Hydrogen or Next.js is worth the extra cost in 2027, and what you take on with it."
summary: "Headless Shopify is usually sold on speed, but HTTP Archive's 2025 Web Almanac found 76% of Shopify sites already pass Core Web Vitals on mobile. Shopify's own developer docs say a headless storefront costs more to build and run than a theme and needs developers to maintain it. Hosting isn't the cost: Oxygen is included on paid Shopify plans from Basic up. The cost is a second application your team owns. Go headless when your storefront needs something themes can't do, such as several frontends from one catalogue or content from another system. Otherwise, fix the theme."
key_points:
  - "76% of Shopify sites have good mobile Core Web Vitals (HTTP Archive, July 2025 data)."
  - "Shopify's docs: headless costs more to build and run than a theme, and needs developers after launch."
  - "Oxygen hosting for Hydrogen is included on paid plans from Starter and Basic up; Vercel Pro is $20 a month per developer seat plus usage."
  - "Every app that adds features through your theme needs checking before you go headless."
faq:
  - q: "Does headless make a Shopify store faster?"
    a: "It can, but most Shopify stores are already fast on mobile. In HTTP Archive's 2025 Web Almanac, 76% of Shopify sites had good Core Web Vitals on mobile. If yours is in the other 24%, a theme fix is usually cheaper than a rebuild."
  - q: "How much does Shopify Hydrogen hosting cost in 2027?"
    a: "Shopify says Oxygen, its hosting for Hydrogen, is available at no extra charge on paid plans: Starter, Basic, Grow, Advanced, Plus, and Pause and build. It isn't available on Agentic plans. The cost of headless is the development and upkeep, not the hosting."
  - q: "When is headless Shopify worth it in 2027?"
    a: "When the store needs something themes can't do: one catalogue feeding a website, an app and other frontends, content and commerce merged from different systems, or a fully custom experience. If the main reason is speed, fix the theme first."
comparison:
  title: "Should we rebuild our Shopify store as headless, or stay on a theme?"
  answer: "Stay on a theme unless you need something themes can't do. Ahy fits when you're unsure and want your requirements and current speed checked before deciding, then the build done either way. If you already have a React team and a clear reason, build Hydrogen in house."
  criteria:
    - "What you'd build it with"
    - "Hosting"
    - "Who maintains it"
    - "Apps that use the theme"
    - "Best for"
  options:
    - name: "Ahy Consulting: check, then build"
      url: "https://www.ahyconsulting.com/shopify-development"
      ours: true
      values:
        - "Theme or headless, after a requirements check"
        - "Shopify, or Oxygen if headless"
        - "Ongoing support plans with priority fixes"
        - "Checked app by app before any rebuild"
        - "Stores unsure whether headless is needed"
    - name: "Stay on an Online Store theme"
      url: "https://www.shopify.com/"
      values:
        - "Liquid theme, edited in the theme editor"
        - "Included"
        - "Your team, in the theme editor"
        - "Work as designed"
        - "Most stores"
    - name: "Hydrogen on Oxygen, in house"
      url: "https://shopify.dev/docs/storefronts/headless/hydrogen/fundamentals"
      values:
        - "Hydrogen (built on React Router)"
        - "No extra charge on paid plans"
        - "Your React developers"
        - "Need an API or headless option"
        - "Teams with React developers already"
    - name: "Next.js on Vercel"
      url: "https://vercel.com/pricing"
      values:
        - "Next.js with Shopify's Storefront API"
        - "Vercel Pro $20 per developer seat a month, plus usage"
        - "Your React developers"
        - "Need an API or headless option"
        - "Teams already running Next.js sites"
  sources:
    - label: "Shopify: Hydrogen and Oxygen fundamentals"
      url: "https://shopify.dev/docs/storefronts/headless/hydrogen/fundamentals"
    - label: "Shopify: headless overview"
      url: "https://shopify.dev/docs/storefronts/headless/overview"
    - label: "Vercel pricing"
      url: "https://vercel.com/pricing"
    - label: "HTTP Archive Web Almanac 2025: Ecommerce"
      url: "https://almanac.httparchive.org/en/2025/ecommerce"
  checked: 2026-12-14
methodology: "Shopify's Core Web Vitals pass rate is from the Ecommerce chapter of HTTP Archive's Web Almanac 2025 (published 15 January 2026), based on Chrome UX Report field data from July 2025 for 567,932 Shopify origins. Hosting details are from Shopify's developer docs and Vercel's pricing page, read 14 December 2026. The upkeep example is a hypothetical, not a quote."
share_caption: "Headless Shopify is usually sold on speed, yet 76% of Shopify sites already pass Google's Core Web Vitals on mobile. The real cost of headless is a second application you own."
---
Headless Shopify gets pitched with a speed score. A Lighthouse number in the 90s, a demo that feels instant, and a line about how themes hold you back.

Before you agree, look at where you're starting from.

## Most Shopify stores are already fast

HTTP Archive's [Web Almanac 2025](https://almanac.httparchive.org/en/2025/ecommerce), using Chrome field data from July 2025, found that 76% of Shopify sites have good Core Web Vitals on mobile. That's more than twice the rate for WooCommerce or Magento (35% each). Shopify runs every store on the same infrastructure and limits what themes can do, and it shows.

So if speed is the reason for going headless, check your own store first. Our [10-minute Core Web Vitals check](/core-web-vitals-store-speed-check-2027/) shows whether you're in the 76% and, if not, which metric fails. A failing store is usually failing because of a heavy hero image, a slider or a stack of app scripts. All of those can be fixed in a theme.

## What Shopify itself says about the cost

Shopify's [headless overview](https://shopify.dev/docs/storefronts/headless/overview) for developers is unusually direct: "A headless storefront costs more to build and run than a theme. Before you commit, make sure that the merchant accepts the added cost and complexity, and has developers to maintain the storefront after launch."

Hosting isn't where the cost comes from. Shopify's [Hydrogen and Oxygen docs](https://shopify.dev/docs/storefronts/headless/hydrogen/fundamentals) say Oxygen is available "at no extra charge" on paid plans: Starter, Basic, Grow, Advanced, Plus, and Pause and build (not Agentic plans). If you'd rather run Next.js, [Vercel Pro](https://vercel.com/pricing) is $20 a month per developer seat plus usage. Neither will break the budget.

The cost is ownership. On a theme, Shopify maintains the platform your storefront runs on and your team edits pages in the theme editor. With headless, you own a React application: its dependencies, its upgrades, its bugs. Even Hydrogen moves fast; Shopify now labels its docs for versions 2026-04 and earlier as legacy.

Here's a hypothetical to size it. Say a developer spends 8 hours a month keeping a headless storefront updated and fixing what breaks, and you pay $75 an hour. That's $600 a month, $7,200 a year, before any new features. Put your own rate in. On a theme, most of that work doesn't exist.

## What you give up

Many Shopify apps add their features through the theme: review widgets, upsell blocks, size charts, loyalty badges. A headless storefront isn't an Online Store theme, so each of those needs an API or headless option, or a rebuild. List every app that shows something on your storefront and check each one before anyone quotes you.

Your marketing team also loses the theme editor. Headless stores usually add a content management system to replace it, which is one more tool and one more bill.

## When headless is the right call

We'd go headless when the storefront needs something a theme can't do. One catalogue feeding a website, a mobile app and in-store screens. Content and products merged from different systems. An experience so custom that you'd be fighting the theme on every page. Or when you already employ React developers who'd rather work in code than in Liquid.

If your reason is "faster" or "more modern", spend the money on the theme instead. If your reason is that Shopify's plan limits are in the way, read our post on [whether Shopify Plus is worth it](/is-shopify-plus-worth-it/) first, because that's a different decision.

Next time someone shows you a 98 on a headless demo, ask what your store scores on real visitors today. If it already passes, the 98 is a number you'd be paying to maintain.
