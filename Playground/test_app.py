import unittest

import app


class BowlingSimulationTests(unittest.TestCase):
    def test_frame_mode_is_deterministic(self) -> None:
        frame_one = app.simulate_single_frame(0.75, 42, False)
        frame_two = app.simulate_single_frame(0.75, 42, False)
        self.assertEqual(frame_one, frame_two)

    def test_game_mode_is_deterministic(self) -> None:
        game_one = app.simulate_game(0.75, 42)
        game_two = app.simulate_game(0.75, 42)
        self.assertEqual(game_one, game_two)

    def test_non_final_frames_never_exceed_ten_pins(self) -> None:
        for seed in range(50):
            frame = app.simulate_single_frame(0.55, seed, False)
            if len(frame["rolls"]) == 2:
                self.assertLessEqual(sum(frame["rolls"]), 10)

    def test_game_has_ten_frames_and_consistent_totals(self) -> None:
        game = app.simulate_game(0.75, 42)
        self.assertEqual(len(game["frames"]), 10)
        self.assertEqual(game["frames"][-1]["cumulative_score"], game["total_score"])

    def test_wsgi_game_response_is_json(self) -> None:
        statuses = []
        headers = []

        body = b"".join(
            app.application(
                {"QUERY_STRING": "mode=game&skill=0.65&seed=11"},
                lambda status, response_headers: (statuses.append(status), headers.append(response_headers)),
            )
        )

        self.assertEqual(statuses[0], "200 OK")
        self.assertIn(("Content-Type", "application/json"), headers[0])
        self.assertIn(b'"total_score"', body)


if __name__ == "__main__":
    unittest.main()
