---
title: "How to get your products shown in ChatGPT and Google's AI answers: a product page checklist"
author: harpreet
categories: [ eCommerce, seo, ai ]
tags: [ ai search, aeo, product pages, chatgpt shopping, merchant center, structured data ]
description: "What Google and OpenAI say decides whether your products appear in AI answers, and the product page and feed work that follows from it."
summary: "Google says there is no special markup or file needed to appear in its AI features: a page has to be indexed and eligible for a snippet. OpenAI says sites that block OAI-SearchBot won't appear in ChatGPT search answers, and merchants can apply to share a product feed. So the work is unglamorous: let the right crawlers in, keep a complete product feed, put price, stock and specifics in the page's HTML, and write descriptions that answer the questions shoppers ask."
key_points:
  - "Google: no new files, AI text files or special schema are needed to appear in AI features."
  - "OpenAI: sites that block OAI-SearchBot are not shown in ChatGPT search answers."
  - "Shopify and Etsy catalogues are already connected to ChatGPT shopping; other merchants can apply to share a feed."
  - "Specific product facts on the page beat clever copy. AI answers match questions to facts."
faq:
  - q: "Do I need special schema or an llms.txt file to appear in Google's AI Overviews?"
    a: "No. Google's guidance says you don't need new machine-readable files, AI text files or special schema.org markup. A page has to be indexed and eligible to show with a snippet. Google still recommends structured data as part of normal SEO."
  - q: "How do I get my products into ChatGPT shopping results?"
    a: "Make sure your robots.txt doesn't block OAI-SearchBot. If you sell on Shopify or Etsy, OpenAI says your catalogue is already integrated. Other merchants can apply at chatgpt.com/merchants to share a product feed."
  - q: "Does blocking GPTBot remove my store from ChatGPT?"
    a: "No. OpenAI says GPTBot is for model training and OAI-SearchBot is for search, and a site can allow one while blocking the other. Blocking OAI-SearchBot is what removes you from ChatGPT search answers."
comparison:
  title: "Who should get my product pages ready for AI search?"
  answer: "Start with the free checks yourself: robots.txt, Merchant Center errors and one product page read as a shopper would. Ahy fits when the fixes are in the store itself, such as product data, templates, structured data and speed, on Magento, Shopify or WooCommerce. An SEO specialist fits when you need content and tracking across hundreds of keywords."
  criteria:
    - "Crawler access and feeds"
    - "Product page content"
    - "Template and data changes"
    - "Ongoing tracking"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/commerce-ai"
      ours: true
      values:
        - "Checked and fixed at the source, in the store"
        - "Structure and attributes; your team or writer supplies the words"
        - "Yes, on Magento, Shopify and WooCommerce"
        - "Not a reporting service"
        - "Stores whose data or templates hold them back"
    - name: "An SEO or AEO specialist"
      values:
        - "Audited, then passed to your developer"
        - "Yes, usually their core service"
        - "Recommendations"
        - "Yes"
        - "Content-heavy stores with budget for ongoing work"
    - name: "Do it yourself with Google and OpenAI's tools"
      url: "https://developers.google.com/search/docs/appearance/ai-features"
      values:
        - "robots.txt, Merchant Center and the ChatGPT merchant form"
        - "You write it"
        - "Limited to what your theme allows"
        - "Search Console's generative AI report"
        - "Small catalogues and owners with time"
    - name: "Rely on your platform's built-in feed"
      url: "https://chatgpt.com/merchants"
      values:
        - "Shopify and Etsy catalogues already connect to ChatGPT"
        - "Whatever your product pages already say"
        - "None"
        - "Platform analytics"
        - "Shopify stores with complete product data"
  sources:
    - label: "Google Search Central: AI features and your website"
      url: "https://developers.google.com/search/docs/appearance/ai-features"
    - label: "OpenAI: overview of OpenAI crawlers"
      url: "https://developers.openai.com/api/docs/bots"
    - label: "OpenAI: ChatGPT merchants"
      url: "https://chatgpt.com/merchants"
  checked: 2026-12-07
---
A shopper types into ChatGPT: "quiet blender for a flat with a sleeping baby, under $150." Three products come back. Yours isn't one of them, even though your blender is quieter than all three.

That question, how ecommerce brands stay visible as AI search grows, was one of the most discussed threads in our research this week, on [Reddit](https://www.reddit.com/r/AISearchOptimizers/comments/1x84pyz/how_can_ecommerce_brands_stay_visible_as_ai/) and in a [LinkedIn post on AEO for ecommerce](https://www.linkedin.com/posts/garbacciojp_doing-aeo-for-e-commerce-is-an-art-youre-activity-7526947044234637312-E64W) that drew 26 comments. A lot of the advice going around is guesswork. So start with what Google and OpenAI themselves say.

## What Google says

Google's page on [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) is blunt. "You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search." Structured data "isn't required for generative AI search, and there's no special schema.org markup you need to add", though Google says to keep using it for SEO in general.

The requirement is ordinary: "a page must be indexed and eligible to be shown in Google Search with a snippet."

For products, Google's [product structured data guide](https://developers.google.com/search/docs/appearance/structured-data/product) adds one useful line: "Providing both structured data on web pages and a Merchant Center feed maximizes your eligibility to experiences." Since October, the same Merchant Center feed also drives [ads in AI Mode](/google-ads-in-ai-mode-what-it-means-for-your-store/).

## What OpenAI says

OpenAI's [crawler documentation](https://developers.openai.com/api/docs/bots) separates its bots. OAI-SearchBot finds pages for ChatGPT search. GPTBot collects training data. The page says "Sites that are opted out of OAI-SearchBot will not be shown in ChatGPT search answers", and that you can allow OAI-SearchBot while blocking GPTBot.

On the [ChatGPT merchants page](https://chatgpt.com/merchants), OpenAI says Shopify and Etsy catalogues are already integrated. Other merchants can apply to share a product feed. Asked whether a feed is needed when ChatGPT already crawls your site, the page answers: "No, but feeds give you greater control over how your products appear." OpenAI says shopping is live for ChatGPT users in the US.

## The checklist

1. Open your robots.txt. Make sure it doesn't block OAI-SearchBot or Googlebot. Security plugins and CDN bot settings sometimes block them without anyone deciding to.
2. Fix every error and warning in Google Merchant Center. Titles, GTINs, price, stock, shipping and returns all need to be filled in and accurate.
3. If you're not on Shopify or Etsy and you sell to US shoppers, apply to share a feed with OpenAI.
4. Put price, stock status and the key specifications in the page's HTML. If they only appear after JavaScript runs, check with your developer that a crawler can see them.
5. Write the facts a shopper would ask about. "Quiet" means nothing to a machine. A line like "measured at 62 dB on the highest setting" (an illustration, use your own tested figure) can be matched to the question. So can dimensions, materials, what's in the box and who it's for.
6. Answer the real questions on the page: delivery time, returns, compatibility, sizing. An honest FAQ on a product page is content AI answers can quote.
7. Keep product structured data in place and matching the visible page. A schema price that disagrees with the page price is worse than none.

None of this is new. It's what good product pages needed for Google Shopping five years ago. The difference is that AI answers punish thin pages harder, because they only show three products where a results page showed forty. Our older guide on [ecommerce SEO](/how-to-improve-seo-for-ecommerce-website/) covers the foundations underneath.

## How to tell if it's working

Since [1 December 2026](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights), Google Search Console's generative AI performance report shows impressions, clicks and click-through rate from AI Overviews and AI Mode, by page. Pick ten product pages, fix them using the checklist, and compare those pages in the report against ten you left alone after six to eight weeks.

Then go back to the blender. Your product page should state the decibel level, the price and that it fits a small kitchen in words a machine can match to the question.

Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>
