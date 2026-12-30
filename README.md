# No Shorts

[Polski](README.pl.md) | English

A tiny Chrome extension (Manifest V3) that removes YouTube Shorts from your experience. Part of [SafeNest](https://github.com/safenest-oss), a collection of small open source tools that make the Internet safer for children.

## Features

- Hides Shorts shelves and individual Shorts on the home page, subscriptions, search results and recommendations
- Removes the "Shorts" entry from the sidebar and the mini guide (the collapsed sidebar)
- Hides the "Shorts" tab on channel pages and the "Shorts" filter chip
- Redirects `youtube.com/shorts/<ID>` links to the regular player (`/watch?v=<ID>`)
- Sends `youtube.com/shorts/` (no ID) to the home page, so YouTube cannot pick a Short for you

No tracking, no network requests, no special permissions. The extension only runs on `youtube.com`.

**It works on a computer, not on a phone.** Chrome on Android and iPhone does not support extensions. For phones, see [Limit Shorts on phones](docs/youtube-shorts-limit.md).

## Installation

**Easiest:** install from the [Chrome Web Store](https://chromewebstore.google.com/detail/no-shorts/mdfcjmongbnjhgmaigbeohlkekepkohp) and click **Add to Chrome**. We have tested it only in Google Chrome on a computer. Edge, Brave and Opera are built on the same engine, so it may work there too, but we have not checked.

Prefer to install it manually (for example from source)? It takes about a minute, see below.

### 1. Get the files

- **Easiest (no technical knowledge needed):** download `no-shorts-vX.Y.Z.zip` from the [latest release](https://github.com/safenest-oss/no-shorts/releases/latest), unzip it and open `START-HERE.html` (English) or `START-TUTAJ.html` (Polish) for a step-by-step guide. The `no-shorts` folder inside is the extension.
- **From source:** click the green **Code** button, then **Download ZIP**, or run `git clone https://github.com/safenest-oss/no-shorts.git`

### 2. Load it into Chrome

1. Open a new tab and go to `chrome://extensions`
2. Turn on **Developer mode** (switch in the top right corner)
3. Click **Load unpacked**
4. Select the `no-shorts` folder (the one containing `manifest.json`) and confirm
5. "No Shorts" appears on the list of extensions. Optionally pin it with the puzzle icon in the toolbar

> Chrome may show a "Disable developer mode extensions" notice when you restart the browser. Choose to keep the extension. This message does not appear when you install from the Chrome Web Store.

### 3. Updating

Download the new version, replace the folder contents, then click the reload icon on the extension's card in `chrome://extensions`.

### Installing for a child (parents)

**Manual installation does not work on a Chrome profile supervised with Google Family Link.** In our test Developer mode is locked there, and supervised profiles can only add extensions from the Chrome Web Store. For a child's profile, install from the [Chrome Web Store](https://chromewebstore.google.com/detail/no-shorts/mdfcjmongbnjhgmaigbeohlkekepkohp). Tested on supervised profiles: the child taps **Ask a parent** and you approve with your password. Keep the Family Link setting **Extensions** (Controls → Google Chrome and web → Advanced settings) turned off, otherwise the child can add extensions without asking. **Limit:** a supervised child can still remove or disable the extension without a password, because Google does not require parent approval for removal. Removing it means re-adding needs your approval again. Ideas to lock it are tracked in the [issues](../../issues).

**On phones** (no extensions in the YouTube app or mobile Chrome), use YouTube's Shorts time limit in Family Link: see [Limit Shorts on phones](docs/youtube-shorts-limit.md).

A regular extension can also be switched off by a child who has full control of the profile, so it works best together with supervision and a conversation about why you use it.

## Safari on a Mac (manual, temporary)

Releases newer than v1.0.3 include `no-shorts-safari-vX.Y.Z.zip`. Download it from the [latest release](https://github.com/safenest-oss/no-shorts/releases/latest), unzip it and open `START-HERE.html`.

**This is not permanent protection:** Safari removes a manually added extension after some time (in our test it survived closing Safari but was gone two days later). It needs a recent Safari on a Mac (not iPhone or iPad). For everyday use choose the Chrome Web Store version.

## How to check that it works

Open [youtube.com](https://www.youtube.com) and verify:

| Check | Expected result |
|---|---|
| Home page | No "Shorts" shelf between the videos |
| Left sidebar | No "Shorts" entry |
| Search for any popular topic | Results contain only regular videos, no Shorts row |
| Open a channel and look at its tabs | No "Shorts" tab |
| Paste a link like `youtube.com/shorts/<ID>` in the address bar | It opens as a normal video (`/watch?v=<ID>`) |
| Open `youtube.com/shorts/` without an ID | You land on the YouTube home page |

To compare, turn the extension off with the switch in `chrome://extensions` and reload YouTube: the Shorts come back. Turn it on again to block them.

If a Short slips through, see [Known limitations](#known-limitations).

## How it works

- `content.css` hides Shorts elements with selectors based on YouTube's custom elements and `/shorts/` links
- `content.js` redirects Shorts URLs. YouTube is a single-page app, so it listens to `yt-navigate-*` and `popstate` events in addition to the initial page load

## Known limitations

YouTube changes its markup regularly, so some selectors may stop working over time. If a Short slips through, please [open an issue](../../issues/new/choose) with the page where it appeared and, if you can, the element's tag name from DevTools.

The extension works in desktop browsers. It does not affect the YouTube mobile app, and the mobile site (`m.youtube.com`) is not fully covered ([#25](https://github.com/safenest-oss/no-shorts/issues/25)).

## Roadmap

- [ ] Popup with an on/off toggle and age profiles
- [ ] Allow-list for selected channels
- [ ] Firefox support
- [x] Publish to the Chrome Web Store (listing materials in [`store/LISTING.md`](store/LISTING.md))

## Contributing

Issues and pull requests are welcome. For selector fixes, just edit `content.css` and describe where the Short appeared. See the SafeNest [contributing guide](https://github.com/safenest-oss/.github/blob/main/CONTRIBUTING.md).

## Privacy

No data is collected. See the [privacy policy](PRIVACY.md).

## License

[MIT](LICENSE)
