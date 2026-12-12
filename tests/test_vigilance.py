from src.utils import classify_target


def test_premature():
    assert classify_target(.099, .1, .5) == "false_start"
    assert classify_target(.1, .1, .5) == "valid_response"


def test_lapse_and_miss():
    assert classify_target(.5, .1, .5) == "valid_response"
    assert classify_target(.501, .1, .5) == "lapse"
    assert classify_target(None, .1, .5) == "no_response"
