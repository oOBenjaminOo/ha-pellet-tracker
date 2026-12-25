"""UI configuration for independent pellet journals."""

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import DOMAIN
from .settings import RANGES, merged_settings, notification_choices, validate_settings
from .shared_stock import migrate_reserve, migration_preview
from .stove import stove_choices


class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Create a journal without credentials or cloud dependencies."""

    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return OptionsFlow()

    async def async_step_user(self, user_input=None):
        sources = {"dedicated": "Dedicated stock"}
        entries = {
            entry.entry_id: entry
            for entry in self.hass.config_entries.async_entries(DOMAIN)
        }
        sources.update(
            {
                identity: entry.title
                for identity, entry in entries.items()
                if not entry.data.get("stock_source")
            }
        )
        if user_input is not None:
            user_input = {**user_input, "season_month": int(user_input["season_month"])}
            source = user_input.pop("stock_source", "dedicated")
            if source != "dedicated":
                target = entries.get(source)
                if target is None or target.data.get("stock_source"):
                    return self.async_abort(reason="stock_unavailable")
                user_input.update(
                    stock_source=source,
                    currency=target.data.get("currency", "EUR"),
                    season_month=target.data.get("season_month", 7),
                )
            return self.async_create_entry(title=user_input["name"], data=user_input)
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required("name", default="Poêle"): str,
                    vol.Required(
                        "stock_source", default="dedicated"
                    ): selector.SelectSelector(
                        selector.SelectSelectorConfig(
                            options=[
                                {"value": key, "label": label}
                                for key, label in sources.items()
                            ],
                            mode=selector.SelectSelectorMode.DROPDOWN,
                            translation_key="stock_source",
                        )
                    ),
                    vol.Required("language", default="fr"): vol.In(
                        {"fr": "Français", "en": "English"}
                    ),
                    vol.Required("currency", default="EUR"): vol.In(
                        ["EUR", "CHF", "GBP", "USD", "CAD"]
                    ),
                    vol.Required("season_month", default="7"): selector.SelectSelector(
                        selector.SelectSelectorConfig(
                            options=[str(month) for month in range(1, 13)],
                            mode=selector.SelectSelectorMode.DROPDOWN,
                            translation_key="season_month",
                        )
                    ),
                    vol.Required("low_stock", default=10): vol.All(
                        vol.Coerce(int), vol.Range(min=0, max=10000)
                    ),
                    vol.Required("cleaning_bags", default=5): vol.All(
                        vol.Coerce(int), vol.Range(min=0, max=10000)
                    ),
                }
            ),
        )


class OptionsFlow(config_entries.OptionsFlow):
    """Edit thresholds, estimation and notifications without a restart."""

    async def async_step_init(self, user_input=None):
        current = merged_settings(self.config_entry)
        choices = notification_choices(self.hass)
        stock_entries = {
            e.entry_id: e
            for e in self.hass.config_entries.async_entries(DOMAIN)
            if not e.data.get("stock_source")
            and e.entry_id != self.config_entry.entry_id
        }
        stock_sources = {
            "dedicated": "Dedicated stock",
            **{key: entry.title for key, entry in stock_entries.items()},
        }
        current_source = self.config_entry.data.get("stock_source") or "dedicated"
        stock_sources.setdefault(current_source, current_source)
        errors = {}
        if user_input is not None:
            try:
                user_input = dict(user_input)
                user_input.setdefault("cleaning_hours_entity", "")
                source = user_input.pop("stock_source", current_source)
                changed_source = source != current_source
                target = stock_entries.get(source)
                if changed_source:
                    ledger = self.hass.data[DOMAIN].get(self.config_entry.entry_id)
                    dependents = [
                        e
                        for e in self.hass.config_entries.async_entries(DOMAIN)
                        if e.data.get("stock_source") == self.config_entry.entry_id
                    ]
                    if (
                        not ledger
                        or dependents
                        or self.config_entry.data.get("stock_migration")
                        or (source != "dedicated" and target is None)
                    ):
                        raise ValueError(
                            "Only an empty stove without dependent stoves can change reserve"
                        )
                settings = validate_settings(user_input, current, choices)
                if (
                    settings["stove_control_enabled"]
                    and settings["stove_control_entity"]
                    != current["stove_control_entity"]
                    and settings["stove_control_entity"] not in stove_choices(self.hass)
                ):
                    raise ValueError("Choose an available stove control switch")
                settings["settings_revision"] = (
                    self.config_entry.options.get("settings_revision", 0) + 1
                )
                if changed_source and ledger.journal["events"]:
                    if target is None:
                        return self.async_abort(reason="migration_unavailable")
                    target_ledger = self.hass.data[DOMAIN].get(target.entry_id)
                    try:
                        preview = migration_preview(ledger, target_ledger)
                    except ValueError as err:
                        return self.async_abort(reason=str(err))
                    self.migration = (ledger, target_ledger, preview, settings)
                    return await self.async_step_confirm_stock()
                if changed_source:
                    data = dict(self.config_entry.data)
                    data["stock_source"] = "" if source == "dedicated" else source
                    if target:
                        data.update(
                            currency=target.data.get("currency", "EUR"),
                            season_month=target.data.get("season_month", 7),
                        )
                    self.hass.config_entries.async_update_entry(
                        self.config_entry, data=data
                    )
                return self.async_create_entry(title="", data=settings)
            except (ValueError, TypeError, OverflowError):
                errors["base"] = "invalid_settings"
        sources = {"": "Pas de poêle connecté", **stove_choices(self.hass)}
        if current["stove_entity"] not in sources:
            sources[current["stove_entity"]] = (
                current["stove_entity"] + " · indisponible"
            )
        switches = {
            "": "-",
            **{k: v for k, v in sources.items() if k.startswith("switch.")},
        }
        if current["stove_control_entity"]:
            switches.setdefault(
                current["stove_control_entity"],
                current["stove_control_entity"] + " · indisponible",
            )
        fields = {
            vol.Optional(
                "stock_source", default=current_source
            ): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=[
                        {"value": key, "label": value}
                        for key, value in stock_sources.items()
                    ],
                    mode=selector.SelectSelectorMode.DROPDOWN,
                    translation_key="stock_source",
                )
            ),
            vol.Optional(
                "cleaning_hours_entity",
                **(
                    {"default": current["cleaning_hours_entity"]}
                    if current["cleaning_hours_entity"]
                    else {}
                ),
            ): selector.EntitySelector(
                selector.EntitySelectorConfig(domain=["sensor", "input_number"])
            ),
            vol.Required("show_sidebar", default=current["show_sidebar"]): bool,
            vol.Required("name", default=current["name"]): str,
            vol.Required("language", default=current["language"]): vol.In(
                {"fr": "Français", "en": "English"}
            ),
            vol.Optional("stove_entity", default=current["stove_entity"]): vol.In(
                sources
            ),
            vol.Optional("stove_attribute", default=current["stove_attribute"]): str,
            vol.Required("stove_on_states", default=current["stove_on_states"]): str,
            vol.Required("stove_off_states", default=current["stove_off_states"]): str,
            vol.Required(
                "stove_control_enabled", default=current["stove_control_enabled"]
            ): bool,
            vol.Optional(
                "stove_control_entity", default=current["stove_control_entity"]
            ): vol.In(switches),
        }
        for key, (minimum, maximum) in RANGES.items():
            fields[vol.Required(key, default=current[key])] = vol.All(
                vol.Coerce(int), vol.Range(min=minimum, max=maximum)
            )
        for key in ("notify_enabled", "notify_recovery", "notify_actions"):
            fields[vol.Required(key, default=current[key])] = bool
        fields[
            vol.Optional("notification_action", default=current["notification_action"])
        ] = vol.In(choices)
        return self.async_show_form(
            step_id="init", data_schema=vol.Schema(fields), errors=errors
        )

    async def async_step_confirm_stock(self, user_input=None):
        source, target, preview, settings = self.migration
        errors = {}
        if user_input is not None:
            try:
                await migrate_reserve(
                    source, target, preview, user_input["opening_stock"], settings
                )
            except ValueError as err:
                reason = str(err)
                if reason in {
                    "migration_changed",
                    "migration_unavailable",
                    "migration_units",
                }:
                    return self.async_abort(reason=reason)
                errors["base"] = (
                    "migration_quantity"
                    if reason == "migration_quantity"
                    else "invalid_settings"
                )
            except OSError:
                errors["base"] = "invalid_settings"
            else:
                return self.async_create_entry(title="", data=settings)
        a, b = preview[1]
        combined = round(a + b, 4)
        return self.async_show_form(
            step_id="confirm_stock",
            data_schema=vol.Schema(
                {
                    vol.Required("opening_stock", default=combined): vol.All(
                        vol.Coerce(float), vol.Range(min=0, max=1000000)
                    )
                }
            ),
            description_placeholders={
                "source": source.entry.title,
                "target": target.entry.title,
                "source_stock": f"{a:g}",
                "target_stock": f"{b:g}",
                "combined_stock": f"{combined:g}",
            },
            errors=errors,
        )
