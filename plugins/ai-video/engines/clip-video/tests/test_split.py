"""Focused checks for two-person split-screen framing."""
import subprocess
import tempfile
import unittest
from pathlib import Path

from clipper.reframe import crop_width, crop_x, face_pair, plan_shots, shot_filter, split_crops


def sample(left=(0.25, 0.5, 0.2), right=(0.75, 0.5, 0.18)):
    return [right, left]  # unsorted on purpose


class FacePairTests(unittest.TestCase):
    def test_accepts_two_far_apart_similar_faces(self):
        pair = face_pair([sample() for _ in range(5)])
        self.assertIsNotNone(pair)
        self.assertEqual(len(pair), 2)
        self.assertAlmostEqual(pair[0][0], 0.25)
        self.assertAlmostEqual(pair[1][0], 0.75)
        self.assertAlmostEqual(pair[0][2], 0.2)
        self.assertAlmostEqual(pair[1][2], 0.18)

    def test_rejects_single_face(self):
        self.assertIsNone(face_pair([[(0.25, 0.5, 0.2)]] * 5))

    def test_rejects_tiny_second_face(self):
        self.assertIsNone(face_pair([sample(right=(0.75, 0.5, 0.05))] * 5))

    def test_rejects_pair_seen_in_only_two_of_five_samples(self):
        per_sample = [sample(), sample(), [(0.25, 0.5, 0.2)], [(0.25, 0.5, 0.2)],
                      [(0.25, 0.5, 0.2)]]
        self.assertIsNone(face_pair(per_sample))

    def test_rejects_two_faces_that_are_too_close(self):
        self.assertIsNone(face_pair([sample(right=(0.40, 0.5, 0.18))] * 5))


class PlanShotsTests(unittest.TestCase):
    def shot(self, pair):
        return [{'a': 0.0, 'b': 2.0, 'face': (0.5, 0.5, 0.2), 'pair': pair}]

    def test_wide_pair_becomes_split_and_split_false_gives_crop(self):
        shots = self.shot([(0.25, 0.5, 0.2), (0.75, 0.5, 0.2)])
        plan = plan_shots(shots, 1920, 1080)
        self.assertEqual(plan[0]['mode'], 'split')
        self.assertEqual(plan[0]['x0'], 0)
        self.assertEqual(plan[0]['focus'], [540, 960])
        self.assertEqual(plan[0]['crops'], split_crops(plan[0]['pair'], 1920, 1080))
        no_split = plan_shots(shots, 1920, 1080, split=False)
        self.assertEqual(no_split[0]['mode'], 'crop')

    def test_close_faces_get_one_crop_centred_between_them(self):
        shots = self.shot([(0.40, 0.45, 0.1), (0.60, 0.45, 0.1)])
        plan = plan_shots(shots, 1920, 1080)
        self.assertEqual(plan[0]['mode'], 'crop')
        self.assertEqual(plan[0]['x0'], crop_x(0.5, 1920, 1080))
        fx = (0.5 * 1920 - plan[0]['x0']) / crop_width(1920, 1080) * 1080
        self.assertEqual(plan[0]['focus'], [round(fx), round(0.45 * 1920)])

    def test_split_crops_are_even_and_inside_the_frame(self):
        for pair in ([(0.25, 0.5, 0.2), (0.75, 0.5, 0.2)],
                     [(0.10, 0.3, 0.35), (0.85, 0.7, 0.35)]):
            crops = split_crops(pair, 1920, 1080)
            self.assertEqual(len(crops), 2)
            for x0, y0, cw, ch in crops:
                for v in (x0, y0, cw, ch):
                    self.assertEqual(v % 2, 0)
                self.assertGreater(cw, 0)
                self.assertGreater(ch, 0)
                self.assertGreaterEqual(x0, 0)
                self.assertGreaterEqual(y0, 0)
                self.assertLessEqual(x0 + cw, 1920)
                self.assertLessEqual(y0 + ch, 1080)
            plan = plan_shots(self.shot(pair), 1920, 1080)
            self.assertEqual(plan[0]['crops'], crops)

    def test_shots_without_pair_still_crop_as_before(self):
        plan = plan_shots([{'a': 0.0, 'b': 2.0, 'face': (0.3, 0.4, 0.15)}], 1920, 1080)
        self.assertEqual(plan[0]['mode'], 'crop')
        self.assertEqual(plan[0]['x0'], crop_x(0.3, 1920, 1080))


class SplitFilterTests(unittest.TestCase):
    def test_ffmpeg_split_shot_produces_1080x1920(self):
        shot = plan_shots(
            [{'a': 0.0, 'b': 1.0, 'face': (0.5, 0.5, 0.2),
              'pair': [(0.25, 0.5, 0.2), (0.75, 0.5, 0.2)]}], 1920, 1080)[0]
        self.assertEqual(shot['mode'], 'split')
        filt = shot_filter('0:v', shot, 1920, 1080, 'v0')
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / 'split.mp4'
            cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
                   '-f', 'lavfi', '-i', 'testsrc2=size=1920x1080:rate=30:duration=1',
                   '-filter_complex', filt, '-map', '[v0]', str(dst)]
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
            self.assertEqual(r.returncode, 0, r.stderr)
            probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
                                    '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(dst)],
                                   capture_output=True, text=True, encoding='utf-8', errors='replace')
            self.assertEqual(probe.returncode, 0, probe.stderr)
            self.assertEqual(probe.stdout.strip(), '1080,1920')


if __name__ == '__main__':
    unittest.main()
