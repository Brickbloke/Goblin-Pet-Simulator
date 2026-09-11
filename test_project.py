
import pytest

from project import (
    get_food_effect,
    update_stats,
    determine_stage,
    check_goblin_reaction,
    determine_ending,
    render_progress_bar,
)

#=========================== test food effect =============================================

def test_get_food_effect_known_food():
    hunger, happiness, health, flavor_text = get_food_effect("salad")
    assert hunger == -10
    assert happiness == -5
    assert health == 5
    assert isinstance(flavor_text, str) and len(flavor_text) > 0


def test_get_food_effect_case_and_whitespace_insensitive():
    assert get_food_effect("  Golden Apple  ") == get_food_effect("golden apple")


def test_get_food_effect_unknown_food_raises():
    with pytest.raises(ValueError):
        get_food_effect("shoe leather")

#=========================== test food effect =============================================

#=========================== test update effect =============================================
def test_update_stats_applies_changes():
    stats = {"hunger": 50, "happiness": 50, "health": 50}
    effect = (-10, 5, -5, "flavor")
    new_stats = update_stats(stats, effect)
    assert new_stats == {"hunger": 40, "happiness": 55, "health": 45}


def test_update_stats_does_not_mutate_input():
    stats = {"hunger": 50, "happiness": 50, "health": 50}
    effect = (-10, 5, -5, "flavor")
    update_stats(stats, effect)
    assert stats == {"hunger": 50, "happiness": 50, "health": 50}


def test_update_stats_clamps_to_valid_range():
    stats = {"hunger": 5, "happiness": 95, "health": 2}
    effect = (-50, 50, -50, "flavor")
    new_stats = update_stats(stats, effect)
    assert new_stats == {"hunger": 0, "happiness": 100, "health": 0}
#=========================== test update effect =============================================

#=========================== test determination effect =============================================
def test_determine_stage_first_day_is_stage_one():
    assert determine_stage(1) == 1


def test_determine_stage_boundaries():
    assert determine_stage(3) == 1
    assert determine_stage(4) == 2
    assert determine_stage(9) == 3
    assert determine_stage(10) == 4


def test_determine_stage_caps_at_five():
    assert determine_stage(15) == 5
    assert determine_stage(100) == 5


def test_determine_stage_rejects_invalid_day():
    with pytest.raises(ValueError):
        determine_stage(0)
#=========================== test determination effect =============================================

#=========================== test reaction effect =============================================
def test_check_goblin_reaction_ecstatic():
    stats = {"hunger": 20, "happiness": 90, "health": 90}
    assert check_goblin_reaction(stats) == "ecstatic"


def test_check_goblin_reaction_hostile():
    stats = {"hunger": 80, "happiness": 10, "health": 50}
    assert check_goblin_reaction(stats) == "hostile"


def test_check_goblin_reaction_gravely_ill_overrides_happiness():
    stats = {"hunger": 90, "happiness": 90, "health": 0}
    assert check_goblin_reaction(stats) == "gravely ill"
#=========================== test reaction effect =============================================

#=========================== test ending effect =============================================
def test_determine_ending_treasure():
    stats = {"hunger": 20, "happiness": 85, "health": 80}
    assert determine_ending(stats) == "treasure"


def test_determine_ending_loyal_companion():
    stats = {"hunger": 30, "happiness": 60, "health": 60}
    assert determine_ending(stats) == "loyal_companion"


def test_determine_ending_goblin_attacks():
    stats = {"hunger": 90, "happiness": 10, "health": 40}
    assert determine_ending(stats) == "goblin_attacks"


def test_determine_ending_goblin_dies():
    stats = {"hunger": 90, "happiness": 40, "health": 0}
    assert determine_ending(stats) == "goblin_dies"
#=========================== test ending effect =============================================

#=========================== test progress bar effect =============================================
def test_render_progress_bar_empty():
    assert render_progress_bar(0, 10, width=10) == "[----------] Day 0/10"


def test_render_progress_bar_full():
    assert render_progress_bar(10, 10, width=10) == "[##########] Day 10/10"


def test_render_progress_bar_partial():
    assert render_progress_bar(5, 10, width=10) == "[#####-----] Day 5/10"


def test_render_progress_bar_rejects_zero_total():
    with pytest.raises(ValueError):
        render_progress_bar(1, 0)
#=========================== test progress bar effect =============================================
