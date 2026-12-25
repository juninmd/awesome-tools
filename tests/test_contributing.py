"""The suggestion form and the guide must keep up with the catalog."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
FORM = (ROOT / ".github" / "ISSUE_TEMPLATE" / "sugerir-ferramenta.yml").read_text(encoding="utf-8")


class TestContributing(unittest.TestCase):
    def test_form_offers_every_category_that_takes_suggestions(self):
        sections = re.split(r"^## ", README, flags=re.M)[1:]
        categories = [s.splitlines()[0] for s in sections if "| Recurso | Descrição |" in s]
        categories.remove("Diversos")  # leftovers from the original list, closed to new items
        options = FORM.split("label: Categoria")[1].split("validations:")[0]
        self.assertEqual(re.findall(r"^\s+- (.+)$", options, flags=re.M), categories)

    def test_readme_links_to_the_guide_and_the_form(self):
        self.assertIn("(CONTRIBUTING.md)", README)
        self.assertIn("template=sugerir-ferramenta.yml", README)


if __name__ == "__main__":
    unittest.main()
