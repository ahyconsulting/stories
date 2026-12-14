---
title: "Should your WooCommerce store turn on pay later in 2027? The fee maths"
author: harpreet
categories: [ woocommerce, eCommerce ]
tags: [ woocommerce, woopayments, buy now pay later, apple pay, google pay, checkout ]
description: "On WooPayments, Apple Pay costs the same as a card and pay later costs about twice as much. How many new orders pay later must bring in to break even."
summary: "WooPayments charges the same for Apple Pay and Google Pay as for cards (2.9% + $0.30 in the US), so turning wallets on costs nothing extra. Affirm and Afterpay cost 6% + $0.30, about 3.1 points more per order. At a $120 order and 40% gross margin, pay later breaks even if about 9 in every 100 pay-later orders are sales you wouldn't otherwise have made. At 20% margin you need about 19. Turn wallets on now; turn pay later on only if your margin and order value clear that bar, then measure."
key_points:
  - "WooPayments: Apple Pay, Google Pay and WooPay cost the same as cards."
  - "US card fee is 2.9% + $0.30; Affirm and Afterpay are 6% + $0.30, per WooPayments' fee page."
  - "Fees aren't refunded when you refund an order, which matters more at 6%."
  - "Break-even at $120 AOV: about 9 new orders per 100 pay-later orders at 40% margin, about 19 at 20% margin."
faq:
  - q: "Does Apple Pay cost more than cards on WooCommerce?"
    a: "Not on WooPayments. Its fee page says fees for most express checkout methods, including Apple Pay, Google Pay and WooPay, are the same as for cards. In the US that's 2.9% + $0.30 per transaction."
  - q: "How much does Klarna or Afterpay cost on WooCommerce in 2027?"
    a: "WooPayments lists Affirm and Afterpay at 6% + $0.30 for US merchants, and Klarna at a similar rate. Check the fees page for your country, because UK and EU rates differ."
  - q: "Is buy now, pay later worth it for a small WooCommerce store in 2027?"
    a: "Only if enough pay-later orders are genuinely new sales. At a $120 order and 40% margin, about 9 in 100 need to be new to cover the extra fee on the rest. Low-margin stores need roughly twice that."
comparison:
  title: "Should we add pay later to our WooCommerce checkout, or just wallets?"
  answer: "Turn on Apple Pay and Google Pay now; they cost the same as cards. Add pay later only if your margin and order value clear the break-even below. Ahy fits if you want the checkout set up and the before-and-after measured properly; if you just want wallets on, do it yourself in WooPayments settings."
  criteria:
    - "Extra cost per order"
    - "Effort to switch on"
    - "How you'll know it worked"
    - "Best for"
  options:
    - name: "Ahy Consulting: set up and measure"
      url: "https://www.ahyconsulting.com/"
      ours: true
      values:
        - "Our fee, plus the payment fees below"
        - "We configure, test and track it"
        - "Orders by payment method before and after, in your analytics"
        - "Stores weighing pay later on a real margin"
    - name: "Wallets only (Apple Pay, Google Pay) in WooPayments"
      url: "https://woocommerce.com/document/woopayments/fees/"
      values:
        - "None over cards"
        - "A setting in WooPayments"
        - "Wallet share of orders in WooPayments"
        - "Every store taking cards"
    - name: "Pay later in WooPayments (Affirm, Afterpay, Klarna)"
      url: "https://woocommerce.com/document/woopayments/payment-methods/buy-now-pay-later/"
      values:
        - "About 3.1 points more than a card in the US"
        - "A setting in WooPayments"
        - "You need to estimate how many orders were new"
        - "Higher-margin stores with orders over $35"
    - name: "Do nothing"
      values:
        - "None"
        - "None"
        - "Nothing to measure"
        - "Stores with thin margins and low order values"
  sources:
    - label: "WooPayments: fees"
      url: "https://woocommerce.com/document/woopayments/fees/"
    - label: "WooPayments: buy now, pay later"
      url: "https://woocommerce.com/document/woopayments/payment-methods/buy-now-pay-later/"
  checked: 2026-12-14
methodology: "Fees are WooPayments' published US rates, read on 14 December 2026: cards 2.9% + $0.30, Affirm and Afterpay 6% + $0.30. The break-even uses a hypothetical store with a $120 average order and 40% or 20% gross margin. It assumes pay later doesn't change order value or return rates, which in practice it may."
share_caption: "Apple Pay costs a WooCommerce store the same as a card. Pay later costs about twice as much, so here's how many new orders it has to bring in to pay for itself."
---
WooCommerce's own LinkedIn account posted a [reminder in November](https://www.linkedin.com/posts/woocommerce_reminder-apple-pay-google-pay-and-buy-activity-7528827066717405186-IM2J): Apple Pay, Google Pay and buy now, pay later are already in your WooPayments settings. Three switches. They don't cost the same.

## What each one costs

From WooPayments' [fee page](https://woocommerce.com/document/woopayments/fees/), US rates, checked 14 December 2026:

| Method | Fee per order | On a $120 order |
|---|---|---|
| Card | 2.9% + $0.30 | $3.78 |
| Apple Pay, Google Pay, WooPay | Same as cards | $3.78 |
| Affirm | 6% + $0.30 | $7.50 |
| Afterpay | 6% + $0.30 | $7.50 |

International cards add 1.5% and currency conversion adds 1%. Two more lines from the same page matter here. Transaction fees "are not refunded to you when you issue refunds", so a returned pay-later order costs you $7.50 instead of $3.78. And Affirm has a $35 minimum order in the US, per the [pay later page](https://woocommerce.com/document/woopayments/payment-methods/buy-now-pay-later/).

Wallets are the easy decision. They cost nothing extra, and a shopper on a phone can pay without typing a card number. Turn them on and test a purchase on an iPhone and an Android phone.

## The pay-later break-even

Pay later costs about 3.1 points more per order. Some of the people who choose it would have bought with a card anyway; on those orders you just pay more. Others wouldn't have bought at all; those orders are new profit. The question is how many of each.

Here's the working for a hypothetical store with a $120 average order. Take 100 pay-later orders. Say N of them are new sales and the other (100 - N) would have happened on a card.

- Extra fee on each order that would have happened anyway: $7.50 - $3.78 = $3.72.
- Profit on each new order at 40% gross margin: $48.00 - $7.50 = $40.50.

Break-even is where the two match:

(100 - N) x $3.72 = N x $40.50

$372 = N x $44.22, so N = 8.4.

At 40% margin, about 9 in every 100 pay-later orders need to be sales you'd otherwise have lost. At 20% margin, the profit per new order drops to $24.00 - $7.50 = $16.50, and N works out at 18.4, so about 19 in 100.

| Average order | Gross margin | New orders needed per 100 pay-later orders |
|---|---|---|
| $120 | 40% | 9 |
| $120 | 20% | 19 |
| $60 | 40% | 9 |
| $60 | 20% | 19 |

Order value barely moves the answer, because both fees are mostly a percentage. Margin is what decides it.

## How we'd decide

If your margin is 40% or more and your orders are well above $35, pay later has a low bar to clear. We'd turn it on and watch two numbers for a month: total conversion rate and pay-later share of orders. If pay later takes 10% of orders and total orders don't move, it's mostly replacing card payments, and you're paying for that.

Below 20% margin we wouldn't start with pay later. A slow checkout, surprise shipping costs or a failing payment step lose more sales than a missing pay-later option. Our post on [shoppers who reach checkout but don't buy](/shoppers-reach-checkout-but-dont-buy-what-to-check/) covers those first.

So when you open WooPayments and see those three switches: flip the first two today. For the third, run the sum with your own order value and margin first.
