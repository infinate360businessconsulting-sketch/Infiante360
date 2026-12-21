import csv, os, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OK = {"not_started", "drafted", "approved", "submitted", "live", "rejected", "do_not_submit"}


class OffpageTests(unittest.TestCase):
    def setUp(self):
        self.rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "offpage", "directories.csv"), encoding="utf-8")))

    def test_unique_ids_and_valid_status(self):
        ids = [r["id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        for r in self.rows:
            self.assertIn(r["status"], OK)

    def test_urls_https_and_no_unsupported_live_claims(self):
        for r in self.rows:
            if r["url"]:
                self.assertTrue(r["url"].startswith("https://"), r["id"])
            if r["status"] == "live":
                self.assertTrue(r["live_url"].startswith("https://"), r["id"])

    def test_inventory_is_curated_not_bulk(self):
        self.assertLess(len(self.rows), 200)


if __name__ == "__main__":
    unittest.main()
