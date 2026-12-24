# Guess Who sign-in: setup steps

Guess Who (play.html) asks everyone to sign in with Google. The first time, they
enter the group's invite code. After that they stay signed in on that phone.
The rest of the site stays open.

Everything here fits Firebase's free plan (Spark). Google sign-in is free, and
the copied photos use about 20 MB of the free 1 GB, plus a few hundred of the
free 20,000 writes a day. No card is needed.

## What's where in Firebase

| Firestore collection | What it holds | Who can see it |
|---|---|---|
| `members/{account id}` | Google name, email, the name picked for scores, the code used, join date | The player, and the organizer |
| `gwsecret/invite` | The invite code | Members (to send to friends) and the organizer |
| `gwadmins/{email}` | Who the organizer is (added by hand) | Only that person, about themselves |
| `gwblocked/{account id}` | People the organizer removed | The organizer |
| `gwbank/all` | The photo list with the name fixes | Members |
| `gwimg/{photo id}` | One small JPEG of each face | Members |
| `rooms/...` | Room games, Daily scores, all-time scores (same as before) | Members |

The rules are in `firestore.rules`.

## Steps, in this order

Do these in the Firebase console (console.firebase.google.com), project
**weha07boyoz-game**.

1. **Check your access.** Gear icon > Project settings > Users and permissions.
   Your role needs to be Owner or Editor. If it says Viewer, ask Sam to change it.
2. **Turn on Google sign-in.** Build > Authentication > Get started (if shown) >
   Sign-in method > Add new provider > Google > Enable. Pick your email as the
   support email, then Save.
3. **Allow the site.** Authentication > Settings > Authorized domains > Add domain:
   `weha07boyoz.com`. Add `www.weha07boyoz.com` too.
4. **Make yourself the organizer.** Firestore Database > Data > Start collection.
   Collection ID: `gwadmins`. Document ID: your Google email, all lowercase.
   Add one field, for example `name` = `Matt` (any text), then Save.
5. **Merge the pull request.** The site updates a minute or two later.
6. **Paste the new rules.** Firestore Database > Rules. Replace everything with
   the contents of `firestore.rules`, then Publish. Do this right after step 5:
   until the rules are in, new players can't join, and once they're in, the old
   page (before step 5) can't load the game.
7. **Join and make the code.** Open weha07boyoz.com/play.html, Sign in with Google,
   tap "Join as the organizer", pick your name, then tap "Members and invite code"
   at the bottom of the start screen. Tap "Make a new random code" (or type one).
8. **Copy the photos.** On the same page, on a computer on Wi-Fi, tap "Copy the
   photos". It takes a few minutes and says when it's done.
9. **Check it.** Play the Daily Challenge. The photos should look the same as before.
   Then the yearbook pages and guesswho-names.json can come out of the site (a
   separate change, see below).

## Sending the code

Members see "Send the invite code" on the start screen. It shares (or copies) a
message with the code and a link that fills it in. The code is never shown to
anyone who isn't signed in, because anyone who sees it can join.

## Removing someone

Members and invite code > Remove. They can't join again with that Google account.
If they know the code, make a new one. To undo a removal, delete their document
in `gwblocked` in the console.

## What's still public until the next change

- `images/pages/` (the full yearbook pages) and `guesswho-names.json` are still in
  the site's files, so anyone with a link can open them. They come out in a
  separate change once the copy is checked.
- Even after that, they stay in the repo's history on GitHub, because the repo is
  public. Clearing that is a separate decision (a private repo needs a paid GitHub
  plan to keep the site on GitHub Pages; moving hosting or rewriting history are the
  other options).
- Until the photos are copied (step 8), the game still loads the pages from the
  public files.

## Adding photos later

`play.html?dev` (organizer only) still saves new photos to the old list in
`rooms/game1/rounds`, which needs the yearbook pages in the site. Once the pages
are removed, adding photos needs a new upload screen.
