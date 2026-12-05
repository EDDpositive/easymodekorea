# Link tags (`?ref=`): which channel a visit came from

GoatCounter takes `?ref=` in the address as the referrer. Its script sends `location.search` with each visit. The counted page stays the canonical address, so page totals do not split, and search engines follow the canonical too.

Use one lowercase tag per channel, exactly as below, so the weekly report can add them up. Never put a name, email or anything personal in a tag. Do not tag links between pages of the site.

| Channel | Tag | Set by |
|---|---|---|
| Share button on a guide | `share` | automatic (`app.js`) |
| My trip: stay address and places, QR or link | `trip-share` | automatic (`saved.html`) |
| Won a Day result | `won-share` | automatic (`won/`) |
| Korea Ready share card | `ready-share` | to add once #41 is merged (same lines) |
| Food card "send" | `card-share` | to add once #32 is merged |
| Play listing "Website" field | `play` | Play Console, value in [store/listing.md](../store/listing.md) |
| Reddit or forum post and reply | `reddit` | whoever posts the link |
| Daily game lists (Dailies.games, DLES.gg, Playlin) | `dailies` | the listing form; new entries only |
| QR letter to a hotel or partner | `qr` | the letter's QR link |

The Play app needs no tag: its first page of each launch arrives with the referrer `android-app://com.easymodekorea.app`.

Reading referrers per channel needs the GoatCounter API token (operator step in the traffic roadmap). Until then the tags just wait in the data.
