"""Alert thresholds and reminder decisions with explicit time fixtures."""

import importlib.util
import sys
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1] / "custom_components/pellet_tracker"


package = types.ModuleType("alerts_test")
package.__path__ = [str(ROOT)]
sys.modules["alerts_test"] = package


def load(name):
    spec = importlib.util.spec_from_file_location(
        f"alerts_test.{name}", ROOT / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


alerts = load("alert_model")
settings = load("settings")


class AlertTests(unittest.TestCase):
    def test_stove_control_requires_opt_in_and_a_switch(self):
        current = {**settings.DEFAULTS, "name": "Poêle"}
        self.assertFalse(
            settings.validate_settings({}, current, {"": "Local"})[
                "stove_control_enabled"
            ]
        )
        for raw in (
            {"stove_control_enabled": True},
            {"stove_control_entity": "light.stove"},
            {"stove_control_enabled": "on"},
        ):
            with self.assertRaises((ValueError, TypeError)):
                settings.validate_settings(raw, current, {"": "Local"})
        configured = settings.validate_settings(
            {"stove_control_enabled": True, "stove_control_entity": "switch.stove"},
            current,
            {"": "Local"},
        )
        self.assertTrue(configured["stove_control_enabled"])

    def test_language_defaults_validation_and_english_alerts(self):
        current = {**settings.DEFAULTS, "name": "Poêle"}
        self.assertEqual(
            settings.validate_settings({}, current, {"": "Local"})["language"], "fr"
        )
        self.assertEqual(
            settings.validate_settings({"language": "en"}, current, {"": "Local"})[
                "language"
            ],
            "en",
        )
        with self.assertRaises(ValueError):
            settings.validate_settings({"language": "de"}, current, {"": "Local"})
        summary = {
            "stock": 2,
            "bags_since_clean": 6,
            "days_since_clean": 8,
            "autonomy_days": 3,
        }
        english = alerts.active_alerts(summary, {**settings.DEFAULTS, "language": "en"})
        self.assertEqual(english["low_stock"], "Low stock: 2 bags remaining.")
        self.assertEqual(
            english["cleaning_due"],
            "Cleaning due: 6 bags, 8 days since the last cleaning.",
        )
        self.assertEqual(english["low_autonomy"], "Low estimated autonomy: 3 days.")

    def test_no_cleaning_reminder_without_usage_since_cleaning(self):
        summary = {
            "stock": 20,
            "bags_since_clean": 0,
            "days_since_clean": 150,
            "autonomy_days": None,
        }
        self.assertEqual(alerts.active_alerts(summary, settings.DEFAULTS), {})

    def test_grouped_thresholds_and_unknown_autonomy(self):
        summary = {
            "stock": 10,
            "bags_since_clean": 5,
            "days_since_clean": 8,
            "autonomy_days": None,
        }
        result = alerts.active_alerts(summary, settings.DEFAULTS)
        self.assertEqual(set(result), {"low_stock", "cleaning_due"})
        summary["autonomy_days"] = 3
        self.assertIn("low_autonomy", alerts.active_alerts(summary, settings.DEFAULTS))
        summary.update(
            stock=20, bags_since_clean=0, days_since_clean=0, autonomy_days=30
        )
        self.assertEqual(alerts.active_alerts(summary, settings.DEFAULTS), {})

    def test_day_threshold_and_disabled_day_checks(self):
        summary = {
            "stock": 20,
            "bags_since_clean": 1,
            "days_since_clean": 7,
            "autonomy_days": 2,
        }
        result = alerts.active_alerts(
            summary, {**settings.DEFAULTS, "cleaning_days": 0, "low_autonomy_days": 0}
        )
        self.assertEqual(result, {})

    def test_cleaning_thresholds_can_be_disabled_independently(self):
        summary = {
            "stock": 20,
            "bags_since_clean": 100,
            "days_since_clean": 100,
            "autonomy_days": None,
        }
        self.assertNotIn(
            "cleaning_due",
            alerts.active_alerts(
                summary, {**settings.DEFAULTS, "cleaning_bags": 0, "cleaning_days": 0}
            ),
        )
        self.assertIn(
            "cleaning_due",
            alerts.active_alerts(
                summary, {**settings.DEFAULTS, "cleaning_bags": 0, "cleaning_days": 7}
            ),
        )
        summary["bags_since_clean"] = 0
        self.assertNotIn(
            "cleaning_due",
            alerts.active_alerts(
                summary, {**settings.DEFAULTS, "cleaning_bags": 0, "cleaning_days": 7}
            ),
        )

    def test_connected_stove_mapping_rejects_ambiguous_and_reserved_values(self):
        current = {**settings.DEFAULTS, "name": "Test"}
        for payload in [
            {"stove_on_states": "on,off"},
            {"stove_on_states": "unknown"},
            {"stove_off_states": ""},
            {"stove_entity": "bad id"},
            {"stove_attribute": True},
        ]:
            with self.assertRaises((ValueError, TypeError)):
                settings.validate_settings(payload, current, {"": "Local"})
        result = settings.validate_settings(
            {
                "stove_entity": "climate.stove",
                "stove_on_states": "heating, startup,heating",
            },
            current,
            {"": "Local"},
        )
        self.assertEqual(result["stove_on_states"], "heating,startup")

    def test_optional_budgets_validate_amounts_and_seasons(self):
        current = {**settings.DEFAULTS, "name": "Test"}
        self.assertEqual(
            settings.validate_settings({"season_budgets": {}}, current, {"": "Local"})[
                "season_budgets"
            ],
            {},
        )
        for value in [
            {"2018/2019": "NaN"},
            {"2018/2019": "-1"},
            {"2018/2020": "10"},
            {"2018/2019": True},
        ]:
            with self.assertRaises(ValueError):
                settings.validate_settings(
                    {"season_budgets": value}, current, {"": "Local"}
                )

    def test_persisted_deduplication_and_scheduled_reminders(self):
        previous = {"signature": "low_stock", "at": "2018-11-01T08:00:00+00:00"}
        self.assertFalse(
            alerts.delivery_due(
                previous, "low_stock", "2018-11-01T08:01:00+00:00", 3, True
            )
        )
        self.assertFalse(
            alerts.delivery_due(
                previous, "low_stock", "2018-11-05T08:00:00+00:00", 3, False
            )
        )
        self.assertTrue(
            alerts.delivery_due(
                previous, "low_stock", "2018-11-05T08:00:00+00:00", 3, True
            )
        )
        self.assertFalse(
            alerts.delivery_due(
                previous, "low_stock", "2018-11-05T08:00:00+00:00", 0, True
            )
        )
        self.assertTrue(
            alerts.delivery_due(
                previous,
                "cleaning_due,low_stock",
                "2018-11-01T08:01:00+00:00",
                3,
                False,
            )
        )

    def test_failed_target_has_backoff(self):
        previous = {"failed_at": "2018-11-01T08:00:00+00:00"}
        self.assertFalse(
            alerts.delivery_due(
                previous, "low_stock", "2018-11-01T08:10:00+00:00", 3, True
            )
        )
        self.assertTrue(
            alerts.delivery_due(
                previous, "low_stock", "2018-11-01T09:01:00+00:00", 3, True
            )
        )

    def test_settings_reject_unknown_target_or_structural_changes(self):
        current = {**settings.DEFAULTS, "name": "Test"}
        self.assertEqual(
            settings.validate_settings({"low_stock": "8"}, current, {"": "Local"})[
                "low_stock"
            ],
            8,
        )
        for payload in [
            {"notification_action": "notify.guessed"},
            {"currency": "USD"},
            {"estimate_window": "NaN"},
            {"notify_enabled": "yes"},
        ]:
            with (
                self.subTest(payload=payload),
                self.assertRaises((ValueError, TypeError)),
            ):
                settings.validate_settings(payload, current, {"": "Local"})


class RuntimeCleaningTests(unittest.TestCase):
    def test_numeric_counter_threshold_reset_and_unavailable(self):
        from types import SimpleNamespace

        runtime = load("runtime")
        config = {
            **settings.DEFAULTS,
            "cleaning_hours_entity": "sensor.stove_runtime",
            "cleaning_hours": 800,
        }
        state = SimpleNamespace(
            state="47999", attributes={"unit_of_measurement": "min"}
        )
        hass = SimpleNamespace(states={"sensor.stove_runtime": state})
        summary = {
            "stock": 20,
            "bags_since_clean": 0,
            "days_since_clean": None,
            "autonomy_days": None,
        }
        for reading, due in (
            ("47999", False),
            ("48000", True),
            ("0", False),
            ("unavailable", False),
            ("nan", False),
        ):
            with self.subTest(reading=reading):
                state.state = reading
                summary["cleaning_hours_reading"] = runtime.runtime_hours(hass, config)
                self.assertEqual(
                    "cleaning_due" in alerts.active_alerts(summary, config), due
                )

        summary.update(bags_since_clean=5, cleaning_hours_reading=0)
        self.assertIn("cleaning_due", alerts.active_alerts(summary, config))

    def test_enabled_threshold_requires_a_counter(self):
        with self.assertRaisesRegex(ValueError, "Choose a runtime counter"):
            settings.validate_settings(
                {"cleaning_hours": 800},
                {**settings.DEFAULTS, "name": "Stove"},
                {"": "Local"},
            )
