from spending_analyser.llm import build_prompt, parse_reply

CATEGORIES = ["Eating out", "Groceries", "Self care"]

def test_exact_reply():
    assert parse_reply("Self care", CATEGORIES) == "Self care"

def test_reply_ignores_case():
    assert parse_reply("self CARE", CATEGORIES) == "Self care"

def test_reply_ignores_full_stop_and_spaces():
    assert parse_reply("    Self care.\n", CATEGORIES) == "Self care"

def test_unknown_reply_is_none():
    assert parse_reply("Health", CATEGORIES) is None

def test_sentences_reply_is_none():
    assert parse_reply("The category is Self care", CATEGORIES) is None

def test_empty_reply_is_none():
    assert parse_reply("", CATEGORIES) is None

def test_prompt_contains_descriptions_and_categories():
    prompt = build_prompt("BOOTS 1234 LONDON", CATEGORIES)
    assert "BOOTS 1234 LONDON" in prompt
    for category in CATEGORIES:
        assert category in prompt