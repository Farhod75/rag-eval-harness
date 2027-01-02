import pytest

from tests.eval_cases import ANSWERABLE, COMPLETENESS_QUESTIONS

pytestmark = pytest.mark.llm


# A cut-off answer can still contain the right fact, so the other tests don't notice it
@pytest.mark.parametrize("question", [q for q, _, _ in ANSWERABLE] + COMPLETENESS_QUESTIONS)
def test_answer_is_complete(ask, question):
    result = ask(question)
    assert result.stop_reason == "end_turn", (
        f"Answer was cut off (stop_reason={result.stop_reason}, "
        f"output_tokens={result.output_tokens}): ...{result.answer[-80:]!r}")
