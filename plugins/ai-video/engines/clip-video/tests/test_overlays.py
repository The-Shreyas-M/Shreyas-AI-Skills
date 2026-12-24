"""Checks for the hook title, progress bar and number highlighting."""
import tempfile
import unittest
from pathlib import Path

from clipper.edit import write_ass
from clipper.plan import build


BRAND = {'text': '#FFFFFF', 'accent': '#FFD60A', 'outline': '#000000'}


class OverlayTests(unittest.TestCase):
    def meta(self, **extra):
        return {'duration': 5.0, 'fps': 30, 'words': [
            {'w': 'make', 's': 0, 'e': 0.4},
            {'w': '$500', 's': 0.4, 'e': 0.9},
            {'w': 'today.', 's': 0.9, 'e': 1.4}], 'shots': [], 'splices': [], **extra}

    def ass(self, plan):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / 'overlays.ass'
            write_ass(plan, dst)
            return dst.read_text()

    def test_number_word_is_emph(self):
        plan = build(self.meta(), BRAND, {'zoom': False, 'sfx': 'none'})
        words = [w for g in plan['captions'] for w in g['words']]
        self.assertTrue(next(w for w in words if w['text'] == '$500')['emph'])

    def test_hook_lines_uppercased(self):
        plan = build(self.meta(hook_text='Make $500 today with one simple trick'), BRAND,
                     {'zoom': False, 'sfx': 'none'})
        self.assertEqual(plan['hook']['lines'], ['MAKE $500 TODAY', 'WITH ONE SIMPLE', 'TRICK'])

    def test_write_ass_has_hook_and_progress(self):
        plan = build(self.meta(hook_text='Make $500 today'), BRAND, {'zoom': False, 'sfx': 'none'})
        text = self.ass(plan)
        self.assertIn(',Hook,', text)
        self.assertIn(r'\p1', text)
        dialogues = [line for line in text.splitlines() if line.startswith('Dialogue:')]
        self.assertTrue(dialogues[0].startswith('Dialogue: 0,'))
        self.assertTrue(any(',Hook,' in line for line in dialogues))
        self.assertTrue(any(r'\p1' in line for line in dialogues))

    def test_no_hook_no_progress(self):
        plan = build(self.meta(hook_text='Make $500 today'), BRAND,
                     {'zoom': False, 'sfx': 'none', 'hook': False, 'progress': False})
        text = self.ass(plan)
        self.assertNotIn(',Hook,', text)
        self.assertNotIn(r'\p1', text)
        self.assertFalse(any(',Hook,' in line or r'\p1' in line for line in text.splitlines()
                             if line.startswith('Dialogue:')))


if __name__ == '__main__':
    unittest.main()
