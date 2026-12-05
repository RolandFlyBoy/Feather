# Changelog

Releases are tags (`vX.Y.Z`) published to PyPI by `.github/workflows/publish.yml`
(trusted publishing, no tokens). See "Releasing" in CLAUDE.md.

0.9.6, 0.9.7 and 0.9.8 are documented below but were never uploaded to PyPI.
They were milestones on the way to 0.9.9, which contains all of their changes
and is the first release after 0.9.5. Upgrading from 0.9.5 means reading all
four sections, and `pip install feather-framework==0.9.7` will not resolve.

## Unreleased

## 0.9.44 (2026-12-05): toasts stack

- **Two toasts at once no longer sit on top of each other.** Every toast was
  `position: fixed` at the same spot, so an "added" toast and a "Connected"
  toast shown together overlapped. `#toast-container` now holds the place on
  screen and stacks its toasts in a column, newest at the bottom
  (`components/toast.html`). A project that styles `.toast` itself should
  move `position`, `bottom`, `left` and `transform` to `#toast-container` and
  make it `display: flex; flex-direction: column`.
- **A toast fades out with a class (`.toast.is-leaving`)** instead of inline
  styles, and is removed when its fade ends. With reduced motion it neither
  slides nor fades. A `warning` type joins success, error and info.
- **The scaffolded admin pages show a redirect's toast once.** They rendered
  a second `#toast-container` and a second `pending-toast-data`, and
  `admin.js` showed the pending toast as well as `toast.js`, so it appeared
  twice in the same place. `base.html` and `toast.js` now do it alone, and
  `toast.js` removes the pending toast's data once shown. An existing project
  can delete the toast container and `pending-toast-data` from
  `pages/admin/base.html` and `initPendingToast` from `static/js/admin.js`.

## 0.9.43 (2026-11-03): Feather owns the admin's styles

- **The admin shell's styles belong to Feather.** They were scaffolded into
  `static/css/app.css`, which the project owns, while the admin markup that
  needs them was scaffolded beside it; customise or regenerate `app.css` and
  the markup kept classes nothing defined. They now live in
  `feather/templates/styles/admin.css` in the installed package, and a new
  `app.css` imports them through `.feather-templates` (the link every build
  already uses for the framework's templates). A project overrides any of
  them by writing the same selector in `app.css`; it can no longer delete
  them by accident. An existing project keeps its copied rules and needs no
  change; to switch, replace the admin section of `app.css` with
  `@import "../../.feather-templates/styles/admin.css";` after the `ui.css`
  import. `feather new` now creates the `.feather-templates` link as well
  (`feather dev` and `feather build` already did), so a fresh project's
  `npm run build` works straight away; a build without the link now fails
  with "Can't resolve '../../.feather-templates/styles/admin.css'" instead of
  quietly shipping CSS without the framework components' classes.
- **Icons have a size without CSS.** Every `<svg>` in the scaffold and the
  framework templates has `width` and `height` attributes matching its CSS
  size. A missing rule used to leave the sidebar's feather logo, which has
  only a `viewBox`, at its natural size: the width of the page.
- **`feather check` warns (`admin-styles-missing`)** when templates use the
  admin shell's classes and `app.css` neither imports Feather's admin styles
  nor defines them.
- **Two dark-mode regressions from 0.9.42's admin restyle.** The backdrops
  behind the mobile drawer, the confirm dialog and the New Tenant form were
  the ink at 60%, and the ink is near-white in dark mode, so they lit the
  page up instead of dimming it; they are black at 45%, as `.ui-dialog`'s is.
  And a switch that was on showed a white knob on the accent, which is
  near-white in dark mode too; the knob is now `accent-ink` when on.
- **`feather dev --no-vite` serves styled pages.** The scaffolded templates
  chose between the Vite dev server and the built assets on `config.DEBUG`
  alone, so with `--no-vite` every page pointed at a dev server that wasn't
  running and rendered unstyled. They test `feather_vite` instead, a new
  template variable that is true in debug unless Vite is turned off
  (`--no-vite`, `FEATHER_VITE=0`). An existing project can make the same
  swap in `base.html` and the pages that load scripts from
  `localhost:5173`.
- **Suspending a user or a tenant asks first.** The status switches on the
  user and tenant pages posted as soon as they were flipped; they now carry
  `hx-confirm`. The shared confirm handler in `app.js` flips a switch back
  when the question is cancelled, since a checkbox has already changed by the
  time it asks.
- **The tenant page's status badge follows the switch.** Toggling a tenant
  re-rendered only the switch; the response now also updates the badge
  out-of-band (`partials/admin/tenant_status_badge.html`), as the user page
  already did.

## 0.9.42 (2026-10-30): the admin takes the app's look

- **The scaffolded admin takes the app's own look.** Its styles in
  `static/css/app.css` are built on the design tokens in `ui.css` (bg,
  surface, ink, line, accent and the status colours) instead of fixed greys,
  black and navy, so the admin matches the rest of the app and its dark mode
  follows the tokens' dark values. The sidebar icons are in the ink, not a
  pale grey, and the current page's icon in the accent; the current page has
  the accent's soft tint behind it; cards have a hairline border on the
  app's background; the stat and card icons sit on a soft tint of the accent
  or of their status colour; badges, buttons, inputs, dropdowns, the confirm
  dialog and the spinner use the tokens too.
- **Dark mode without the override list.** About 120 `.dark` rules with
  fixed slate colours are gone. Status text (warnings, errors, Active) is
  lightened in dark mode, where `success`, `warn` and `danger` are too dim to
  read on a dark tint; an app that defines `--color-good`, `--color-caution`
  and `--color-bad` gets those instead.
- **The admin templates use token utilities** (`text-ink-2`, `bg-surface`,
  `border-line`, `admin-card`, `admin-badge-*`, `admin-card-icon-*`) in place
  of `text-gray-*`, `bg-white` and `bg-black`. Admin pages an app writes
  itself with Tailwind's greys are mapped to the tokens inside
  `.admin-content`, in both themes.
- **The user growth chart** draws in the accent and the page's font (it fell
  back to a serif), and redraws when the theme is switched.
- `--color-navy` is no longer defined; nothing in the scaffold uses it.

These are scaffold files: new projects get them, and an existing project
can copy `app.css`'s admin section, the admin templates and
`static/js/admin-chart.js` from a new scaffold.

## 0.9.41 (2026-10-29): the sign-in email's text is replaceable

- **`email_link.code_email_text(code, name, minutes)`** returns the
  plain-text part of the sign-in email sent through Resend, as
  `code_email_html` already did for the HTML part. `send_code` looks both
  up at call time, so an app replaces either by assigning
  `email_link.code_email_text = ...` (documented under "Setup: email" in
  Authentication). Before this the text was built inside `send_code` and
  could only be changed by forking it.
- **Shorter wording in both parts:** "It works once and expires in N
  minutes. If you didn't ask to sign in, ignore this email." The subject,
  the relay payload and the behaviour are unchanged.

## 0.9.40 (2026-10-29): a centred sign-in card

- **The email sign-in card centres its heading and intro.** `.fsi-title`
  and `.fsi-text` in `auth/email_sign_in.html` are `text-align: center`,
  so the email form, the code step and the expired or too-many-tries step
  all match the centred code boxes. Labels, inputs, the button and the
  "Send a new code" / "Use a different email" row are unchanged, as are
  the markup and class names `sign-in-code.js` relies on. The intro also
  takes `overflow-wrap: anywhere`: a long email address in the code step
  wrapped nowhere and pushed past the card on a phone.

## 0.9.39 (2026-10-28): islands mount once, dialogs survive a drag

- **An island mounts once.** `island()` mounts matching elements as soon as
  an island is registered, and `Feather.init()` mounted every
  `[data-island]` again on `DOMContentLoaded` without checking. Island
  scripts are ES modules, which run before `DOMContentLoaded`, so in the
  usual order every island was mounted twice: `init()` ran twice (doubling
  listeners, timers and requests) and each `data-action` fired twice per
  click. `init()` now skips elements already mounted.

- **Dialogs and the lightbox stay open at the end of a drag.** They closed
  on any click whose target was the overlay itself, which is how a backdrop
  click is reported, but a click whose press and release land on different
  elements is reported on their nearest common ancestor. Pressing inside the
  content and releasing over the backdrop (dragging a slider, selecting
  text, panning a map or panorama) therefore closed the dialog. An overlay
  now closes only when the press and the release are both on the backdrop
  (for the lightbox, its frame counts as backdrop). Escape and the close
  buttons are unchanged.

## 0.9.38 (2026-10-24): secrets from the hosting platform's key service

- **Secrets a platform hands the app as files are environment variables.**
  When `APPENTIC_SECRETS_DIR` names a folder, each file in it whose name is a
  variable's (`ANTHROPIC_API_KEY`) is loaded into the environment before
  config is read, and wins over a variable of the same name. Appentic's Key
  service fetches a service's secrets into a memory-backed folder before the
  app starts, so an API key kept there reads like any other setting, with no
  code change. Links out of the folder are never followed.

## 0.9.37 (2026-10-22): Pillow 13, a fresh OS trust store, Vite 7.3.7

- **The `pdf` extra requires `pillow>=13.0.0`.** Pillow is WeasyPrint's image
  decoder, and 13.0 fixes some thirty advisories, among them heap overflows in
  the TIFF and JPEG decoders and argument injection into Ghostscript for EPS
  files. Any image a user can put into a rendered PDF reaches them.
  `feather security-check` fails an older Pillow.
- **The generated Dockerfile installs `ca-certificates`,** which upgrades the
  OS trust store past the compromised eMudhra roots even when the cached
  `python:3.11-slim` base predates Debian's fix. Python's `ssl` module, `curl`
  and libpq read that store rather than certifi's.
- **The scaffold asks for `vite@^7.3.7`.** 7.3.7 fixes two dev-server
  advisories (CVE-2026-112945, CVE-2026-112946) and the launch-editor command
  injections on Windows (CVE-2026-112942 to 112944). An existing app updates
  its lockfile with `npm install vite@^7.3.7`.

## 0.9.36 (2026-10-21): certifi without the compromised eMudhra roots

- **Feather now requires `certifi>=2026.10.19`.** Eight eMudhra intermediate
  CA keys were compromised, so anyone could forge a certificate chaining to
  emSign ECC Root CA - G3 or AAA Certificate Services. certifi 2026.10.19
  drops them, and `requests`, `urllib3` and Authlib's HTTP calls all trust
  certifi's bundle. Upgrading Feather now upgrades certifi with it.
  https://blog.cloudflare.com/emudhra-certificate-compromise/
- **`feather security-check` fails an older certifi.** It joins the other
  dependency floors, and the fix is `pip install --upgrade 'certifi>=2026.10.19'`.

## 0.9.35 (2026-10-17): the worker's banner hides the Redis password

- **`feather worker` no longer prints the Redis password.** Its start-up
  banner showed `REDIS_URL` in full, so on a host that collects the worker's
  output (Appentic, any container platform) the password sat in the log. It
  now reads `redis://:***@host:6379/0`. Anyone who could read those logs may
  have seen it: rotate the password if that matters to you.

## 0.9.34 (2026-10-03): each test starts with empty tables

- **Each test starts with empty tables.** The scaffold's database
  `tests/conftest.py` clears every table after each test, so fixtures that
  create the same user (the admin tests' `admin@test.com` and your own) no
  longer fail on a unique constraint the second time. Existing apps can copy
  the `_empty_tables` fixture from a freshly scaffolded app.

## 0.9.33 (2026-09-29): no compatibility code

Feather is pre-1.0 and every shim kept for an older release is gone. Each one
is now the only behaviour:

- **Discovery is always strict.** `FEATHER_LENIENT_DISCOVERY` no longer
  exists; a module under `models/`, `services/` or `routes/` that fails to
  import stops startup.
- **Logout is POST only.** `GET /auth/logout` answers 405.
- **JSON is the job serializer by default** on RQ. Set
  `JOB_SERIALIZER=pickle` only if a job argument cannot be JSON-encoded.
- **Removed:** `feather worker --simple-worker` (use `--simple`), the
  `_queue_instance`, `_cache_instance` and `_rate_limiter` module attributes
  (use `get_queue()`, `get_cache()`, `get_rate_limiter()`), the one-time
  honouring of a Google refresh token kept in the session, and
  `feather.core.config._parse_trusted_hosts` (use `parse_trusted_hosts`).
- **One health check.** New apps get `/health` only; the scaffold no longer
  writes `routes/api/health.py`, and `routes/api/me.py` holds the `/api/me`
  example.

## 0.9.32 (2026-09-29): sign in with a code, not a link

Email sign-in sends a six-digit code instead of a link. A link signs in
whoever opens it, so a forwarded, intercepted or
scanned email signed someone else in; a code works only in the browser that
asked for it.

- **A six-digit code.** It works once, lasts `SIGN_IN_CODE_MINUTES` (15), and
  stops working after five wrong tries. The browser's session holds a keyed
  hash of it (never the code), the address and the expiry; the tries and
  "works once" are counted in the cache as well, so replaying an old cookie
  buys nothing. **Send a new code** replaces it.
- **A box per digit, and no button.** The code page signs in as soon as the
  last digit is typed, the code is pasted, or a phone fills it in from the
  email (`autocomplete="one-time-code"`), through
  `/feather-static/sign-in-code.js`. Without JavaScript it is one field and a
  button.
- **The email carries only the code**, large and centred, and no link.
- **Links are gone.** `GET /auth/email/verify` no longer answers; nothing signs
  in from a link.
- **Avatars without a picture show an initial.** Someone who signs in by email
  has no picture, and the scaffold's fallback was an image from ui-avatars.com,
  which the content security policy blocks, so a broken image showed. A new
  `components/avatar.html` draws the picture when there is one and the first
  letter of the name or address otherwise; the admin pages, the header and the
  home page use it. `AdminService.fallback_avatar` is gone
  (`AdminService.initial` gives the letter).

Upgrade notes

- Bump the pin. Apps using the framework template need nothing else.
- `SIGN_IN_LINK_MINUTES` is now `SIGN_IN_CODE_MINUTES`.
- An app with its own `templates/auth/email_sign_in.html` must follow the new
  states: `form`, `code` (the code form, posting `code` to
  `email_auth.verify_post`) and `expired` (with `reason`: "expired" or
  "attempts"). The `sent`, `confirm` and `invalid` states are gone.
- `send_link`, `make_link` and `read_token` are gone; a relay now receives
  `{"email", "code", "app_name", "minutes"}` instead of a link.
- Existing apps: add `"email_auth.resend"` to the rate-limited endpoints in
  `rate_limits.py`, next to `"email_auth.login_post"`.
- Existing apps: replace each `fallback_avatar(user)` image in
  `templates/partials/admin/users_table.html`, `templates/pages/admin/user_detail.html`
  and the admin header with `{{ avatar(user) }}` from `components/avatar.html`,
  and drop `fallback_avatar` from `routes/pages/admin.py` and
  `services/admin_service.py`.

## 0.9.31 (2026-09-26): health checks outside the rate limit

Found on Appentic, where every Feather app dropped out of rotation about an
hour after each deploy. Upgrading from 0.9.30 is a pin bump plus one line in an
existing app's `rate_limits.py`.

- **Health checks never count against the rate limit.** The scaffold's
  `rate_limits.py` exempted only static files, so `/health`, `/health/live`
  and `/health/ready` spent the default 600 requests an hour per address. A
  platform probing readiness every 5 seconds sends 720 an hour from one
  address, so about an hour after each deploy the app answered its own check
  with 429 and was taken out of rotation. Existing apps: add
  `"health.health_check", "health.liveness_check", "health.readiness_check"`
  to `EXEMPT_ENDPOINTS` in `rate_limits.py`.

## 0.9.30 (2026-09-25): faster image builds

Found timing deploys of the Kanban tutorial app on Appentic, where a one-line
template change took two and a half minutes to build. Upgrading from 0.9.29 is
a pin bump; the scaffold changes reach new apps, and the notes say what an
existing app copies by hand.

- **The frontend build no longer waits for the Python base stage.** It copied
  Feather's own templates (which Tailwind scans) out of `base`, so `vite build`
  waited for the system packages and the framework install: 43 s idle in a cold
  build. A new `feather-templates` stage installs the pinned framework alone,
  `--no-deps`, and the frontend stage copies from it, so it builds alongside
  `base`. Existing apps: add the stage from a new app's Dockerfile and change
  the frontend stage's `COPY --from=base` to `COPY --from=feather-templates`.
- **`vite build` minifies with esbuild.** Terser took 2.8 times as long for
  output about a tenth smaller (the lazy ECharts chunk is most of the work);
  `esbuild.keepNames` keeps function and class names as terser's
  `keep_fnames`/`keep_classnames` did. `terser` leaves the scaffold's
  devDependencies. Existing apps: replace `minify: "terser"` and
  `terserOptions` in `vite.config.js` with `minify: "esbuild"` and a top-level
  `esbuild: { keepNames: true }`.
- **`logs/` is made before the code is copied** in the web and worker stages,
  so a build cache keeps that step instead of rerunning it on every change.

## 0.9.29 (2026-09-25): lessons from building the Kanban tutorial on Appentic

Found building part 4 of the tutorial ("Personal Kanban") with email sign-in
and deploying it to Appentic. Upgrading from 0.9.28 is a pin bump; the
scaffold changes reach new apps, and the notes say what an existing app copies
by hand.

- **The `postgres` extra installs psycopg 3 as well as psycopg2.** A
  `postgresql+psycopg://` `DATABASE_URL` (what Appentic, and SQLAlchemy 2's own
  docs, hand out) failed the first deploy's `feather db upgrade` with
  `No module named 'psycopg'`. Existing apps: bump the pin and reinstall.
- **The first migration creates the circular foreign keys.** The scaffold's
  `users` and `accounts` point at each other, one side `use_alter=True`.
  Autogenerate rendered that key inside `op.create_table`, where SQLAlchemy
  leaves a `use_alter` key out, so neither key was ever created, and the next
  `feather db migrate` added both inside an unrelated change. The new
  `feather.db.migrations.process_revision_directives` moves such keys into
  `op.create_foreign_key` after the tables (and drops them first on the way
  down); new apps' `migrations/env.py` passes it to `context.configure`.
  SQLite, which cannot add a constraint to an existing table, is unchanged.
  Existing apps: add the import and the keyword argument to `env.py`. An app
  whose database already lacks the keys gets them from its next migration.
- **A `NotFoundError` raised under a page route renders the 404 page.** It
  returned the JSON error body to the browser, so a service that raised it for
  a missing or someone else's record showed JSON in place of a page. Only a
  request that accepts HTML gets the page (browsers do); API routes, htmx
  requests and clients that ask for JSON, or send no Accept header, still get
  JSON.
- **The confirm and prompt modals have a close button**, as the house rules
  require of every modal, and the prompt's click handling uses `closest()`,
  so a click on the icon inside a button counts as that button.
- **Dialogs are centred** (new apps: `.ui-dialog` gains `m-auto` in
  `static/css/ui.css`). Tailwind's preflight zeroes every margin, including the
  auto margins that centre a modal `<dialog>`, so every foundation dialog
  opened in the top-left corner.
- **ECharts loads only on a page with a chart** (new apps). `vendor.js` put
  1.2 MB of charting code on every page for the admin analytics chart alone;
  it now imports ECharts as its own chunk when an element has `data-echarts`,
  and exposes `window.echartsReady`, a promise of the library. `vendor.js`
  drops from 1.24 MB to 64 KB. Existing apps: copy `vendor.js` and
  `admin-chart.js` from a new app and add `data-echarts` to
  `#user-growth-chart`.
- **The pending and suspended pages sign out through `/auth/logout`** (new
  apps). The scaffold's own `/account/logout` used `@login_only`, which
  `feather check` flags, and skipped clearing the session, so the remember-me
  cookie signed the person straight back in. The route is gone.
- **`APP_NAME` is in every new app's config**, from the project name ("my-shop"
  becomes "My Shop"). Sign-in emails said "Sign in to the app" without it, and
  the admin sidebar now shows it instead of "Feather".
- **The Docker image installs fonts** (`fonts-inter`, `fonts-dejavu-core`).
  The slim base image has none, so a PDF rendered in production had no
  typeface for its text.
- **Docs.** PDF generation builds its document from a template with a URL
  fetcher that refuses outside addresses (the old f-string example put user
  input straight into markup). File storage covers checking content, not just
  the extension, and serving private files through a route, with the
  `frame-ancestors 'self'` needed to show a PDF in an iframe. Routes cover
  registering template filters and error handlers on the `page` blueprint:
  `app.py` never runs under the test suite, and discovery skips modules whose
  name starts with an underscore. Tutorials 3 to 5 fix a card move that left
  a gap (the end-of-column query autoflushed the card into its new column
  first) and sign out by POST. Tutorial 4 escapes card titles in its PDF
  export and explains building it with email sign-in instead of Google.

## 0.9.28 (2026-09-21): a select that matches the form it is in

Upgrading from 0.9.27 is a pin bump. New apps only: an app already scaffolded
owns its `static/css/ui.css`, and takes these rules by hand.

- **`.ui-select` draws its own arrow.** It was styled exactly like `.ui-input`
  and left the browser to paint the chevron, so the one select on a form never
  matched the fields beside it: the browser's colour, the browser's size, and
  unchanged in dark mode. It now sets `appearance: none` and draws the arrow
  from `--ui-chevron`, a token with a light and a dark value. A list
  (`multiple`, or a `size` above one) keeps its normal padding and no arrow.
  A background image cannot read `--color-ink-3`, so retint `--ui-chevron`
  alongside the neutrals.
- **An invalid select turns red.** `.ui-field-error` styled `.ui-input` and
  `.ui-textarea`, and stopped there.

## 0.9.27 (2026-09-20): a UI foundation in every new app, and uploads that show

Upgrading from 0.9.26 is a pin bump. The foundation is new apps only; the
content policy change applies to every app on this version.

- **New apps start with a UI foundation**: `static/css/ui.css` holds the design
  tokens (colour, type, radius, spacing, and their dark mode values) as Tailwind
  `@theme` variables and the components built on them, `components/ui.html` has
  the macros, and `/feather-static/ui.js` the behaviours. Page shells,
  navigation, buttons, forms, an uploader with previews and drag and drop,
  cards, lists, tables that stack on a phone, galleries, an image lightbox,
  dialogs, notices, and empty, loading and error states. Set an app's look by
  editing the tokens, then compose the classes; AGENTS.md lists them, so an
  assistant builds with them instead of inventing a button.
- **A page can show the files it stores.** The default content policy blocked
  both an upload preview (`blob:`) and any image served from the app's own
  bucket, silently, which looked like a broken page rather than a policy. The
  defaults now allow `blob:` for images and media, and the app's storage host
  is added from `S3_PUBLIC_URL` or `S3_ENDPOINT`. `FEATHER_CSP_DIRECTIVES`
  still has the last word.

## 0.9.26 (2026-09-19): AGENTS.md carries the components and tests reference

Upgrading from 0.9.25 is a pin bump. New apps only.

- **New apps' AGENTS.md lists the components with their arguments, the
  `feather test` syntax for one file or one test, and the test fixture pattern
  that avoids `DetachedInstanceError`.** Coding assistants were reading
  framework source to find these, and guessing `feather test -k`, which isn't
  an option: it is `feather test -p tests/test_x.py -- -k name`. It also says
  plainly which components style themselves and which are starters to style
  with your own classes.

## 0.9.25 (2026-09-18): email sign-in finds its settings, and never logs a live link

Upgrading from 0.9.24 is a pin bump. Apps using email sign-in should take it.

- **Sign-in settings are read from the environment when config.py doesn't list
  them.** An app's config class names the keys it uses, and Feather's defaults
  for the rest never reached `app.config`, so a deployed app ignored the
  `SIGN_IN_RELAY_URL` and `SIGN_IN_RELAY_TOKEN` its host had set and sent no
  email. New apps also list both in config.py.
- **A sign-in link is never written to the log outside development and
  tests.** With no way to send email, 0.9.23 and 0.9.24 logged the link at
  warning level, and anyone who could read the logs could sign in with it.
  Now nothing is sent, the person is told the email couldn't be sent, and an
  error is logged without the link.
- The email and pages no longer call the app "app" when `APP_NAME` isn't set.

## 0.9.24 (2026-09-18): the app's admin is let in on their first sign-in

Upgrading from 0.9.23 is a pin bump; add `ADMIN_EMAIL` to `config.py` to use it
in an existing app.

- **`ADMIN_EMAIL` in config.py: the first sign-in from that address creates an
  active admin**, by Google or by email link, in a single-tenant app. Before,
  a new app's owner signed in to a pending account and was locked out of it
  until someone ran `seeds.py`, which nobody does for an app built for them.
  Everyone else still waits for approval. New apps get it from
  `--admin-email`. Multi-tenant apps keep their tenant rules.

## 0.9.23 (2026-09-18): sign in by email link

Upgrading from 0.9.22 is a pin bump. Nothing changes for an app that signs in
with Google.

- **`SIGN_IN_METHOD = "email"` signs people in with a link sent by email**, for
  apps whose users shouldn't need a Google account, and developers who
  shouldn't need a Google Cloud project. `feather new --sign-in email` sets it.
  The link is signed with `SECRET_KEY`, works once, and expires after
  `SIGN_IN_LINK_MINUTES` (15). Opening it shows a **Sign in** button rather
  than signing in, because mail scanners open links and would use them up.
  New addresses go through the same approval, admin and tenant rules as a
  first Google sign-in. The routes are under `/auth/email`, and answer 404 in
  an app that signs in with Google.
- **The email goes through a host's relay when one is configured**
  (`SIGN_IN_RELAY_URL` and `SIGN_IN_RELAY_TOKEN`, which Appentic sets), else
  Resend, else it is written to the log for development.
- **Signed-out visitors go to the right sign-in.** The login redirect, the
  "authentication required" page and the scaffold's sign-in card follow
  `SIGN_IN_METHOD`; an email-sign-in app never shows the Google setup page.
- The docs' fixture for a signed-in test client set the session by hand,
  which session protection signs straight out. It uses `login_as` now.

## 0.9.22 (2026-09-18): `feather check` catches a form without its CSRF token

Upgrading from 0.9.21 is a pin bump, and `feather check` may now report
errors in templates that were already broken.

- **New rule `form-missing-csrf`**: a `<form method="post">` with no
  `csrf_token` inside it is an error. Every submission of such a form is
  refused with 400 "The CSRF token is missing", and tests don't notice, because
  the scaffold's `csrf_client` sends the token as a header. Found in an app
  whose Add item, Edit, Receive and Use forms had never worked, with a green
  test suite. Forms submitted with `hx-post` (and `hx-put`, `hx-patch`,
  `hx-delete`) are exempt: htmx sends the token itself. Mark a deliberate
  exception with `{# feather: allow form-missing-csrf #}`.

## 0.9.21 (2026-09-18): tests can sign a user in

Upgrading from 0.9.20 is a pin bump. Existing apps can use the helper straight
away; only new apps get the generated tests below.

- **`feather.testing.login_as(client, user)` signs a user in on a test
  client.** Feather protects sessions with Flask-Login's "strong" mode, which
  signs out any session without the request's identifier, so setting
  `_user_id` by hand looked signed in and then was not on the next request. An
  app's tests had no reliable way to reach a signed-in page. `logout(client)`
  undoes it. Both accept the CSRF-aware client from `tests/conftest.py`.
- **New apps with sign-in test their admin panel signed in.** The generated
  `tests/test_admin.py` checks that an admin reaches it and a regular user does
  not, in place of a comment saying how one might. Its user fixtures also set
  `username`, which the model requires and which they had left out, and in a
  multi-tenant app each user gets a tenant of its own.
- **AGENTS.md shows how to test a signed-in page**, under the auth decorators.

## 0.9.20 (2026-09-18) — `feather new --files-only`

For a platform that writes an app's files on one machine and installs, migrates
and runs it on another. Upgrading from 0.9.19 is a pin bump.

- **`feather new --files-only` writes the project's files and nothing else.**
  No database is created, no git repository initialised, no virtualenv or npm
  install run and no first migration generated, so it needs none of Postgres,
  git, Node or the app's dependencies where it runs, and it takes a second
  rather than a minute.
- **It can scaffold into a fresh clone.** With `--files-only`, `feather new .`
  accepts a directory that holds only dotfiles, which is what a just-cloned
  empty repository looks like. A directory with anything else in it is still
  refused, so it can never write over someone's work.

## 0.9.19 (2026-09-18) — scaffolding from flags, and tests with their own database

### `feather new` runs from flags, and a new app's tests get their own database

Both found building a platform that scaffolds a Feather app on a server and
then tests it in a container. The command could only be driven by hand, and the
tests it generated ran against the app's own database.

- **Every question the prompts ask now has a flag**: `--app-type`,
  `--database`, `--db-name`, `--jobs/--no-jobs`, `--cache/--no-cache`,
  `--storage/--no-storage`, `--email/--no-email`,
  `--auto-approve-users/--no-auto-approve-users` and `--admin-email`. A flag
  answers its question outright, and once the flags answer every question the
  chosen app type needs, the command runs without a terminal even without
  `--no-prompt`. Until now `--no-prompt` was the only way to skip the prompts
  and it always produced a simple app with no database, so an orchestrator
  could not scaffold a real one. It still means "defaults for anything not
  given".
- **A generated app's circular foreign keys are named.** `Account.owner_user_id`
  and `User.subscription_owner_account_id` are deferred with `use_alter` to
  break the circle between the two tables, and an unnamed deferred constraint
  cannot be dropped again. On SQLite nothing noticed; on PostgreSQL the new test
  suite failed in teardown with "Can't emit DROP CONSTRAINT ... it has no name".
  Both are named now. An app generated before this keeps working; only a suite
  that drops its schema was affected.
- **A combination the prompts could never produce fails with a message naming
  the flag**, rather than with a traceback or a half-built project:
  multi-tenant on anything but PostgreSQL, an app with user accounts and no
  database, an auth-only flag on a simple app, `--db-name` without PostgreSQL,
  and a missing `--admin-email` when there is nobody to ask.
- **`feather new --json` prints one JSON object and nothing else**: the path,
  the app type, the database and its URL, the feature flags, the admin email
  and whether the first migration was created. A caller reads the result
  instead of parsing "Next steps", so this flag never prompts either. Without
  `--json` the output is unchanged.
- **Scaffolded apps carry a `TestingConfig` and their `tests/conftest.py`
  builds the app from it.** The generated conftest used to import the app from
  `app.py`, which configures it from `DATABASE_URL`, while creating and
  dropping the schema around the run: `feather test` emptied the database the
  app was being developed against. Tests now run against `TEST_DATABASE_URL`
  when it is set, otherwise the app's own database with `_test` appended for
  PostgreSQL, otherwise in-memory SQLite. `FLASK_ENV=testing` selects the same
  config. Scaffold only: an app generated earlier keeps its own conftest.

## 0.9.18 (2026-09-17) — a new app carries its first migration

Found deploying a freshly scaffolded app: `feather new` left
`migrations/versions` empty, git does not track an empty directory, so the app
reached the server with no migrations. `feather db upgrade` applied nothing,
said "Migrations applied!", and the app served an empty database. Upgrading
from 0.9.17 is a pin bump.

- **`feather new` generates the first migration and applies it** when the app
  has a database and it is reachable. The next steps it prints drop the two
  migration commands, since they have already run. When the database is not
  reachable it prints them as before.
- **`feather db upgrade` stops when there is nothing to apply.** A project with
  a `migrations` directory and no migration in it now exits non-zero with the
  command to generate one. On a platform that runs migrations as a release
  step, such as Appentic, this fails the deploy instead of starting the app
  against an empty database.
- **`feather security-check` has a `migrations` check**: FAIL when
  `migrations/versions` holds no migration, SKIP when the project has no
  migrations directory.

## 0.9.17 (2026-09-17) — no deploy link in the README

Scaffold only; upgrading from 0.9.16 is a pin bump.

- **A new app's README no longer carries a "Deploy to Appentic" link** with an
  `OWNER/REPO` placeholder to edit. Its Deploy section points to the Docker
  guide and to the Appentic guide, where the app is added from a project's
  Services page and set up in one step.

## 0.9.16 (2026-09-17) — a new app starts in production

Found deploying a freshly scaffolded app on Appentic. Upgrading from 0.9.15 is a
pin bump.

- **Production cookies are secure by default.** A new simple app's
  `ProductionConfig` set no cookie flags, so `feather start` refused to start:
  the startup security check failed on `SESSION_COOKIE_SECURE`,
  `REMEMBER_COOKIE_SECURE` and `REMEMBER_COOKIE_HTTPONLY`. In production (a
  `ProductionConfig`, or `FLASK_CONFIG`/`FLASK_ENV` naming production, and
  neither `DEBUG` nor `TESTING`), the session and remember-me cookies are now
  Secure, HttpOnly and SameSite=Lax unless the config class sets them itself.
- **The `.gitignore` check skips outside a git checkout.** The generated
  `.dockerignore` leaves `.git` and `.gitignore` out of the image, so inside
  every container the check failed with "No .gitignore in the project" and
  the app refused to start. With neither `.git` nor `.gitignore` present it now
  reports SKIP.

## 0.9.15 (2026-09-17) — at home on Appentic

- **S3 storage backend, `STORAGE_BACKEND=s3`.** Works with AWS S3 and with
  S3-compatible services (MinIO, Garage, Cloudflare R2, Hetzner) through
  `S3_ENDPOINT`. Keys: `S3_BUCKET`, `S3_ENDPOINT`, `S3_REGION`,
  `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY` (both unset means the boto3
  credential chain), `S3_ADDRESSING_STYLE` (`path` when `S3_ENDPOINT` is set,
  else `auto`), `S3_URL_EXPIRES` (3600) and `S3_PUBLIC_URL`. Buckets are
  treated as private: `upload()` and `get_url()` return presigned GET URLs
  unless `S3_PUBLIC_URL` is set. With a custom endpoint, boto3 only sends and
  checks checksums where an operation requires them, since the defaults boto3
  1.36 introduced break most S3-compatible services. Uploads use the same
  extension block and allow lists as local storage, and unsafe keys are
  refused before any request. New `s3` extra (boto3), included in `all`.
- **Backends are chosen from what the environment provides.** When the app
  does not set them, `REDIS_URL` selects `JOB_BACKEND=rq` and
  `CACHE_BACKEND=redis`, and `S3_BUCKET` selects `STORAGE_BACKEND=s3`. An
  explicit value in `config.py` or the environment always wins. Otherwise
  `JOB_BACKEND_FALLBACK`, `CACHE_BACKEND_FALLBACK` and
  `STORAGE_BACKEND_FALLBACK` apply, then `sync`, `memory` and `local`. The
  app resolves them once at startup, writes the result into `app.config` and
  logs it at INFO (`Backends: jobs=rq (REDIS_URL is set), ...`).
  `feather.core.config.resolve_backend()` exposes the same rule.
- **`CACHE_URL` defaults to `REDIS_URL`.** Before, `CACHE_BACKEND=redis`
  without `CACHE_URL` connected to localhost even when `REDIS_URL` was set.
- **`feather jobs run NAME`** runs one `@job` function synchronously in the
  app context, in the current process, for cron-style schedulers on any
  platform. `NAME` is the function name or dotted path; `--arg VALUE` and
  `--kwarg KEY=VALUE` pass arguments (JSON-decoded when they parse). It prints
  one line and exits 1 if the job raises. `@job` now records each function in
  a registry (`feather.jobs.registered_jobs()`, `find_job()`).
- **Scaffold.** `config.py` leaves `JOB_BACKEND`, `CACHE_BACKEND` and
  `STORAGE_BACKEND` unset. Apps with background jobs get
  `JOB_BACKEND_FALLBACK = "thread"` and apps with storage get
  `STORAGE_BACKEND_FALLBACK = "gcs"`, so without Redis or S3 they behave as
  before. The generated `.env` keeps its explicit development values, so local
  development is unchanged. New apps get a `README.md` with a Deploy section,
  and the storage `.env` lists the S3 keys, commented out. An app with storage
  installs both the `gcs` and `s3` extras, so connecting an S3 bucket needs no
  requirements change.
- **`feather docker init`** sets `JOB_BACKEND: sync` on the web service when
  compose has Redis but no worker, because `REDIS_URL` alone would now queue
  jobs that nothing runs.
- **`feather security-check`** checks the job serializer whenever jobs run on
  rq, including when `REDIS_URL` selected it.

Upgrade notes

- **Apps that set `REDIS_URL` without setting `JOB_BACKEND` or
  `CACHE_BACKEND` now get `rq` and `redis`.** That includes apps without a
  `config.py` and apps whose `config.py` does not mention those keys. Jobs
  then wait in Redis for a `feather worker`. To keep the old behaviour, set
  the backend explicitly, in `config.py`
  (`JOB_BACKEND = os.environ.get("JOB_BACKEND", "thread")`) or in the
  environment (`JOB_BACKEND=thread`, `CACHE_BACKEND=memory`).
- **Apps that set `S3_BUCKET` without `STORAGE_BACKEND`** now get the `s3`
  backend and need the `s3` extra. Set `STORAGE_BACKEND=local` to keep local
  files.
- A `config.py` that already hard-defaults a backend, such as
  `os.environ.get("JOB_BACKEND", "thread")`, is explicit and keeps working
  exactly as before.
- The built-in `Config` no longer defaults `STORAGE_BACKEND`,
  `CACHE_BACKEND` and `JOB_BACKEND` to strings. Read the resolved value from
  `app.config` after the app is created, not from `feather.core.config.Config`.
- Every command that imports the app logs one `Backends:` line to stderr.

## 0.9.14 (2026-09-16) — the scaffold knows about 0.9.13

Documentation and scaffold only; upgrading from 0.9.13 is a pin bump.

- **A new app's CLAUDE.md** says what `@login_only` is for and shows
  `redirect_with_toast`, so an assistant writing routes in a fresh project
  reaches for them instead of repeating the mistakes 0.9.13 checks for.
- **The upgrade guide** lists `@login_only` under "Worth grepping for".

## 0.9.13 (2026-09-16) — suspended means suspended

Found while hardening Appentic: suspending an account did nothing, because
every route used `@login_only`.

- **`feather check` warns about `@login_only` where it lets a suspended
  account act.** `@login_only` deliberately skips the active-account check so
  that pending and suspended users can read their status pages. On an API
  route, or on a POST, PUT, PATCH or DELETE route, it means a suspended
  account can go on changing data. The new `login-only-action` warning
  reports those; use `@auth_required` instead. It is a warning, and the usual
  `feather: allow login-only-action` marker records a deliberate exception.

- **`redirect_with_toast(url, message, toast_type="success")`.** Ending an
  action with a redirect and a toast took the same six lines in every route:
  set `session["_pending_toast"]`, then send `HX-Redirect` for htmx or a 302
  otherwise. Getting the second half wrong renders the whole target page into
  the swapped element. One call now does both, and is exported from
  `feather` beside `htmx_redirect`.

Upgrading from 0.9.12: bump the pin, then run `feather check`. New
`login-only-action` warnings are routes to switch to `@auth_required`.

## 0.9.12 (2026-09-12) — one home for the documentation

Documentation only. No code changed, so upgrading from 0.9.11 is a pin bump
with nothing to check.

- **The README is now 108 lines instead of 2,994.** It covers what Feather
  is, how to install it, what is included, and where the documentation
  lives. Everything it used to hold is at
  [docs.featherframework.org](https://docs.featherframework.org), which is
  built from `docs/` in this repository.

  The docs site was generated from the README, so every change had to be
  made twice and the two had started to disagree: the README still
  advertised `feather deploy`, removed in 0.9.7. One source removes that
  failure mode. The old text remains in git history.

- **Package metadata points at the documentation.** `Documentation` was
  `github.com/RolandFlyBoy/Feather#readme`, which is now a page that
  deliberately says very little. PyPI's sidebar now links
  docs.featherframework.org, and `Homepage` is the website rather than the
  repository.

- **This release exists to update the PyPI page.** Its metadata is fixed
  per release and cannot be edited after upload, so 0.9.11 will keep
  serving the old README for as long as it is the latest version.

## 0.9.11 (2026-09-11) — a way to say "not here"

- **`feather check` takes a `feather: allow <rule>` marker** on the
  offending line or the one above it, in whatever comment syntax the file
  already uses, scoped to that line and accepting a comma-separated list.

  ```html
  {# feather: allow inline-style — width comes from per-row data #}
  <div class="campaign-bar-fill" style="width: {{ pct }}%"></div>
  ```

  Some violations are the right answer. A progress bar whose width is
  per-row data cannot move to a stylesheet, and setting it from JavaScript
  trades a lint error for a flash of empty bar on every render. Until now
  the only way past that was to stop running the check, which costs every
  other rule it enforces. Write the reason after a dash: the marker records
  a decision, and the point is that the next person can see what it was.


## 0.9.10 (2026-09-11) — the checkers tell the truth

Every fix here came out of upgrading the two apps this framework runs from
0.9.0 and 0.9.5 to 0.9.9. Three of the four are cases where a command
reported confidently on something other than what it was asked about, which
is worse than not reporting: the first one cost an afternoon before anyone
doubted the tool rather than the app.

Fixed

- **`feather security-check --env-file X` audited `.env` instead of X.**
  Importing anything under `feather.cli` loads the project's `.env` into the
  process environment as a side effect, and two checks consulted the
  environment ahead of the settings they were handed. Auditing production
  from a developer's checkout therefore announced that production's
  `SECRET_KEY` was the development default and its debugger was on. Both
  were false. The merged settings answer first now, with the environment as
  the fallback so that app mode keeps working: there the settings are the
  live `app.config`, which carries no `FLASK_ENV`.
- **`feather check` failed on `<script type="application/json">`.** A data
  island carries no executable code and is the supported way to hand server
  data to a module; import maps and template elements are the same. They are
  no longer inline scripts. Real inline code still is, `type="module"`
  included.
- **`feather test` ran whichever `pytest` came first on `PATH`.** In a shell
  with another project's virtualenv active that was the other project's
  pytest, which failed on imports belonging to neither app, so the error
  read as this app's problem. The project's own virtualenv wins now,
  matching the `venv/bin/python -m pytest` that app docs already recommend.
- **`feather env check` listed forgotten keys and deliberately-empty ones
  together.** A key read as `os.environ.get("X")` cannot raise, so some of
  them are keys where `None` is the right answer. The output now names the
  explicit form that says so.
- A generated app passes its own `feather check`. Two scaffolded templates
  used inline styles, so a new project reported two errors against code it
  had not touched.

Documentation

- A single **Upgrading** section: the sequence once, the two changes that
  account for most breakage (extras, and the Tailwind source path that fails
  silently), and a table of what to grep for with the reason beside it.

Upgrade notes

- Drop-in from 0.9.9. `feather check` may now report fewer errors, and
  `feather security-check --env-file` may report different results, because
  the previous ones were wrong.


## 0.9.9 (2026-09-10) — real rate limiting in scaffolded apps

Additive. Nothing an existing app does changes; the new behaviour only
appears in newly generated projects.

- **Scaffolded apps with authentication now rate-limit through
  Flask-Limiter.** The framework's own `@rate_limit` keeps its counters in
  the process, so under `gunicorn --workers 4` a limit of ten per minute is
  really forty per minute. Generated apps get a `rate_limits.py` that covers
  the Google OAuth login and callback and every admin POST route, backed by
  Redis through `RATELIMIT_STORAGE_URI` or `REDIS_URL`, and falling back to
  memory with a warning that names the multi-worker consequence.
- Limits live in `config.py` as `RATELIMIT_DEFAULT`, `RATELIMIT_LOGIN` and
  `RATELIMIT_ADMIN`, each overridable by environment variable, rather than
  being buried in the logic.
- Static endpoints are exempt. A single page load fetches ten or more scripts
  and fonts from Flask, so without the exemption a busy user earns a 429 on
  the app's own JavaScript while the page is still loading.
- New `ratelimit` extra (`flask-limiter>=4.1`), included in `all`. Generated
  requirements name it when the app has authentication.
- `@rate_limit`'s documentation now says plainly that it is a single-process
  guard and points at the generated module for production.
- **A generated app passes its own `feather check`.** Two scaffolded
  templates used inline styles, so a new project reported two errors against
  code it had not touched, which is the fastest way to teach someone to
  ignore a linter. The toast data carrier now uses the `hidden` attribute and
  the analytics chart's dimensions moved to a class. A test asserts zero
  errors across all four app configurations.
- The nightly CI job runs the suite in three processes rather than one. The
  whole suite in a single pytest process was killed locally partway through
  the end-to-end tests, which spawn subprocess apps.

Two traps are worth recording, because both fail silently and both cost real
debugging time in production:

1. Flask-Limiter only enforces a limit through the wrapper it returns.
   `limiter.limit(rule)(app.view_functions[endpoint])` with the result
   discarded is not merely a no-op: the endpoint also drops out of the
   default limit, so the call makes things worse than doing nothing. The
   result must be assigned back.
2. Static assets count against the default limit unless `static` and
   `feather_static` are exempted through `limiter.request_filter`.

Both are covered by tests that boot a generated app and watch for a real 429,
and the first has a mutation test that reintroduces the bug and asserts the
limit stops firing, so the passing test cannot pass for the wrong reason.

## 0.9.8 (2026-09-10) — optional dependencies, one auth decorator, per-app backends

This is the release with intentional breaks. Every one is listed under
"Upgrade notes", and each has a deprecation warning rather than a silent
change of behaviour where that was possible.

Optional dependencies

- **A bare install no longer pulls in WeasyPrint, google-cloud-storage,
  psycopg2, redis, rq, resend, gunicorn or pytest.** Every app was installing
  a PDF renderer and a cloud SDK whether or not it used them. They are extras
  now: `pdf`, `gcs`, `postgres`, `redis`, `email`, `prod`, `test`, plus `all`.
- Every module that imports one of them fails with a message naming the exact
  install command instead of an import traceback.
- `feather new` writes a `requirements.txt` naming the extras the app actually
  enabled, so a generated app installs what it needs and nothing else.
- `feather --version` and `feather security-check` report which extras are
  installed.

One `auth_required`

- `feather.auth_required` and `feather.auth.auth_required` were two different
  decorators with the same name. Which one an app imported decided whether a
  suspended user got a generic authorization error or the specific one that
  drives the suspended and pending page redirects. They are now the same
  object, and the tenancy-aware behaviour is the one that survives.

Per-app backends

- The job queue, cache, rate limiter and asset manifest were module-level
  singletons, so two apps in one process shared them. They now live in
  `app.extensions["feather"]`. `get_queue()` and `get_cache()` are unchanged;
  reading the old private names warns, and assigning to them no longer does
  anything. Use `feather.core.registry.set_backend` and `reset_backends`.
- The event dispatcher stays process-wide on purpose: `@listen` runs at import
  time, before any app exists, so a per-app dispatcher would silently drop
  every listener. An app opts in by setting its own on `app.extensions`.

Fixed

- `@job(retry=N)` was silently ignored on the RQ backend while working on the
  others. It is honoured now. `@job(concurrency=N)` cannot be supported on RQ
  and warns once per job instead of doing nothing quietly.
- The RQ backend passed framework keyword arguments through to the job
  function, which the other backends stopped doing in 0.9.6.
- The job and cache backends re-read the environment directly, ignoring
  values set in `config.py`. They go through the app's configuration now, with
  the environment as the fallback. No default changed.
- **A scaffolded app with email but no authentication could not start.** The
  generated `services/__init__.py` imported an email service module that was
  only written when authentication was also enabled, and service discovery
  raised on the missing module before the app served a request.
- The scaffold's own template files were missing from the built wheel, so a
  `feather new` run from a PyPI install would have failed. They ship now, and
  a test builds a wheel to keep it that way.

Typing

- `paginate`, `to_dict`, `JobResult`, `@inject` and the storage, cache and
  queue interfaces are annotated. With `py.typed` from 0.9.7, a type checker
  and an AI assistant now both get real signatures.

Internal

- The scaffold generator was 7,785 lines of Python string literals containing
  CSS, HTML, Jinja and Python. The file bodies are now 123 real files under
  `feather/scaffold/`, applied as overlays, and the generator is 627 lines.
  Generated output is unchanged: 176 option combinations, 10,176 files,
  compared byte for byte. Two things fell out of the move: the sidebar logo
  was pasted four times and is now written once, and the multi-tenant admin
  service was previously produced by eleven string replacements against the
  single-tenant source, any one of which could have silently stopped matching
  and shipped an admin panel that read every tenant's data.

Upgrade notes

- **Every app must name its extras in `requirements.txt`:**

  ```
  - feather-framework==0.9.7
  + feather-framework[postgres,redis,email,prod,test]==0.9.8
  ```

  Choose by feature: `postgres` for a `postgresql://` URL, `redis` for
  `CACHE_BACKEND=redis` or `JOB_BACKEND=rq`, `email` for Resend, `gcs` for
  `STORAGE_BACKEND=gcs`, `pdf` for WeasyPrint, `prod` for gunicorn (which
  `feather start` and the Docker web process need), `test` for the app's own
  pytest run. `feather-framework[all]==0.9.8` reproduces 0.9.7 exactly.
  `feather security-check` reports what is installed. Dockerfiles need no
  change: the generated install line already quotes the whole specifier.
- **A suspended user now yields `ACCOUNT_SUSPENDED`, not
  `AUTHORIZATION_ERROR`.** The status is still 403 and the exception is still
  an `AuthorizationError` subclass, so only code matching on the error string
  is affected. A user model with no `approved_at` attribute now reports
  suspended rather than pending.
- **Assigning to `feather.jobs._queue_instance`, `feather.cache._cache_instance`
  or the private rate limiter no longer has any effect.** Reading them warns.
  Tests that swapped a backend that way should use
  `feather.core.registry.set_backend`.
- **`GET /auth/logout` is deprecated.** It still works and now warns. Change
  `<a href="/auth/logout">` to a form that POSTs; the scaffold already does.
- `GCSStorage` without the package raises `MissingGCSDependency`, which is both
  an `ImportError` and a `StorageError`, so existing handlers still catch it.

## 0.9.7 (2026-09-10) — Docker deployment, Render removed, machine-checkable conventions

Additive for apps on 0.9.6. One manual step is needed to fix a bug that
silently stripped framework styles from production images; see "Upgrade
notes".

Deployment

- **`feather deploy render` is gone.** Both apps this framework was built
  alongside left Render for a single VPS running Docker Compose, and the
  command only ever wrote files. Your existing `Dockerfile` and `render.yaml`
  are yours and keep working.
- **`feather docker init`** writes a complete deployment: a multi-stage
  `Dockerfile` (non-root, no Node in the runtime image, container
  healthcheck), `.dockerignore`, a production `docker-compose.yml` with Caddy,
  Postgres and Valkey, a `docker-compose.dev.yml` that runs only the
  dependencies so `feather dev` keeps Vite's hot reload, `deploy/Caddyfile`,
  `deploy/deploy.sh`, `deploy/backup.sh` and `.env.example`. `feather new`
  scaffolds the same set. Nothing is overwritten without `--force`.
- Migrations deliberately do not run in the container command. Two web
  containers starting at once would race on `feather db upgrade`, so
  `deploy/deploy.sh` runs them once against the new image before swapping
  containers, then waits on Docker's own health status.
- **`feather start`** honours `PORT` and `WEB_CONCURRENCY`, takes
  `--graceful-timeout` and `--max-requests`, runs the security audit first,
  and replaces its own process with gunicorn so signals reach it directly.
- **`feather env check`** lists the environment keys the project's
  `config.py` reads and reports which are missing. Both production apps had
  written this by hand.
- **`feather worker`** takes `--simple` / `--fork` instead of guessing from
  the operating system.

Fixed

- **Framework component styles were missing from every production image.**
  The scaffold wrote the absolute path of the machine's Feather installation
  into `static/css/app.css` as a Tailwind `@source`. That path does not exist
  in a container, so Tailwind silently emitted no CSS for any framework
  component: buttons, modals, toasts and dropdowns shipped unstyled. The
  generated CSS now scans a project-relative `.feather-templates`, which
  `feather dev` and `feather build` point at the installed package and the
  Dockerfile copies in as a real directory. **Existing apps must fix this by
  hand: see "Upgrade notes".**
- Generated healthchecks pointed at a scaffolded route that only proved the
  process was listening. They now use the framework's `/health`, which checks
  the database.

Conventions and AI assistance

- **`feather check`** turns the rules a scaffolded app's guidance states in
  prose into checks that pass or point at a file and line: no inline scripts,
  styles, event handlers or Tailwind utilities in templates; no `alert`,
  `confirm`, `prompt` or raw `fetch` in JavaScript; routes that declare their
  access; tenant filtering on tenant-scoped models; islands that are actually
  mounted; Google avatars carrying `referrerpolicy`. It exits non-zero on an
  error, so it works as a pre-commit hook or a CI step, and `--json` feeds
  tooling.
- **`feather components`** lists every component macro with its real
  signature and import line, parsed from the macros themselves. The README's
  hand-maintained list had drifted; there are 14, not the 7 to 11 documented.
  `--markdown` writes a reference an assistant can read.
- Scaffolded apps get an `AGENTS.md`, the vendor-neutral name other tools look
  for, with the same content as `CLAUDE.md` and generated alongside it so the
  two cannot drift, plus a `.claude/settings.json` pre-approving the read-only
  commands an assistant needs to check its work.
- The framework ships `py.typed`, so type checkers use its annotations.

Documentation

- The README's Render sections are replaced by "Deploying with Docker",
  covering the generated files, the local loop, a first VPS deploy, how
  migrations run, TLS, backups, continuous deployment and a production
  checklist. A new tutorial walks the same ground end to end.
- Corrected against the code: the health endpoints are the framework's
  `/health`, `/health/live` and `/health/ready`, not the scaffolded
  `/api/health`; the component list; the serializer examples, which showed a
  style the generator does not emit; the dark-mode toggle markup; the test
  fixture example, which recommended holding one application context across
  requests and so resolved every request to the first user loaded; Python 3.11
  rather than 3.10; and the scaffolded test filenames.
- The tutorials no longer break when followed. They deleted a model file that
  does not exist, rewrote a package to drop models that scaffolded services
  import, imported a module that was never generated, showed prompts the CLI
  does not ask, and gated a feature on a role the admin panel cannot assign.

Upgrade notes

- **Every existing app should apply the Tailwind fix**, or framework
  component styles are missing from any image built on a machine other than
  the one that ran `feather new`. In `static/css/app.css`, replace the
  absolute `@source "/…/feather/templates/**/*.html"` line with:

  ```css
  @source "../../.feather-templates/**/*.html";
  ```

  then add `.feather-templates` to `.gitignore` and `.dockerignore`. Running
  `feather build` recreates the link.
- To adopt the new deployment layout, run `feather docker init` in the
  project root. It skips files you already have.
- Pin the framework in `requirements.txt` (`feather-framework==0.9.7`) if you
  do not already.

## 0.9.6 (2026-09-10) — security and correctness

Drop-in for apps on 0.9.5. Two behaviour changes are called out under
"Upgrade notes" below; everything else is a fix.

Security

- `?next=` on the Google OAuth routes rejected `//`, `/\`, newlines and
  carriage returns, but not tabs or other control characters. Browsers strip
  those before resolving a URL, so `?next=/%09/evil.com` became `//evil.com`
  and sent the user off-site straight after login. Any whitespace or control
  character is now refused anywhere in the value, and the value must parse
  with no scheme and no host.
- `@platform_admin_required` did not check whether the account was active, so
  suspending a platform admin left their cross-tenant access intact. It now
  raises `AccountSuspendedError` / `AccountPendingError` like the other
  decorators.
- `@rate_limit` keyed its buckets on the raw `X-Forwarded-For` header, which a
  client can set freely to reset its own limit. It now uses
  `request.remote_addr`, which ProxyFix already resolves from the trusted hop.
- The in-memory rate-limit store never pruned itself and grew for the life of
  the process. It now sweeps expired keys.
- `LocalStorage` joined caller-supplied paths onto the upload directory with no
  normalisation, so `../` segments and absolute paths escaped it for upload,
  download, delete, exists and url. Every path is now resolved and must stay
  inside the upload directory.
- Uploads live under `static/`, where Flask serves them with a content type
  taken from the extension, so an uploaded `.html` or `.svg` ran script on the
  application's own origin. Script-capable extensions are now refused by
  default. See `STORAGE_BLOCKED_EXTENSIONS` below.
- Serializers with no explicit `Meta.fields` auto-discovered every column,
  including `google_refresh_token` and `password_hash`. Columns matching
  `*token*`, `*secret*`, `password*`, `*api_key*` and `*private_key*` are now
  skipped unless listed explicitly.
- `cache_response` keyed only on the query string, so on an authenticated route
  the first visitor's rendered page was served to everyone. The key now
  includes the logged-in user and the `HX-Request` header.
- The Google refresh token was kept in the Flask session, which is signed but
  not encrypted, so it travelled in the cookie. It is now read from the user
  model's `google_refresh_token` column when one exists.
- `feather platform-admin <email>` built a Python script by interpolating the
  email into source and running it, so a crafted address could execute
  arbitrary code. Arguments now travel through the environment.
- `ApiUtility` attached the site's CSRF token to every request, including
  cross-origin ones. It now attaches it only to same-origin requests.
- Sign-in log lines masked no email addresses despite `mask_email` existing;
  they do now. Outbound calls to Google gained a 10-second timeout.
- An incoming `X-Request-ID` was reflected into logs and response headers
  unvalidated. It must now match `[A-Za-z0-9._-]{1,128}` or a fresh id is used.

Fixed

- `@job(...).enqueue()` raised `TypeError: got an unexpected keyword argument
  'job_timeout'` on the sync backend, which is the default, so every decorated
  job failed in development. 0.9.5 fixed this for the thread backend only.
- The thread backend's job timeout waited for the job to finish anyway, so a
  one-second timeout on a three-second job returned after three seconds and
  never freed the worker. Delayed and concurrency-queued jobs could not be
  cancelled because they were marked started before they waited.
  `enqueue_at()` raised on a timezone-aware datetime.
- An `ImportError` inside a `models/`, `services/` or `routes/` module was
  printed and swallowed: the routes silently vanished, or authentication was
  silently disabled, and the app started green. Startup now fails with the
  module name and traceback. Set `FEATHER_LENIENT_DISCOVERY` to restore the
  old behaviour.
- Values in `.env` never reached the built-in configuration, because it read
  the environment at import time and `.env` was loaded later. An app with no
  `config.py` of its own kept the development secret key and could not start
  in production. Relatedly, `FLASK_CONFIG=production` failed outright without
  a project `config.py`; the documented shorthands now fall back to the
  built-in classes.
- `abort(403)`, 405 and CSRF failures returned HTML on API routes, so
  `ApiUtility` threw while parsing the response. All `HTTPException`s now use
  the standard JSON envelope for API requests.
- Error responses carried a freshly generated request id rather than the one
  in the `X-Request-ID` header, so logs and response bodies could not be
  correlated.
- Every line written through `app.logger` was emitted twice, because Flask's
  default handler stayed attached alongside the framework's.
- Island scripts in debug mode were hard-coded to `localhost:5173`, so
  `feather dev --no-vite` served broken scripts. The URL comes from
  `VITE_DEV_SERVER`, and built assets are used when Vite is not running.
- `showPrompt` captured its modal elements when the script loaded, so it threw
  if the script came before the markup. It now resolves them at call time.
- `feather db` subcommands buffered Alembic's output and discarded it, which
  hid the reason a migration failed. They stream it now.
- Startup logs a warning when neither `FLASK_ENV` nor `FLASK_CONFIG` is set
  and the development configuration is chosen by default. In a container that
  silently meant a dev secret key, no security headers and insecure cookies.
- `htmx_redirect`, `htmx_refresh`, `with_trigger`, `AccountPendingError`,
  `AccountSuspendedError` and `RateLimitError` are exported from `feather`
  instead of requiring deep imports.

Scaffolded apps

- The multi-tenant admin panel showed every tenant's error logs, including
  request paths, user ids and stack traces, to any tenant admin. The
  multi-tenant rewrite scoped users and statistics but never the log queries.
  Both are now tenant-scoped; platform admins still see everything, including
  rows with no tenant from unauthenticated errors. **Existing multi-tenant
  apps must patch this by hand: see "Upgrade notes".**
- The admin panel's email tool could send to any address from the app's
  verified sender. Recipients are now restricted to users the admin
  administers.
- `static/js/vendor.js` was only generated for apps with authentication, but
  every app's `base.html` loads it and `vite.config.js` builds it, so `feather
  build` failed and htmx was undefined for simple apps.
- `hx-confirm` fell through to the browser's own dialog, because `app.js`
  looked the modal up before `base.html` rendered it. The lookup now happens
  when the event fires, and the admin layout no longer renders a second copy
  of the modal.
- Generated `.env` set `FLASK_DEBUG=1` alongside the thread job backend, a
  combination that silently kills background jobs. Apps with jobs now ship
  with the reloader off.
- Generated configuration now sets `REMEMBER_COOKIE_SECURE` (per environment),
  `REMEMBER_COOKIE_HTTPONLY`, `REMEMBER_COOKIE_SAMESITE`,
  `WTF_CSRF_TIME_LIMIT = None`, `SESSION_PROTECTION = "basic"` in development
  and `JOB_SERIALIZER=json`, and warns in production when RQ points at a
  password-less remote Redis.
- The unused `feather new --template` option is gone.

Dependency floors raised for published advisories: flask 3.1.3, werkzeug
3.1.5, authlib 1.6.5, requests 2.32.4, weasyprint 70. jinja2 3.1.6 and urllib3
2.5.0 are now direct pins rather than whatever a transitive resolve picked.

New

- `feather security-check` audits a deployment: secret strength, debug and
  environment settings, cookie flags, CSRF, job serializer, unauthenticated
  Redis, `OAUTH_CALLBACK_URL`, `TRUSTED_HOSTS`, security headers, `.env` in
  `.gitignore`, and installed dependency versions. Exits non-zero on any
  failure and takes `--json` for CI. Works against a running project or, with
  `--env-file`, against an environment file alone.
- `TRUSTED_HOSTS` is honoured (Flask 3.1), and `FEATHER_PROXY_FIX` /
  `FEATHER_PROXY_FIX_NUM` make the proxy handling explicit. Without them the
  OAuth redirect URI and every external URL derive from a client-supplied Host
  header on any host that is not behind a normalising proxy.
- `feather --version` and `feather new` check PyPI once (2-second timeout,
  silent when offline) and mention a newer release. `FEATHER_NO_UPDATE_CHECK=1`
  turns it off.
- The framework's own test suite no longer shares one SQLite file across
  runs, which was causing sporadic "table already exists" and "readonly
  database" errors unrelated to the test being run. Full suite: 1211 tests.
- Continuous integration: `.github/workflows/test.yml` runs the suite on every
  push and pull request across Python 3.11, 3.12 and 3.13, with the full
  scaffolding and end-to-end suites nightly. Previously tests ran only on a
  release tag, after the version had already been bumped.

Upgrade notes

- The Google refresh token is no longer written to the session. Apps that want
  token refresh need a `google_refresh_token` column on their user model;
  without one, refresh is skipped rather than failing. Sessions written by
  0.9.5 keep working, and the stored value is used once and then dropped.
- `cache_response` now varies on the current user by default. Pass
  `vary_on_user=False` on genuinely public pages to restore the old key.
- `LocalStorage.upload` refuses `html`, `htm`, `svg`, `xhtml`, `xml`, `js`,
  `mjs`, `php` and `phtml`. Set `STORAGE_ALLOWED_EXTENSIONS` to an allow-list
  (which wins over the block list) or replace `STORAGE_BLOCKED_EXTENSIONS` to
  permit any of them.
- Suspending a platform admin now actually removes their access.
- Discovery is strict: a broken `models/`, `services/` or `routes/` module now
  stops the app instead of disappearing. Set `FEATHER_LENIENT_DISCOVERY=1` if
  an app relies on the old behaviour.
- Job functions cannot have parameters named `timeout`, `retry`,
  `concurrency`, `delay` or `queue_name`; those names are reserved by the
  enqueue call. This was already true on the thread backend.
- **Existing multi-tenant apps** carry the admin log leak in their own
  `services/admin_service.py`. In `get_logs()`, directly after
  `query = Log.query`, and in `get_log_stats()`, directly after the
  `base_query` assignment, add:

  ```python
  tenant_id = self._get_tenant_id()
  if tenant_id:
      query = query.filter(Log.tenant_id == tenant_id)
  ```

  using `base_query` in the second case. `_get_tenant_id()` returns `None` for
  platform admins, which is what keeps rows with no tenant visible to them.
  Apps using the admin email tool should add the matching recipient check.

New configuration keys

| Key | Default | Purpose |
|-----|---------|---------|
| `TRUSTED_HOSTS` | unset | Hostnames this app answers to. A foreign `Host` header gets 400. |
| `FEATHER_PROXY_FIX` | `True` | Install ProxyFix. Turn off when nothing normalises forwarded headers. |
| `FEATHER_PROXY_FIX_NUM` | `1` | Trusted proxy hops. |
| `WTF_CSRF_TIME_LIMIT` | `None` | The session bounds the token. Flask-WTF's one-hour default broke long-open forms. |
| `FEATHER_LENIENT_DISCOVERY` | `False` | Warn and continue on a broken module instead of failing. |
| `VITE_DEV_SERVER` | `http://localhost:5173` | Where debug-mode island scripts are served from. |
| `STORAGE_BLOCKED_EXTENSIONS` | script-capable types | Extensions `LocalStorage.upload` refuses. Setting it replaces the list. |
| `STORAGE_ALLOWED_EXTENSIONS` | unset | Allow-list; wins over the block list. |
| `FEATHER_NO_UPDATE_CHECK` | unset | Skip the PyPI version check in the CLI. |

## 0.9.5 (2026-09-10)

First release published through GitHub Actions. Everything below came out of
running OpenCVNGN on the framework in production.

Security
- `?next` on the Google OAuth routes only accepts site-relative paths.
- Logout clears the whole session and, since 0.9.5, does so before
  `logout_user()` so the remember-me cookie is actually deleted (previously
  the next request signed the user straight back in).
- `/health` no longer echoes database error text.
- Cookie flags on the session and remember cookies; configurable
  `FEATHER_PERMISSIONS_POLICY` (default denied camera/microphone, which broke
  in-browser recording).
- Google sign-in requires a verified email; emails are masked in logs.
- Local storage backend is contained to its upload directory; GCS signed URLs
  default to 15 minutes (V4).

Jobs
- `JOB_SERIALIZER=json` for RQ (opt-in; pickle payloads are code execution
  for anyone who can reach Redis).
- Thread backend accepts `job_timeout` (what `@job(timeout=...)` passes)
  instead of forwarding it to the job function.

Other
- `.env` is loaded from the current working directory, not the framework's.
