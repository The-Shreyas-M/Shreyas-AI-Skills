"""Checks for split-screen shots: neutral camera, caption and hook placement."""
import tempfile
import unittest
from pathlib import Path

from clipper.edit import write_ass
from clipper.plan import build, mode_at


BRAND = {'text': '#FFFFFF', 'accent': '#FFD60A', 'outline': '#000000'}
NEUTRAL = [1.0, 540.0, 960.0]


class SplitPlanTests(unittest.TestCase):
    def meta(self, **extra):
        return {
            'duration': 6.0, 'fps': 30,
            'words': [
                {'w': 'first', 's': 0.0, 'e': 0.5},
                {'w': 'line.', 's': 0.6, 'e': 1.2},
                {'w': 'second', 's': 3.2, 'e': 3.8},
                {'w': 'line.', 's': 4.0, 'e': 4.6},
            ],
            'shots': [
                {'t0': 0.0, 't1': 3.0, 'mode': 'solo', 'focus': [540, 800]},
                {'t0': 3.0, 't1': 6.0, 'mode': 'split', 'focus': [540, 960]},
            ],
            'splices': [], **extra,
        }

    def plan(self, meta, **opts):
        return build(meta, BRAND, {'sfx': 'none', **opts})

    def ass(self, plan):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / 'split.ass'
            write_ass(plan, dst)
            return dst.read_text()

    def test_mode_at(self):
        shots = self.meta()['shots']
        self.assertEqual(mode_at(shots, 1.0), 'solo')
        self.assertEqual(mode_at(shots, 4.0), 'split')
        self.assertEqual(mode_at(shots, 9.0), 'split')
        self.assertIsNone(mode_at([], 1.0))
        self.assertIsNone(mode_at([{'t0': 0, 't1': 1}], 0.5))

    def test_split_shot_cam_is_neutral_and_solo_zooms(self):
        plan = self.plan(self.meta())
        fps = plan['fps']
        cam = plan['cam']
        for f, frame in enumerate(cam):
            if f / fps >= 3.0:
                self.assertEqual(frame, NEUTRAL, f'frame {f}')
        self.assertTrue(any(cam[f][0] != 1.0 for f in range(0, 90)))

    def test_caption_y_only_in_split(self):
        caps = self.plan(self.meta())['captions']
        self.assertEqual(len(caps), 2)
        self.assertNotIn('y', caps[0])
        self.assertEqual(caps[1]['y'], 960)

    def test_hook_y_when_split_starts_before_hook_ends(self):
        plan = self.plan(self.meta(hook_text='Make $500 today'))
        self.assertEqual(plan['hook']['y'], 230)

    def test_hook_y_when_split_starts_after_hook_ends(self):
        meta = self.meta(hook_text='Make $500 today', shots=[
            {'t0': 0.0, 't1': 4.0, 'mode': 'solo', 'focus': [540, 800]},
            {'t0': 4.0, 't1': 6.0, 'mode': 'split', 'focus': [540, 960]},
        ])
        self.assertEqual(self.plan(meta)['hook']['y'], 250)

    def test_write_ass_split_caption_position(self):
        text = self.ass(self.plan(self.meta()))
        self.assertIn(r'\pos(540,960)', text)
        self.assertIn(r'\pos(540,1270)', text)


if __name__ == '__main__':
    unittest.main()
