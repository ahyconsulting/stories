---
layout: post
title:  "Progressive Web App"
author: Aditya
categories: [ tech, web ]
tags: [ outsource, webdesign ]
image: assets/images/2021/09/1200px-Progressive_Web_Apps_Logo.jpg
featured: false
hidden: false
description: "What a Progressive Web App (PWA) is and its key parts: the app shell, web app manifest, service worker and HTTPS."
summary: "A PWA is a website that behaves like a native app. It uses an app shell for instant loading, a manifest for its name, icon and launch settings, a service worker for caching, offline use and push notifications, and must be served over HTTPS."
key_points:
  - "Service workers enable offline use and push notifications."
  - "The manifest controls the icon, name and splash screen."
  - "PWAs must be served over HTTPS."
faq:
  - q: "What is a Progressive Web App?"
    a: "A website built with standard web technologies that offers app-like features such as installation, offline use and push notifications."
  - q: "Does a PWA need HTTPS?"
    a: "Yes. Service workers only run on secure origins."
  - q: "Is a PWA cheaper than a native app?"
    a: "Usually, because one codebase works across devices and no app store is required."
comparison: build-partner
updated: 2026-12-04
changes:
  - date: 2026-12-04
    note: "Added a summary, frequently asked questions and a comparison."
---

Progressive Web Apps (PWAs) have become an important part of the mobile web, because most people now spend much of their online time on smartphones. Brands such as Pinterest, Twitter and Starbucks have published case studies reporting higher engagement after launching PWAs. Here's what makes a PWA work and why it matters.

As more people use the web on their phones, businesses need to focus on the performance of their sites and make sure visitors get an excellent experience on every device.

A PWA is built with standard web technologies but offers features and a user experience usually associated with native apps.

## Key parts of a PWA

### The app shell

A PWA separates static content from dynamic content. The application shell holds the core interface, such as navigation and layout, and loads almost instantly. Dynamic content then loads into it. This works well for apps with stable navigation and changing content.

### The web app manifest

The manifest is a JSON file that holds information about the PWA: its name, the URL to open when it launches, the home screen icon and so on. It lets developers control how the app appears to users, including the splash screen, much like a native app.

### The service worker

A service worker is JavaScript that runs separately from the page and can respond to network requests from the pages it controls. It can cache the app shell so the app loads instantly on repeat visits, and serve content when the connection is poor or offline. Dynamic content refreshes when the connection returns.

Service workers also support background sync, so actions taken offline can complete once the connection is back, and push notifications, even when the site isn't open.

### HTTPS

Security is essential. PWAs must be served over HTTPS (TLS), which means you need an SSL/TLS certificate. Service workers only run on secure origins. HTTPS encrypts the connection between browser and server and protects the integrity of the data.

### Conclusion

Brands are always looking for better ways to increase conversions. PWAs can be a cheaper and more practical option than building separate native apps, and a fast, well-built PWA supports both user experience and SEO.

Before you start, discuss with an experienced development team which features would benefit your business, how they fit your workflows and what you want the PWA to achieve.

Feel free to reach out to me if you need help with what is right for you, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>

Cheers!
