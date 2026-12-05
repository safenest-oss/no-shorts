# No Shorts in Safari: testing on a Mac

English | [Polski](safari-test.pl.md)

This is a **test**, not a finished version. The first test in Safari on a Mac passed (December 2026: no Shorts in the menu and search). We have not checked a child's account or Screen Time yet. Plan: [#26](https://github.com/safenest-oss/no-shorts/issues/26).

A temporary extension is removed after some time. In our test it survived closing Safari but was gone two days later; a third-party source says the limit is 24 hours ([source](https://moderok.dev/blog/convert-chrome-extension-to-safari-web-extension/)), which we have not confirmed. It is not a way to protect a child permanently.

**Requirements:** a newer Safari with the **Add Temporary Extension** button (according to [this write-up](https://www.stefanvd.net/blog/2026/02/01/how-to-load-and-debug-safari-extensions-without-xcode/) it arrived in Safari 26). In our test, Safari 16.6 on macOS Big Sur offered no way to add a local extension. On such a Mac, use the [Chrome Web Store](https://chromewebstore.google.com/detail/no-shorts/mdfcjmongbnjhgmaigbeohlkekepkohp) version in Chrome.

## 1. Get the files

1. Download the [ZIP of the `develop` branch](https://github.com/safenest-oss/no-shorts/archive/refs/heads/develop.zip).
2. If Safari does not unzip it, double-click the file.
3. Note the folder that contains `manifest.json`.

## 2. First turn on the developer tools

Without this step you will not see the button that adds the extension.

1. Open Safari > **Settings** (⌘ ,).
2. Go to **Advanced**.
3. Tick **Show features for web developers**.

A new **Developer** pane appears in the settings window.

## 3. Add the extension

1. In the **Developer** pane tick **Allow unsigned extensions**. The Mac may ask for a password.
2. Click **Add Temporary Extension** and choose the folder with `manifest.json`.
3. In the **Extensions** pane, turn on **No Shorts**.
4. Open [youtube.com](https://www.youtube.com). When Safari asks about access (or after you click the extension icon next to the address bar), choose **Always Allow on This Website**.
5. Reload the page.

**Shorts stay visible until you grant this access.** Do not choose the highlighted **Allow for One Day** button, because the permission expires after a day. Access to **Every Website** is not needed.

Safari warns that the extension can read and alter the page, including data such as passwords. This describes what such access allows. No Shorts does not collect or send anything ([privacy](../PRIVACY.md)).

Missing an option? Write down the macOS and Safari versions and take a screenshot. Options may be locked on a child's account, which is a test result too.

If the child has a separate account on the Mac, run the test while signed in to that account.

## 4. Does it work

| No. | Check | Expected result |
|---|---|---|
| T1 | Home page | No "Shorts" shelf |
| T2 | Left menu, wide and collapsed | No "Shorts" entry |
| T3 | Search for a popular topic | No Shorts in the results |
| T4 | Any channel | No "Shorts" tab |
| T5 | Paste a `youtube.com/shorts/<ID>` address | Opens as a regular video (`/watch?v=<ID>`) |
| T6 | Browse YouTube for a few minutes without reloading | Shorts do not come back |
| T7 | Private window (after allowing the extension in private windows in settings) | Same as T1 and T5 |

To compare, turn No Shorts off and reload. The Shorts should come back.

## 5. Can a child turn it off

This part is optional. It only makes sense if the child has a child account set up on the Mac. Run it on that account, without quitting Safari:

| No. | Check |
|---|---|
| S1 | Before any change: can No Shorts be turned off without a password? |
| S2 | In **Screen Time**, turn on content restrictions and limit adult websites. Is the No Shorts switch now greyed out? |
| S3 | Does No Shorts still work with the restrictions on? |
| S4 | Can the child revoke access to YouTube in Safari > **Settings** > **Websites**, before and after turning on the restrictions? |

That restrictions lock the switch is only a hypothesis ([note from another extension's vendor](https://support.1blocker.com/en/articles/9313634-extensions-are-greyed-out-in-settings)). An App Store version may behave differently from a temporary one.

## 6. Clean up

Especially on a child's Mac:

1. Remove or turn off the temporary extension.
2. Untick **Allow unsigned extensions**.
3. Untick **Show features for web developers**.
4. Restore the previous Screen Time settings.

## 7. Report the result

Copy the table into a comment on [#26](https://github.com/safenest-oss/no-shorts/issues/26), one column per Mac. The issue is public: leave out children's names and blur personal data in screenshots.

```
| Test | Mac A (parent) | Mac B (child) | Mac C (child) |
|---|---|---|---|
| macOS / Safari |  |  |  |
| Adding the extension |  |  |  |
| T1 home page |  |  |  |
| T2 menu |  |  |  |
| T3 search |  |  |  |
| T4 channel |  |  |  |
| T5 redirect |  |  |  |
| T6 without reloading |  |  |  |
| T7 private window |  |  |  |
| S1 turn off without password |  |  |  |
| S2 switch greyed out |  |  |  |
| S3 works with restrictions |  |  |  |
| S4 revoking access |  |  |  |
```
