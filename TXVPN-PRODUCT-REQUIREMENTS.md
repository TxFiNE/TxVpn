# TxVPN product requirements

This document is the implementation target for the Android TxVPN client. It does not claim that features requiring a provider or backend are already implemented.

## Countries and latency
- Render every country/location returned by the VPN core's live location API. Do not hard-code a short country list or invent locations.
- Use the core's real per-location ping measurements. Show the value in milliseconds, a clear unavailable/error state, and the time of the last measurement.
- Support manual refresh and a sensible stale-result refresh policy; keep the previous valid result visible while a refresh runs.
- Allow search and sorting by measured latency. Provide a best/fastest choice only when the core reports a valid measurement.
- A country is available only when the configured provider/core actually supplies a working endpoint there.

## Languages
- English is a first-class selectable language, alongside Persian.
- Respect the system language on first launch, allow changing language in Settings, and persist the choice.
- Keep RTL layout and Persian typography correct; English uses LTR layout and the bundled Latin font.
- All new visible strings must be localized in both English and Persian ARB files.

## Motion and responsiveness
- Use short, purposeful transitions for page changes, selection, connection state, and list updates.
- Prefer opacity/slide/scale transitions in the 160–260 ms range with ease-out curves; avoid continuous decorative animation.
- Respect the system reduced-motion/accessibility preference and provide a non-animated path.
- Keep animations GPU-friendly: avoid large blur effects, expensive shadows, and repeatedly rebuilding the entire page.
- Keep network and ping work asynchronous; never block the UI thread. Show incremental ping results as they arrive, preserve cached results during refresh, and avoid overlapping duplicate tests.
- Target stable interaction on entry-level Android devices; animation must not delay taps or VPN connection actions.

## CONFIG files
- CONFIG entries are imported files, not empty named profiles.
- Preserve the exact formats supported by the selected VPN core. Do not accept or advertise arbitrary formats without a parser/engine implementation.
- Display safe metadata (filename, detected format, file size, import time). Never expose passwords, private keys, tokens, or other secrets in a plain-text preview or logs.
- Import, select, export, and delete must operate on the actual file and be backed by persistent app storage.
- Selecting a file must validate compatibility before attempting a connection.

## Provider limits
- Quota, device count, and expiry are enforced only when an authorized provider/backend supports them. Client-side UI controls alone are not enforcement.
- Do not imply that Mozilla/Firefox accounts support custom TxVPN subscriptions or limits without an authorized integration.

## Release quality
- Keep the upstream GPL-3.0 license and notices.
- Add tests for locale switching, country list states, ping errors/refresh, config file validation, and reduced-motion behavior before calling the app production-ready.
