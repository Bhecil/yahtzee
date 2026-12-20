from game.game import new_game


def test_new_game():
    state = new_game()
    assert state["dice"] == [None] * 5
    assert state["kept"] == [None] * 5
    assert state["rolls_left"] == 3
    assert state["scores"] == [None] * 13
