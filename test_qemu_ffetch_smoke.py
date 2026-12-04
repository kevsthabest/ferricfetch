"""Host-only regression checks for the bare FreeDOS smoke assertions."""

import unittest

from qemu_ffetch_smoke import stock_absence_errors


class StockAbsenceTests(unittest.TestCase):
    def test_optional_probe_names_in_values_are_not_labels_or_keys(self):
        text = "OS: FreeDOS\r\nShell: FreeCOM XMS\r\nDisk: C:\\\r\n"
        data = {"os": "FreeDOS", "shell": "FreeCOM XMS", "disk": "C:\\"}
        self.assertEqual(stock_absence_errors(text, data), [])

    def test_each_unavailable_report_item_is_caught_in_both_formats(self):
        for label, key in (
            ("XMS", "xms"), ("EMS", "ems"), ("Network", "network"),
            ("Local IP", "local_ip"), ("Ferric", "ferric"), ("Wi-Fi", "wi-fi"),
            ("Modules", "modules"), ("Stack IP", "stack_ip"),
        ):
            with self.subTest(label=label):
                self.assertEqual(stock_absence_errors(f"  {label}: unknown\r\n", {}),
                                 [f"unexpected text label {label!r}"])
                # The contract is no key, not merely an empty/null result.
                self.assertEqual(stock_absence_errors("", {key: None}),
                                 [f"unexpected JSON key {key!r}"])

    def test_independent_probes_can_fail_in_different_formats(self):
        self.assertEqual(stock_absence_errors("XMS: unknown", {"ferric": ""}),
                         ["unexpected text label 'XMS'", "unexpected JSON key 'ferric'"])


if __name__ == "__main__":
    unittest.main()
