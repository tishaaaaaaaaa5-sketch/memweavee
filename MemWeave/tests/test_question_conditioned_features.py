from __future__ import annotations

import unittest

import numpy as np

from memweave.features import (
    QUESTION_CONDITIONED_MESSAGE_FEATURES,
    build_question_conditioned_message_features,
)


class QuestionConditionedMessageFeatureTests(unittest.TestCase):
    def test_shape_and_message_counts(self) -> None:
        sessions = [
            [
                {"role": "user", "content": "the user likes green tea"},
                {"role": "assistant", "content": "green tea is popular"},
            ],
            [{"role": "user", "content": "the user enjoys hiking"}],
        ]
        result = build_question_conditioned_message_features(
            "what drink does the user like", sessions
        )
        self.assertEqual(result.shape, (2, 6))
        self.assertEqual(len(QUESTION_CONDITIONED_MESSAGE_FEATURES), 6)
        self.assertAlmostEqual(float(result[0, 4]), np.log1p(1), places=6)
        self.assertAlmostEqual(float(result[0, 5]), np.log1p(1), places=6)
        self.assertAlmostEqual(float(result[1, 4]), np.log1p(1), places=6)
        self.assertAlmostEqual(float(result[1, 5]), 0.0, places=6)

    def test_empty_vocabulary_is_handled(self) -> None:
        sessions = [[{"role": "user", "content": "the and is"}]]
        result = build_question_conditioned_message_features("the and is", sessions)
        self.assertTrue(np.isfinite(result).all())
        self.assertEqual(result.shape, (1, 6))

    def test_invalid_inputs(self) -> None:
        with self.assertRaises(ValueError):
            build_question_conditioned_message_features("question", [])
        with self.assertRaises(TypeError):
            build_question_conditioned_message_features(123, [[{"role": "user"}]])  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
