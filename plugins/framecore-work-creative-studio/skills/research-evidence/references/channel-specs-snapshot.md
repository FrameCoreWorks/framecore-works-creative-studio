# Channel copy and format snapshot

Snapshot date: 2026-12-23.

Character limits and sizes for common placements, read on the snapshot date. Platforms change these without notice and placements crop differently, so every row is a working default, not a guarantee. The same values drive the [copy checker](../../copy-voice/scripts/pl_copy_check.py) (`--channel`) through [channel-limits.json](../../copy-voice/assets/channel-limits.json) and the [static compositor presets](../../static-graphic-design-creator/assets/static-render/presets.json).

## How to use it

- In Quick mode, reuse a row only when its exact placement/value was confirmed by the cited source within 90 days. Third-party estimates, conflicting values and unestablished limits remain provisional; check them when they materially affect the task. The document date does not verify every row.
- In Deep mode, for a paid campaign at final, or when the user names a placement, a rule or an ad policy not listed here, check the platform's current page. When a check finds a different value, use it and note it in the project.
- **Hard** means the platform refuses longer text; **visible** means longer text is cut behind "more" or truncated in a placement. Write the message to the visible length and use the rest for detail.

## Copy limits

| Channel and field | Visible | Hard | Source and confidence |
| --- | --- | --- | --- |
| Google Ads responsive search ad: headline (up to 15) | 30 | 30 | Google Ads Help "About responsive search ads": confirmed. Double-width characters count twice |
| Google Ads RSA: description (up to 4) | 90 | 90 | same: confirmed |
| Google Ads RSA: display path (2 fields) | 15 | 15 | same: confirmed |
| Meta (Facebook, Instagram) ad: primary text | about 125 | not established (Meta gives recommendations, not a limit) | Meta Ads Guide, Facebook feed image: 50 to 150 characters recommended (search excerpt of the page, which does not load without a sign-in); third-party guides see the cut at about 125 |
| Meta ad: headline | 27 | not established | Meta Ads Guide, Facebook feed image: 27 recommended (search excerpt); about 40 fits in some placements (third party) |
| Meta ad: description | about 27 to 30 | not established | third-party guides; not shown in every placement |
| LinkedIn single image ad: introductory text | 150 | 3,000 | LinkedIn Marketing Help: confirmed; the older help page still says 600, so stay under 600 when the text may be reused |
| LinkedIn single image ad: headline | 70 | 200 | LinkedIn Marketing Help: confirmed |
| LinkedIn single image ad: description | 100 | 300 | LinkedIn Marketing Help: confirmed; mostly shown on the Audience Network, where 70 is advised |
| TikTok in-feed ad: ad text | 100 (4 lines, then "See more") | 100 | TikTok ad help: 100 characters suggested so that "See more" does not cover the text, Chinese, Japanese and Korean count double; the limit differs by ad type (150 for some TopView captions). Non-Spark captions take no links, @ or hashtags |
| TikTok in-feed ad: account name | 20 (one line) | 20 | TikTok ad help: confirmed for Non-Spark ads; 10 in Chinese, Japanese and Korean |
| Search result title (SEO) | about 50 to 60 (about 600 px desktop) | none | Google: truncated to fit the device width, no fixed length; third-party pixel estimates |
| Meta description (SEO) | about 150 to 160 desktop, about 120 mobile | none | Google states snippets have no fixed length and may not use the meta description |
| Email subject line | about 40 to 50 (30 to 40 on phones) | none | common email practice; clients differ |
| Email preheader | about 40 to 100 | none | common email practice; clients differ |
| Allegro offer title | not established | 75 | Allegro developer news of 17 April 2025: maximum 75, minimum 12 characters with spaces and 3 words: confirmed |

## Image and video sizes

The static compositor's [presets](../../static-graphic-design-creator/assets/static-render/presets.json) hold the sizes with their own check date: feed 4:5 at 1080 × 1350, square 1080 × 1080, Stories and Reels 9:16 at 1080 × 1920, link and landscape 1.91:1 at 1200 × 628, LinkedIn square 1200 × 1200. On 2026-12-23 LinkedIn confirms 1200 × 628, 1200 × 1200 and, for mobile only, 4:5 at 720 × 900 without side borders; files up to 5 MB. Meta's Ads Guide names 4:5 at 1440 × 1800 for the Facebook feed and its help pages 1:1 for Instagram feed image ads (search excerpts), so export at the larger size when the source allows. The existing 9:16 presets reserve 14 % at the top, 35 % at the bottom and 6 % at each side which matches the 9:16 safe zone Meta Business Help gives for all its 9:16 placements (Meta's Ads Guide repeats 14, 35 and 6 %, search excerpt of 2026-12-23; checked 2026-10-25 in the platform caption specs (FrameCut: `skills/framecut/references/platform-caption-specs.md`)). Use the exact placement's current overlay/preview and CTA/caption configuration for a final; retain Unknown when it cannot be inspected.

## Sources read on 2026-12-23

- Google Ads Help, About responsive search ads: <https://support.google.com/google-ads/answer/7684791>
- LinkedIn Marketing Help, Single image ads advertising specifications: <https://www.linkedin.com/help/lms/answer/a426534/single-image-ads-advertising-specifications?lang=en>, and the shorter [business page](https://business.linkedin.com/advertise/ads/sponsored-content/single-image-ads-specs)
- TikTok, [auction in-feed ads](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) and [TopView](https://ads.tiktok.com/resources/help/article/tiktok-reservation-topview) (character counting)
- Google Search Central, [snippets](https://developers.google.com/search/docs/appearance/snippet) and [title links](https://developers.google.com/search/docs/appearance/title-link)
- Allegro developer news, title length: <https://developer.allegro.pl/news/zmienimy-minimalna-liczbe-znakow-i-slow-w-tytule-oferty-rjbbekBPohA>
- Meta Ads Guide, [Facebook feed image](https://www.facebook.com/business/ads-guide/update/image) and [Instagram Reels](https://www.facebook.com/business/ads-guide/update/image/instagram-reels): search excerpts only, the pages refuse automated reading
- Not found on a platform page: Meta description, e-mail subject and preheader lengths (common practice, kept from 2026-10-10)

## Video placement evidence

For a video, extend the project's delivery card, not this snapshot with guessed universal values: platform, organic/paid, exact placement, region/account constraints when relevant, source URL and check date; dimensions/aspect, duration, container/codec/FPS, cover/thumbnail crop, captions/sidecars, text/metadata and safe-area source. For each property distinguish requested, verified and Unknown. A new source supersedes only the placement it actually covers.

Primary entry points checked 2026-12-23: [YouTube upload encoding recommendations](https://support.google.com/youtube/answer/1722171) and [TikTok auction in-feed specifications](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads). The first is guidance, not account eligibility; the second distinguishes Spark/Non-Spark and safe areas affected by caption length, dimensions and added formats. TikTok Non-Spark video: at least 540 × 960 (9:16), 960 × 540 or 640 × 640, up to 10 minutes and 500 MB, at least 516 kbps. A square or vertical YouTube upload of up to three minutes is a Short ([YouTube Help](https://support.google.com/youtube/answer/15424877)). Recheck the applicable source at final. Do not generalize either to every short-video placement.

Use the [platform delivery card](../../delivery-documentation/references/production-and-delivery.md#platform-delivery-card). Preserve dated or Unknown status when a source is unavailable; successful file preparation does not establish platform submission or publication.
