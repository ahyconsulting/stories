// Cloudflare Worker: starts the "Deploy to GitHub Pages" workflow at 14:01 UTC every day, so
// posts scheduled for that date go live on time. GitHub's own `schedule:` trigger ran 8 to 13
// hours late (Dec 2026), so it stays in deploy.yml only as a fallback.
//
// Needs one secret, GITHUB_TOKEN: a fine-grained token for ahyconsulting/stories only,
// with "Actions: Read and write" and nothing else. No fetch handler on purpose:
// nobody can trigger a build by visiting the Worker's URL.
const DISPATCH = 'https://api.github.com/repos/ahyconsulting/stories/actions/workflows/deploy.yml/dispatches';

export default {
  async scheduled(event, env) {
    const res = await fetch(DISPATCH, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${env.GITHUB_TOKEN}`,
        Accept: 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
        'User-Agent': 'stories-publish-trigger',
      },
      body: JSON.stringify({ ref: 'master' }),
    });
    // 204 = accepted. Anything else fails the run, so it shows as an error in the Worker's logs.
    if (res.status !== 204) throw new Error(`GitHub dispatch failed: ${res.status} ${await res.text()}`);
    console.log(`Deploy started for ${new Date(event.scheduledTime).toISOString()}`);
  },
};
