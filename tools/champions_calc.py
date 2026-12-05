"""
Pokémon Champions (Regulation M-D) Stat & Damage Calculator.

Implements:
- Level 50 Stat Points (SP) system:
  - All IVs fixed at 31 (no A0/S0).
  - 0 <= SP <= 32 per stat, total SP <= 66.
  - HP = floor((2*Base + 31)*50/100) + 60 + SP = Base + 75 + SP
  - Other = floor((floor((2*Base + 31)*50/100) + 5 + SP) * Nature)
- Standard Gen 8/9 4096-scale single-battle damage formula with exact pokeRound.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

# Type effectiveness chart (Attacking -> Defending -> multiplier)
TYPES = [
    "Normal", "Fire", "Water", "Electric", "Grass", "Ice",
    "Fighting", "Poison", "Ground", "Flying", "Psychic", "Bug",
    "Rock", "Ghost", "Dragon", "Dark", "Steel", "Fairy",
]

CHART: Dict[str, Dict[str, float]] = {
    "Normal":   {"Rock": 0.5, "Ghost": 0.0, "Steel": 0.5},
    "Fire":     {"Fire": 0.5, "Water": 0.5, "Grass": 2.0, "Ice": 2.0, "Bug": 2.0, "Rock": 0.5, "Dragon": 0.5, "Steel": 2.0},
    "Water":    {"Fire": 2.0, "Water": 0.5, "Grass": 0.5, "Ground": 2.0, "Rock": 2.0, "Dragon": 0.5},
    "Electric": {"Water": 2.0, "Electric": 0.5, "Grass": 0.5, "Ground": 0.0, "Flying": 2.0, "Dragon": 0.5},
    "Grass":    {"Fire": 0.5, "Water": 2.0, "Grass": 0.5, "Poison": 0.5, "Ground": 2.0, "Flying": 0.5, "Bug": 0.5, "Rock": 2.0, "Dragon": 0.5, "Steel": 0.5},
    "Ice":      {"Fire": 0.5, "Water": 0.5, "Grass": 2.0, "Ice": 0.5, "Ground": 2.0, "Flying": 2.0, "Dragon": 2.0, "Steel": 0.5},
    "Fighting": {"Normal": 2.0, "Ice": 2.0, "Poison": 0.5, "Flying": 0.5, "Psychic": 0.5, "Bug": 0.5, "Rock": 2.0, "Ghost": 0.0, "Dark": 2.0, "Steel": 2.0, "Fairy": 0.5},
    "Poison":   {"Grass": 2.0, "Poison": 0.5, "Ground": 0.5, "Rock": 0.5, "Ghost": 0.5, "Steel": 0.0, "Fairy": 2.0},
    "Ground":   {"Fire": 2.0, "Electric": 2.0, "Grass": 0.5, "Poison": 2.0, "Flying": 0.0, "Bug": 0.5, "Rock": 2.0, "Steel": 2.0},
    "Flying":   {"Electric": 0.5, "Grass": 2.0, "Fighting": 2.0, "Bug": 2.0, "Rock": 0.5, "Steel": 0.5},
    "Psychic":  {"Fighting": 2.0, "Poison": 2.0, "Psychic": 0.5, "Dark": 0.0, "Steel": 0.5},
    "Bug":      {"Fire": 0.5, "Grass": 2.0, "Fighting": 0.5, "Poison": 0.5, "Flying": 0.5, "Psychic": 2.0, "Ghost": 0.5, "Dark": 2.0, "Steel": 0.5, "Fairy": 0.5},
    "Rock":     {"Fire": 2.0, "Ice": 2.0, "Fighting": 0.5, "Ground": 0.5, "Flying": 2.0, "Bug": 2.0, "Steel": 0.5},
    "Ghost":    {"Normal": 0.0, "Psychic": 2.0, "Ghost": 2.0, "Dark": 0.5},
    "Dragon":   {"Dragon": 2.0, "Steel": 0.5, "Fairy": 0.0},
    "Dark":     {"Fighting": 0.5, "Psychic": 2.0, "Ghost": 2.0, "Dark": 0.5, "Fairy": 0.5},
    "Steel":    {"Fire": 0.5, "Water": 0.5, "Electric": 0.5, "Ice": 2.0, "Rock": 2.0, "Steel": 0.5, "Fairy": 2.0},
    "Fairy":    {"Fire": 0.5, "Fighting": 2.0, "Poison": 0.5, "Dragon": 2.0, "Dark": 2.0, "Steel": 0.5},
}

# Nature table: (boosted_stat, lowered_stat)
NATURES: Dict[str, Tuple[Optional[str], Optional[str]]] = {
    "いじっぱり": ("atk", "spa"),   # Adamant
    "ようき":     ("spe", "spa"),   # Jolly
    "ひかえめ":   ("spa", "atk"),   # Modest
    "おくびょう": ("spe", "atk"),   # Timid
    "わんぱく":   ("def", "spa"),   # Impish
    "ずぶとい":   ("def", "atk"),   # Bold
    "しんちょう": ("spd", "spa"),   # Careful
    "おだやか":   ("spd", "atk"),   # Calm
    "ゆうかん":   ("atk", "spe"),   # Brave
    "れいせい":   ("spa", "spe"),   # Quiet
    "のんき":     ("def", "spe"),   # Relaxed
    "なまいき":   ("spd", "spe"),   # Sassy
    "むじゃき":   ("spe", "spd"),   # Naive
    "せっかち":   ("spe", "def"),   # Hasty
    "まじめ":     (None, None),     # Serious
}


def poke_round(value: int, mod_4096: int) -> int:
    """Gen 5-9 standard five-round-down multiplication in 4096-scale."""
    return (value * mod_4096 + 2047) // 4096


def chain_mod(mod1: int, mod2: int) -> int:
    """Chain two 4096-scale modifiers."""
    return (mod1 * mod2 + 2048) // 4096


def type_effectiveness(move_type: str, defender_types: Tuple[str, ...]) -> float:
    mult = 1.0
    row = CHART.get(move_type, {})
    for dt in defender_types:
        mult *= row.get(dt, 1.0)
    return mult


def apply_stage(stat: int, stage: int) -> int:
    if stage > 0:
        return stat * (2 + stage) // 2
    if stage < 0:
        return stat * 2 // (2 - stage)
    return stat


@dataclass
class Pokemon:
    name: str
    types: Tuple[str, ...]
    base: Tuple[int, int, int, int, int, int]  # H, A, B, C, D, S
    sp: Tuple[int, int, int, int, int, int] = (0, 0, 0, 0, 0, 0)
    nature: str = "まじめ"
    ability: str = ""
    item: str = ""
    stages: Dict[str, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if any(s < 0 or s > 32 for s in self.sp):
            raise ValueError(f"{self.name}: each SP must be 0..32, got {self.sp}")
        if sum(self.sp) > 66:
            raise ValueError(f"{self.name}: total SP must be <= 66, got {sum(self.sp)} ({self.sp})")
        if self.nature not in NATURES:
            raise ValueError(f"Unknown nature: {self.nature}")

    def calc_stats(self) -> Dict[str, int]:
        bh, ba, bb, bc, bd, bs = self.base
        sh, sa, sb, sc, sd, ss = self.sp
        up, down = NATURES[self.nature]

        hp = ((2 * bh + 31) * 50) // 100 + 60 + sh
        raw = {
            "atk": ((2 * ba + 31) * 50) // 100 + 5 + sa,
            "def": ((2 * bb + 31) * 50) // 100 + 5 + sb,
            "spa": ((2 * bc + 31) * 50) // 100 + 5 + sc,
            "spd": ((2 * bd + 31) * 50) // 100 + 5 + sd,
            "spe": ((2 * bs + 31) * 50) // 100 + 5 + ss,
        }
        stats: Dict[str, int] = {"hp": hp}
        for k, v in raw.items():
            if k == up:
                stats[k] = v * 110 // 100
            elif k == down:
                stats[k] = v * 90 // 100
            else:
                stats[k] = v
        return stats

    def effective_speed(self, weather: str = "") -> int:
        s = self.calc_stats()["spe"]
        s = apply_stage(s, self.stages.get("spe", 0))
        if self.item == "こだわりスカーフ":
            s = s * 3 // 2
        if self.ability == "すいすい" and weather == "rain":
            s *= 2
        return s


@dataclass
class Move:
    name: str
    move_type: str
    category: str  # "physical" or "special"
    power: int
    contact: bool = False
    hits: int = 1
    sound: bool = False
    is_body_press: bool = False


@dataclass
class CalcResult:
    rolls: List[int]
    defender_hp: int
    min_dmg: int
    max_dmg: int
    min_pct: float
    max_pct: float
    ohko_chance: float
    twohko_chance: float
    hits: int = 1

    def summary(self) -> str:
        if self.max_dmg == 0:
            return "無効 (0%)"
        hit_note = f" ({self.hits}発計)" if self.hits > 1 else ""
        if self.min_dmg >= self.defender_hp:
            ko = "確定1発"
        elif self.ohko_chance > 0:
            ko = f"乱数1発 ({self.ohko_chance:.1f}%)"
        elif self.min_dmg * 2 >= self.defender_hp:
            ko = "確定2発"
        elif self.twohko_chance > 0:
            ko = f"乱数2発 ({self.twohko_chance:.1f}%)"
        elif self.min_dmg * 3 >= self.defender_hp:
            ko = "確定3発"
        elif self.max_dmg * 3 >= self.defender_hp:
            ko = "乱数3発"
        else:
            ko = "確定4発以上"
        return f"{self.min_dmg}~{self.max_dmg} ({self.min_pct:.1f}%~{self.max_pct:.1f}%) [{ko}]{hit_note}"


def calculate_damage(
    attacker: Pokemon,
    defender: Pokemon,
    move: Move,
    weather: str = "",
    terrain: str = "",
    crit: bool = False,
    burn: bool = False,
    flash_fire_active: bool = False,
    multiscale_active: bool = False,
    reflect: bool = False,
    light_screen: bool = False,
    extra_power_mod: int = 4096,
    extra_final_mod: int = 4096,
) -> CalcResult:
    atk_stats = attacker.calc_stats()
    def_stats = defender.calc_stats()
    def_hp = def_stats["hp"]

    move_type = move.move_type
    power = move.power
    power_mod = extra_power_mod

    # Skin abilities (Aerilate / Pixilate)
    if attacker.ability == "スカイスキン" and move_type == "Normal":
        move_type = "Flying"
        power_mod = chain_mod(power_mod, 4915)
    elif attacker.ability == "フェアリースキン" and move_type == "Normal":
        move_type = "Fairy"
        power_mod = chain_mod(power_mod, 4915)
    elif attacker.ability == "うるおいボイス" and move.sound:
        move_type = "Water"

    # Ability immunities
    if defender.ability == "ふゆう" and move_type == "Ground":
        return CalcResult([0] * 16, def_hp, 0, 0, 0.0, 0.0, 0.0, 0.0, move.hits)
    if defender.ability == "もらいび" and move_type == "Fire":
        return CalcResult([0] * 16, def_hp, 0, 0, 0.0, 0.0, 0.0, 0.0, move.hits)
    if defender.ability == "ちょすい" and move_type == "Water":
        return CalcResult([0] * 16, def_hp, 0, 0, 0.0, 0.0, 0.0, 0.0, move.hits)

    eff = type_effectiveness(move_type, defender.types)
    if eff == 0.0:
        return CalcResult([0] * 16, def_hp, 0, 0, 0.0, 0.0, 0.0, 0.0, move.hits)

    # Power modifiers
    if attacker.ability == "かたいツメ" and move.contact:
        power_mod = chain_mod(power_mod, 5325)
    if attacker.ability == "テクニシャン" and power <= 60:
        power_mod = chain_mod(power_mod, 6144)
    if attacker.ability == "すてみ" and move.name in {"すてみタックル", "ブレイブバード", "フレアドライブ"}:
        power_mod = chain_mod(power_mod, 4915)
    if terrain == "grassy" and move_type == "Grass":
        power_mod = chain_mod(power_mod, 5325)
    if terrain == "grassy" and move.name in {"じしん", "じならし"}:
        power_mod = chain_mod(power_mod, 2048)

    eff_power = max(1, poke_round(power, power_mod))

    # Attack / Defense stat selection & stages
    unaware_def = defender.ability == "てんねん"
    unaware_atk = attacker.ability == "てんねん"

    if move.category == "physical":
        atk_key = "def" if move.is_body_press else "atk"
        atk_stage = 0 if unaware_def else attacker.stages.get(atk_key, 0)
        def_stage = 0 if unaware_atk else defender.stages.get("def", 0)
        if crit:
            atk_stage = max(0, atk_stage)
            def_stage = min(0, def_stage)
        atk_val = apply_stage(atk_stats[atk_key], atk_stage)
        def_val = apply_stage(def_stats["def"], def_stage)
    else:
        atk_stage = 0 if unaware_def else attacker.stages.get("spa", 0)
        def_stage = 0 if unaware_atk else defender.stages.get("spd", 0)
        if crit:
            atk_stage = max(0, atk_stage)
            def_stage = min(0, def_stage)
        atk_val = apply_stage(atk_stats["spa"], atk_stage)
        def_val = apply_stage(def_stats["spd"], def_stage)

    # Attack modifiers (4096-scale)
    atk_mod = 4096
    if move.category == "physical" and attacker.item == "こだわりハチマキ" and not move.is_body_press:
        atk_mod = chain_mod(atk_mod, 6144)
    if move.category == "special" and attacker.item == "こだわりメガネ":
        atk_mod = chain_mod(atk_mod, 6144)
    if attacker.ability == "トランジスタ" and move_type == "Electric":
        atk_mod = chain_mod(atk_mod, 5325)  # Gen 9 / Champions 1.3x
    if attacker.ability == "りゅうのあぎと" and move_type == "Dragon":
        atk_mod = chain_mod(atk_mod, 6144)  # 1.5x
    if flash_fire_active and move_type == "Fire":
        atk_mod = chain_mod(atk_mod, 6144)
    if attacker.ability == "ちからもち" and move.category == "physical":
        atk_mod = chain_mod(atk_mod, 8192)
    atk_val = max(1, poke_round(atk_val, atk_mod))

    # Defense modifiers
    def_mod = 4096
    if move.category == "special" and defender.item == "とつげきチョッキ":
        def_mod = chain_mod(def_mod, 6144)
    if move.category == "special" and weather == "sand" and "Rock" in defender.types:
        def_mod = chain_mod(def_mod, 6144)
    if move.category == "physical" and weather == "snow" and "Ice" in defender.types:
        def_mod = chain_mod(def_mod, 6144)
    def_val = max(1, poke_round(def_val, def_mod))

    # Base damage at Lv 50
    base_dmg = ((22 * eff_power * atk_val) // def_val) // 50 + 2

    # Weather modifier
    if weather == "sun":
        if move_type == "Fire":
            base_dmg = poke_round(base_dmg, 6144)
        elif move_type == "Water":
            base_dmg = poke_round(base_dmg, 2048)
    elif weather == "rain":
        if move_type == "Water":
            base_dmg = poke_round(base_dmg, 6144)
        elif move_type == "Fire":
            base_dmg = poke_round(base_dmg, 2048)

    # Critical hit
    if crit:
        base_dmg = poke_round(base_dmg, 6144)

    # STAB
    is_stab = move_type in attacker.types
    stab_mod = 8192 if (is_stab and attacker.ability == "てきおうりょく") else (6144 if is_stab else 4096)

    # Final modifiers
    final_mod = extra_final_mod
    if attacker.item == "いのちのたま":
        final_mod = chain_mod(final_mod, 5324)
    if attacker.item == "たつじんのおび" and eff > 1.0:
        final_mod = chain_mod(final_mod, 4915)
    if not crit:
        if reflect and move.category == "physical":
            final_mod = chain_mod(final_mod, 2048)
        if light_screen and move.category == "special":
            final_mod = chain_mod(final_mod, 2048)
    if multiscale_active and defender.ability in {"マルチスケイル", "ファントムガード"}:
        final_mod = chain_mod(final_mod, 2048)
    if defender.ability in {"ハードロック", "フィルター"} and eff > 1.0:
        final_mod = chain_mod(final_mod, 3072)

    rolls: List[int] = []
    for r in range(85, 101):
        d = (base_dmg * r) // 100
        if stab_mod != 4096:
            d = poke_round(d, stab_mod)
        if eff >= 1.0:
            d = int(d * eff)
        else:
            # 0.5 -> //2, 0.25 -> //4
            inv = round(1.0 / eff)
            d = d // inv
        if burn and move.category == "physical" and move.name != "からげんき":
            d = poke_round(d, 2048)
        if final_mod != 4096:
            d = poke_round(d, final_mod)
        d = max(1, d)
        rolls.append(d)

    # For multi-hit moves (e.g. Scale Shot), aggregate simple min/max & exact distribution for 2-hit/3-hit/4-hit
    if move.hits == 1:
        ohko = sum(1 for x in rolls if x >= def_hp) / 16.0 * 100.0
        twohko = sum(1 for x in rolls for y in rolls if x + y >= def_hp) / 256.0 * 100.0
        min_d, max_d = rolls[0], rolls[-1]
    else:
        min_d, max_d = rolls[0] * move.hits, rolls[-1] * move.hits
        # Exact convolution for multi-hit OHKO
        dist: Dict[int, int] = {0: 1}
        for _ in range(move.hits):
            nd: Dict[int, int] = {}
            for k, v in dist.items():
                for r in rolls:
                    nd[k + r] = nd.get(k + r, 0) + v
            dist = nd
        total = 16 ** move.hits
        ohko = sum(v for k, v in dist.items() if k >= def_hp) / total * 100.0
        twohko = 100.0 if min_d * 2 >= def_hp else (0.0 if max_d * 2 < def_hp else 50.0)

    return CalcResult(
        rolls=rolls,
        defender_hp=def_hp,
        min_dmg=min_d,
        max_dmg=max_d,
        min_pct=min_d / def_hp * 100.0,
        max_pct=max_d / def_hp * 100.0,
        ohko_chance=ohko,
        twohko_chance=twohko,
        hits=move.hits,
    )


if __name__ == "__main__":
    # Quick sanity test on Mega Golisopod stats
    mg = Pokemon(
        name="メガグソクムシャ",
        types=("Bug", "Steel"),
        base=(75, 150, 175, 70, 120, 40),
        sp=(32, 32, 0, 0, 2, 0),
        nature="いじっぱり",
        ability="かたいツメ",
        item="グソクムシャナイト",
    )
    print("Mega Golisopod stats:", mg.calc_stats())
