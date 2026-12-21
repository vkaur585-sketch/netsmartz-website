# Netsmartz website (static HTML/CSS/JS)

Open `index.html` in a browser to preview locally. No build step is needed.

## Publish free on GitHub Pages
1. On github.com click **New repository**, name it e.g. `netsmartz-website`, set it to **Public**, click **Create repository**.
2. On the new repo page click **uploading an existing file**, drag in everything *inside* this folder
   (index.html, all other .html files, the `assets` folder, `.nojekyll`, README.md) and click **Commit changes**.
3. Go to **Settings → Pages**. Under *Build and deployment* choose **Deploy from a branch**, branch **main**, folder **/ (root)**, click **Save**.
4. After 1–2 minutes the site is live at `https://YOUR-USERNAME.github.io/netsmartz-website/`.

Command-line alternative:
```
cd netsmartz-website
git init && git add . && git commit -m "Netsmartz demo site"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/netsmartz-website.git
git push -u origin main
```
Then do step 3 above.

## Forms
Contact, careers, partner and newsletter forms post to FormSubmit (formsubmit.co) and deliver to info@netsmartz.online.
The very first submission sends an activation email to that inbox; click the link once and all later submissions arrive normally.

## Before going live
- Replace the sample statistics (65%, $14, 68%, 1,500+ etc.) with Netsmartz's real figures.
- Add real social media links (footer, currently `#`) and partner logos (partners.html).
- Have the Privacy Policy and Terms reviewed.
- Photos are loaded from Unsplash (free licence). To self-host them, download and place in `assets/img/`.

## Editing
Pages are generated from `_source/` (Python). Edit `_source/content.py` and run `python3 _source/build.py`,
or simply edit the .html files directly.
