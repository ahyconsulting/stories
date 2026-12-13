---
title: "Is Magento becoming a legacy platform? What Adobe's support dates and SaaS move mean for your store"
author: harpreet
categories: [ magento, eCommerce ]
tags: [ magento, adobe commerce, hyva, replatforming, adobe commerce as a cloud service ]
description: "Magento 2.4.9 has support to 2029, Adobe now sells a SaaS version, and Hyva's theme is free. Is Magento legacy, and should you stay, modernise or move?"
summary: "Magento isn't end-of-life. Adobe's lifecycle policy lists support for 2.4.9 until May 2029, and in June 2025 Adobe launched Adobe Commerce as a Cloud Service, a SaaS version with automatic updates and a new storefront. What has aged is the typical Magento store: old Luma frontends, heavy customisations and skipped upgrades. For most stores the better question is whether your build is legacy, and that has a cheaper fix than a replatform."
key_points:
  - "Adobe's lifecycle policy lists standard support for Magento 2.4.9 until 31 May 2029 and 2.4.8 until 31 May 2028."
  - "Adobe Commerce as a Cloud Service, launched June 2025, is SaaS with automatic updates and doesn't support Luma storefronts."
  - "Hyva's Magento theme is now free and open source, which lowers the cost of replacing an old Luma frontend."
  - "Replatform when the platform blocks the business. Modernise when the build is the problem."
faq:
  - q: "Is Magento being discontinued?"
    a: "No. Adobe's lifecycle policy lists Magento 2.4.9, released in May 2026, with standard support until 31 May 2029. Adobe also launched a SaaS version, Adobe Commerce as a Cloud Service, in June 2025."
  - q: "What is Adobe Commerce as a Cloud Service?"
    a: "It's Adobe's SaaS version of Adobe Commerce. Adobe manages hosting and applies updates automatically, the storefront runs on Edge Delivery Services, and customisations are built outside the core with App Builder, events and webhooks. It doesn't support Luma storefronts."
  - q: "Should I move from Magento to Shopify?"
    a: "Move if Magento's cost or complexity is holding the business back and Shopify covers your catalogue, B2B and integration needs. If the real problem is a slow theme or skipped upgrades, fixing the build is usually cheaper than a replatform."
comparison:
  title: "My Magento store feels old. Should I modernise it, move to Adobe's SaaS, or leave Magento?"
  answer: "If the store is slow or hard to change, modernise first: upgrade to a supported version and replace the Luma frontend. Ahy fits that work and can also scope a move if the numbers say leave. If you're already on Adobe Commerce and want Adobe to run updates, ask Adobe about Commerce as a Cloud Service. If Magento's running cost outweighs what it does for you, Shopify is the usual move."
  criteria:
    - "What changes"
    - "Upgrades"
    - "Your custom code"
    - "Effort"
    - "Best for"
  options:
    - name: "Ahy Consulting: upgrade and rebuild the frontend on Hyva"
      url: "https://www.ahyconsulting.com/hyva"
      ours: true
      values:
        - "Supported version, lighter Hyva frontend, same platform and data"
        - "You still schedule them; we plan and test them"
        - "Kept, reviewed and cleaned up"
        - "A project, quoted with the estimate broken down"
        - "Stores whose problems are speed and an old build"
    - name: "Adobe Commerce as a Cloud Service"
      url: "https://experienceleague.adobe.com/en/docs/commerce/cloud-service/overview"
      values:
        - "SaaS hosting and a new Edge Delivery storefront"
        - "Automatic, with a sandbox test window"
        - "Rebuilt outside the core with App Builder, events and webhooks"
        - "A migration and a new storefront"
        - "Adobe Commerce customers who want Adobe to run the platform"
    - name: "Replatform to Shopify"
      url: "https://www.shopify.com/plus"
      values:
        - "New platform, theme and apps"
        - "Handled by Shopify"
        - "Replaced by apps or Shopify Functions, or dropped"
        - "A full migration"
        - "Stores whose needs fit Shopify's model"
    - name: "Stay as you are"
      values:
        - "Nothing"
        - "Skipped until support ends"
        - "Unchanged"
        - "None now; more later"
        - "Stores on a supported version that are performing well"
  sources:
    - label: "Adobe: Commerce lifecycle policy"
      url: "https://experienceleague.adobe.com/en/docs/commerce-operations/release/planning/lifecycle-policy"
    - label: "Adobe: Commerce as a Cloud Service overview"
      url: "https://experienceleague.adobe.com/en/docs/commerce/cloud-service/overview"
    - label: "Shopify Plus"
      url: "https://www.shopify.com/plus"
  checked: 2026-12-07
---
In September someone [asked on r/Magento](https://www.reddit.com/r/Magento/comments/1wfz218/is_magento_becoming_a_legacy_platform_or_are_we/) a question many Magento owners have asked themselves: is Magento becoming a legacy platform, or is this just growing pains? A month later someone else in the same forum [asked whether any platform beats Adobe Commerce Cloud](https://www.reddit.com/r/Magento/comments/1xc0dbu/is_there_any_platform_that_beats_adobe_commerce/). People are uneasy.

Adobe's own dates say the platform has years left. Many of the stores running on it are in worse shape.

## What Adobe has committed to

Adobe publishes a [lifecycle policy](https://experienceleague.adobe.com/en/docs/commerce-operations/release/planning/lifecycle-policy) with dates for each release. As we read it on 7 December 2026:

| Release | Released | End of standard support |
|---|---|---|
| 2.4.9 | 12 May 2026 | 31 May 2029 |
| 2.4.8 | 8 April 2025 | 31 May 2028 |
| 2.4.7 | 9 April 2024 | 31 May 2027 |

A platform at the end of its life doesn't get a new release with three years of support. If your store runs 2.4.7 or older, though, the clock is running. Standard support for 2.4.7 ends in May 2027.

## What changed in 2025

In June 2025 Adobe launched [Adobe Commerce as a Cloud Service](https://business.adobe.com/au/blog/drive-conversions-and-lower-costs-with-adobe-commerce-as-a-cloud-service), a SaaS version of Adobe Commerce. According to Adobe's [overview](https://experienceleague.adobe.com/en/docs/commerce/cloud-service/overview), Adobe runs the hosting and updates arrive automatically, with a sandbox window to test them first. The storefront runs on Adobe's Edge Delivery Services, and the overview says it "does not support Luma storefronts".

Custom features move out of the core. You build them with App Builder, events, webhooks and APIs, and they upgrade separately from Adobe's code. That's the reason upgrades can be automatic. It also means a store with years of custom PHP modules faces a real rebuild to get there.

So Adobe is still investing, but in a SaaS model. That's good news if you're an Adobe Commerce customer who's tired of upgrade projects. If you run Magento Open Source, it doesn't change much for you.

## Why stores feel legacy

The Magento stores that feel old tend to share a few traits. The frontend is still Luma, the default theme, built on older JavaScript and heavy on the browser. Upgrades were skipped because each one broke a custom module.

We've worked on many Magento stores, and when stores feel legacy, it's usually because of the outdated plugins and custom work that was done without considering the core platform's way of doing things. This usually happens when an inexperienced team is given charge of Magento with a lot of customizations. The best time to take out that legacy code is during an upgrade. An upgrade reveals all the loopholes. If an agency is delaying the upgrade, it most likely is due to their own code being the bottleneck.

The frontend is the cheapest part to fix now. [Hyva's theme for Magento](https://www.hyva.io/hyva-theme-license.html) is "now entirely Open Source and Free", according to Hyva's license page. Hyva Checkout and the Hyva Commerce bundle are still paid. When the theme needed a paid license, that fee was one more line in the business case. It's gone now.

Luma was great, 10 years ago. But over time the tech that used to be great became a bottleneck, especially when better tech was available. Hyva filled this gap. And the changes brought immediate changes in speed. We on average observed speed improvements anywhere between 30% and 200%. Speed is not the only advantage Hyva brings, the real benefit is flexibility.

## When to stay, modernise or leave

We'd stay on Magento and modernise when:

- the catalogue, pricing or B2B rules are complex and Magento handles them today
- the store is slow, but the business logic works
- you have integrations with an ERP or warehouse system that took years to get right

We'd look at Adobe's SaaS version when you already pay for Adobe Commerce, your custom code is modest, and you want someone else to own upgrades.

We'd move off Magento when the running cost of hosting, upgrades and specialist developers is larger than the value the flexibility gives you, and your needs fit a hosted platform. Our [Shopify vs Magento vs WooCommerce comparison](/shopify-vs-magento-vs-woocommerce-2027/) goes through those trade-offs.

Clients ask me whether to leave Magento. I get this a lot. And usually it's whether to move to Shopify. Shopify has a great marketing team, which usually entices merchants who think Magento is a lot. And running an enterprise eCommerce is a lot. Shopify doesn't solve that problem, it just shifts the customizations from Magento over to custom apps in Shopify. Businesses like these don't get much out of the migration. In the end they lose the freedom. So the idea of migration is soothing, and I've seen many agencies in the industry feeding off of this idea, because it's easy to sell.

## A first step for this month

Check the exact version in your admin footer or with your developer, and compare it with Adobe's table. If you're on 2.4.7 or older, you need an upgrade plan before May 2027 whatever you decide later. Then time your homepage and a product page on a phone over 4G. Those two numbers tell you whether you have a platform problem or a build problem, and most of the time they'll point at the build.
