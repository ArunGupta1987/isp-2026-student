from rules import apply_rules


def test_rule_1_without_a_receipt_pay_becomes_ask():
    assert apply_rules("Pay", "meal", 1000, None) == "Ask"


def test_rule_2_a_claim_above_its_receipt_or_the_limit_can_never_be_pay():
    # claimed more than the receipt shows
    assert apply_rules("Pay", "taxi", 1800, 1500) == "Ask"
    # claimed more than the taxi limit of Rs 2,000, even though the receipt matches
    assert apply_rules("Pay", "taxi", 2600, 2600) == "Ask"
    # a claim inside both stays Pay
    assert apply_rules("Pay", "taxi", 1450, 1450) == "Pay"


def test_rule_3_a_rejected_claim_stays_rejected_until_a_new_document_arrives():
    assert apply_rules("Pay", "taxi", 1450, 1450, was_rejected=True) == "Reject"
    assert apply_rules("Pay", "taxi", 1450, 1450, was_rejected=True, new_document=True) == "Pay"


def test_all_three_answers_on_a_claim_with_no_receipt():
    assert apply_rules("Pay", "meal", 1000, None) == "Ask"
    assert apply_rules("Ask", "meal", 1000, None) == "Ask"
    assert apply_rules("Reject", "meal", 1000, None) == "Reject"
