from rules import apply_rule


def test_pin_message_is_scam():
    assert apply_rule("Your bank account closes today. Send us your PIN.", "Safe") == "Scam"


def test_lowercase_pin_is_scam():
    assert apply_rule("please send your pin", "Safe") == "Scam"


def test_other_message_is_left_alone():
    assert apply_rule("Your food is on the way.", "Safe") == "Safe"
