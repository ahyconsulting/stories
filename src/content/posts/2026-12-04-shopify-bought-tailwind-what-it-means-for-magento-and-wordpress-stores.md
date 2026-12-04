---
title: "Shopify bought Tailwind. What it means if your store runs on Magento or WordPress"
author: harpreet
date: 2026-12-04T11:00:00Z
categories: [ eCommerce, web, css ]
tags: [ tailwind, shopify, magento, wordpress, open source ]
description: "Tailwind Labs joined Shopify in September 2026. What changes for Magento and WordPress stores built with Tailwind CSS, and what to do now."
summary: "On 9 September 2026 Tailwind Labs announced it is joining Shopify. Tailwind CSS stays MIT-licensed and the same team keeps maintaining it, but new sign-ups for paid products like Tailwind Plus are closed. If your Magento or WordPress store uses Tailwind, nothing breaks today. The risk is slower, Shopify-shaped priorities over time, and the MIT licence is your safety net."
key_points:
  - "Tailwind CSS stays MIT-licensed. Tailwind Labs says that won't change."
  - "Tailwind Plus and ui.sh are closed to new customers. Existing customers keep access."
  - "Magento stores on Hyvä and custom WordPress themes built with Tailwind need no action today."
  - "Pin your Tailwind version and keep your own copy of any paid components you rely on."
faq:
  - q: "Did Shopify buy Tailwind CSS?"
    a: "Tailwind Labs, the company behind Tailwind CSS, announced on 9 September 2026 that it is joining Shopify. The announcement doesn't give a price or deal terms."
  - q: "Will Tailwind CSS stop being free or open source?"
    a: "Tailwind Labs says nothing changes with Tailwind CSS or its other open-source projects and that everything will always be MIT-licensed. Even if that changed later, the MIT licence lets anyone keep using and forking the existing code."
  - q: "Does my Magento store on Hyvä need changes because of this?"
    a: "No. Hyvä themes are built on Tailwind CSS, which stays MIT-licensed and maintained. Keep your build pinned to a tested Tailwind version and upgrade on your own schedule."
comparison:
  title: "Your store uses Tailwind CSS. What should you do after the Shopify deal?"
  answer: "Nothing urgent: Tailwind CSS stays MIT-licensed, so your site keeps working. Pin your Tailwind version and list any paid Tailwind Plus components you depend on. Ahy is the right call if you run Magento on Hyva or a custom WordPress theme and want that check done properly; a site with one developer who knows the build can do it in-house."
  criteria:
    - "What you do now"
    - "Effort"
    - "Finds paid Tailwind Plus dependencies"
    - "Covers Magento on Hyva"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/"
      ours: true
      values:
        - "Audit where Tailwind and Tailwind Plus are used across the theme and plugins, pin versions, plan upgrades"
        - "A short review, then normal maintenance"
        - "Yes, listed with what replaces each one if needed"
        - "Yes, we build Magento storefronts on Hyva, which is built on Tailwind"
        - "Magento (Hyva) and WordPress stores with a custom theme"
    - name: "Your own developer"
      values:
        - "Pin Tailwind in package.json and follow the release notes"
        - "An hour or two if one person knows the build"
        - "Only if they know where each component came from"
        - "Yes, if they know Hyva's build setup"
        - "Small sites with one maintainer"
    - name: "Wait and see"
      values:
        - "Nothing; the MIT licence keeps existing code usable"
        - "None"
        - "No"
        - "No"
        - "Sites that don't use Tailwind Plus"
    - name: "Rebuild without Tailwind"
      values:
        - "Rewrite the styles in plain CSS or another framework"
        - "A full frontend rewrite"
        - "Not needed"
        - "Means leaving Hyva's standard stack"
        - "Almost nobody; the licence already protects you"
  sources:
    - label: "Tailwind Labs: Tailwind is joining Shopify"
      url: "https://tailwindcss.com/blog/tailwind-is-joining-shopify"
    - label: "Hyva Themes"
      url: "https://www.hyva.io/"
  checked: 2026-12-04
---
If your Magento store runs on Hyvä, September's news probably raised a question you didn't expect to ask: does my shop now depend on Shopify? Hyvä is built on Tailwind CSS, and the company behind Tailwind had just announced it was joining Shopify.

For this year, the answer is no. Your store keeps working, and nothing in the announcement forces you to change anything. There are a couple of things we'd still do, and they take an afternoon.

## What Tailwind announced

On 9 September 2026, Adam Wathan, who created Tailwind CSS, published [Tailwind Labs is joining Shopify](https://tailwindcss.com/blog/tailwind-is-joining-shopify) on the Tailwind blog. He calls it joining. Most headlines called it an acquisition. The post gives no price or deal terms.

On the open-source framework, the post is direct: "Nothing changes with Tailwind CSS or any of our other open-source projects," and "Everything will always be MIT-licensed." The same team will keep maintaining it "with the support of Shopify."

The paid side does change. Tailwind Labs says it will "no longer be trying to grow the business around Tailwind" and is "closing sign ups for new customers". If you already pay for Tailwind Plus (the component library once called Tailwind UI) or ui.sh, you keep access. Nobody new can buy in.

For a sense of scale, the post says the framework is installed "over 110 million times per week".

## Where Tailwind shows up outside Shopify

Tailwind is a way of writing CSS. Any platform can use it, and many Magento and WordPress sites do.

On Magento, you'll most often meet it through [Hyvä](https://www.hyva.io/), the front-end theme that replaced Magento's default Luma stack with Tailwind CSS and Alpine.js. On WordPress, a lot of custom themes from the last few years use it. If you want the background on how it differs from Bootstrap, we wrote about that in [Is TailwindCSS better than Bootstrap?](/is-tailwindcss-better-than-bootstrap/)

## What might change over time

Tailwind's post doesn't include a roadmap, so this is our reading, based on how open-source projects usually behave once a large company funds them.

Shopify's needs will probably come first. The post says the team wanted Tailwind "developed in service of a real product", and that product is now Shopify. Features that help Shopify themes will likely get attention before anything Magento-specific. Most of that work will help everyone anyway, since a CSS framework doesn't know which platform it's on.

Paid components are the one place where you could get stuck. If your developers built pages from Tailwind Plus components, you can still use them, but you can't add a new account if your agency changes. Make sure that code sits in your own repository.

The licence matters less than people think. MIT lets anyone use, change and fork the code. If a future version ever changed terms, every release made under MIT would stay usable as it is today.

## What we'd do this week

1. Ask your developer whether your theme uses Tailwind. If you're on Hyvä, it does. Otherwise, look for a `tailwind.config` file or `tailwindcss` in the theme's `package.json`.
2. Pin Tailwind to the version your theme was tested with, so an upgrade happens when you decide and not during an unrelated deploy.
3. If your team uses Tailwind Plus, copy the components you rely on into your own codebase.
4. Leave the rest alone. Rewriting a working theme's CSS because of this news would cost thousands to fix a problem you don't have.

## The debate on Hacker News

The announcement drew more than 1,100 points and 440 comments on Hacker News. Most of the argument was about Tailwind's business: whether selling UI components could ever support a large company, and whether AI coding tools, which write Tailwind classes well, made those products harder to sell. Interesting, but none of it changes how your store runs.

So, back to the question. A Hyvä store doesn't depend on Shopify. It depends on an MIT-licensed tool that now has a well-funded owner, and if that owner ever loses interest, the code stays yours to keep.

Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>
