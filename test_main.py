import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryTests(unittest.TestCase):
    def test_exact_entry_and_length(self):
        self.assertEqual(main.ENTRY, "Santal 33 at the Kitchen Table (inspired-by) — 100.00g batch\nPerfumer's alcohol (190-proof) 80.90g; sandalwood oil 6.00g; cedarwood oil 4.00g; ambroxan 3.00g; cardamom oil 1.50g; iris (alpha-isomethyl ionone) 1.50g; leather accord (10% in DPG) 1.00g; papyrus (cypriol oil) 0.80g; violet leaf absolute 0.30g; distilled water 1.00g. Total: 100.00g.\nMethod: weigh all on a 0.01g scale into a glass bottle. Add ambroxan to the alcohol first; swirl in warm (not hot) water until dissolved. Add sandalwood, cedar, cypriol, leather accord, iris, cardamom, violet leaf, then water last. Cap, shake 1 minute.\nMaceration/curing: store dark and cool 4 weeks, shaking daily the first week, then weekly; rest 2 more weeks before use (6 weeks total) so spice softens and woods/ambrox fuse. Filter through a coffee filter if cloudy.\nPatch test: dab a drop on the inner elbow, wait 24 hours, and do not use if redness, itching or burning appears. Flammable — keep from flame, eyes, broken skin and children.")
        self.assertEqual(len(main.ENTRY), 991)
        self.assertLessEqual(len(main.ENTRY), 1000)
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

    def test_grams_and_percentages_sum_exactly(self):
        from decimal import Decimal
        grams = [Decimal(g) for g in
                 __import__("re").findall(r"(\d+\.\d{2})g",
                                           main.ENTRY.split("\n")[1])]
        self.assertEqual(grams[-1], Decimal("100.00"))  # stated total
        ingredients = grams[:-1]
        self.assertEqual(len(ingredients), 10)
        self.assertEqual(sum(ingredients), Decimal("100.00"))
        # Grams of a 100g batch are numerically its percentages.
        self.assertEqual(sum(ingredients) / 100 * 100, Decimal("100.00"))
        self.assertEqual(max(ingredients), Decimal("80.90"))  # alcohol

    def test_all_notes_and_safety_present(self):
        lowered = main.ENTRY.lower()
        for beat in ("sandalwood", "cardamom", "iris", "violet",
                     "ambroxan", "leather", "papyrus", "cedar",
                     "maceration", "6 weeks total", "patch test",
                     "24 hours", "flammable"):
            self.assertIn(beat, lowered)

    def test_rejects_bad_shapes(self):
        bad_entries = [
            "",
            "   ",
            "x" * 1001,
            " " + main.ENTRY,
            main.ENTRY + " ",
            '"' + main.ENTRY + '"',
            main.ENTRY.replace("80.90g", "80.91g"),  # grams sum to 100.01
            main.ENTRY.replace("violet leaf", "green leaf"),  # note gone
            main.ENTRY.replace("Patch test", "Skin check"),  # no warning
            main.ENTRY.replace("Maceration/curing", "Resting"),
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad[:60]):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_write_and_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            self.assertEqual(main.write_entry(path), main.ENTRY)
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.ENTRY.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
