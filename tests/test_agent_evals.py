"""A2 (Layer 6): evals for the data-question agent.

The agent isn't deterministic, so we don't test its exact words. We test
whether its answers are *right*, against facts worked out by hand in SQL.
This is how teams test AI features, and a good interview topic.

Run with:  pytest -m agent   (calls the real API, so it costs a little;
it is NOT run in CI by default)
"""
import pytest

pytestmark = pytest.mark.agent

# A2: fill these in from your own SQL answers (S3, S4) on the full data.
EVAL_CASES = [
    # ("Which specialty has the most people waiting 18+ months in the latest month?", "<expected specialty>"),
    # ("Did the total outpatient list go up or down between January and September 2026?", "<up/down>"),
]


@pytest.mark.skip(reason="A2: agent and eval cases not written yet")
@pytest.mark.parametrize("question, expected", EVAL_CASES or [("placeholder", "placeholder")])
def test_agent_answers_correctly(question, expected):
    """Ask the agent; check the expected fact appears in its answer.

    Ideas to go further: run each question 3 times and require 3/3;
    check the agent only ever ran SELECT statements; check it gives up
    politely on a question the data can't answer.
    """
