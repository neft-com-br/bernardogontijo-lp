// The publisher builds a git archive without a .git directory.
const sha = process.env.GIT_SHA || process.env.GITHUB_SHA;
if (sha && /^[a-f0-9]{40}$/.test(sha)) {
  require('node:fs').writeFileSync('out/version.json', JSON.stringify({ sha }));
}
