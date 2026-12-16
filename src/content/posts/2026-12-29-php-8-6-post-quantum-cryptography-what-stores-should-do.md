---
title: "PHP 8.6 added post-quantum cryptography. What Magento and WooCommerce stores should do about it in 2027"
author: harpreet
categories: [ eCommerce, security, magento, wordpress ]
tags: [ php 8.6, post-quantum cryptography, ml-kem, openssl, magento, woocommerce, security ]
description: "PHP 8.6 adds ML-KEM and X-Wing to Sodium. For most stores the urgent post-quantum work is elsewhere: the CDN, the server's OpenSSL and integrations."
summary: "PHP 8.6, released on 19 November 2026, adds the post-quantum key exchange algorithms ML-KEM-768 and X-Wing to its Sodium extension when built against libsodium 1.0.22 or later. It can't yet generate post-quantum signing keys. For an online store, the more important work sits outside PHP: the connection between shopper and site is usually handled by a CDN, and Cloudflare says 73% of human connections to its network already use post-quantum encryption. The gap for most stores is the server's own OpenSSL, which decides whether calls to payment, ERP and shipping APIs are protected. Magento doesn't support PHP 8.6 yet, so plan the server upgrade first and the PHP upgrade when your platform is ready."
key_points:
  - "PHP 8.6 adds ML-KEM-768 and X-Wing to Sodium, if PHP is built against libsodium 1.0.22 or later. PHP still can't generate post-quantum signing keys."
  - "PHP's outgoing TLS (streams and cURL) already negotiates hybrid post-quantum key exchange on every supported PHP version, when built against OpenSSL 3.5 or later."
  - "Ubuntu 24.04 ships OpenSSL 3.0. Debian 13 and Ubuntu 26.04 ship 3.5. Your server's OS matters more this year than your PHP version."
  - "Adobe's requirements list PHP 8.5 as the only supported version for Magento 2.4.9. PHP 8.6 isn't supported yet."
  - "Cloudflare says 73% of human connections to its network use post-quantum encryption, on by default since 2022."
faq:
  - q: "Does upgrading to PHP 8.6 make my store quantum-safe?"
    a: "No. PHP 8.6 adds post-quantum key exchange functions to the Sodium extension, but your store's code has to call them, and most stores don't encrypt anything that way. The connections that matter most are handled by your CDN and by your server's OpenSSL version, not by PHP's new functions."
  - q: "Can Magento run on PHP 8.6?"
    a: "Not officially yet. Adobe's system requirements, last updated 13 October 2026, list PHP 8.5 as the only supported version for Magento Open Source and Adobe Commerce 2.4.9. Wait for Adobe to list PHP 8.6 before upgrading a live store."
  - q: "Is my checkout already protected by post-quantum encryption?"
    a: "If your store is behind Cloudflare and the shopper uses a current browser, probably yes. Cloudflare has turned on hybrid post-quantum key agreement between browsers and its network by default since 2022. You can check your own site in Chrome: open DevTools, go to the Security tab and look for X25519MLKEM768 in the connection details."
methodology: "PHP's position comes from the PHP Foundation's post of 8 December 2026 and the PHP 8.6 manual. Platform support comes from Adobe's system requirements page (updated 13 October 2026) and the WordPress developer blog (18 November 2026). OpenSSL versions come from the Debian and Ubuntu package pages, read on 16 December 2026. NIST's dates come from the Cloud Security Alliance's summary of the final NIST IR 8547; we didn't read the NIST document itself. Key sizes come from FIPS 203 and FIPS 204."
share_caption: "PHP 8.6 shipped post-quantum key exchange. For most online stores, the post-quantum work that matters this year is the server's OpenSSL version, not the PHP upgrade."
comparison:
  title: "Who should get my store ready for post-quantum cryptography?"
  answer: "If your store sits behind Cloudflare, the shopper-to-site connection is probably done already. The rest is your server and your code. Ahy fits when you need the server's OpenSSL upgraded without breaking payment, ERP or shipping integrations, and an inventory of what your Magento, WooCommerce or custom code encrypts and signs. A managed host may handle the OS upgrade for you on its own schedule."
  criteria:
    - "Shopper to site (CDN or host)"
    - "Your server to payment, ERP and shipping APIs"
    - "Keys, tokens and encrypted data in your code"
    - "Price shown publicly"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/our-capabilities"
      ours: true
      values:
        - "Checked and switched on where your CDN or host supports it"
        - "OS and OpenSSL upgrade planned and tested against each integration"
        - "Inventory of what your Magento, WooCommerce or custom code encrypts and signs"
        - "Quoted per project"
        - "Stores with several integrations or custom code"
    - name: "Cloudflare"
      url: "https://blog.cloudflare.com/project-quantum-leap/"
      values:
        - "Hybrid post-quantum on by default since 2022"
        - "Depends on your server's own OpenSSL"
        - "No"
        - "See Cloudflare's plans"
        - "Stores already behind Cloudflare"
    - name: "Your managed host"
      values:
        - "Depends on the host"
        - "OS upgrades on the host's schedule"
        - "No"
        - "Part of your hosting plan"
        - "Stores on managed Magento or WordPress hosting"
    - name: "Wait until your platform supports PHP 8.6"
      values:
        - "As it is"
        - "As it is"
        - "As it is"
        - "Free"
        - "Small stores with no custom integrations"
  sources:
    - label: "PHP Foundation: PHP and post-quantum cryptography, where we stand (8 December 2026)"
      url: "https://thephp.foundation/blog/2026/12/08/php-and-post-quantum-cryptography-where-we-stand/"
    - label: "Adobe Commerce system requirements (updated 13 October 2026)"
      url: "https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/system-requirements"
    - label: "Cloudflare: Project Quantum Leap (3 December 2026)"
      url: "https://blog.cloudflare.com/project-quantum-leap/"
  checked: 2026-12-16
---
A shopper in Chicago opens your checkout in Chrome. If your store sits behind Cloudflare, that connection is probably already protected by post-quantum encryption, and nobody on your team changed a line of code. Cloudflare [said on 3 December](https://blog.cloudflare.com/project-quantum-leap/) that 73% of human connections to its network use post-quantum encryption, and that it has been on by default between visitors and Cloudflare since 2022.

Then PHP 8.6 came out on 19 November with post-quantum cryptography of its own, and a checklist started doing the rounds on LinkedIn telling PHP teams that upgrading isn't enough. That's true. For an online store, though, the order of the work is different from what a PHP developer's checklist suggests.

## What PHP 8.6 added, and what it didn't

The [PHP Foundation's update of 8 December](https://thephp.foundation/blog/2026/12/08/php-and-post-quantum-cryptography-where-we-stand/) sets out where PHP stands:

- PHP 8.6 adds ML-KEM-768 and X-Wing to the Sodium extension. Both are key exchange algorithms, used to agree a secret key that a quantum computer can't recover later. They only exist if PHP is built against libsodium 1.0.22 or later. The [PHP manual](https://www.php.net/manual/en/migration86.new-functions.php) lists them as the `sodium_crypto_kem_*` functions.
- X-Wing combines the classical X25519 with ML-KEM-768. It's still an Internet-Draft, not a finished standard. ML-KEM-768 is the NIST standard, FIPS 203.
- The OpenSSL extension has no key encapsulation API yet.
- Signatures are partly there. On PHP 8.4 and later, with OpenSSL 3.5 or later, PHP can load ML-DSA and SLH-DSA keys and sign and verify with them. It can't generate those keys yet.
- PHP's outgoing TLS, through streams and the cURL extension, already negotiates the hybrid X25519MLKEM768 key exchange on every supported PHP version, as long as PHP and libcurl are built against OpenSSL 3.5 or later. No code change is needed. Neither can tell you which key exchange was used.

The Foundation says a more detailed post will follow, including guidance for people who build and run PHP applications.

## Can your store run PHP 8.6 yet?

For Magento, no. Adobe's [system requirements](https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/system-requirements), last updated 13 October 2026, list PHP 8.5 as the only supported version for 2.4.9. PHP 8.6 isn't listed for any release.

For WooCommerce, WordPress itself is close. The [WordPress developer blog](https://developer.wordpress.org/news/2026/11/whats-new-in-php-8-6-and-what-that-means-for-wordpress/) of 18 November says PHP 8.6 was added to WordPress's test matrix for the 7.2 cycle, and a core contributor commented that all known compatibility issues in WordPress itself had been fixed. That covers WordPress core only. Your theme, WooCommerce and every extension you run need testing on a staging copy first.

So for most stores, PHP 8.6's new Sodium functions are a 2027 job. The good news is that you don't need them for the parts that matter most.

## Where post-quantum encryption matters on a store

A store has four kinds of cryptography worth thinking about. They have different owners and different urgency.

**The shopper's connection to your site.** Usually your CDN or host handles this, and it's the part most exposed to "harvest now, decrypt later": someone records encrypted traffic today and decrypts it when a quantum computer exists. If you use Cloudflare, it's likely done. To check any site, open Chrome's DevTools, go to the Security tab and look for X25519MLKEM768 in the connection details.

**Your server's calls to other services.** When your store calls a payment gateway, an ERP, a tax service or a shipping API, your server's OpenSSL decides the encryption. This is where most stores have a gap. [Ubuntu 24.04](https://packages.ubuntu.com/noble/openssl), which many store servers still run, ships OpenSSL 3.0, which has no post-quantum key exchange. [Debian 13](https://packages.debian.org/trixie/openssl) and Ubuntu 26.04 ship OpenSSL 3.5, which does. The fix is an OS upgrade, and it helps every PHP version you run, including 8.6.

**Data you store encrypted.** Magento encrypts saved credentials, such as payment gateway and API keys, with a symmetric key kept in `env.php`. Symmetric encryption like AES holds up far better against quantum computers than RSA does. The data to worry about is anything kept for years and encrypted with RSA or elliptic-curve keys, such as PGP-encrypted order or customer files sent to a fulfilment partner.

**Signatures.** Webhooks from [Stripe](https://docs.stripe.com/webhooks#verify-events) and Shopify are signed with HMAC-SHA256, which is symmetric, so they're not the concern. JSON Web Tokens signed with RS256 or ES256, common in headless stores and mobile apps, are. A forged signature needs a quantum computer at the moment of the attack, so signatures are less urgent than key exchange. What helps now is code that can switch algorithms without a rebuild.

## Two points in that checklist we'd adjust

The LinkedIn checklist says apps relying on AES-128 still have exposure. NIST disagrees for now. According to the [Cloud Security Alliance's summary](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/) of NIST's final transition guidance, IR 8547, AES-128, AES-192 and AES-256 all stay approved. What NIST deprecates after 2030, and disallows after 2035, is quantum-vulnerable public-key cryptography: RSA and elliptic curves. Fix those first.

It also says most Linux LTS releases don't ship OpenSSL 3.5 yet. That was true a year ago. Debian 13 and Ubuntu 26.04 both do now. The real gap is servers that haven't been upgraded since Ubuntu 24.04 or earlier, which is a lot of them.

We agree with the rest. Don't put unaudited cryptography libraries into production, and plan for bigger keys. An ML-KEM-768 public key is 1,184 bytes against 32 for X25519 ([FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)). An ML-DSA-65 signature is 3,309 bytes against 64 for Ed25519 ([FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)). A post-quantum signed JWT sent in an HTTP header can run into the 8 KB header limits that many servers use by default.

## What we'd do this quarter

1. Check your site in Chrome's Security tab. If the connection doesn't show X25519MLKEM768, ask your CDN or host when it will.
2. Run `openssl version` on your server. If it says 3.0, plan the move to Debian 13 or Ubuntu 26.04 at your next maintenance window, and test every payment, ERP and shipping integration on staging first.
3. List what your store encrypts with RSA or elliptic-curve keys and keeps for more than a few years.
4. If you run a headless store or a mobile app, make sure your token signing algorithm is a setting, not hard-coded.
5. Test WooCommerce on PHP 8.6 on staging now. On Magento, wait until Adobe lists PHP 8.6.

When your server runs OpenSSL 3.5, the connection from that shopper in Chicago is protected from end to end, from the browser to your payment gateway.
