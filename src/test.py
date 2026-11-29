def test_decide_result_knows_who_beats_who():
    assert decide_result("rock", "scissors") == "win"
    assert decide_result("rock", "paper") == "loss"
    assert decide_result("rock", "rock") == "tie"


def test_win_rate_is_a_rounded_percentage():
    game_stats["wins"] = 2
    game_stats["losses"] = 1
    assert get_win_rate() == 67
