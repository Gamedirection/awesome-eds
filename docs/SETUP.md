# Publishing Awesome EDS on GitHub

## Main repository

Create a new **public** GitHub repository (suggested name `awesome-eds`). Confirm the license, description and name. If pushing this full starter to an empty repository, do not initialize GitHub with an additional README or license.

From the extracted `awesome-eds` folder:

```sh
git init -b main
git add .
git commit -m "Initialize Awesome EDS research hub"
git remote add origin https://github.com/YOUR-ACCOUNT/awesome-eds.git
git push -u origin main
```

Replace `YOUR-ACCOUNT` and repository name if needed. Authenticate using your normal GitHub method; never place tokens in files or chat.

## Native GitHub Wiki

1. In repository Settings → Features, enable Wikis. Keep "Restrict editing to collaborators only" enabled. Keep Issues enabled.
2. Open Wiki, create the first page (`Home`) and save it. This initializes the separate Wiki Git repository.
3. From the main repository directory, clone the Wiki and copy the reviewed pages:

```sh
git clone https://github.com/YOUR-ACCOUNT/awesome-eds.wiki.git ../awesome-eds-wiki
cp -a wiki/. ../awesome-eds-wiki/
git -C ../awesome-eds-wiki add .
git -C ../awesome-eds-wiki commit -m "Publish reviewed starter research index"
git -C ../awesome-eds-wiki push
```

4. Open `https://github.com/YOUR-ACCOUNT/awesome-eds/wiki`, check Home, sidebar, tables, anchor links, diagrams, footer and mobile view. The Wiki renderer and repository file browser differ. If a relative image does not render, use an appropriate stable raw image URL from the Wiki repository after checking it publicly. No live GitHub rendering has been verified in this starter.
5. In the README optionally add a direct Wiki link with the actual owner/name. The initial README intentionally uses relative source links so it can work before deployment.

GitHub documentation: [Add or edit Wiki pages](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages), [Wiki access permissions](https://docs.github.com/en/communities/documenting-your-project-with-wikis/changing-access-permissions-for-wikis).

## Maintain

Enable branch rules for main where supported: require PRs, CI checks, appropriate reviews and prevent unauthorized force pushes. Keep Wiki direct editing restricted; treat main `wiki/` as source of truth. Publish only from a reviewed commit. Check for Wiki-only changes before copying; reconcile them in the source repository. Copying does not delete old Wiki files; remove intentionally retired pages after review rather than blanket deletion. Do not embed personal access tokens or enable auto-publishing from unreviewed changes.

Run `python tools/build.py` to update generated tables and CSV. Install Pillow and run `python tools/render_visuals.py` after modifying catalog counts. Run `python tools/build.py --check` and `python tools/check_wiki.py` before opening a PR. CI checks structure and internal links, not scientific accuracy or live external link reachability. Review new records and figures manually.

## Launch checklist

- Confirm name, license and disclaimer.
- Appoint maintainers and establish a safe conduct-reporting route before inviting contributors.
- Recruit independent scientific/methods reviewers and clinician reviewers before assigning formal ratings.
- Verify bibliographic metadata and integrity notes; leave unassessed records U.
- Publish main repo and Wiki, verify navigation and images.
- Enable Issues and review requirements, label submissions, set initial priorities.
