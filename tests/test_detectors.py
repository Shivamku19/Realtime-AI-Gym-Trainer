from dataclasses import dataclass
import unittest

from detectors.biceps_curl import BicepsCurlDetector
from detectors.pushup import PushUpDetector
from detectors.squat import SquatDetector


@dataclass
class Landmark:
    x: float = 0.5
    y: float = 0.5
    visibility: float = 1.0


def blank_landmarks(visibility: float = 1.0) -> list[Landmark]:
    return [Landmark(0.5, 0.5, visibility) for _ in range(33)]


class TestExerciseDetectors(unittest.TestCase):
    def test_calculate_angle_geometry(self):
        detector = SquatDetector()
        self.assertAlmostEqual(
            detector.calculate_angle((0.0, 1.0), (0.0, 0.0), (1.0, 0.0)),
            90.0,
            places=5,
        )
        self.assertAlmostEqual(
            detector.calculate_angle((0.0, 1.0), (0.0, 0.0), (0.0, -1.0)),
            180.0,
            places=5,
        )
        self.assertEqual(
            detector.calculate_angle((0.0, 0.0), (0.0, 0.0), (1.0, 0.0)),
            0.0,
        )

    def test_squat_rep_cycle_and_reset(self):
        detector = SquatDetector()

        # Deep squat position: left knee angle ~90 degrees (< 100)
        down = blank_landmarks()
        down[11] = Landmark(0.5, 0.2, 1.0)  # left shoulder
        down[23] = Landmark(0.5, 0.5, 1.0)  # left hip
        down[25] = Landmark(0.6, 0.5, 1.0)  # left knee
        down[27] = Landmark(0.6, 0.8, 1.0)  # left ankle

        res_down = detector.process(down)
        self.assertEqual(res_down["reps"], 0)
        self.assertEqual(res_down["depth_status"], "GOOD DEPTH")

        # Standing position: left knee angle 180 degrees (>= 160)
        up = blank_landmarks()
        up[11] = Landmark(0.5, 0.2, 1.0)
        up[23] = Landmark(0.5, 0.5, 1.0)
        up[25] = Landmark(0.5, 0.7, 1.0)
        up[27] = Landmark(0.5, 0.9, 1.0)

        res_up = detector.process(up)
        self.assertEqual(res_up["reps"], 1)
        self.assertEqual(res_up["depth_status"], "STANDING")

        detector.reset()
        self.assertEqual(detector.reps, 0)
        self.assertIsNone(detector.stage)

    def test_squat_ignores_low_visibility_landmarks(self):
        detector = SquatDetector()
        hidden = blank_landmarks(visibility=0.3)
        hidden[23] = Landmark(0.5, 0.5, 0.3)
        hidden[25] = Landmark(0.6, 0.5, 0.3)
        hidden[27] = Landmark(0.6, 0.8, 0.3)

        res = detector.process(hidden)
        self.assertEqual(res["reps"], 0)
        self.assertEqual(res["depth_status"], "N/A")

    def test_biceps_curl_rep_and_elbow_drift(self):
        detector = BicepsCurlDetector()

        # Curled up (~26 degrees < 50) with elbow drifting horizontally
        curled = blank_landmarks()
        curled[11] = Landmark(0.4, 0.3, 1.0)
        curled[12] = Landmark(0.6, 0.3, 1.0)
        curled[23] = Landmark(0.4, 0.6, 1.0)
        curled[24] = Landmark(0.6, 0.6, 1.0)
        curled[13] = Landmark(0.55, 0.5, 1.0)  # drift 0.15 > 0.06
        curled[15] = Landmark(0.42, 0.32, 1.0)

        res_up = detector.process(curled)
        self.assertEqual(res_up["shoulder_status"], "ELBOW DRIFTING")
        self.assertEqual(res_up["swing_status"], "NO SWING")
        self.assertEqual(res_up["reps"], 0)

        # Extended down (180 degrees > 160) with stable elbow
        extended = blank_landmarks()
        extended[11] = Landmark(0.4, 0.3, 1.0)
        extended[12] = Landmark(0.6, 0.3, 1.0)
        extended[23] = Landmark(0.4, 0.6, 1.0)
        extended[24] = Landmark(0.6, 0.6, 1.0)
        extended[13] = Landmark(0.4, 0.5, 1.0)
        extended[15] = Landmark(0.4, 0.7, 1.0)

        res_down = detector.process(extended)
        self.assertEqual(res_down["shoulder_status"], "STABLE")
        self.assertEqual(res_down["reps"], 1)

    def test_pushup_rep_and_hip_alignment(self):
        detector = PushUpDetector()

        # Bottom of push-up (< 90 deg elbow), straight body
        down = blank_landmarks()
        down[11] = Landmark(0.3, 0.5, 1.0)
        down[13] = Landmark(0.3, 0.7, 1.0)
        down[15] = Landmark(0.5, 0.65, 1.0)
        down[23] = Landmark(0.5, 0.5, 1.0)
        down[27] = Landmark(0.7, 0.5, 1.0)

        res_down = detector.process(down)
        self.assertEqual(res_down["hip_status"], "LEVEL")
        self.assertEqual(res_down["reps"], 0)

        # Top plank (180 deg elbow)
        up = blank_landmarks()
        up[11] = Landmark(0.3, 0.5, 1.0)
        up[13] = Landmark(0.3, 0.6, 1.0)
        up[15] = Landmark(0.3, 0.7, 1.0)
        up[23] = Landmark(0.5, 0.5, 1.0)
        up[27] = Landmark(0.7, 0.5, 1.0)

        res_up = detector.process(up)
        self.assertEqual(res_up["reps"], 1)


if __name__ == "__main__":
    unittest.main()
