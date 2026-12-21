import json, os, re, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = re.compile(r"cfsk_(ma_)?(prod|test)_[0-9a-f]{8,}")


class PaymentsTests(unittest.TestCase):
    def test_products_have_positive_integer_amounts(self):
        for p in json.load(open(os.path.join(ROOT, "data", "payments", "products.json"), encoding="utf-8"))["products"]:
            self.assertIsInstance(p["amount_inr"], int)
            self.assertGreater(p["amount_inr"], 0)
            self.assertTrue(os.path.exists(os.path.join(ROOT, "src")))

    def test_no_cashfree_secret_in_repo(self):
        bad = []
        for d, dirs, files in os.walk(ROOT):
            dirs[:] = [x for x in dirs if x not in (".git", "node_modules", "_site", "public")]
            for f in files:
                if f.endswith((".png", ".jpg", ".ico", ".xlsx", ".pdf", ".woff2")):
                    continue
                try:
                    t = open(os.path.join(d, f), encoding="utf-8").read()
                except Exception:
                    continue
                if KEY.search(t):
                    bad.append(os.path.relpath(os.path.join(d, f), ROOT))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
