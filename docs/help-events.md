# Help-done events (GoatCounter)

The weekly report (`tools/goatcounter_report.py`, PR #30) lists every event under "Help-done taps". This table says what each name means, so the count can be read. Events carry only their name: no address, dates, passport or card text.

**Help done** means the reader got what they came for: a card shown to someone, a call, a place found, a plan finished. That is the number to watch. The other groups show what readers prepare and what spreads.

## Help done

| Event | When it is sent | Where |
|---|---|---|
| `show-card` | a Korean card opens full screen to show staff or a driver | cards, guides, trouble screens, food card |
| `ask-answer` | staff tap a Korean answer on an ask card | cards, food card |
| `speak` | "Play aloud" reads a Korean card | full-screen card |
| `own-card-show` | the reader's own food card is shown | My card |
| `copy-address` | the stay address is copied in Korean | the stay address box |
| `copy-place` | a saved place is copied. Only the event name is sent, never the place | My trip, places list |
| `copy/<page>` | a Korean sentence is copied | guides, cards |
| `near/<word>` | Naver Map opens with a Korean search word (pharmacy, police box…) | Help |
| `map/naver`, `map/kakao` | the stay address or a saved place opens in Naver Map or KakaoMap. Only the map's name is sent, never the place | My trip, a shared trip |
| `sos/find` | the SOS screen works out where the reader is | SOS |
| `sos/text` | a text to 119 or 112 is opened | SOS |
| `sos/call-<n>` | an SOS call button is tapped (112, 119, 1330) | SOS |
| `call/<n>` | a call button the site builds is tapped: public numbers only (1330, 112, 119, embassies), never a number the reader saved (after #56) | trouble screens, Help, Refused? |
| `go/<site>` | a link to a Korean government site is tapped, such as `go/k-eta.go.kr` or `go/e-arrivalcard.go.kr` (after #58) | entry guides, passport picker, K-ETA screens |
| `refused/<place>-<answer>` | Refused? gives its answer | Refused? |
| `arrival-helper` | the e-Arrival Card window is worked out from the landing time | K-ETA guide |
| `arrival-remind` | a calendar reminder for the moment the e-Arrival Card window opens is saved | K-ETA guide, My trip |
| `ready/done` | the Korea Ready check is finished | Korea Ready |
| `days/remind` | a calendar reminder is saved for a trip-day item | trip mode (home, My trip) |
| `entry/answer` | the reader picks a passport and gets the entry answer (after #55) | passport picker |
| `holidays/trip` | trip dates are set and the holidays inside are marked (after #55) | 2027 holidays |
| `holidays/ics` | the holiday calendar file is saved, once per visit (after #55) | 2027 holidays |

## Getting ready (saved for later)

| Event | When it is sent |
|---|---|
| `setup/<lang>/<number>/<phone>` | the reader picks their setup on the home screen (no Korean number, Korean SIM or resident; iPhone or Android) |
| `setup-guide/<number>/<phone>` | the same, picked on a guide |
| `save/<guide>` | a guide is saved to My trip |
| `addr-saved` | the stay address is saved |
| `place-added` | a place is added to My trip |
| `own-card-save` | the reader's own food card is saved |
| `ready/start` | the Korea Ready check is started |
| `persist` | the browser agrees to keep the saved trip data (after #48) |

## Finding the way (navigation)

| Event | When it is sent |
|---|---|
| `list/<situation>` | a situation tile on the home screen opens its guides |
| `cards/<group>` | a card group opens on the Korean cards screen |
| `fold/<part>` | a part of My trip is opened |

## Spreading (shares and the app)

| Event | When it is sent |
|---|---|
| `share/<page>` | the share button on a page |
| `share-trip` | My trip is sent to another phone (link or QR) |
| `ready/share` | the Korea Ready result picture is shared |
| `install` | the install prompt is accepted |
| `installed` | the browser reports the app was installed |
| `rate` | the Play rating button or toast is tapped (after #38) |

Where a visit came from is a different thing: see `ref-tags.md`.
