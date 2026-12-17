# 404 read, 17 Dec 2026

SEO Expert. GA4 property 313308193 via `tools/google_data.py`, pulled 17 Dec, data to 16 Dec. **Filter:** pageTitle contains "not found" (case-insensitive). That catches both the new 404 page ("Page not found | Hadi Photography London", served by the Worker at the missing URL with status 404) and the old Showit 404 ("Page Not Found | London Elopement Photographer | Hadi Photography"). Live statuses checked with `curl -sI` today. The old Showit host (38.58.225.33) still answers for some paths and was checked read-only. Wayback was offline.

## Headline

**This is a real rise, and it started at the 3 Dec cutover, not with the 5 Dec fixes.** In the four weeks before cutover, 404 views ran at 0 to 6 a week. Since cutover there have been 58 views from 54 users. **About 33 of those views are people. The rest are bots probing old WordPress addresses on 3 to 5 Dec.** Two URLs matter:

1. **`/booking/`: 32 views from 32 new users, 4 to 16 Dec, between 1 and 6 every day.** 29 of them are UK iPhones in an in-app browser (Instagram, WhatsApp, Gmail and similar), with no referrer and no source, all landing directly on that URL. On the old WordPress, `/booking` sent people to `/contact` with a 301 (still visible on the old host today). That rule never made it into `_redirects`. A link Hadi uses outside the site, most likely the Instagram bio, a Business Profile booking link or a message template, points at it. **For a fortnight, everyone who tapped "book" in that place has been told "That page has moved".** That is more people than organic search brought to the whole site in the same period.
2. **`/thank-you`: 1 view on 12 Dec, referred by portal.dubsado.com.** This was a real Showit page titled "Thank You". The Dubsado contact form sends people there after they submit (portal.dubsado.com has referred it 2 to 4 times a month since March). The rebuild has no such page, so **every enquiry since 3 Dec ends on the 404.** **Someone submitted the Dubsado form on 12 Dec. Hadi should check Dubsado for that enquiry today.**

## Weekly 404 views (GA4, all countries)

| ISO week | Old Showit 404 | New 404 | Site views that week |
|---|---|---|---|
| 44 (26 Oct) | 1 | 0 | 77 |
| 45 (2 Nov) | 6 | 0 | 80 |
| 46 (9 Nov) | 0 | 0 | 44 |
| 47 (16 Nov) | 1 | 0 | 75 |
| 48 (23 Nov) | 0 | 0 | 71 |
| 49 (30 Nov, cutover 3 Dec) | 6 | 26 | 262 |
| 50 (7 Dec) | 0 | 23 | 175 |
| 51 (14 to 16 Dec, 3 days) | 0 | 9 | 69 |

Weeks 50 and 51 are almost entirely `/booking/`.

## Missing URLs, last 28 days, ranked

| Path | Views | Who | Live now | Cause | Fix |
|---|---|---|---|---|---|
| `/booking/` | 32 | People: UK, iOS in-app browser, direct | 404 (with and without the slash) | Old WordPress redirect not carried over; the link sits outside the site | **Redirect rule** |
| `/thank-you` | 1 | Person: Dubsado form submit | 404 (both) | Showit page not rebuilt | **Restore the page** |
| `/wp-json/oembed/...`, `/wp-json/wp/v2/...` | 12 | Bots: headless Chrome from Singapore, US, Vietnam, Venezuela, Indonesia, 4 to 5 Dec | 404 | Old WordPress API | Ignore |
| `/blog/*/feed`, `/blog/category/portraits/feed` | 3 | Bots: Singapore | 404 | Old WordPress feeds | Ignore (optional rule below) |
| `/wp-admin/`, `/wp-admin/*.php` | 4 | UK desktop Safari, 3 and 5 Dec; probably Hadi checking | 404 | Old WordPress admin | Ignore |
| `/how-to-use-lightroom-presets-in-adobe-photoshop/` | 2 | Bots: Colombia, Singapore, 4 Dec | 301 to the /blog/ post (200) | Already fixed by the 5 Dec root-slug rule | None |
| `/media-kit`, `/specific-service` | 3 | Bots: desktop Chrome in Singapore and the US | 404 (both) | No record on the old site (old host returns 403) | Ignore |
| `/404.html?page=...` | 6 | Old Showit search box and a Facebook link, 1 to 2 Dec | Gone with Showit | Before cutover | Ignore |

None of these paths is linked from our own pages: a grep of `rebuild/` for `/booking`, `/thank-you` and `/media-kit` found nothing.

GA4 notes. `pagePath` drops the query string, so the oembed rows were read from `pagePathPlusQueryString`. A link to `/booking` without the slash would also show up separately; none did. The `/booking/` rows come from new users only, with no referrer, which is exactly how in-app browsers look. GA4 cannot tell which app they came from.

## Tag and asset check

`404.html` loads the GA tag once (one `gtag config`), so views are not counted twice. The Worker's `not_found_handling: "404-page"` also serves `404.html` for missing images and CSS. Those are loaded as assets, so their scripts never run and they never reach GA4. No asset path (.jpg, .css, .js) appears among the 404 rows.

## Rules to add (`rebuild/_redirects`, Jodie applies)

```
/booking /contact 301
```
One line covers both forms. The Worker's `oldAddress()` strips the trailing slash from `/booking/` and follows the rule in a single hop. After deploying, check: `curl -sI https://www.hadiphotographylondon.com/booking/` should return 301 to `/contact`.

Optional, low value, only if feed readers keep coming:
```
/blog/:slug/feed /blog/:slug/ 301
```

**`/thank-you` is not a redirect job.** Sending a person who has just enquired to `/contact` would read as if the form had failed. There are two ways to fix it:
- **Interim:** today, Hadi changes the Dubsado form's after-submit setting to Dubsado's own confirmation message.
- **Proper:** restore `/thank-you` as a noindex page. Its text is customer-facing copy, so it goes through the Copywriter.

**Hadi, also:** find out where the `/booking` link lives (Instagram bio, Business Profile booking link, saved replies) and confirm it. Once the redirect is in, it works wherever the link is. Pointing the link straight at `/contact` saves the hop.
