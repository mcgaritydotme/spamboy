# Spamboy: working instructions

Eleventy blog at https://spamboy.com. A push to `main` deploys to production.
McG manages content by chatting with Claude, often from a phone.

For any request to create, edit, publish, unpublish or delete a post or page, or
to add media, use the `spamboy-content` skill
(`.claude/skills/spamboy-content/SKILL.md`). Read it before touching files.

## Rules

- **His words are his words.** Publish supplied text as written. Fix only
  Markdown structure. List suspected typos and let him decide.
- **Preview, then wait.** Show the preview described in the skill and wait for
  "publish" before pushing anything to `main`.
- **Drafts live in Bear** (`#Blog/Drafts`), never in the repo. Nothing on
  `main` is private.
- **Content goes straight to `main`.** No branch or pull request for posts,
  pages and media once approved. This is McG's standing instruction.
- **Theme and config changes** (`_includes/`, `public/css`, `public/js`,
  `.eleventy.js`, workflows) go on a branch with a pull request.
- **Build before every push:** `npm install --no-save` then `npm run build`.
  Don't commit `package-lock.json` churn, `_site/` or `node_modules/`.
- **Never force-push.** If `main` moved, rebase and rebuild.
- Any new Markdown file that isn't site content must be added to
  `eleventyConfig.ignores`, or it gets published.
