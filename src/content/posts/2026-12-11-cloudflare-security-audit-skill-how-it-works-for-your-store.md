---
title: "Cloudflare open-sourced its security-audit skill. How it works, and how to point it at your store's code"
author: harpreet
categories: [ eCommerce, security, AI ]
tags: [ cloudflare, security, ai agents, magento, woocommerce, shopify ]
description: "Cloudflare's free security-audit skill turns a coding agent into a code auditor. How it works, what it costs, what it misses, and how to use it on a store."
summary: "On 9 December 2026 Cloudflare released a new version of its open-source security-audit skill, MIT-licensed on GitHub. It runs in Claude Code, OpenCode, Codex or oh-my-pi on any capable model. It splits a codebase into small units, gives each one to a read-only reviewer, has a separate checker re-trace every finding, and joins weaknesses into attack chains. In Cloudflare's test it found 7 of 10 known bugs for about $19 a repository. For a store, the catch is scope: it reads your repository, and much of a store's risk sits in plugins, extensions and settings that aren't in it."
key_points:
  - "Cloudflare's security-audit skill is free and MIT-licensed. It works inside Claude Code, OpenCode, Codex and oh-my-pi."
  - "Run blind on 10 Cloudflare repos with known bugs, it found 7, part of an 8th, and missed 2 that sat in third-party library code."
  - "Cloudflare measured full audits at $17 to $51 in model spend at medium effort. Findings are leads from reading code, not proof."
  - "For a store, point it at your own modules, theme and custom plugins, and check third-party extensions and settings separately."
faq:
  - q: "What is Cloudflare's security-audit skill?"
    a: "It's an open-source skill for coding agents, published by Cloudflare on GitHub under the MIT licence. You install it in an agent such as Claude Code, ask it to audit a codebase or review a branch, and it returns a ranked report of security defects, each checked by a second, independent agent."
  - q: "How much does a security audit with the skill cost?"
    a: "The skill is free. You pay your model provider. Cloudflare's README reports full audits of $17 to $51 at medium effort for services of 47 to 183 units, and its blog post says a typical service costs about $15 to $100. A review of one pull request uses a single agent."
  - q: "Can it audit my WordPress plugins or Magento extensions?"
    a: "Only the code it can read. Your own theme, custom plugins and custom modules are fine if they're in the repository. Third-party plugins and extensions usually aren't, and its dependency check only looks up public packages, so premium plugins need a separate check."
comparison:
  title: "How should a store get its code checked for security holes in 2027?"
  answer: "If your store has custom modules, a custom theme or custom plugins, run an audit like Cloudflare's skill on that code and have someone who knows your platform read the findings. Ahy fits when you have no developer in-house to triage the results or to set the reviews up in your pipeline. A team with a security-minded developer can run the skill on its own today."
  criteria:
    - "What it checks"
    - "Third-party plugins and extensions"
    - "Who turns findings into fixes"
    - "Price shown publicly"
    - "Best for"
  options:
    - name: "Ahy Consulting"
      url: "https://www.ahyconsulting.com/"
      ours: true
      values:
        - "Your custom code on Magento, WooCommerce, WordPress or Shopify, plus the reviews wired into your CI/CD"
        - "Plugin and extension checks on the platforms we build on"
        - "We confirm each finding against how your store works, then fix it"
        - "Quoted per project"
        - "Stores with custom code and no security person in-house"
    - name: "Run the skill yourself"
      url: "https://github.com/cloudflare/security-audit-skill"
      values:
        - "Code in your repository, by reading it; no code runs by default"
        - "Public packages in your lock files, through OSV advisories"
        - "You; Cloudflare found about half its medium and low findings were noise or overstated"
        - "Free, plus $17 to $51 of model spend per full audit in Cloudflare's runs"
        - "Teams with a developer who can confirm findings"
    - name: "Sansec eComscan"
      url: "https://sansec.io/ecomscan"
      values:
        - "Files, databases and components for malware, vulnerabilities and unauthorised accounts"
        - "Alerts on extensions with known and 0-day bugs"
        - "Alerts to you by email, Slack and other channels"
        - "Not on the product page"
        - "Magento stores that want ongoing monitoring"
    - name: "Cloudflare Managed Defense vulnerability discovery"
      url: "https://blog.cloudflare.com/vulnerability-discovery-remediation/"
      values:
        - "Codebases you authorise, prioritised with production traffic and WAF data"
        - "Not stated"
        - "Proposes code patches and WAF rules; you decide what ships"
        - "Not stated; invitation-only early access"
        - "Cloudflare customers invited to early access"
  sources:
    - label: "Cloudflare security-audit skill on GitHub (README)"
      url: "https://github.com/cloudflare/security-audit-skill"
    - label: "Sansec eComscan"
      url: "https://sansec.io/ecomscan"
    - label: "Cloudflare: context-aware vulnerability discovery and remediation"
      url: "https://blog.cloudflare.com/vulnerability-discovery-remediation/"
  checked: 2026-12-11
methodology: "Figures are from Cloudflare's blog post of 9 December 2026 and the skill's GitHub README, read on 11 December 2026. The 10-bug test was run by Cloudflare on its own repositories, with bugs already found by bounty hunters, testers and internal teams. The cost figures are Cloudflare's measured runs at medium effort. We haven't run an independent benchmark."
share_caption: "Cloudflare open-sourced the security-audit skill its Red Team uses, misses included. Here's how it works, and what to point it at if you run a store."
---
Cloudflare's Red Team did something most security vendors don't. It published the tool it uses to hunt bugs in its own code, along with the bugs that tool missed.

On 9 December 2026 Cloudflare released a [new version of its security-audit skill](https://blog.cloudflare.com/new-security-audit-skill/), free under the MIT licence on [GitHub](https://github.com/cloudflare/security-audit-skill). To test it, the team took 10 real bugs from 10 of its own repositories, bugs that bounty hunters, testers and internal teams had already found and fixed. They ran the skill blind on the code from before the fixes. It found 7, the critical part of an 8th, and missed 2. Both misses sat in third-party library code the skill didn't read. The whole test cost $190, about $19 a repository.

Credit to Cloudflare for showing the misses. That detail is the most useful thing in the post for anyone who runs a store, and I'll come back to it.

## What the skill is

A skill is a folder of instructions and scripts that a coding agent loads when a request matches it. You copy this one into your agent's skills folder, open the agent in your codebase and type "security audit this codebase". It works in [Claude Code](https://code.claude.com), [OpenCode](https://opencode.ai), [Codex](https://openai.com/codex) and [oh-my-pi](https://omp.sh), on whatever capable model you already pay for. Cloudflare says it doesn't need a special security model. It needs Node.js 18 or later and git.

Cloudflare calls it "a harness pretending to be a skill". Most of the workflow is ordinary code: scripts plan the audit, split the work, merge the results and write the report. The models only read code and check each other's claims. The post puts the reason in five words: "Prompts ask, but they can't enforce."

## How an audit runs

1. It plans first. A script reads the repository and tells you how many agents it will start, how long it should take and roughly what it will cost. It asks before starting agents, before sending public package names to an advisory database and before downloading dependency source.
2. It splits the code into units of about 12 files. Each unit goes to its own read-only reviewer, which gets only the attack types that fit that code. Cloudflare's catalogue has nearly 500 of them, built from two years of public disclosures, CVEs and HackerOne reports.
3. Each reviewer reads twice. Once following input from where it enters to what it reaches. Once looking for checks that should be there and aren't.
4. A separate agent re-checks every finding. It goes back to the source and has to establish who controls the input, what that control lets them do, and what else must be true. If it can't settle that, it marks the finding "unclear" instead of guessing. The agent that checks a finding is never the one that found it.
5. Cross-unit passes look between files. A check in one file that another file skips only shows up when you read both. Later passes look at login and session states, entry points that lack their neighbours' checks, known bugs in your locked dependencies, and past security fixes repeated elsewhere.
6. Weak spots are chained. A weakness that needs a second bug to do harm is listed as a "primitive". When two of them join up, the chain is reported as one finding, rated by what it reaches.

The report has four parts: findings ranked by severity, each with the attack path, impact and a fix; primitives; questions only you can answer because the answer lives outside the repository; and the findings the checker refuted, with reasons, so you can check the checker.

There's also a diff review for every pull request, which uses one agent, and an incremental audit that re-reads only the units whose files changed. In Cloudflare's runs that took 16 to 20% of the tokens of a full audit.

## The numbers, read together

The blog post and the README give slightly different figures, and the difference matters if you plan to rely on one run.

| What | Blog post | README |
|---|---|---|
| Cost of a full audit | About $15 to $100 for a typical service | $17 to $51 measured at medium effort (47 to 183 units) |
| Time | Not stated | 1 to 2.6 hours for a medium repository, 20 to 40 minutes for a small one |
| Repeat runs | Two runs agreed on nearly 90% of the known bugs found | One run finds roughly half of what repeated runs find in total |
| Accuracy | "It's AI, not magic" | Most high findings were real; about half of medium and low ones were noise or overstated |

Both figures about repeat runs can be true. The 90% is about a fixed list of known bugs. The "half" is about everything a run turns up. My reading: a single run catches most of the serious bugs, and each extra run turns up new, smaller ones. Cloudflare's own advice is to run it twice on code that matters, and the skill can merge both runs into one report.

## What it can't see on a store

This is where a store differs from Cloudflare's services. The skill audits the repository you point it at. On most stores, a large share of the code that handles customers and money isn't in that repository.

- WordPress and WooCommerce. Your repository may hold your theme and a custom plugin. The plugins installed from the dashboard usually aren't in git at all. Those plugins are where the [backdoor that closed 31 plugins this April](/wordpress-plugin-backdoor-and-ai-exploit-security-checklist/) lived.
- Magento and Adobe Commerce. Your own modules sit in `app/code` and your theme in `app/design`. Marketplace extensions arrive through Composer into `vendor`. The skill's dependency check asks the OSV database about locked versions, but only for public packages. A paid extension from a private repository won't be looked up.
- Shopify. Shopify runs the platform, so the code you own is your theme and any custom app. Apps from the App Store are someone else's code on someone else's servers.

Remember where Cloudflare's 2 misses were: third-party library code. For most stores that's the biggest part of the risk.

Three more limits apply everywhere:

- No code runs by default. Every finding is one model's reading of the source, checked by a second model. Confirm a finding before you schedule a fix, especially at medium or low severity.
- Settings aren't code. Admin accounts without two-factor sign-in, a staging site left open, an API key with too much access: none of these is in the repository. The report lists them as questions for the owners, and someone has to answer them.
- Your code goes to your model provider. Cloudflare's tool sends it nowhere else, but if an agency built your store, check who owns the code and whether your contract allows sending it to an AI provider. Keep the report private until the fixes ship. It's a list of open holes.

## How we'd point it at a store

Start with a threat model file. Ask the skill to "write a threat model file for this repository", then correct its draft. For a store, the file should name these attackers:

- an anonymous visitor
- a logged-in customer
- a B2B buyer with special prices
- a staff member with a limited admin role
- a compromised plugin or extension

And it should state what must always hold:

- prices, discounts and shipping are calculated on the server, never taken from the browser
- a customer sees only their own orders, addresses and invoices
- coupon and gift card limits hold even when two requests arrive at once
- every admin route checks admin sign-in
- payment and webhook calls are verified before an order changes state

The skill reads this file on every run and ranks findings by it. On a store, those properties are where the money is.

Then run a full audit on the code you own, once, to get a baseline. After that, use the diff review on every pull request and a full audit before peak season or a major platform upgrade. Check third-party plugins and extensions separately: an update policy, a watch on ownership changes and, on Magento, a scanner built for extensions.

If you've been reading about AI in your store's other work, the same rule from our [conversion audit method](/how-to-use-ai-to-audit-your-stores-conversion-rate/) applies here. Give the AI the real material, ask for findings tied to evidence, and have a person check each claim before anyone acts on it.

Feel free to reach out to me if you need help with your project, using <a href="https://experts.ahycommerce.com/book/" target="_blank" rel="noopener">this link.</a>
