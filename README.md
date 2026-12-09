# Smart Shift Advisors — review draft

Static marketing site for Smart Shift Advisors, LLC, a single-member LLC in Lehi, Utah, owned by Trevor Hopkins. Five pages, no backend, no database, and no paid services. Nothing in this repository is deployed, and no domain is connected.

Open the pages through a local server so every link resolves:

```bash
python3 -m http.server 8080
```

Then visit `http://localhost:8080/`. Optional check before you publish:

```bash
python3 scripts/check_site.py
```

## Brand

Clean, warm, and plain-spoken. The mark is three offset bars: a shift.

| Role | Hex | Use |
| --- | --- | --- |
| Ink | `#152033` | Text, mark, footer |
| Paper | `#F3EFE6` | Page background |
| Card | `#FBFAF6` | Cards and forms |
| Copper | `#9A431F` | Buttons and links |
| Copper bright | `#C4622D` | Large accents |
| Pine | `#1F4F42` | Labels and the closing band |

The header logo is the mark plus the words “Smart Shift Advisors,” set in Fraunces. Standalone files:

- `assets/mark.svg` — icon
- `assets/wordmark.svg` — outlined wordmark, safe to use outside the site
- `assets/favicon.svg` and `assets/apple-touch.png`
- `assets/og-cover.png` — social preview, 1200×630

Fraunces and Source Sans 3 are under the SIL Open Font License. See `fonts/Fraunces-OFL.txt` and `fonts/SourceSans3-OFL.txt`.

## Fill these in before the site goes public

Search the repo for each token. Do not invent values.

| Token | Where it belongs |
| --- | --- |
| `[EMAIL]` | Footer, contact page, and the form note. Then add `"email"` to the LocalBusiness JSON-LD in each page head |
| `[PHONE]` | Footer and contact page. Add `telephone` to the JSON-LD when it is real |
| `[BOOKING LINK]` | Contact page scheduler box. Turn that box into a real link |
| `[PRICE TBD]` | Assessment, pilot/setup, and monthly support. Keep “Contact for pricing” until a number is chosen. These are not quotes |
| `[PLACEHOLDER: Trevor, add a first-person line only you would say.]` | About page. Rewrite the whole About story in your own voice. Do not name an employer unless you decide to. Remove the copper “Placeholder copy” note |
| `https://REPLACE-WITH-YOUR-DOMAIN.example` | Canonical URLs, Open Graph tags, JSON-LD, `sitemap.xml`, and `robots.txt`. Replace the origin only, with no trailing slash. For a project site, include the path: `https://username.github.io/repo-name` |
| Client stories | The home page block “Client stories coming soon.” Replace it only with real stories you have permission to share, or delete the section |
| Street address | Not listed. Add it to the visible footer and the JSON-LD `address` if you want one |
| Contact form | `contact/index.html` posts nowhere. `js/main.js` cancels submit and says so. Point the form at the real inbox or a form service. Remove the TODO notes |
| Review-draft chrome | The green bar at the top of every page, and the draft sentence in the footer |

The form does not store or send what a visitor types. There is no CNAME file in this repo on purpose.

## Publish on GitHub Pages

Use a user or organization site (`username.github.io`) or a custom domain so the site lives at the domain root. A project site also works, because links in this repo are relative. Do not enable Pages until the placeholders above are gone. If you must share a preview early, set every page’s robots meta tag to `noindex, nofollow`.

1. Push the branch you want to publish. GitHub Pages serves a branch you choose; `main` at the repository root is the usual choice. This site is already built. There is no build command.
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Choose the branch and the `/ (root)` folder. Save.
5. Wait until the Pages URL is live, then replace `https://REPLACE-WITH-YOUR-DOMAIN.example` with that URL if you are not using a custom domain yet.

`.nojekyll` is included so GitHub Pages serves the files as they are.

## Point a custom domain at GitHub Pages

Add the domain in the repository before you change DNS, and verify the domain in GitHub first. That avoids someone else hosting a site on a name you have not claimed. GitHub’s guide is [Managing a custom domain for your GitHub Pages site](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

1. **Settings → Pages → Custom domain.** Enter the domain and save. Publishing from a branch makes GitHub commit a `CNAME` file. Pull that commit before you keep editing.
2. At your DNS host, remove any default record that would fight the new ones. Do not use a wildcard such as `*.example.com`.
3. For an apex domain (`example.com`), create four `A` records and four `AAAA` records, all named `@`:

   | Type | Value |
   | --- | --- |
   | A | `185.199.108.153` |
   | A | `185.199.109.153` |
   | A | `185.199.110.153` |
   | A | `185.199.111.153` |
   | AAAA | `2606:50c0:8000::153` |
   | AAAA | `2606:50c0:8001::153` |
   | AAAA | `2606:50c0:8002::153` |
   | AAAA | `2606:50c0:8003::153` |

   If your DNS host supports `ALIAS` or `ANAME`, you can point the apex at `USERNAME.github.io` instead of the `A` / `AAAA` records.

4. For `www` (recommended alongside the apex), create a `CNAME` record for `www` pointing at `USERNAME.github.io`. Point it at the user or organization site, not at `*.pages.github.io`, and do not include a repository name.
5. Confirm with `dig example.com +noall +answer -t A` (and `AAAA`, and the `www` `CNAME`). DNS can take up to 24 hours.
6. Back in Pages, turn on **Enforce HTTPS** once GitHub offers it. That can also take up to 24 hours.
7. Replace `https://REPLACE-WITH-YOUR-DOMAIN.example` in this repo with the public origin, then push.

## Publish on Cloudflare Pages instead

Use GitHub Pages or Cloudflare Pages, not both, for the same domain.

1. In Cloudflare, create a **Pages** project and connect the Git repository.
2. Framework preset: **None**. Build command: empty. Build output directory: `/`.
3. Deploy. Cloudflare will give the project a `pages.dev` address.
4. When you are ready, open the project’s **Custom domains** and add the domain. If DNS is already on Cloudflare, accept the record it offers.
5. Replace `https://REPLACE-WITH-YOUR-DOMAIN.example` with the public origin. Do not add a GitHub `CNAME` file if Cloudflare is the host.
