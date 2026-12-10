# Meta pixel fix for student-web (10 Dec 2026)

For: Sumit (student-web / learn app). From: AllCoaching. Short version of P1 in `TRACKING-FIX-FOR-DEVELOPER.md`.

## The problem

Student sites send events into the **educator** Meta dataset `391186199904157` ("AllCoaching Pixel"). Every Purchase in that dataset since 13 Nov came from student sites (learn.allcoaching.in, skeducationpoint.allcoaching.in), not from educators buying plans. That breaks Meta ads for AllCoaching: Meta learns from student purchases and builds audiences full of students.

## The cause (one line)

Repo `allcoaching/allcoaching-student-web`, file `apps/learn/src/shared/analytics-ids.ts`:

```ts
export const META_PIXEL_ID = "391186199904157";   // educator dataset, wrong here
```

`setMetaIdentity()` in `apps/learn/src/shared/analytics.ts` calls `fbq('init', META_PIXEL_ID, fields)` when a student signs in. From that moment the educator pixel is registered on the page, so every later `fbq('track', …)` call (PageView, InitiateCheckout, Purchase) goes to the educator dataset too.

Seen in the live bundles on 10 Dec 2026: `fbq("init","391186199904157",…)` in the learn chunk `28vmvh83b-b5g.js` and in the academy chunk `4374-b9917559a7943322.js`.

The learn GTM container `GTM-K3C28Z7T` is fine: it initialises only `776849551172060` ("Allcoaching App" dataset).

## The fix

The fix is ready on the local branch `fix/student-meta-pixel-id` (not committed or pushed yet):

```ts
export const META_PIXEL_ID = "776849551172060";
```

After deploying to learn and every academy site:
1. Open a student site, sign in, and check in the console that `fbq.getState().pixels` lists only `776849551172060`, plus the academy's own pixel if it has one. It must never list `391186199904157`.
2. Use Meta **Test Events** or the Pixel Helper to check. **Do not send test purchases to production.**
3. Tell the owner the deploy date, so the educator dataset can be read again a week later.

Please confirm one thing: is `776849551172060` the intended student web dataset? It is the "Allcoaching App" dataset in Events Manager, and the learn GTM container already uses it.

## Already done on our side (10 Dec 2026)

- GTM-T3KFKD3G **version 51**: every Meta, Google Ads and X tag now has an exception. Tags do not fire unless the hostname is allcoaching.in, www.allcoaching.in or studio.allcoaching.in. Localhost previews and academies are blocked at the GTM level.
- The Meta block list already has learn.allcoaching.in and localhost.

## Optional (studio)

The studio (`allcoaching-educator-preact`, `index.html`) loads GTM-T3KFKD3G in local dev too. Since GTM v51 the ad tags no longer fire on localhost. Skipping the GTM snippet when `location.hostname` is `localhost` or `127.0.0.1` would still keep GA4 and Clarity clean.
