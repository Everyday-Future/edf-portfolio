# Everyday Future — website

The website for Everyday Future Consulting. One small Python script (`build.py`) turns the text and images in `content/` into a static site in `dist/`, which is hosted on Cloudflare Pages.

You don't need a framework, Node or a database. To change the site, edit text files, drop in images and rebuild.

---

## Quick start

```bash
pip install Pillow          # optional, but recommended (see "Images")
python3 build.py            # builds the site into dist/
python3 -m http.server -d dist 8000
```

Then open <http://localhost:8000>.

To open the built files directly from disk without a local server, build with links that end in `index.html`:

```bash
python3 build.py --explicit-index
```

Use the plain `python3 build.py` for anything you deploy.

---

## Folder layout

```
.
├── build.py                 # the site generator
├── requirements.txt         # Pillow (image resizing)
├── content/
│   ├── site.json            # company name, hero text, capabilities, clients, contact, footer links
│   ├── about.md             # About page
│   ├── 404.md               # "page not found" page
│   └── projects/
│       ├── professional/    # "Professional work" on the home page
│       │   ├── 01-turf-3d-scanner/
│       │   │   ├── project.md   # text and details for this project
│       │   │   └── images/      # 01.jpg, 02.jpg, …
│       │   └── …
│       └── personal/        # "Personal projects" on the home page
│           └── …
├── static/
│   ├── css/site.css         # all styles
│   ├── js/site.js           # full-screen image viewer + contact form
│   └── img/                 # logo.svg, clients/*.png
└── dist/                    # build output (not committed)
```

---

## Projects

Projects live in two folders, one per section of the home page: `content/projects/professional/` and `content/projects/personal/`. Each project folder becomes a page at `/work/<name>/`.

- **Order:** the number at the start of the folder name sets the order on the homepage and in the previous/next navigation. `06-first-man` comes before `07-quorum-prosthetics`.
- **Grid and "more":** the first 9 projects in each section show in the grid. The rest are tucked behind a "+ N more" toggle under it. To change which projects lead, renumber the folders. To show more or fewer in the grid, change `grid` for that section in `site.json`.
- **Web address:** the folder name without the number becomes the URL: `06-first-man` → `/work/first-man/`. Names must be unique across both sections.
- **Previous / next:** project pages link to the previous and next project in the same section.
- **Add a project:** copy an existing folder, rename it, edit `project.md` and replace the images.
- **Remove a project:** delete its folder, or add `draft: true` to its `project.md` to hide it without deleting it.

### `project.md`

The top section, between the `---` lines, holds the details, one per line. Everything after the second `---` is the write-up.

```markdown
---
title: Impact Drop Tester
teaser: Drops a precise weight onto a field and measures the rebound.
tags: Mechatronics, Test rig
meta: Client | Acme Sports
meta: Year | 2024
meta: Our role | Design, build, software
link: Video of the rig | https://vimeo.com/…
link: Related: Field Surface Scanner | ../field-surface-scanner/
# hero: 01.jpg
# cover: 01.jpg
# gallery: auto
# caption: 02.jpg | Release mechanism, mid-drop
# focus: 01.jpg | top
# draft: true
---
The drop tester releases a specific, repeatable weight onto a playing field…

Second paragraph…
```

| Field | What it does |
|---|---|
| `title` | Project name, shown on the card and the page. |
| `teaser` | One-line summary, shown on the homepage card, under the page title, and as the page description for search engines and link previews. |
| `tags` | Comma-separated disciplines, shown above the title. |
| `meta` | `Label \| Value` rows in the side column. Add as many as you like. |
| `link` | `Label \| URL` rows under the details. Links to other sites open in a new tab and get a ↗. |
| `hero` | Which image is the large top image. Defaults to the first image by name. |
| `cover` | Which image is used for the homepage card and previous/next thumbnails. Defaults to the hero. |
| `gallery` | `auto` (default), `grid` (three across, all 4:3) or `stack` (full width, never cropped). |
| `caption` | `file \| text`: caption shown in the full-screen viewer. |
| `focus` | `file \| position`: which part of an image stays visible when it's cropped. Use `top`, `bottom`, `left`, `right`, `center`, or percentages like `50% 30%`. |
| `draft` | `true` hides the project. |
| `contact_title` | Replaces the contact heading on this project's page. |
| `slug` | Sets the web address yourself instead of taking it from the folder name. |

Lines that start with `#` are ignored. Remove the `#` to turn an option on.

**Write-up formatting:** separate paragraphs with a blank line. You can use `[link text](https://…)`, `**bold**`, `*italic*`, lines starting `- ` for a list, and `## HEADING` for a small section heading.

---

## Images

Put images in a project's `images/` folder and name them in the order you want them shown:

```
images/
  01.jpg      ← hero (the large top image) and homepage card
  02.jpg      ← gallery starts here
  03.jpg
  04-wide.jpg ← "-wide" or "-full" in the name forces a full-width row
```

- **Formats:** JPG, PNG, WebP, GIF and AVIF.
- **Size:** use full-resolution originals. With Pillow installed, the build makes a 2400 px copy for the full-screen viewer and a 1200 px copy for the page, rotates phone photos the right way up, and compresses them. Your originals in `content/` are never changed.
- **Without Pillow:** images are copied as they are. The site still works but loads slower, so keep files under about 1 MB each.

### Gallery layout (`gallery: auto`)

The build reads each image's proportions and packs the gallery into a mosaic. It's plain HTML and CSS, with no layout library:

- **Rows of equal height:** images are grouped into rows. Each column is sized to its image's shape, so everything in a row shares one height and shows nearly uncropped. Only very tall or very wide shapes are trimmed a little.
- **Small galleries (under 8 images):** taller rows, usually two images side by side with the occasional full-width feature image.
- **Large galleries (8 or more):** shorter rows of three or four. Every so often two landscape images are stacked on top of each other inside a row, which gives the mosaic its nested look.
- **Forced full rows:** a file named `*-wide` or `*-full` always gets a row of its own.
- **On phones:** rows of three or more become two-across square tiles.

The hero is cropped to a banner shape between 16:9 and 21:9, and homepage cards are cropped to 3:2. Use `focus:` when a crop cuts off the important part. Clicking any project-page image opens it full screen, uncropped:
- **Move between images:** ← →, the arrow buttons, or a swipe.
- **Zoom:** click the image to see it at full size.
- **Close:** Esc.

---

## Site settings — `content/site.json`

| Key | What it controls |
|---|---|
| `name`, `descriptor`, `legal_name`, `year` | Header wordmark and footer copyright. |
| `base_url` | Your live address, e.g. `https://everydayfuture.com`. When set, the build adds canonical links, `sitemap.xml` and `robots.txt`. |
| `description` | The homepage description for search engines and link previews. |
| `accent` | The accent colour, `#3BB4D8`. |
| `hero_label`, `hero_title`, `hero_text`, `hero_button` | The homepage hero. Leave `hero_button` empty to remove the button. |
| `capabilities` | The four skill areas under the hero, each with a `title` and `text`. |
| `sections` | The work sections on the home page, in order. Each has an `id` (page anchor), `dir` (folder in `content/projects/`), `title`, `label` (nav link and breadcrumb), `intro` (one line under the title), `noun` (used in "+ 8 more …") and `grid` (how many show before the toggle). |
| `clients_label`, `clients` | The logo strip. Each entry has `name`, `file` (in `static/img/clients/`) and `height` in px, used to balance the logos visually. |
| `contact` | Form heading and text, email address, Formspree endpoint, email subject line and the project-type options. |
| `footer_links` | Footer links, each with a `label` and `url`. |

**Client logos:** use a transparent PNG or SVG in light grey (about `#C3C8CE`) so it sits quietly on the dark background. Export it about 120 px tall, so it stays sharp on high-resolution screens.

---

## Contact form

The form posts to Formspree: `contact.form_action` in `site.json`.

- **Sending:** the form submits in the background and shows a confirmation or Formspree's error message on the page. If the script doesn't load, it posts normally and Formspree shows its own thank-you page.
- **Subject:** each email gets the subject line in `contact.subject`.
- **Spam:** a hidden `_gotcha` field filters out spam bots.
- **Without Formspree:** if `form_action` is empty, the form opens the visitor's email app with the message already filled in.

Manage submissions, notification addresses and spam settings in the Formspree dashboard.

---

## Deploying to Cloudflare Pages

### Option A — connect the GitLab repository (recommended)

1. In the Cloudflare dashboard, open **Workers & Pages → Create → Pages → Connect to Git** and choose this GitLab repository.
2. Build settings:
   - **Framework preset:** None
   - **Build command:** `pip install -r requirements.txt && python3 build.py`
   - **Build output directory:** `dist`
3. Save and deploy. Every push to `main` rebuilds and publishes the site, and other branches get their own preview addresses.

Check the first build log for the line `Built N projects, N images`. If the log says Pillow isn't installed, images were copied without resizing. Either add the images already resized, or try `python3 -m pip install Pillow` in the build command.

### Option B — upload by hand

Run `python3 build.py` locally, then in Cloudflare choose **Pages → Upload assets** and drag in the `dist` folder.

### Custom domain

In the Pages project, open **Custom domains** and add your domain. Then set `base_url` in `site.json` and redeploy.

---

## Changing the look

All styles are in `static/css/site.css`. The variables at the top control the main colours, fonts and page padding:

```css
--accent, --bg, --line, --text, --muted, --sans, --mono, --pad
```

Fonts are Instrument Sans and JetBrains Mono, loaded from Google Fonts in `build.py`.

Page structure (header, cards, project layout, contact form, footer) lives in the template functions in `build.py`: `header()`, `card()`, `build_project()`, `contact()` and `footer()`.

---

## Notes

- `dist/` is rebuilt from scratch every time. Never edit files in it.
- The previous/next links wrap around within a section: the last project links to the first.
- The build needs only Python 3.8 or newer. Pillow is the only optional dependency.
