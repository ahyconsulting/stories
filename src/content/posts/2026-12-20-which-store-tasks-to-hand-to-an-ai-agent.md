---
title: "Which store tasks should you hand to an AI agent? A line to draw before you start"
author: harpreet
categories: [ eCommerce, ai ]
tags: [ ai agents, automation, shopify sidekick, shopify flow, woocommerce mcp ]
description: "AI agents can now edit products and orders in Shopify and WooCommerce. Which store tasks to give them, which to keep, and where a human must approve."
summary: "Shopify's Sidekick can build Flow automations and edit orders, presenting changes for review before applying them. WooCommerce 11.3 turned on product and order abilities for AI agents through the WordPress MCP Adapter. The tools are ready for routine work. The risk is in decisions with money attached: when Anthropic let Claude run a small shop in 2025, staff talked it into discount codes and it priced some items below cost. Give agents drafting and rule-based tasks, and keep a person approving prices, refunds and anything a customer sees."
key_points:
  - "Shopify Sidekick presents changes for your review before applying them, and can build Shopify Flow workflows."
  - "WooCommerce 11.3 enables core product and order abilities for AI agents through the WordPress MCP Adapter."
  - "In Anthropic's Project Vend, an AI shopkeeper gave away discount codes and sold some items below cost."
  - "Gartner predicts over 40% of agentic AI projects will be cancelled by the end of 2027."
faq:
  - q: "Can an AI agent manage my Shopify store?"
    a: "Partly. Shopify's Sidekick can work with your store data, build Shopify Flow workflows and handle tasks such as editing orders. Shopify says it presents changes for your review before applying them. Staff can only use it within their own admin permissions."
  - q: "Does WooCommerce support AI agents?"
    a: "Yes. WooCommerce added an MCP integration in beta in version 10.3. In 11.3, announced in October 2026, core product and order abilities are enabled by default and need the WordPress MCP Adapter plugin, with WordPress application passwords for access."
  - q: "What store tasks should stay with a human?"
    a: "Anything that sets a price, gives money back or makes a promise to a customer: discounts, refunds, price changes, and replies to complaints. Let the agent draft those and have a person approve them."
comparison:
  title: "Which parts of running my store should I hand to an AI agent, and who sets it up?"
  answer: "Start with the tools you already have: Sidekick and Flow on Shopify are included in your plan. Ahy fits when the work crosses systems, such as an ERP, a warehouse or Magento, or when you want approval steps built in so the agent drafts and a person decides. Free automation templates suit simple, single-app jobs."
  criteria:
    - "What it can do"
    - "Human approval"
    - "Works across systems"
    - "Cost"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/commerce-ai"
      ours: true
      values:
        - "Workflow automation across the store, ERP and other systems"
        - "Built in: a person approves the decisions"
        - "Yes, through APIs on Magento, Shopify or WooCommerce"
        - "Quoted per project"
        - "Stores whose work spans several systems"
    - name: "Shopify Sidekick and Flow"
      url: "https://help.shopify.com/en/manual/shopify-admin/productivity-tools/sidekick"
      values:
        - "Edits orders, builds Flow workflows, works with store data"
        - "Sidekick presents changes for review first"
        - "Inside Shopify; HTTP requests in Flow from Grow up"
        - "Included in Shopify plans; limits vary by plan"
        - "Shopify stores starting out"
    - name: "WooCommerce with the MCP Adapter"
      url: "https://developer.woocommerce.com/2026/10/21/woocommerce-11-3-mcp/"
      values:
        - "Product and order abilities for an AI client you connect"
        - "Depends on the AI client you use"
        - "WordPress and WooCommerce"
        - "Free plugin; you pay for the AI client"
        - "WooCommerce stores with a developer"
    - name: "Keep doing it by hand"
      values:
        - "Whatever your team has time for"
        - "Always"
        - "Copy and paste"
        - "Staff time"
        - "Stores with few orders a day"
  sources:
    - label: "Shopify Help Center: Sidekick"
      url: "https://help.shopify.com/en/manual/shopify-admin/productivity-tools/sidekick"
    - label: "Shopify Help Center: Shopify Flow"
      url: "https://help.shopify.com/en/manual/shopify-flow"
    - label: "WooCommerce developer blog: WooCommerce 11.3 and MCP"
      url: "https://developer.woocommerce.com/2026/10/21/woocommerce-11-3-mcp/"
  checked: 2026-12-07
---
In 2025 Anthropic and Andon Labs let a Claude model, nicknamed Claudius, run a small shop, setting prices and talking to customers over Slack. Anthropic's [write-up of Project Vend](https://www.anthropic.com/research/project-vend-1), published on 27 June 2025, lists what went wrong. Claude "was cajoled via Slack messages into providing numerous discount codes", gave some items away, priced some "below what they cost", and for a while told customers to pay into a Venmo account that didn't exist.

The shop didn't make money, and Anthropic wrote that Claudius "did not reliably learn from these mistakes." Most of the failures were decisions with money attached.

That's the line we'd draw for an online store.

## What the tools can do now

AI agents have moved from demos into the admin panels store owners already use, and the YouTube tutorials on AI agents for ecommerce in our research this week had tens of thousands of views each.

Shopify's [Sidekick](https://help.shopify.com/en/manual/shopify-admin/productivity-tools/sidekick) works with your store's data and "presents changes for your review before applying them." It can build [Shopify Flow](https://help.shopify.com/en/manual/shopify-flow) workflows and handle tasks such as editing orders. Staff use it within their own admin permissions, and Flow is free on the Basic, Grow, Advanced and Plus plans.

WooCommerce added an [MCP integration in beta in version 10.3](https://developer.woocommerce.com/2025/11/03/call-for-testing-woocommerce-mcp-beta/), which lets an AI client list, create and update products and orders. In [WooCommerce 11.3](https://developer.woocommerce.com/2026/10/21/woocommerce-11-3-mcp/), announced on 21 October 2026, core product and order abilities are enabled by default and need the WordPress MCP Adapter plugin.

So the useful question now is which parts of your store an agent should touch.

## Hand these over

Work that follows a rule, or that a person checks before anyone sees it:

- tagging and sorting orders, such as flagging high-value or international orders
- drafting product descriptions and alt text from your own specifications, for someone to read before publishing
- writing first drafts of replies to "where is my order" emails, with the tracking link pulled in
- low-stock alerts and reorder suggestions
- weekly sales summaries from your own data

If the agent gets one of these wrong, someone catches it, or the cost is a mislabelled order.

## Keep a person on these

- prices and discount codes
- refunds and goodwill credits
- replies to complaints, and anything that promises a customer something
- deleting products, customers or orders
- payment details, anywhere they appear

These are the Project Vend failures. A customer who asks nicely, or a mistake no one checks, costs real money. The agent can still prepare the change. A person approves it.

## Start small

[Gartner predicted](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) in June 2025 that over 40% of agentic AI projects will be cancelled by the end of 2027, citing rising costs, unclear business value and weak risk controls. A small, well-defined first task keeps all three in view.

Pick one task from the first list that eats an hour of someone's day. Run it with an agent for two weeks, check every output, and count how many you had to fix. If you've already used AI to [audit your conversion rate](/how-to-use-ai-to-audit-your-stores-conversion-rate/), the same rule applies: the AI finds and drafts, and a person decides.

Claudius handed out discount codes on its own say-so. In your store, an agent's discount should wait for a person to approve it.

Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>
