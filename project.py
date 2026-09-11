import random  # for randomly selected foods and events
import time  # dealys
import sys  # slow print text

# SET CONDITIONS
TOTALL_DAYS = 15
DAYS_PER_STAGE = 3
BAR_WIDTH_ = 20

# FOOD CATEGORIES ================================================================
# food changes (hunger,happiness,health) and prints message to player
FOODS = {
    "DAY OLD CHICKEN": (
        -30, 15, -10,
        "the goblin rips into the day old chicken with unsettling enthusiasm."
        "It is oily and grimy."
        "the goblin is drolling at the sight of it."
    ),
    "SALAD": (
        -10, -5, 5,
        "the goblin picks at the salad." "Squells."
        "this is not enough for a growing goblin"
    ),
    "SUSPICIOUS STEW": (
        -40, 5, -25,
        "Purple fumes exit the rotting wooden bowl"
        "Goblin slurps it down in one gulp"
        "Gross"
    ),
    "Golden egg": (
        -15, 20, 15,
        "The goblins eyes go wide as it bites on a golden egg shell"
        "melts and goes down its throat"
    ),
    "rat tails": (
        -20, -10, -5,
        "The goblin gnaws on the rat tail"
        "ugly scenes follows"
        "swallows them like ramen"
    ),
    "moonberries": (
        -10, 25, 10,
        "The moonberries glow faintly in the goblin's claws before he eats them."
        "odourless...." "almost ethereal"
    ),
    "ancient bone": (
        -5, 10, 0,
        "The goblin starts playing with the bone."
        "It buries and digs it up"
        "Almost like an archeologist"
    ),
    "glowing mushroom": (
        -20, 10, -15,
        "The goblin eats the glowing mushroom."
        "The goblin seems to be radiating a green glow"
    ),
    "ashy bread": (
        -25, 0, 0,
        "Solid as a rock"
        "goblin tries to swallow it whole."
        "coughs out black ash with fainting breath"
    ),
}

# GOBLIN GROWTH ========================================================================
# GOBLIN GROWTH ========================================================================
# GOBLIN GROWTH ========================================================================

STAGE_INTROS = {
    1: (
        "  ___\n"
        " <(o.o)>   Day 1: A small, warty creature is curled up in your\n"
        " _/|_|\\   woodpile. It blinks up at you. You have a goblin now.\n"
    ),
    2: (
        "  ___\n"
        " <(^.^)>  The goblin's warts have started to look almost like\n"
        " _/|=|\\  freckles. It follows you around at a suspicious distance.\n"
    ),
    3: (
        "  _____\n"
        " <(>o<)>  The goblin is taller than your knee now and has opinions\n"
        " /|===|\\ about which foods are 'acceptable'.\n"
    ),
    4: (
        "  _____\n"
        " <(?.?)>  Something is different. The goblin's shadow seems\n"
        " /|=+=|\\ longer than it should be at this hour.\n"
    ),
    5: (
        "   ___\n"
        " <(o_o)>  The goblin has reached its final growth stage. Whatever\n"
        " /|+=+|\\  it becomes next is mostly up to you now.\n"
    ),
}

# Endings========================================================================
# Endings========================================================================
# Endings========================================================================

ENDING_TEXT = {
    "goblin_dies": (
        "The goblin grows weaker with each passing day. One morning, "
        "the woodpile is empty and cold. You never do learn what "
        "happened to it."
        "<(;_;)>"
    ),
    "treasure": (
        "The goblin beckons you outside at midnight, grinning ear to "
        "ear. Beneath the old oak tree, it has dug up a chest of gold "
        "coins.... a gift, apparently, for a job well done."
        "<($u$)>"
    ),
    "loyal_companion": (
        "The goblin curls up by the fire, perfectly content. It's not "
        "going anywhere. You've made a friend for life, warts and all."
        "<3"
    ),
    "goblin_attacks": (
        "The goblin's patience finally snaps. It bares its teeth, "
        "grabs whatever isn't nailed down, and vanishes into the "
        "night, leaving nothing but claw marks on the door."
        "<(@ _ @)>"
        "Looks like you may need to sleep with one eye open"
    ),
    "goblin_leaves": (
        "One morning you wake up and the goblin is simply gone. No "
        "note, no mess, just an empty spot by the fire and a strange "
        "quiet in the house."
        "Maybe you should have treated it better"
    ),
}

# functions ========================================================================
# functions ========================================================================
# functions ========================================================================

# ============================ get food effect ============================================


def get_food_effect(food_name):
    """Return the (hunger, happiness, health, flavor_text) tuple for a food.

    Raises a ValueError if the food is not recognized, since feeding the
    goblin something that doesn't exist should never silently do nothing.
    """
    key = food_name.strip().lower()
    normalized_foods = {name.lower(): effect for name, effect in FOODS.items()}
    if key not in normalized_foods:
        raise ValueError(f"Unknown food: {food_name!r}")
    return normalized_foods[key] 
# =========================== get food effect =============================================

# =========================== stat update =============================================


def update_stats(stats, effect):
    """Apply an (hunger, happiness, health, flavor_text) effect to stats.

    Returns a *new* stats dict with all three values clamped to [0, 100].
    Does not mutate the dict that was passed in.
    """
    hunger_change, happiness_change, health_change, _ = effect
    new_stats = {
        "hunger": _clamp(stats["hunger"] + hunger_change),
        "happiness": _clamp(stats["happiness"] + happiness_change),
        "health": _clamp(stats["health"] + health_change),
    }
    return new_stats
# =========================== stat update =============================================


def _clamp(value, low=0, high=100):
    return max(low, min(high, value))

# =========================== stage determination =============================================


def determine_stage(day):
    """Map a day number (1-indexed) to a growth stage from 1 to 5."""
    if day < 1:
        raise ValueError("day must be 1 or greater")
    stage = ((day - 1) // DAYS_PER_STAGE) + 1
    return min(stage, 5)
# =========================== stage determination =============================================

# =========================== reaction determination =============================================


def check_goblin_reaction(stats):
    """Return a short mood keyword describing the goblin's current state."""
    if stats["health"] <= 0:
        return "gravely ill"
    if stats["happiness"] >= 80:
        return "ecstatic"
    if stats["happiness"] >= 50:
        return "content"
    if stats["happiness"] >= 25:
        return "sulky"
    return "hostile"
# =========================== reaction determination =============================================

# =========================== ending determination =============================================


def determine_ending(stats):
    """Decide which ending the player earns based on final stats."""
    if stats["health"] <= 0:
        return "goblin_dies"
    if stats["happiness"] >= 80 and stats["health"] >= 70:
        return "treasure"
    if stats["happiness"] >= 50:
        return "loyal_companion"
    if stats["happiness"] < 20 or stats["health"] < 20:
        return "goblin_attacks"
    return "goblin_leaves"
# =========================== ending determination =============================================

# =========================== progress determination =============================================


def render_progress_bar(current, total, width=BAR_WIDTH_):
    """Render a simple text progress bar like '[####------] Day 4/15'."""
    if total <= 0:
        raise ValueError("total must be positive")
    filled = int(width * min(current, total) / total)
    bar = "#" * filled + "-" * (width - filled)
    return f"[{bar}] Day {current}/{total}"
# =========================== progress determination =============================================

# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------

# =========================== slow speed =============================================


def _slow_print(text, delay=0.01):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()
# =========================== slow speed =============================================

# food choice


def _prompt_food_choice(options):
    print("\nWhat will you feed the goblin tonight?")
    for i, food in enumerate(options, start=1):
        print(f"  {i}. {food}")
    while True:
        choice = input("> ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Pick a number from the list.")

# random events


def _maybe_random_event(stats, rng):
    """Occasionally throw in a bit of flavor and a small stat nudge."""
    if rng.random() < 0.25:
        event_happiness = rng.choice([-10, -5, 5, 10, 15])
        stats["happiness"] = _clamp(stats["happiness"] + event_happiness)
        if event_happiness > 0:
            _slow_print(
                "\nThe goblin does something small and oddly endearing "
                "-- you're not sure what, but it lifts your spirits."
            )
        else:
            _slow_print(
                "\nThe goblin knocks something off a shelf and stares "
                "at you, daring you to react."
            )
    return stats
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------


def main():
    rng = random.Random()

    print("=" * 60)
    _slow_print("GOBLIN PET", delay=0.03)
    print("=" * 60)
    _slow_print(
        "\nYou wake up to find something small, warty, and very "
        "hungry has decided your woodpile is its new home.\n"
    )

    stats = {"hunger": 70, "happiness": 50, "health": 100}
    current_stage = 0

    for day in range(1, TOTALL_DAYS + 1):
        stage = determine_stage(day)
        if stage != current_stage:
            current_stage = stage
            print(STAGE_INTROS[stage])

        print(render_progress_bar(day, TOTALL_DAYS))

        choices = rng.sample(list(FOODS.keys()), k=3)
        food = _prompt_food_choice(choices)
        effect = get_food_effect(food)
        _slow_print(f"\n{effect[3]}")
        stats = update_stats(stats, effect)
        stats["hunger"] = _clamp(stats["hunger"] + 10)
        stats["happiness"] = _clamp(stats["happiness"] - 5)
        if stats["hunger"] >= 80:
            stats["health"] = _clamp(stats["health"] - 5)

        stats = _maybe_random_event(stats, rng)

        mood = check_goblin_reaction(stats)
        print(f"\nThe goblin seems {mood}.")
        print(
            f"(hunger: {stats['hunger']}, happiness: {stats['happiness']}, "
            f"health: {stats['health']})"
        )

        if stats["health"] <= 0:
            print("\nThe goblin's condition takes a turn for the worse...")
            break

        time.sleep(0.3)

    ending = determine_ending(stats)
    print("\n" + "=" * 60)
    _slow_print(ENDING_TEXT[ending])
    print("=" * 60)


if __name__ == "__main__":
    main()
