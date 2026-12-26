import unittest
from unittest.mock import patch
from pathlib import Path
from ask import search, passages, generate


class Retrieval(unittest.TestCase):
    def test_rank(self):
        hits = search(passages(Path("notes")), "When does a patch pass regression tests?")
        self.assertEqual(hits[0]["source"], "patches.md#1.1")

    def test_unknown(self):
        self.assertEqual(search(passages(Path("notes")), "zebra"), [])
        self.assertEqual(generate("what?", [], "local"), "No matching passage.")

    def test_ties(self):
        self.assertEqual(search([("a","map"),("b","map")], "map", 1)[0]["source"], "a")

    @patch("ask.urllib.request.urlopen")
    def test_citations(self, mock):
        mock.return_value.__enter__.return_value.read.side_effect = [
            b'{"response":"It works [4]"}', b'{"response":"It works [1]"}']
        hits = [{"text": "It works"}]
        self.assertIn("Could not verify", generate("why", hits, "test"))
        self.assertEqual(generate("why", hits, "test"), "It works [1]")
