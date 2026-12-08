# Publish trigger (Cloudflare Worker)

Starts the GitHub Pages deploy at **14:01 UTC every day**, so scheduled posts go live on time.

Why: GitHub's `schedule:` trigger is best effort. Ours ran 7 h 41 m to 13 h 23 m late on
4 to 7 Dec 2026. Cloudflare cron triggers run on time. The GitHub cron in
`.github/workflows/deploy.yml` stays as a fallback; an extra build is harmless.

## Setup (once)

1. **GitHub token.** GitHub, Settings, Developer settings, Personal access tokens,
   Fine-grained tokens, Generate new token.
   - Resource owner: `ahyconsulting`. Repository access: only `ahyconsulting/stories`.
   - Permissions: Repository, **Actions: Read and write**. Nothing else.
   - Expiry: up to 1 year. Put a reminder in the calendar to renew it.
2. **Worker**, either way:
   - *Dashboard:* Cloudflare, Workers & Pages, Create, Worker, name it `stories-publish-trigger`,
     Deploy, then Edit code, paste `worker.js`, Deploy. Settings, Variables and Secrets, add
     secret `GITHUB_TOKEN`. Settings, Trigger events, add Cron trigger `1 14 * * *`.
     Settings, Domains & Routes, turn off the workers.dev route.
   - *CLI:* from this folder, `npx wrangler login`, `npx wrangler deploy`,
     `npx wrangler secret put GITHUB_TOKEN`.
3. **Test.** Worker, Settings, Trigger events, the cron's menu, "Run" (or wait for 14:01 UTC).
   A new "Deploy to GitHub Pages" run with event `workflow_dispatch` should appear in
   GitHub Actions within seconds.

## If it fails

The Worker's Logs tab shows the GitHub error. 401 or 403 means the token expired or lacks
Actions write. 404 means the token can't see the repo.
