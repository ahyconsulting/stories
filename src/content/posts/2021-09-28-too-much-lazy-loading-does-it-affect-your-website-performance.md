---
layout: post
title:  "Too much Lazy-loading: Does it affect your website performance?"
author: Aditya
categories: [ tech, web ]
tags: [ outsource, webdesign ]
image: assets/images/2021/09/illustration-computer-icon_53876-5559.jpg
featured: false
hidden: false
description: "How lazy-loading images above the fold can slow Largest Contentful Paint, a summary of Chrome team research and the WordPress fix."
summary: "Native image lazy-loading saves bytes, but lazy-loading images in the initial viewport can slow LCP. Chrome team research led WordPress 5.9 to stop lazy-loading the first content image. Load above-the-fold images eagerly and lazy-load the rest."
key_points:
  - "Don't lazy-load your LCP image."
  - "WordPress 5.9 stopped lazy-loading the first content image."
  - "Lighthouse flags a lazy-loaded LCP image."
faq:
  - q: "Can lazy-loading hurt performance?"
    a: "Yes. Lazy-loading images visible on first load can delay Largest Contentful Paint."
  - q: "Which images should I lazy-load?"
    a: "Images below the fold. Load images in the initial viewport, especially the main one, normally."
  - q: "Does WordPress lazy-load images by default?"
    a: "Yes, since version 5.5. Since 5.9 it skips the first content image to protect LCP."
comparison: build-partner
updated: 2026-12-04
changes:
  - date: 2026-12-04
    note: "Added a summary, frequently asked questions and a comparison."
---

Lazy-loading means deferring the download of a resource until it's needed. It saves data and reduces network contention for important assets. Native lazy-loading for images, using `loading="lazy"`, became a web standard in 2019 and is supported by all major browsers. But can you have too much lazy-loading?

In 2021 the Chrome team published research on this question on web.dev: [The performance effects of too much lazy-loading](https://web.dev/articles/lcp-lazy-loading) by Rick Viscomi and Felix Arntz. This post summarizes what they found and what it means for your site.

### The finding in short

Lazy-loading is very effective at cutting unnecessary image downloads. But lazy-loading images that are visible when the page first loads (above the fold) can slow down Largest Contentful Paint (LCP), one of Google's Core Web Vitals. The best results come from loading images in the initial viewport eagerly and lazy-loading the rest.

### Adoption

According to HTTP Archive data at the time, about 17% of websites used native image lazy-loading, and adoption was growing fast. About 84% of those sites ran WordPress, which added lazy-loading by default in version 5.5 (August 2020).

### The problem

WordPress originally lazy-loaded every image, including those above the fold. Testing showed that pages where the LCP image was lazy-loaded tended to have slower LCP.

### The fix

The fix tested in WordPress skipped lazy-loading for the first content image, which is likely to be above the fold, and lazy-loaded the rest. In tests, this improved LCP compared with lazy-loading everything, without increasing the bytes downloaded.

There are caveats. WordPress decides which images to lazy-load on the server, so it doesn't know the visitor's screen size. It has to guess which images will be visible based on their position in the page. Long headings, introductory text or anchor links that change the scroll position can make that guess wrong.

### What happened next

WordPress 5.9 (January 2022) shipped the change: it no longer lazy-loads the first content image. Lighthouse also added an audit that flags when the LCP image is lazy-loaded.

### What to do

* If your site uses native image lazy-loading, check how it's implemented.
* Don't lazy-load images that appear in the initial viewport, especially your LCP image.
* Lazy-load images further down the page.
* Measure the effect with real-user data or A/B tests.

New web platform features bring both risks and rewards. Used carefully, lazy-loading is a simple way to make pages faster.

[B2B Website Design Companies](https://www.designrush.com/agency/website-design-development/b2b)

Feel free to reach out to me if you need help with what is right for you, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>

Cheers!
