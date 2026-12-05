"""
Final Team Verification & Complete Damage Calculation Report Generator
for Pokémon Champions Regulation M-D Single Battle (Mega Golisopod Core).
"""

from champions_calc import CHART, TYPES, Move, Pokemon, calculate_damage, type_effectiveness
from optimize_team import META, MOVES

# =============================================================================
# FINAL 6-POKEMON TEAM (ALL SP SUMS == 66, EACH SP <= 32)
# =============================================================================
TEAM = {
    "メガグソクムシャ": Pokemon(
        name="メガグソクムシャ",
        types=("Bug", "Steel"),
        base=(75, 150, 175, 70, 120, 40),
        sp=(32, 32, 2, 0, 0, 0),
        nature="いじっぱり",
        ability="かたいツメ",
        item="グソクムシャナイト",
    ),
    "ヒードラン": Pokemon(
        name="ヒードラン",
        types=("Fire", "Steel"),
        base=(91, 90, 106, 130, 106, 77),
        sp=(27, 0, 0, 0, 16, 23),
        nature="おだやか",
        ability="もらいび",
        item="たべのこし",
    ),
    "アシレーヌ": Pokemon(
        name="アシレーヌ",
        types=("Water", "Fairy"),
        base=(80, 74, 74, 126, 116, 60),
        sp=(32, 0, 14, 17, 3, 0),
        nature="ひかえめ",
        ability="げきりゅう",
        item="とつげきチョッキ",
    ),
    "ラティオス": Pokemon(
        name="ラティオス",
        types=("Dragon", "Psychic"),
        base=(80, 90, 80, 130, 110, 110),
        sp=(0, 0, 2, 32, 0, 32),
        nature="おくびょう",
        ability="ふゆう",
        item="こだわりスカーフ",
    ),
    "ガブリアス": Pokemon(
        name="ガブリアス",
        types=("Dragon", "Ground"),
        base=(108, 130, 95, 80, 85, 102),
        sp=(0, 32, 2, 0, 0, 32),
        nature="ようき",
        ability="さめはだ",
        item="きあいのタスキ",
    ),
    "ミミッキュ": Pokemon(
        name="ミミッキュ",
        types=("Ghost", "Fairy"),
        base=(55, 90, 80, 50, 105, 96),
        sp=(1, 32, 1, 0, 0, 32),
        nature="いじっぱり",
        ability="ばけのかわ",
        item="いのちのたま",
    ),
}

# Extra meta threats for full verification
EXTRA_META = {
    "レジエレキ(CS臆病眼鏡)": Pokemon("レジエレキ(CS臆病眼鏡)", ("Electric",), (80, 100, 50, 100, 50, 200), (2, 0, 0, 32, 0, 32), "おくびょう", "トランジスタ", "こだわりメガネ"),
    "サーフゴー(CS控眼鏡)": Pokemon("サーフゴー(CS控眼鏡)", ("Steel", "Ghost"), (87, 60, 95, 133, 91, 84), (2, 0, 0, 32, 0, 32), "ひかえめ", "おうごんのからだ", "こだわりメガネ"),
    "カイリュー(HA+1)": Pokemon("カイリュー(HA意地+1)", ("Dragon", "Flying"), (91, 134, 95, 100, 100, 80), (32, 32, 0, 0, 2, 0), "いじっぱり", "マルチスケイル", "あつぞこブーツ", stages={"atk": 1, "spe": 1}),
}
ALL_META = {**META, **EXTRA_META}


def verify_team_stats():
    print("=" * 76)
    print("FINAL TEAM STAT & SP VERIFICATION")
    print("=" * 76)
    for name, mon in TEAM.items():
        assert sum(mon.sp) == 66, f"{name} SP sum is {sum(mon.sp)} != 66"
        assert all(0 <= x <= 32 for x in mon.sp), f"{name} SP out of range"
        st = mon.calc_stats()
        eff_s = mon.effective_speed()
        s_note = f" (実効S{eff_s})" if eff_s != st["spe"] else ""
        print(
            f"{name:10s} @ {mon.item:10s} | {mon.nature:5s} | SP: {mon.sp} (計{sum(mon.sp)}) | "
            f"実数値: {st['hp']}-{st['atk']}-{st['def']}-{st['spa']}-{st['spd']}-{st['spe']}{s_note}"
        )


def verify_type_coverage():
    print("\n" + "=" * 76)
    print("DEFENSIVE TYPE COVERAGE MATRIX (Ability-adjusted)")
    print("=" * 76)
    for atk_t in TYPES:
        weak, resist, immune = [], [], []
        for name, mon in TEAM.items():
            if mon.ability == "もらいび" and atk_t == "Fire":
                eff = 0.0
            elif mon.ability == "ふゆう" and atk_t == "Ground":
                eff = 0.0
            else:
                eff = type_effectiveness(atk_t, mon.types)
            if eff == 0.0:
                immune.append(name)
            elif eff < 1.0:
                resist.append(f"{name}({eff:g}x)")
            elif eff > 1.0:
                weak.append(f"{name}({eff:g}x)")
        print(f"{atk_t:9s} | 弱点({len(weak)}): {', '.join(weak) or '-':28s} | 半減/無効({len(resist)+len(immune)}): {', '.join(immune + resist)}")


def run_all_matchup_calcs():
    print("\n" + "=" * 76)
    print("KEY DAMAGE CALCULATIONS FOR ALL 6 TEAM MEMBERS")
    print("=" * 76)

    # 1. Mega Golisopod
    mg = TEAM["メガグソクムシャ"]
    print("\n[1] メガグソクムシャ (H182 A222 B197 C81 D140 S60)")
    print("  --- 与ダメージ ---")
    for t, m in [
        ("ラティオス(CS臆病)", "であいがしら"),
        ("メガラティオス(CS臆病)", "であいがしら"),
        ("メガラティアス(HB図太い)", "であいがしら"),
        ("ゲッコウガ(CS臆病珠)", "であいがしら"),
        ("レジエレキ(CS控眼鏡)", "であいがしら"),
        ("レジドラゴ(CS控スカーフ)", "であいがしら"),
        ("ガブリアス(AS陽気)", "であいがしら"),
        ("ガブリアス(AS陽気)", "ふいうち"),
        ("レジドラゴ(CS控スカーフ)", "ふいうち"),
        ("サーフゴー(CS臆病眼鏡)", "ふいうち"),
        ("ヒードラン(HD穏やか)", "インファイト"),
        ("メガヒードラン(HC控えめ)", "インファイト"),
        ("ドドゲザン(HA意地)", "インファイト"),
        ("ブリジュラス(HB持久力)", "インファイト"),
        ("アシレーヌ(HC控チョッキ)", "アイアンヘッド"),
        ("ミミッキュ(AS意地珠)", "アイアンヘッド"),
    ]:
        print(f"    {m:8s} -> {t:18s}: {calculate_damage(mg, ALL_META[t], MOVES[m]).summary()}")
    print("  --- 被ダメージ ---")
    for a, m in [
        ("メガボーマンダ(AS意地+1)", "すてみタックル"),
        ("ガブリアス(AS鉢巻)", "じしん"),
        ("レジエレキ(CS控眼鏡)", "10まんボルト"),
        ("レジエレキ(CS臆病珠)", "10まんボルト"),
        ("サーフゴー(CS臆病眼鏡)", "シャドーボール"),
        ("ゲッコウガ(CS臆病珠)", "ハイドロポンプ"),
        ("アシレーヌ(HC控チョッキ)", "うたかたのアリア"),
        ("ドドゲザン(HA意地)", "ドゲザン"),
    ]:
        print(f"    {a:18s} {m:10s}: {calculate_damage(ALL_META[a], mg, MOVES[m]).summary()}")

    # 2. Heatran
    ht = TEAM["ヒードラン"]
    print("\n[2] ヒードラン (H193 A99 B126 C150 D156 S120)")
    print("  --- 与ダメージ ---")
    for t, m in [
        ("メガヒードラン(HC控えめ)", "だいちのちから"),
        ("ヒードラン(HD穏やか)", "だいちのちから"),
        ("サーフゴー(CS臆病眼鏡)", "マグマストーム"),
        ("サーフゴー(HB図太い)", "マグマストーム"),
        ("メガグソクムシャ(HA意地)", "マグマストーム"),
        ("ブリジュラス(HB持久力)", "だいちのちから"),
    ]:
        print(f"    {m:8s} -> {t:18s}: {calculate_damage(ht, ALL_META[t], MOVES[m]).summary()}")
    print("  --- 被ダメージ ---")
    for a, m in [
        ("サーフゴー(CS臆病眼鏡)", "シャドーボール"),
        ("サーフゴー(CS控眼鏡)", "シャドーボール"),
        ("レジエレキ(CS控眼鏡)", "10まんボルト"),
        ("メガラティオス(CS臆病)", "りゅうせいぐん"),
        ("メガラティオス(CS臆病)", "ラスターパージ"),
        ("アシレーヌ(HC控チョッキ)", "うたかたのアリア"),
        ("メガリザードンY(CS臆病)", "ソーラービーム"),
    ]:
        w = "sun" if "リザードンY" in a else ""
        print(f"    {a:18s} {m:10s}: {calculate_damage(ALL_META[a], ht, MOVES[m], weather=w).summary()}")

    # 3. Primarina
    pr = TEAM["アシレーヌ"]
    print("\n[3] アシレーヌ (H187 A84 B108 C179 D139 S80 / チョッキ実効D208)")
    print("  --- 与ダメージ ---")
    for t, m in [
        ("ガブリアス(AS陽気)", "ムーンフォース"),
        ("メガボーマンダ(AS陽気)", "ムーンフォース"),
        ("メガヒードラン(HC控えめ)", "うたかたのアリア"),
        ("ヒードラン(HD穏やか)", "うたかたのアリア"),
        ("カバルドン(HB腕白)", "うたかたのアリア"),
        ("ヘイラッシャ(HB腕白)", "ムーンフォース"),
        ("ゲッコウガ(CS臆病珠)", "ムーンフォース"),
        ("レジドラゴ(CS控スカーフ)", "ムーンフォース"),
    ]:
        print(f"    {m:8s} -> {t:18s}: {calculate_damage(pr, ALL_META[t], MOVES[m]).summary()}")
    print("  --- 被ダメージ ---")
    for a, m in [
        ("ガブリアス(AS鉢巻)", "じしん"),
        ("ガブリアス(AS陽気)", "じしん"),
        ("メガボーマンダ(AS陽気)", "すてみタックル"),
        ("レジエレキ(CS臆病眼鏡)", "10まんボルト"),
        ("レジエレキ(CS控眼鏡)", "10まんボルト"),
        ("レジエレキ(CS臆病珠)", "10まんボルト"),
        ("サーフゴー(CS臆病眼鏡)", "ゴールドラッシュ"),
        ("メガラティオス(CS臆病)", "ラスターパージ"),
        ("メガヒードラン(HC控えめ)", "ラスターカノン"),
        ("メガグソクムシャ(HA意地)", "アイアンヘッド"),
    ]:
        print(f"    {a:18s} {m:10s}: {calculate_damage(ALL_META[a], pr, MOVES[m]).summary()}")

    # 4. Latios
    lt = TEAM["ラティオス"]
    print("\n[4] ラティオス (H155 A99 B102 C182 D130 S178 / スカーフ実効S267)")
    print("  --- 与ダメージ ---")
    for t, m in [
        ("ガブリアス(AS陽気)", "りゅうせいぐん"),
        ("メガボーマンダ(AS陽気)", "りゅうせいぐん"),
        ("メガボーマンダ(H32B0)", "りゅうせいぐん"),
        ("メガラティオス(CS臆病)", "りゅうせいぐん"),
        ("レジドラゴ(CS控スカーフ)", "りゅうせいぐん"),
        ("レジエレキ(CS控眼鏡)", "りゅうせいぐん"),
        ("ゲッコウガ(CS臆病珠)", "りゅうせいぐん"),
        ("ヘイラッシャ(HB腕白)", "10まんボルト"),
        ("メガリザードンY(CS臆病)", "10まんボルト"),
        ("メガリザードンY(CS臆病)", "りゅうせいぐん"),
        ("ブリジュラス(CS頑丈)", "りゅうせいぐん"),
    ]:
        print(f"    {m:8s} -> {t:18s}: {calculate_damage(lt, ALL_META[t], MOVES[m]).summary()}")

    # 5. Garchomp
    gc = TEAM["ガブリアス"]
    print("\n[5] ガブリアス (H183 A182 B117 C90 D105 S169)")
    print("  --- 与ダメージ ---")
    for t, m in [
        ("メガヒードラン(HC控えめ)", "じしん"),
        ("ヒードラン(HD穏やか)", "じしん"),
        ("サーフゴー(CS臆病眼鏡)", "じしん"),
        ("サーフゴー(HB図太い)", "じしん"),
        ("ブリジュラス(HB持久力)", "じしん"),
        ("ドドゲザン(HA意地)", "じしん"),
        ("レジエレキ(CS控眼鏡)", "じしん"),
        ("メガリザードンY(CS臆病)", "がんせきふうじ"),
        ("ガブリアス(AS陽気)", "スケイルショット4"),
        ("メガボーマンダ(AS陽気)", "スケイルショット4"),
        ("カイリュー(HA意地)", "スケイルショット4"),
    ]:
        print(f"    {m:10s} -> {t:18s}: {calculate_damage(gc, ALL_META[t], MOVES[m]).summary()}")

    # 6. Mimikyu
    mk = TEAM["ミミッキュ"]
    mk2 = Pokemon("ミミッキュ(+2)", ("Ghost", "Fairy"), (55, 90, 80, 50, 105, 96), (1, 32, 1, 0, 0, 32), "いじっぱり", "ばけのかわ", "いのちのたま", stages={"atk": 2})
    print("\n[6] ミミッキュ (H131 A156 B101 C63 D125 S148)")
    print("  --- 与ダメージ ---")
    for t, m in [
        ("メガボーマンダ(AS陽気)", "じゃれつく"),
        ("メガボーマンダ(AS陽気)", "かげうち"),
        ("ガブリアス(AS陽気)", "じゃれつく"),
        ("メガラティオス(CS臆病)", "じゃれつく"),
        ("レジドラゴ(CS控スカーフ)", "じゃれつく"),
        ("ゲッコウガ(CS臆病珠)", "じゃれつく"),
        ("サーフゴー(CS臆病眼鏡)", "シャドークロー"),
        ("サーフゴー(CS臆病眼鏡)", "かげうち"),
    ]:
        print(f"    {m:8s} -> {t:18s}: {calculate_damage(mk, ALL_META[t], MOVES[m]).summary()}")
    print("  --- +2つるぎのまい後 かげうち ---")
    for t in ["サーフゴー(CS臆病眼鏡)", "メガラティオス(CS臆病)", "レジエレキ(CS控眼鏡)", "ミミッキュ(AS意地珠)"]:
        print(f"    +2かげうち -> {t:18s}: {calculate_damage(mk2, ALL_META[t], MOVES['かげうち']).summary()}")


if __name__ == "__main__":
    verify_team_stats()
    verify_type_coverage()
    run_all_matchup_calcs()
