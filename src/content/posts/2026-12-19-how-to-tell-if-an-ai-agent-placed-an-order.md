---
title: "How to tell if an AI agent placed an order on your store, and whether you should care"
author: harpreet
categories: [ eCommerce, ai ]
tags: [ agentic commerce, woocommerce, shopify, chatgpt, web bot auth, order attribution ]
description: "AI agents can now buy through protocols or by using your own checkout. How each kind shows up in your orders, and what to set up on WooCommerce and Shopify."
summary: "AI agents reach your store in two ways. Some buy through a protocol or channel, such as Google's Universal Commerce Protocol or Shopify's Agentic Storefronts, and those orders can carry the channel's name. Others use a cloud browser on your normal checkout, and those look like any other order in WooCommerce's attribution. ChatGPT's browser can sign its requests with Web Bot Auth, so your CDN can recognise it. The first job is making sure your firewall doesn't block these visits."
key_points:
  - "Agent orders arrive through a protocol or channel, or through a browser using your normal checkout."
  - "WooCommerce order attribution records origin, source type, UTM, device and page views. It has no AI agent field."
  - "ChatGPT's cloud browser can sign requests with Web Bot Auth, and Cloudflare, Akamai, HUMAN and Vercel can verify them."
  - "OpenAI says ChatGPT requires human review before any consequential action, such as a purchase."
faq:
  - q: "Can I see in WooCommerce if ChatGPT placed an order?"
    a: "Not directly. WooCommerce's order attribution shows origin, source type, UTM parameters, device type and session page views, and an order with no referrer shows as Direct. You can tag links you control with UTM parameters, and your CDN may label verified agent traffic."
  - q: "Should I block AI agents from my checkout?"
    a: "For most stores, no. OpenAI says ChatGPT requires a human to review consequential actions such as a purchase, so an agent order usually has a real customer behind it. Allow verified agents in your firewall and keep your normal fraud checks."
  - q: "What is the Universal Commerce Protocol?"
    a: "UCP is an open standard co-developed by Google, Shopify, Walmart and others. Google's merchant documentation says adopting it enables agentic actions in AI Mode and Gemini, starting with direct buying, and the merchant stays the merchant of record."
comparison:
  title: "Should I set up my store for orders placed by AI agents now?"
  answer: "Do the free part now: check that your firewall isn't blocking verified agents. On Shopify, the Agentic Storefronts channel is the simplest route. Ahy fits Magento and WooCommerce stores, or Shopify stores with custom checkouts, that need feeds, protocol work or bot rules set up properly. If you don't sell to the US yet, where most of this is live, waiting a few months is reasonable."
  criteria:
    - "How agents reach you"
    - "Seeing agent orders"
    - "Platforms"
    - "Effort"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/commerce-ai"
      ours: true
      values:
        - "Feeds, protocol integration and bot rules, set up in your store"
        - "Tagging and reporting built around your analytics"
        - "Magento, Shopify, WooCommerce"
        - "A scoped project"
        - "Stores with custom checkouts or no built-in channel"
    - name: "Shopify Agentic Storefronts"
      url: "https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/agentic-plan-setup"
      values:
        - "A sales channel connecting products to AI platforms"
        - "Orders carry channel information where available"
        - "Shopify"
        - "Settings in the admin"
        - "Shopify stores selling to US buyers"
    - name: "Allow verified agents in your CDN yourself"
      url: "https://developers.openai.com/commerce/agent-access"
      values:
        - "Your normal checkout, through a signed cloud browser"
        - "In CDN or bot logs, not in your orders"
        - "Any, behind Cloudflare, Akamai, HUMAN or Vercel"
        - "An hour with your CDN settings"
        - "Every store, as the first step"
    - name: "Do nothing yet"
      values:
        - "Only if your firewall lets them in"
        - "No"
        - "Any"
        - "None"
        - "Stores not selling to the US"
  sources:
    - label: "OpenAI: help ensure cloud browser access"
      url: "https://developers.openai.com/commerce/agent-access"
    - label: "Google Merchant: Universal Commerce Protocol"
      url: "https://developers.google.com/merchant/ucp/"
    - label: "WooCommerce: order attribution tracking"
      url: "https://woocommerce.com/document/order-attribution-tracking/"
    - label: "Shopify Help Center: Agentic Storefronts"
      url: "https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/agentic-plan-setup"
  checked: 2026-12-07
---
Someone on r/woocommerce asked a question in September that most store owners haven't thought to ask yet: ["How do you tell if an AI shopping agent placed an order on your store? (and do you care?)"](https://www.reddit.com/r/woocommerce/comments/1wh8y56/how_do_you_tell_if_an_ai_shopping_agent_placed_an/)

For a WooCommerce store, the short answer today is that you mostly can't, from the order alone. Whether that matters depends on how the agent got there.

## Two ways an agent buys from you

The first is through a protocol or a channel. OpenAI launched [Instant Checkout and the Agentic Commerce Protocol](https://openai.com/index/buy-it-in-chatgpt/) in September 2025, built with Stripe, and said "orders, payments, and fulfillment are handled by the merchant using their existing systems." Google's [Universal Commerce Protocol](https://developers.google.com/merchant/ucp/) does the same job for AI Mode and Gemini. Google's documentation says adopting it enables "agentic actions on AI Mode in Google Search and Gemini, starting with direct buying", and that "You remain the Merchant of Record." Shopify, Walmart, Etsy and Target are among UCP's co-developers listed on [ucp.dev](https://ucp.dev).

Orders that come this way pass through a named channel, so they can be labelled. Shopify's [Agentic Storefronts](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/agentic-plan-setup) is a sales channel in the admin, and its help pages describe orders carrying channel information where it's available.

The second way is an agent using a browser on your normal site. ChatGPT's cloud browser can go to your product page, add to cart and work through your checkout with the customer confirming. OpenAI's [agent access guide](https://developers.openai.com/commerce/agent-access) says "across all our users, we require human review before any consequential action." These orders go through your usual checkout, so they look like any other order.

## What WooCommerce records

WooCommerce's [order attribution](https://woocommerce.com/document/order-attribution-tracking/) shows the origin, source type, UTM campaign and medium, device type and session page views. It uses the last click, stored in a cookie, and an order with no referrer shows as "Direct". The documentation doesn't mention AI agents.

So a browser-agent order will usually show up as Direct, or with whatever referrer the agent's browser passed. You can't separate it from a customer who typed your address.

## Where you can see agents

The clearer signal is at your CDN or firewall, before the order. OpenAI says ChatGPT's cloud browser can sign its requests with Web Bot Auth, which uses the HTTP Message Signatures standard (RFC 9421). A signed request carries a `Signature-Agent` header of `"https://chatgpt.com"`, and the public keys are published so your CDN can verify it.

According to OpenAI's guide, Cloudflare shows verified ChatGPT browser traffic under Personal Agents, Akamai and HUMAN list it as "ChatGPT Agent", and Vercel verifies the signatures automatically. [Cloudflare's own documentation](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/) describes Web Bot Auth as a way "to verify that a request comes from an automated bot."

## What we'd do this month

1. Check your bot and firewall settings. OpenAI wrote its guide because firewalls block or interrupt these visits. If your security plugin or CDN challenges every automated browser, agent shoppers fail at your checkout and you never see it. Allow verified agents. Keep blocking unverified ones.
2. On Shopify, look at the Agentic channel in your admin and decide which AI platforms to turn on.
3. On WooCommerce or Magento, start with your product feed. Agents choose products from feeds and pages before they ever reach checkout. Our [product page checklist for AI search](/how-to-optimise-a-product-page-for-ai-search/) covers that.
4. Keep your fraud rules as they are. An agent order still has a person and a payment method behind it.

Do you care? The Reddit poster asked a fair question. We haven't found reliable public figures on how many orders agents place, and Walmart found in-chat buying [converted worse than its own site](/walmart-chatgpt-checkout-converted-3x-worse-why-your-checkout-matters/). What we'd care about now is the order you lose because your firewall turned the agent away, since you'll never see it in any report.

Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>
