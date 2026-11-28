---
name: spamboy-content
description: Create, edit, publish, unpublish or delete Spamboy blog posts and pages, including images, video and embeds. Use for any content request about spamboy.com.
---

# Spamboy content

## 1. Work out the request

| He says | Do |
| --- | --- |
| "New post" + text | New file in `posts/` |
| "New page" + text | New root `<slug>.md` |
| "Draft this" | Save it as a Bear note tagged `#Blog/Drafts` (see section 9). No repo change |
| "Publish the draft X" | Read the Bear draft, create the file with `draft: false` and today's `date`, then Preview and Ship |
| "Edit / fix X" | Change only what he asked; keep `date` and filename |
| "Update my now page" | Edit `now.md` |
| "Unpublish X" | `draft: true` (the URL will 404) |
| "Delete X" | Confirm first, then `git rm` the file and its now-unused media |

Start with `git pull --rebase` so edits made on another device aren't lost.
Ask one question at a time, and only when you can't reasonably decide. Propose
title, tags, excerpt and slug yourself.

## 2. Posts: `posts/<slug>.md`

```markdown
---
title: "Title Here"
date: 2026-01-31
excerpt: "One short line in his voice."
tags:
  - travel
draft: false
---
Opening paragraph. No H1; the layout prints the title.
```

- `layout`, `permalink` and the `posts` tag come from `posts/posts.11tydata.js`.
  Don't add them. (Older posts repeat `layout`; leave it.)
- URL is `/blog/<slug>/`. Slug: lowercase, hyphens, no apostrophes.
  Check the file doesn't already exist. Never rename a published post.
- `date`: today in **America/Chicago** (run `TZ=America/Chicago date +%F`).
  Date only. There is no scheduling: a future date publishes immediately.
- `excerpt`: shown on `/blog/` and used as the meta description. Quote it and
  the title.
- `tags`: lowercase; usually one. Reuse an existing tag where it fits
  (`grep -h -A4 '^tags:' posts/*.md`). The first tag shows on the home page.
  Never use `all`, `nav` or `post`.

## 3. Pages: `<slug>.md` in the repo root

```markdown
---
layout: page.njk
title: "Title"
permalink: /slug/
subhead: "Optional line under the title"
draft: false
---
Body. Sections start at ##.
```

- Existing: `about.md`, `now.md`, `projects.md`.
- For a menu link, add `{ label, url }` to `nav` in `_data/site.js`; the URL
  must match `permalink` exactly. Ask whether he wants it in the menu. This one
  config edit may go straight to `main`.
- `now.md`: bullets look like `- **Reading.** text`. Keep the final
  `_Last updated: {{ page.inputPath | gitDate }}_` line.
- `projects.md`: one `## Name` section per project.
- Home, blog index, tags and feed are generated from `.njk` files. Don't edit
  them for content.

## 4. Body Markdown

- Headings: `##` and `###` only. On posts they build the table of contents.
- Footnotes: `claim[^1]` and later `[^1]: The note.`
- Tables, fenced code, blockquotes, lists and `---` are all styled.
- Internal links are root-relative: `/blog/<slug>/`.
- **Nunjucks runs on Markdown.** If text contains `{{`, `{%` or `{#` (code
  samples, usually), wrap that block in `{% raw %}` … `{% endraw %}`.

## 5. Images

Always process with the script. It rotates correctly, resizes, strips metadata
(including GPS) and prints the web path. Never copy a phone photo in by hand:
everything in `public/` is public.

```bash
pip install pillow pillow-heif   # if missing
python3 scripts/add-image.py <source> <post-or-page-slug> <short-name>
```

Output goes to `public/img/<slug>/<name>.jpg` (PNG and GIF keep their type).

| Want | Markdown |
| --- | --- |
| Framed figure, caption | `![Alt text](/img/slug/name.jpg "Caption")` on its own paragraph |
| Figure, no caption | `![Alt text](/img/slug/name.jpg)` on its own paragraph |
| Small inline icon | the same image inside a sentence or table cell |

- Blank line before and after every figure, including between two figures.
- Click-to-enlarge works on posts only.
- No `"` inside captions or alt text; use curly quotes.
- Write real alt text by looking at the image.
- Table icons: supply them at about 100×100 (`--max 100`).
- No gallery or side-by-side layout exists. Say so rather than inventing one.

If an attached image has no file on disk (visible in chat only), say so and ask
him to attach it another way. Never substitute or recreate it.

## 6. Video and embeds

The theme has no video styles, so use inline sizing.

YouTube (preferred for anything long):

```html
<iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID" title="Describe it"
  style="width:100%;aspect-ratio:16/9;border:0" allowfullscreen></iframe>
```

Short self-hosted clip, in `public/img/<slug>/`, MP4 (H.264), under about 10 MB,
with location metadata removed
(`ffmpeg -i in.mov -map_metadata -1 -vf "scale='min(1280,iw)':-2" -c:v libx264 -pix_fmt yuv420p -movflags +faststart out.mp4`):

```html
<video controls playsinline preload="metadata" style="width:100%"
  src="/img/slug/clip.mp4"></video>
```

Keep each HTML block free of blank lines.

## 7. Preview

Run `npm run build` (drafts are excluded; to check a draft's output, set
`draft: false` locally, build, then restore it). Show him:

1. File path and final URL
2. The frontmatter and full body (for edits, just the changes)
3. Processed images
4. Suspected typos or broken links, listed, not fixed
5. The question: **publish, draft, or change something?**

## 8. Ship

```bash
git add <only the files for this change>
git commit -m "Post: <title>"          # or Page: / Edit: / Draft: / Remove:
git pull --rebase && npm run build && git push origin HEAD:main
```

After a draft from Bear goes live, ask whether to archive its Bear note.

Then check the deploy (`gh run list --limit 1`, or the GitHub tools) and report
success with a link to the live URL. If the push or deploy fails, say exactly
what failed. If this session can only push to its own branch, open a pull
request and give him the link to merge.

Anything on `main` is public, including files of a page marked `draft: true`.
That is why drafts live in Bear and photos are processed only at publish time.

## 9. Drafts in Bear

Drafts never go into the repo. Each one is a Bear note:

```markdown
# Title Here
#Blog/Drafts

excerpt: One short line in his voice.
tags: notes

Body in Markdown. Photos noted as [photo: what it shows].
```

- Create, read and update drafts with the Bear tools. Search `#Blog/Drafts`
  before creating one, so a draft isn't duplicated.
- Photos stay out of Bear drafts. He attaches them in the chat at publish
  time, and they go through `scripts/add-image.py` as usual.
- When he asks to see a draft, render it as an artifact styled like the site.
- Bear on his iPhone syncs to the Mac only after the app opens there. If a
  draft looks out of date, say so instead of guessing.
