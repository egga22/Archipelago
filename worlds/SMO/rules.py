from worlds.generic.Rules import set_rule


def set_rules(world) -> None:
    multiworld = world.multiworld
    player = world.player

    # --- Kingdom Progression Rules (Per-Kingdom Moon Requirements) ---

    set_rule(
        multiworld.get_entrance("Cap Kingdom -> Cascade Kingdom", player),
        lambda state: True,
    )

    set_rule(
        multiworld.get_entrance("Cascade Kingdom -> Sand Kingdom", player),
        lambda state: state.has("Cascade Kingdom Moon", player, 5),
    )

    set_rule(
        multiworld.get_entrance("Sand Kingdom -> Lake Kingdom", player),
        lambda state: state.has("Sand Kingdom Moon", player, 16),
    )

    set_rule(
        multiworld.get_entrance("Lake Kingdom -> Wooded Kingdom", player),
        lambda state: state.has("Lake Kingdom Moon", player, 8),
    )

    set_rule(
        multiworld.get_entrance("Wooded Kingdom -> Cloud Kingdom", player),
        lambda state: state.has("Wooded Kingdom Moon", player, 16),
    )

    set_rule(
        multiworld.get_entrance("Cloud Kingdom -> Lost Kingdom", player),
        lambda state: True,
    )

    set_rule(
        multiworld.get_entrance("Lost Kingdom -> Metro Kingdom", player),
        lambda state: state.has("Lost Kingdom Moon", player, 10),
    )

    set_rule(
        multiworld.get_entrance("Metro Kingdom -> Snow Kingdom", player),
        lambda state: state.has("Metro Kingdom Moon", player, 20),
    )

    set_rule(
        multiworld.get_entrance("Snow Kingdom -> Seaside Kingdom", player),
        lambda state: state.has("Snow Kingdom Moon", player, 10),
    )

    set_rule(
        multiworld.get_entrance("Seaside Kingdom -> Luncheon Kingdom", player),
        lambda state: state.has("Seaside Kingdom Moon", player, 10),
    )

    set_rule(
        multiworld.get_entrance("Luncheon Kingdom -> Ruined Kingdom", player),
        lambda state: state.has("Luncheon Kingdom Moon", player, 18),
    )

    set_rule(
        multiworld.get_entrance("Ruined Kingdom -> Bowser's Kingdom", player),
        lambda state: state.has("Ruined Kingdom Moon", player, 3),
    )

    set_rule(
        multiworld.get_entrance("Bowser's Kingdom -> Moon Kingdom", player),
        lambda state: state.has("Bowser's Kingdom Moon", player, 20),
    )
    # --- Ability Gated Moons ---

    def require(*items):
        return lambda state: all(state.has(item, player) for item in items)

    # Exact per-moon requirements
    # Add moon requirements here as you identify them from gameplay or guides
    # Format: "Kingdom Moon #": ["ability1", "ability2", ...]
    moon_requirements = {
        # Example format:
        # "Sand Kingdom Moon 12": ["Ground Pound"],
        # "Cascade Kingdom Moon 8": ["Capture"],
        # "Wooded Kingdom Moon 22": ["Ground Pound", "Capture"],
    }

    for moon, abilities in moon_requirements.items():
        set_rule(
            multiworld.get_location(moon, player),
            require(*abilities),
        )
    # --- Completion Condition ---

    world.multiworld.completion_condition[player] = (
        lambda state: state.has("Moon Kingdom Moon", player, 1)
    )