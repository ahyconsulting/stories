---
title: "Is Cloudflare's EmDash the end of WordPress? An honest take for business owners"
author: harpreet
categories: [ wordpress, web ]
tags: [ wordpress, emdash, cloudflare, cms, astro ]
description: "Cloudflare's EmDash promises WordPress without the plugin security problem. What it is, what it isn't yet, and whether your business should switch."
summary: "In April 2026 Cloudflare released EmDash, an open-source CMS written in TypeScript on Astro, with each plugin running in its own sandbox and limited to the permissions it declares. It can import WordPress content. It is a v0.1.0 preview with almost no plugins, so for a business site it's something to watch, not something to move to. WordPress's strength is its plugins and the people who know it, and EmDash doesn't have those yet."
key_points:
  - "EmDash is a TypeScript CMS built on Astro, MIT-licensed, released as a v0.1.0 preview in April 2026."
  - "Each plugin runs in its own sandbox and can only do what its manifest declares."
  - "It imports WordPress content through a WXR export or an exporter plugin."
  - "For most business sites, stay on a well-maintained WordPress and revisit EmDash in a year."
faq:
  - q: "What is Cloudflare EmDash?"
    a: "EmDash is an open-source, MIT-licensed content management system from Cloudflare, written in TypeScript and built on Astro. Cloudflare describes it as a spiritual successor to WordPress. It runs on Cloudflare Workers or any Node.js server."
  - q: "Can I move my WordPress site to EmDash?"
    a: "EmDash can import posts, pages, media and custom post types from a WordPress export file or through its exporter plugin. Your WordPress plugins and theme won't come across, so any feature that depends on them has to be rebuilt."
  - q: "Is EmDash ready for a business website?"
    a: "Cloudflare launched it as a v0.1.0 preview and early developer beta. It's worth testing on a side project, but we wouldn't move a revenue-earning site to it yet."
comparison:
  title: "Should you move your business site from WordPress to EmDash?"
  answer: "Not yet. EmDash is a v0.1.0 preview with almost no plugins, so a business site should stay on WordPress and make it safer now. Ahy fits if you want the WordPress hardening done and someone who works in Astro, the framework EmDash is built on, to tell you when a move makes sense. Developers with a side project can try EmDash today."
  criteria:
    - "Plugin security"
    - "Plugins you can use today"
    - "Your content"
    - "Who can maintain it"
    - "Best for"
  options:
    - name: "Ahy Consulting: harden WordPress now, plan the move later"
      url: "https://www.ahyconsulting.com/"
      ours: true
      values:
        - "Plugin audit, ownership checks and tested updates on WordPress"
        - "Everything you use now"
        - "Stays put; EmDash can import WordPress content when you are ready"
        - "We work in WordPress and Astro (this blog runs on Astro)"
        - "Businesses that want WordPress safer today and a plan for later"
    - name: "Move to EmDash now"
      url: "https://github.com/emdash-cms/emdash"
      values:
        - "Each plugin runs in its own sandbox with the permissions it declares"
        - "Almost none; it is a v0.1.0 preview"
        - "Imports WordPress content"
        - "TypeScript and Astro developers; a small community so far"
        - "Developers and side projects"
    - name: "Stay on WordPress as it is"
      url: "https://wordpress.org/"
      values:
        - "Plugins run with full access to the site"
        - "The full WordPress plugin directory"
        - "Nothing to move"
        - "Most web developers"
        - "Sites with a short, well-kept plugin list"
  sources:
    - label: "Cloudflare: introducing EmDash"
      url: "https://blog.cloudflare.com/emdash-wordpress/"
    - label: "EmDash on GitHub"
      url: "https://github.com/emdash-cms/emdash"
  checked: 2026-12-04
---
WordPress has run a large share of the web for twenty years, and the most common way a WordPress site gets hacked is through a plugin. Cloudflare says it has fixed that, and it put "spiritual successor to WordPress" in the announcement's title.

If you own a business website, you want to know one thing. Should you be planning a move?

## What Cloudflare released

Cloudflare announced [EmDash](https://blog.cloudflare.com/emdash-wordpress/) on 1 April 2026. The date invites suspicion, but the code is real and [on GitHub](https://github.com/emdash-cms/emdash).

From Cloudflare's post:

- EmDash is "a full-stack serverless JavaScript CMS built on Astro 6.0", and "it's written entirely in TypeScript."
- It's "fully open source, MIT licensed", and Cloudflare says it contains no WordPress code.
- It runs on Cloudflare Workers, or "on any Node.js server".
- It launched as "v0.1.0 preview", described as an early developer beta.

The security idea is the interesting part. Each plugin runs in its own isolated sandbox and has to declare what it needs in a manifest, for example permission to read content and send email. The post says "an EmDash plugin can only perform the actions explicitly declared in its manifest." A WordPress plugin, by contrast, can do anything WordPress itself can do, including touch the database and every file.

Cloudflare cites a Patchstack figure that "96% of security issues for WordPress sites originate in plugins." Two stories this year made the point again. We covered them in [our WordPress security checklist](/wordpress-plugin-backdoor-and-ai-exploit-security-checklist/).

EmDash also imports from WordPress, either from the standard WXR export file or through an exporter plugin that brings across media and maps custom post types.

## Why we're not moving clients yet

People don't choose WordPress for its code. They choose it because a plugin exists for almost anything, because thousands of developers and agencies know it, and because the editor in their marketing team already knows how to use it. Many of the 504 comments on the Hacker News thread made the same point.

EmDash has none of that yet. A preview release with a handful of plugins can't replace a site that depends on WooCommerce, a booking system, a membership plugin and a form builder. Every one of those would need rebuilding.

There's also a hosting question. The sandboxing depends on Cloudflare's runtime. The runtime is open source, and EmDash runs on plain Node.js, but commenters asked how much of the security model survives outside Cloudflare, and the post doesn't fully answer that.

## Who should look at it now

A developer-run blog or a small brochure site with no special plugins could try EmDash today and learn a lot. So could a team already building on Astro.

We have some skin in this. This site moved from Jekyll to Astro in December 2026, and we like Astro for content sites. That's also why we'd keep EmDash on a test project for now. A preview release can change its data model, its plugin API or its hosting needs between versions, and a business site shouldn't be the place you find out.

## What to do instead

If plugin security is the worry that brought you here, you can fix most of it on WordPress today. Cut your plugin list to what you use, keep core updated automatically, watch for plugins that change owners, and keep backups you've tested. That gets you most of what EmDash promises, without a migration.

So, is it the end of WordPress? Not this year. EmDash is the first serious attempt to fix WordPress's biggest weakness, and it's worth checking again around its 1.0 release. Until then, put the time into the WordPress site you already have.

Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>
