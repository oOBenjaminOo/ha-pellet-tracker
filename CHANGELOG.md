# Changelog

## 1.3.0

- Add an optional cleaning reminder based on the stove's operating hours. The reminder triggers as soon as the counter reaches the threshold, including between bag entries.
- In Home Assistant, go to **Settings → Devices & services → Pellet Tracker**, then select **Configure** for the stove. Under **Stove runtime counter**, select a numeric entity that measures operating time since maintenance, such as a counter reset during servicing. Set **Remind after (hours, 0 = disabled)** to the desired threshold and save.
- Pellet Tracker accepts counters in hours, minutes, seconds or days. Unitless values are interpreted as hours. Resetting the counter below the threshold clears the hours criterion and rearms it for the next cycle. Bag and day thresholds can also trigger a reminder. Set the hours threshold to 0 to disable the hours criterion.

## 1.2.0

- **Shared pellet stock.** When adding a stove, keep a dedicated reserve or select the reserve of an existing stove. Record each delivery once. Stock changes and estimated autonomy are shared, while each stove keeps its own consumption, FIFO consumption costs and maintenance history.
- **Migrate existing stoves.** In Pellet Tracker's integration options, open the stove with the dedicated reserve and select the reserve it should join. Both reserves must use the same currency and season start month. The confirmation screen shows both balances and suggests their sum. Enter the actual bag count if it differs.
- **Opening inventory and historical costs.** Previous entries and costs stay with their original stove. After the merge, the oldest remaining lots are consumed first. A lower confirmed count removes bags from the oldest lots. Extra bags enter the shared reserve with an unknown price. If the journal changes while the confirmation screen is open, review the updated balance before confirming.
- **Upgrade and backups.** Existing installations keep their current reserve setup until a stove is linked. Home Assistant backups include the journals and reserve links. An individual JSON export contains the selected stove's journal.

## 1.1.0

- Remove trailing zeros from bag counts and round displayed autonomy down to whole days.
- Offer a fully editable dashboard card and add direct links to the stove tracker.
- Add an integration option for the sidebar shortcut.
- Explain the autonomy calculation and show the observed days, recorded consumption and daily average.
- Explain how to edit the full dashboard card in YAML and link to the sidebar options from tracker settings.
- Filter stock history by heating season, defaulting to the current season and extending it through today.
- Show a smoother stock chart with a labeled axis, daily closing balances and an instant date and quantity tooltip.

## 1.0.0

First stable release, following user acceptance of the tested beta.

- Local pellet stock journal, automatic seasons and FIFO purchase/consumption costs.
- Monthly graphs, season comparisons, supplier/brand analysis, optional budgets and PDF reports.
- French/English panel, native entities and a dynamic ready-to-add Mushroom dashboard card.
- Configurable maintenance/stock notifications and optional confirmed stove switch control.
- Validated JSON restore, recovery archives, reversible entries and concurrency protection.
- English/French documentation, fictional screenshots and successful HACS/hassfest validation.

## 0.9.0b1

- Add server-validated JSON restore preview and explicit journal replacement confirmation.
- Save a local recovery copy before restoration and on tracker removal; expose recovery copies in the panel.
- Keep restore revision/digest guards and refuse incompatible currency or season settings.
- Label incomplete financial data explicitly in French and English.
- Improve panel touch target sizes and header reflow for narrow screens.
- Rewrite English/French installation, backup and recovery documentation for HACS preparation.
- Add HACS validation alongside hassfest, formatting and regression tests.

## 0.8.0b1

- Live Pellet Tracker dashboard card with per-journal subscription and native card picker editor.
- Automatic language/settings/entity-rename updates without recopying dashboard YAML.
- Confirmed latest-entry undo directly on the image, protected by journal revision.
- Downloadable French/English season PDFs with embedded fonts and paginated tables.
- Three-step observed-heating/control/review assistant; saving never actuates hardware.
- Read permissions for card streams, admin-only control/undo, and subscription cleanup.
- Remove only a deleted journal’s own storage. ReportLab is installed automatically by HA.

## 0.7.1b1

- Spell out day units: jour/jours in French and day/days in English.
- Preserve numeric values and update existing cards through the live sensor unit.

## 0.7.0b1

- French day display uses lowercase j; English retains d.
- Optional, default-disabled stove switch control from the stove image.
- Explicit on/off confirmations and server-side opt-in/target/state checks.
- Disabling control also blocks previously copied cards; preserve user context.
- Separate observed heating source and physical command switch.

## 0.6.3b1

- Preserve the original 3:2 stove image proportions and full framing.
- Overlay live stock and maintenance chips directly on every stove image variant.
- Add an in-image home shortcut and reposition metrics/actions for narrower screens.
- Preserve unknown/disabled alert handling and French/English translations.

## 0.6.2b1

- Click the pellet bag or ash vacuum directly on the stove image to record usage or cleaning.
- Preserve today confirmations and disable long/double-tap writes.
- Remove duplicate Mushroom action buttons below the image; retain native entities.
- Bundle transparent object assets, with French/English action titles.

## 0.6.1b1

- Four dynamic stove images combining heating and maintenance-due states.
- Dirty glass follows the existing configurable cleaning reminder sensor.
- Empty firebox burn pot when off, with pellets retained in the upper hopper.
- Preserve unknown-state handling and dashboard metrics without extra status labels.

## 0.6.0b1

- French/English language choice per journal at setup and in settings.
- Full panel translation, including dialogs, charts, CSV headings and messages.
- Localised notification text/actions and generated Mushroom/native cards.
- Locale-aware numbers and month names; preserve user data and entity identifiers.
- French default for existing journals; existing dashboard cards retain their language.
- Neutral Pellet Tracker sidebar name for multilingual installations.

## 0.5.0b2

- Carte Mushroom : état du poêle indiqué uniquement par l’image, sans libellé ni badge redondant.
- Création du suivi : menu déroulant des mois de saison avec noms traduits.

## 0.5.0b1

- Explicit confirmations for a bag consumed today and cleaning performed today.
- Optional connected-stove source, attribute and explicit on/off state mappings.
- Event-driven heating-state sensor with distinct unconfigured and unknown handling.
- Matching flame/no-flame images in the Mushroom card, without inferring consumption.
- Existing copied cards require replacement with the new generated card configuration.

## 0.4.2b1

- One overview action button with operation selection in the modal.
- Guided installation of the complete Mushroom card into a chosen dashboard/view/section.
- Preserve existing configuration, recheck it before saving and reject duplicate cards.
- Keep YAML copying as an advanced option.

## 0.4.1b1

- Replace the entry page with accessible modal forms for consumption, purchases, cleaning and edits.
- Preserve the underlying page, keep form errors in the modal and close only after successful saving.
- Add direct editable stock/cleaning thresholds from the overview, with live settings and alert updates.

## 0.4.0b1

- Atomic undo of the latest compound entry, protected by journal revision.
- Heating end dates and inclusive period reports, distinct from accounting seasons.
- Optional per-season budgets and budget/date sensors.
- Weighted supplier/brand comparisons with unknown-price coverage.
- Delivery charges and discounts included in actual purchase and FIFO costs.
- Scoped, expiring Companion notification actions and persisted 24-hour snooze.
- Configurable bag/day cleaning thresholds with independent disable options.
- Ready-to-copy Mushroom card with bundled stove image and live alert states.

## 0.3.0b1

- Separate overview, entry, statistics, seasons, history, dashboards and settings views.
- Explain automatic season rollover, stock carry-over and first ignition dates.
- Contextual entry fields, preserved form drafts and filtered, paginated history.
- Separate monthly, season-comparison and stock analyses.
- Discover actual entity IDs from the registry, including user renames.
- Generate a ready-to-copy native dashboard card with confirmed action buttons.
- Regression checks for view isolation, pagination, season dates and dashboard YAML.

## 0.2.0b1

- Classify the integration as a service so journals are selectable in native action pickers.

- Rolling autonomy and exhaustion date with minimum observation rules and stale-data suppression.
- Monthly quantity, FIFO cost, spending and weighted price charts, with CSV exports.
- Same-calendar-date season comparisons, including leap-year handling.
- Built-in grouped notifications, persisted deduplication, reminders and optional recovery messages.
- Optional notify service/entity or script destination, plus a notification test action.
- Editable options in the panel and Home Assistant options flow.
- Native record/edit/cancel/restore/export/notification actions and quick-action buttons.
- Atomic combined usage/cleaning entries and optional idempotency keys for automation records.
- Restoring cancelled operations, compact audit display and minimal private-data-free diagnostics.
- Additional regression coverage for estimation, monthly costs, notification delivery and concurrency.
- Local brand assets for custom-repository distribution.

## 0.1.0b1

- Initial original integration with UI configuration and multiple journals.
- Durable, revision-controlled operations with correction and cancellation audit.
- FIFO valuation, missing-price tracking and seasonal summaries.
- Admin panel with journal, stock graph, JSON import/export and seasonal comparison.
- Sensors and configurable stock/cleaning threshold entities.
- French Excel-history conversion utility; no private data included.
- Calculation and persistence regression tests; automated validation workflow.
