# Fixed strategy (safer early game)

def decide_action(state):
    phase = state.get("phase")
    hp = state.get("hp")
    energy = state.get("energy")
    win_prob = state.get("win_prob")
    target_hp = state.get("target_hp")
    weapon_tier = state.get("weapon_tier")

    # Early game safety
    if phase == "EARLY":
        if hp < 85:
            return "HEAL"
        if weapon_tier < 2:
            return "LOOT"
        if win_prob >= 85 and target_hp < 75 and hp > 85:
            return "ATTACK"
        return "LOOT"

    # General safety
    if hp < 80:
        return "HEAL"

    if energy < 4:
        return "REST"

    if win_prob >= 85 and target_hp < 80:
        return "ATTACK"

    return "LOOT"
