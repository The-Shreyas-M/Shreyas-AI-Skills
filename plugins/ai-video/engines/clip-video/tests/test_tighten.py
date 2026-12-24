"""Focused checks for pause and filler cutting."""
import unittest

from clipper.tighten import FILLER, segments, slice_shots


class SegmentsTests(unittest.TestCase):
    def test_two_second_gap_is_cut_keeping_handles(self):
        words = [{'w': 'first.', 's': 0.0, 'e': 1.0}, {'w': 'second.', 's': 3.0, 'e': 4.0}]
        pieces, kept = segments(0.0, 4.0, words)
        self.assertEqual(pieces, [(0.0, 1.15), (2.90, 4.0)])
        self.assertEqual(kept, words)

    def test_short_gap_is_not_cut(self):
        words = [{'w': 'first.', 's': 0.0, 'e': 1.0}, {'w': 'second.', 's': 1.4, 'e': 2.0}]
        pieces, kept = segments(0.0, 2.0, words)
        self.assertEqual(pieces, [(0.0, 2.0)])
        self.assertEqual(kept, words)

    def test_filler_word_is_removed_and_its_span_cut(self):
        words = [{'w': 'hello', 's': 0.0, 'e': 0.5}, {'w': 'um,', 's': 0.6, 'e': 0.9},
                 {'w': 'world', 's': 1.0, 'e': 1.5}]
        pieces, kept = segments(0.0, 1.6, words)
        self.assertTrue(FILLER.match('Um,'))
        self.assertEqual(kept, [words[0], words[2]])
        self.assertEqual(pieces, [(0.0, 0.56), (0.94, 1.6)])

    def test_fillers_false_keeps_everything(self):
        words = [{'w': 'hello', 's': 0.0, 'e': 0.5}, {'w': 'um,', 's': 0.6, 'e': 0.9},
                 {'w': 'world', 's': 1.0, 'e': 1.5}]
        pieces, kept = segments(0.0, 1.6, words, fillers=False)
        self.assertEqual(kept, words)
        self.assertEqual(pieces, [(0.0, 1.6)])

    def test_all_fillers_returns_unchanged(self):
        words = [{'w': 'um', 's': 0.0, 'e': 0.3}, {'w': 'uh,', 's': 0.4, 'e': 0.7}]
        self.assertEqual(segments(0.0, 1.0, words), ([(0.0, 1.0)], words))


class SliceShotsTests(unittest.TestCase):
    def test_rebases_to_zero(self):
        shots = [{'a': 0.0, 'b': 1.0, 'mode': 'crop', 'focus': [10, 20]},
                 {'a': 1.0, 'b': 3.0, 'mode': 'fit', 'focus': [30, 40]}]
        out = slice_shots(shots, 1.0, 2.5)
        self.assertEqual(out, [{'a': 0.0, 'b': 1.5, 'mode': 'fit', 'focus': [30, 40]}])

    def test_no_overlap_returns_nearest_shot(self):
        shots = [{'a': 0.0, 'b': 1.0, 'mode': 'crop', 'focus': [10, 20]}]
        out = slice_shots(shots, 2.0, 3.0)
        self.assertEqual(len(out), 1)
        self.assertEqual((out[0]['a'], out[0]['b']), (0, 1.0))
        self.assertEqual(out[0]['mode'], 'crop')


if __name__ == '__main__':
    unittest.main()
