---
layout: post
title:  "How we increased the conversion rate of a UK IT retailer by over 35 percent"
author: harpreet
categories: [ business, eCommerce ]
tags: [ growth, business, ecommerce, ROI ]
image: assets/images/2022/05/how-did-we-increase-conversions.png
featured: false
hidden: false
description: "Case study: how Ahy Consulting improved a UK IT retailer's ecommerce site stability and performance, with a reported 35% increase in conversion rate."
summary: "For a UK IT retailer (Technoworld), the team documented the platform, separated development, staging and production, fixed bugs that broke caching, improved search and filters with a separate Sphinx node, upgraded the core and redesigned the product page for mobile. Conversion rate rose by a reported 35%."
key_points:
  - "Separate development, staging and production environments."
  - "Fix stability and caching before cosmetic changes."
  - "Prioritize work by business impact, not complexity."
faq:
  - q: "What improved the retailer's conversion rate?"
    a: "Fixing stability and caching, faster search and filters, a core upgrade and a mobile-friendly product page redesign."
  - q: "Why separate staging from production?"
    a: "Shared environments mean restarting services for testing also affects the live store. Separate environments make changes safer."
comparison: magento-partner
updated: 2026-12-04
changes:
  - date: 2026-12-04
    note: "Added a summary, frequently asked questions and a comparison. Corrected typos and formatting."
---
We initiated conversations with this UK-based business in Jan 2021, where they shared their pain-points and issues with the eCommerce website. Although they were doing immensely well offline, they were continuously struggling with performance and basic stability of their website.

Our goal was to carefully understand these bottlenecks and its impact on the business. Accordingly we prioritised the tasks based on its impact on online business and not based on the complexity.

We started working on the website and here's how we planned our activities.


#### 1\. Onboarding

Understanding the project infrastructure, components, active modules, unused modules, dependencies and 3rd party integrations were very important before we did any major modifications. We also carefully understood all the admin based operations which were most often used. This helped us understand the business better, hence enabling us to take better decisions. Our teams spent good amount of time understanding this undocumented project and creating a baseline documentation for our reference.

#### 2\. Streamlining Dev-Deployment Cycle

There was no development instance, staging was on the same environment as production and was actively and regularly been modified by the their team members. So when web service or http accelerator (Varnish) had to be reloaded/restarted on staging, it would also do it for production since both the instances were sharing the services.

We separated instances based on its role. Development server only for development, staging (no code instance) for deployment testing, review and approvals and production of course for the customers. We also introduced Git and Gitflow to manage, track and document our work.

#### 3\. Fixing Bugs affecting the Cache

We realised the website was not efficiently using the caching layers because there were several compilation errors and the website was not functioning with effective use of resources that were made available. We fixed these underlying issues that helped us to improve the caching mechanism, resolve module dependencies conflicts and immediately the caching layers were working properly and site performance improved.

#### 4\. Improving Search and Product Filters

The product details were being fetched from the ERP and the attribution of the products were not aligning with site search and filter functionality. We worked with the client's team to improve product attributes and made several modifications in the database as well as application layer to control attribute based search and filters.

In the process of doing so, we also made sure the filters and search pulls data from a separate Sphinx node ensuring the response time is optimal.


#### 5\. Important Core Upgrade

We identified all the stale modules and services that on upgrade would render better results. We upgraded the entire application and introduced additional security layers for overall stability.

#### 6\. Redesigning Product Page

Only after fixing core website issues, speed, security and performance we started to look at cosmetic changes on the website. We started with product page optimisation and responsiveness. With our UX team working closely with our development team members, we made sure the customer journey on the product page should be hassle-free and easy.

We also optimised the website design for mobile, identifying & fixing abrupt layout shifts during load and separation of blocks from clickable / touch areas from otherwise.   

#### 7\. Results

The results were already started to be visible from our initial set of fixes and kept on making progress. We made sure our work is being accounted for the improvements and results it is bringing along. The customer complains dropped significantly, the orders kept growing and operations team were more relaxed in their daily operations. We saw the the **conversion rate jump by 35%**.

Website: Technoworld.com (a UK-based IT retailer)

At the time of writing (May 2022), our team was still working on further improvements.

Conclusion:
-----------

The site stability, UX and Customer Journey is way more important than we think. Often always site improvement is not about introduction of new and advanced features, it's about removing the features which are hindering and not adding any significant value.


Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>

Cheers!
