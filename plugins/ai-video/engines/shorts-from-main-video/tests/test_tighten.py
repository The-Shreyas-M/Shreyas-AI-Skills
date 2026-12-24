import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from pieces import is_key, pieces

WORDS = [(0.1, 0.4, 'We'), (0.5, 0.9, 'made'), (3.0, 3.5, '$500'), (3.6, 4.0, 'um'), (4.1, 4.5, 'today.')]


def said(ps):
    return [t for _, _, ws in ps for _, _, t in ws]


class Tighten(unittest.TestCase):
    def test_pause_and_filler_are_cut(self):
        ps = pieces([(0.0, 4.7)], WORDS)
        self.assertGreater(len(ps), 1)
        self.assertLess(sum(b - a for a, b, _ in ps), 3.0)
        self.assertEqual(said(ps), ['We', 'made', '$500', 'today.'])

    def test_keep_pauses(self):
        ps = pieces([(0.0, 4.7)], WORDS, keep=True)
        self.assertEqual(len(ps), 1)
        self.assertIn('um', said(ps))

    def test_clean_speech_stays_whole(self):
        ps = pieces([(0.0, 1.0)], WORDS)
        self.assertEqual(len(ps), 1)

    def test_key_words(self):
        for t in ('$500,', '40%', '10x'):
            self.assertTrue(is_key(t), t)
        self.assertTrue(is_key('Free!', ['free']))
        self.assertFalse(is_key('made'))


if __name__ == '__main__':
    unittest.main()
