---
title: "Shoppers reach checkout but don't buy. What to check first"
author: harpreet
categories: [ eCommerce, conversion ]
tags: [ checkout, cart abandonment, conversion rate, baymard ]
description: "Baymard puts average cart abandonment at 70.22%, and extra costs are the top reason. A step-by-step check for when visitors reach checkout and leave."
summary: "Baymard Institute's average cart abandonment rate is 70.22%, across 50 studies. Among US shoppers who left for a reason other than browsing, 40% said extra costs were too high, 19% didn't trust the site with their card, 18% didn't want to create an account and 17% hit errors. When people reach checkout and buy nothing, test the checkout yourself first: total cost, payment, errors and trust, in that order. Recovery emails come after the checkout works."
key_points:
  - "Average cart abandonment is 70.22%, Baymard's unweighted mean of 50 studies from 2006 to 2025."
  - "Extra costs (shipping, tax, fees) are the top reason, cited by 40% of shoppers who left for a real reason."
  - "17% left because the site had errors or crashed. Zero purchases often means something is broken."
  - "Baymard counts 23.48 form elements in the average US checkout, against an ideal of 12 to 14."
faq:
  - q: "What is a normal cart abandonment rate?"
    a: "Baymard Institute's average across 50 studies is 70.22%, with studies ranging from 55% to 84%. So about 7 in 10 carts don't become orders. A rate far above that, or zero orders from many checkouts, points to a problem with the checkout."
  - q: "Why do people abandon checkout?"
    a: "In Baymard's survey of US online shoppers, excluding those just browsing, the top reasons were extra costs too high (40%), slow delivery (20%), not trusting the site with card details (19%), forced account creation (18%), and a long checkout or site errors (17% each)."
  - q: "Should I send abandoned cart emails?"
    a: "Yes, once the checkout works. Emails recover some shoppers who got distracted. They can't fix a shipping cost that shocks people or a payment step that fails, so test the checkout first."
comparison:
  title: "Shoppers reach my checkout and leave. Who should find and fix the cause?"
  answer: "Start by placing a real order yourself on a phone. That finds broken payments and surprise costs for free. Ahy fits when the cause is in the checkout build: errors, slow steps, too many fields, missing payment methods. If the checkout works and the problem is price or delivery, that's a business decision no developer can fix."
  criteria:
    - "What it finds"
    - "Fixes the checkout"
    - "Cost"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/"
      ours: true
      values:
        - "Errors, slow steps, form fields and payment gaps, from your data and the site"
        - "Yes, on Magento, Shopify or WooCommerce"
        - "Quoted per project, estimate broken down"
        - "Stores where the checkout itself is the problem"
    - name: "Test it yourself against Baymard's research"
      url: "https://baymard.com/lists/cart-abandonment-rate"
      values:
        - "Surprise costs, failed payments, forced accounts"
        - "Settings you can change in your admin"
        - "Free"
        - "Every store, as the first step"
    - name: "Abandoned checkout emails"
      values:
        - "Nothing; they bring some shoppers back"
        - "No"
        - "Included or cheap on most platforms"
        - "Stores whose checkout already works"
    - name: "A CRO freelancer"
      values:
        - "Hypotheses and A/B test results"
        - "Usually through your developer"
        - "Agreed per contract"
        - "Stores with enough orders to run tests"
  sources:
    - label: "Baymard Institute: cart abandonment rate statistics"
      url: "https://baymard.com/lists/cart-abandonment-rate"
  checked: 2026-12-07
methodology: "Figures are from Baymard Institute's cart abandonment page, updated 28 October 2026. The 70.22% average is the unweighted mean of 50 studies published 2006 to 2025. The reasons come from Baymard's survey of US online shoppers, shown with 'just browsing' answers removed; the page doesn't state the sample size. The 35.26% figure is Baymard's estimate for large US and EU sites, not a measured result."
---
A post on [r/dropshipping](https://www.reddit.com/r/dropshipping/comments/1x735p6/getting_people_to_checkout_but_zero_purchases/) in October had a title that will make any store owner wince: "Getting people to checkout but zero purchases. What am I missing?" A few weeks earlier, someone on [r/ecommerce](https://www.reddit.com/r/ecommerce/comments/1wunk30/abandoned_checkouts_are_killing_me_what_works_nowadays/) wrote "Abandoned checkouts are killing me."

Some abandonment is normal. Zero purchases isn't.

## What normal looks like

Baymard Institute keeps the most cited number on this. Its [average cart abandonment rate](https://baymard.com/lists/cart-abandonment-rate), updated 28 October 2026, is 70.22%. It's the plain average of 50 studies published between 2006 and 2025, and those studies range from 55% to 84%.

So if 100 people start a checkout and 25 buy, you're in the normal range. If 100 start and none buy, something is stopping them, and it's usually something you can find in an afternoon.

## Why people leave

Baymard surveys US online shoppers on why they abandoned. Leave out the 42% who say they were just browsing, and the reasons people give are:

| Reason | Share |
|---|---|
| Extra costs too high (shipping, tax, fees) | 40% |
| Delivery was too slow | 20% |
| Didn't trust the site with card details | 19% |
| The site wanted me to create an account | 18% |
| Checkout too long or complicated | 17% |
| Website had errors or crashed | 17% |
| Returns policy wasn't satisfactory | 13% |
| Couldn't see the total cost up front | 12% |
| Card was declined | 10% |
| Not enough payment methods | 9% |

Shoppers could pick more than one reason, so the shares add up to more than 100%.

## The order we'd check in

1. Place a real order on your phone, on mobile data, with a real card. This is where the obvious failures show up: a payment gateway still in test mode, a shipping zone with no rates, or a discount field that throws an error.
2. Look at the total at each step. If shipping or tax first appears on the payment page, that's the 40% reason. Show the full cost in the cart.
3. Turn on guest checkout if it's off. Ask for the account after the order.
4. Count the fields. Baymard finds the average US checkout shows 23.48 form elements, while an ideal one needs 12 to 14. Our guide to [designing effective forms](/how-to-design-and-build-highly-effective-forms/) covers what to cut.
5. Check payment methods against your market. A US store without a wallet like Apple Pay or PayPal, or an Indian store without UPI, loses people at the last step.
6. Read the page the way a stranger would. Is there a returns policy, a contact address, a recognisable payment logo near the card field? 19% of these shoppers left because they didn't trust the site.

Our older post on [why customers abandon carts](/nine-reasons-why-your-customers-are-abandoning-the-cart/) has more on each of these. The 2026 data says much the same thing, and the top reason hasn't changed.

## Then recover

Abandoned checkout emails work best on people who meant to buy and got distracted. They can't bring back someone who saw a $19 shipping charge on a $25 order. Fix the checkout first, then [set up recovery](/how-to-recover-abandoned-carts/).

Baymard estimates that a large ecommerce site can gain a 35.26% increase in conversion rate through better checkout design. That's a modelled figure for big US and European sites, not a promise for your store. It's still a big enough number to justify ten minutes buying from your own checkout on your phone today.

Feel free to reach out to me if you need help with your project, using <a href="https://www.calendly.com/ahyconsulting/book" target="_blank" rel="noopener">this link.</a>
