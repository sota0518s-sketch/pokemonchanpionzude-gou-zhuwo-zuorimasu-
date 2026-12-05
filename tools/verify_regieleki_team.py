"""
Final Verification Script for the Choice Specs Regieleki Core Team
("Kaba-Mence-Eleki" / Ground-Lure & Electric-Sweep VoltTurn Cycle)
Pokémon Champions — Regulation M-D Single Battle.
"""

from champions_calc import Move, Pokemon, calculate_damage, type_effectiveness, TYPES
from optimize_team import META

# Additional Regulation M-D meta benchmarks
EXTRA_META = {
    "メガガブリアスZ(CS臆病)": Pokemon(
        "メガガブリアスZ(CS臆病)", ("Dragon",), (108, 130, 85, 141, 85, 151),
        (2, 0, 0, 32, 0, 32), "おくびょう", "ふゆう", "ガブリアスナイトZ"
    ),
    "メガシャリタツ(CS臆病+1)": Pokemon(
        "メガシャリタツ(CS臆病+1)", ("Dragon", "Water"), (68, 65, 90, 135, 125, 92),
        (2, 0, 0, 32, 0, 32), "おくびょう", "とくじょう", "シャリタツナイト", stages={"spa": 1}
    ),
    "ゴリランダー(HAチョッキ)": Pokemon(
        "ゴリランダー(HAチョッキ)", ("Grass",), (100, 125, 90, 60, 70, 85),
        (17, 32, 0, 0, 15, 2), "いじっぱり", "グラスメイカー", "とつげきチョッキ"
    ),
    "メガグソクムシャ(HD慎重)": Pokemon(
        "メガグソクムシャ(HD慎重)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40),
        (21, 13, 0, 0, 32, 0), "しんちょう", "かたいツメ", "グソクムシャナイト"
    ),
    "マンムー(AS意地タスキ)": Pokemon(
        "マンムー(AS意地タスキ)", ("Ice", "Ground"), (110, 130, 80, 70, 60, 80),
        (2, 32, 0, 0, 0, 32), "いじっぱり", "あついしぼう", "きあいのタスキ"
    ),
    "カイリュー(HA意地鉢巻)": Pokemon(
        "カイリュー(HA意地鉢巻)", ("Dragon", "Flying"), (91, 134, 95, 100, 100, 80),
        (32, 32, 0, 0, 2, 0), "いじっぱり", "マルチスケイル", "こだわりハチマキ"
    ),
    "オーロンゲ(HBD壁)": Pokemon(
        "オーロンゲ(HBD壁)", ("Dark", "Fairy"), (95, 120, 65, 95, 75, 60),
        (32, 0, 16, 0, 18, 0), "わんぱく", "いたずらごころ", "ひかりのねんど"
    ),
}
ALL_META = {**META, **EXTRA_META}

MOVES = {
    "10まんボルト": Move("10まんボルト", "Electric", "special", 90),
    "ボルトチェンジ": Move("ボルトチェンジ", "Electric", "special", 70),
    "かみなり": Move("かみなり", "Electric", "special", 110),
    "サンダープリズン": Move("サンダープリズン", "Electric", "special", 80),
    "はかいこうせん": Move("はかいこうせん", "Normal", "special", 150),
    "すてみタックル": Move("すてみタックル", "Normal", "physical", 120, contact=True),
    "じしん": Move("じしん", "Ground", "physical", 100),
    "うたかたのアリア": Move("うたかたのアリア", "Water", "special", 90, sound=True),
    "ムーンフォース": Move("ムーンフォース", "Fairy", "special", 95),
    "クイックターン": Move("クイックターン", "Water", "physical", 60, contact=True),
    "アクアジェット": Move("アクアジェット", "Water", "physical", 40, contact=True),
    "れいとうビーム": Move("れいとうビーム", "Ice", "special", 90),
    "ハイドロポンプ": Move("ハイドロポンプ", "Water", "special", 110),
    "あくのはどう": Move("あくのはどう", "Dark", "special", 80),
    "みずしゅりけん3": Move("みずしゅりけん(3発)", "Water", "special", 15, hits=3),
    "マグマストーム": Move("マグマストーム", "Fire", "special", 100),
    "だいちのちから": Move("だいちのちから", "Ground", "special", 90),
    "りゅうせいぐん": Move("りゅうせいぐん", "Dragon", "special", 130),
    "ラスターパージ": Move("ラスターパージ", "Psychic", "special", 95),
    "シャドーボール": Move("シャドーボール", "Ghost", "special", 80),
    "ゴールドラッシュ": Move("ゴールドラッシュ", "Steel", "special", 120),
    "しんそく": Move("しんそく", "Normal", "physical", 80, contact=True),
    "グラススライダー": Move("グラススライダー", "Grass", "physical", 55, contact=True),
    "ふいうち": Move("ふいうち", "Dark", "physical", 70, contact=True),
    "ドゲザン": Move("ドゲザン", "Dark", "physical", 85, contact=True),
    "じゃれつく": Move("じゃれつく", "Fairy", "physical", 90, contact=True),
    "かげうち": Move("かげうち", "Ghost", "physical", 40, contact=True),
    "インファイト": Move("インファイト", "Fighting", "physical", 120, contact=True),
    "つららばり4": Move("つららばり(4発)", "Ice", "physical", 25, hits=4),
    "こおりのつぶて": Move("こおりのつぶて", "Ice", "physical", 40),
}

ELEKI_TEAM = {
    "レジエレキ": Pokemon(
        name="レジエレキ",
        types=("Electric",),
        base=(80, 100, 50, 100, 50, 200),
        sp=(0, 0, 10, 32, 12, 12),
        nature="ひかえめ",
        ability="トランジスタ",
        item="こだわりメガネ",
    ),
    "メガボーマンダ": Pokemon(
        name="メガボーマンダ",
        types=("Dragon", "Flying"),
        base=(95, 145, 130, 120, 90, 120),
        sp=(12, 22, 0, 0, 0, 32),
        nature="ようき",
        ability="スカイスキン",
        item="ボーマンダナイト",
    ),
    "カバルドン": Pokemon(
        name="カバルドン",
        types=("Ground",),
        base=(108, 112, 118, 68, 72, 47),
        sp=(32, 0, 32, 0, 2, 0),
        nature="わんぱく",
        ability="すなおこし",
        item="ゴツゴツメット",
    ),
    "アシレーヌ": Pokemon(
        name="アシレーヌ",
        types=("Water", "Fairy"),
        base=(80, 74, 74, 126, 116, 60),
        sp=(27, 0, 19, 18, 0, 2),
        nature="ひかえめ",
        ability="げきりゅう",
        item="とつげきチョッキ",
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
    "ゲッコウガ": Pokemon(
        name="ゲッコウガ",
        types=("Water", "Dark"),
        base=(72, 95, 67, 103, 71, 122),
        sp=(0, 0, 2, 32, 0, 32),
        nature="おくびょう",
        ability="きずなへんげ",
        item="きあいのタスキ",
    ),
}


def run_verification() -> None:
    print("=" * 80)
    print("CHOICE SPECS REGIELEKI CORE TEAM — FINAL VERIFICATION (Reg M-D Singles)")
    print("=" * 80)
    for name, mon in ELEKI_TEAM.items():
        assert sum(mon.sp) == 66, f"{name}: SP sum != 66 ({sum(mon.sp)})"
        assert all(0 <= x <= 32 for x in mon.sp), f"{name}: SP out of 0..32"
        st = mon.calc_stats()
        print(
            f"{name:10s} @ {mon.item:10s} | {mon.nature:5s} | SP: {mon.sp} (計{sum(mon.sp)}) | "
            f"実数値: {st['hp']}-{st['atk']}-{st['def']}-{st['spa']}-{st['spd']}-{st['spe']}"
        )

    # Type coverage check
    print("\n[0] タイプ耐性バランスチェック（全18タイプ）")
    missing_resist = []
    for t in TYPES:
        resists = 0
        for mon in ELEKI_TEAM.values():
            eff = type_effectiveness(t, mon.types)
            if mon.ability == "もらいび" and t == "Fire":
                eff = 0.0
            if eff <= 0.5:
                resists += 1
        if resists == 0:
            missing_resist.append(t)
    print(f"  半減・無効が0体のタイプ: {missing_resist if missing_resist else 'なし（全18タイプに受け先あり）'}")

    # [1] Regieleki
    el = ELEKI_TEAM["レジエレキ"]
    print("\n[1] レジエレキ (ひかえめ B10 C32 D12 S12 / 155-108-80-167-82-232)")
    print("  --- 与ダメージ（眼鏡＋トランジスタ） ---")
    for mname, tname in [
        ("ボルトチェンジ", "ヘイラッシャ(HB腕白)"),
        ("ボルトチェンジ", "ゲッコウガ(CS臆病珠)"),
        ("ボルトチェンジ", "メガリザードンY(CS臆病)"),
        ("ボルトチェンジ", "アシレーヌ(HC控チョッキ)"),
        ("ボルトチェンジ", "メガボーマンダ(AS陽気)"),
        ("10まんボルト", "アシレーヌ(HC控チョッキ)"),
        ("10まんボルト", "メガボーマンダ(AS陽気)"),
        ("10まんボルト", "サーフゴー(CS臆病眼鏡)"),
        ("10まんボルト", "サーフゴー(HB図太い)"),
        ("10まんボルト", "メガヒードラン(HC控えめ)"),
        ("10まんボルト", "ヒードラン(HD穏やか)"),
        ("10まんボルト", "メガグソクムシャ(HA意地)"),
        ("10まんボルト", "メガグソクムシャ(HD慎重)"),
        ("10まんボルト", "ドドゲザン(HA意地)"),
        ("10まんボルト", "ブリジュラス(HB持久力)"),
        ("10まんボルト", "メガシャリタツ(CS臆病+1)"),
        ("10まんボルト", "ミミッキュ(AS意地珠)"),
        ("10まんボルト", "オーロンゲ(HBD壁)"),
        ("かみなり", "アシレーヌ(HC控チョッキ)"),
        ("かみなり", "メガボーマンダ(AS陽気)"),
        ("かみなり", "サーフゴー(CS臆病眼鏡)"),
        ("かみなり", "ヒードラン(HD穏やか)"),
        ("かみなり", "ブリジュラス(HB持久力)"),
        ("はかいこうせん", "ガブリアス(AS陽気)"),
        ("はかいこうせん", "カバルドン(HB腕白)"),
        ("はかいこうせん", "メガガブリアスZ(CS臆病)"),
    ]:
        res = calculate_damage(el, ALL_META[tname], MOVES[mname])
        print(f"    {mname:8s} -> {tname:20s}: {res.summary()}")

    print("  --- 被ダメージ（B10 D12 耐久調整の恩恵） ---")
    for aname, mname, kw in [
        ("アシレーヌ(HC控チョッキ)", "ムーンフォース", {}),
        ("ミミッキュ(AS意地珠)", "じゃれつく", {}),
        ("カイリュー(HA意地鉢巻)", "しんそく", {}),
        ("ゴリランダー(HAチョッキ)", "グラススライダー", {"terrain": "grassy"}),
        ("ドドゲザン(HA意地)", "ふいうち", {}),
        ("メガグソクムシャ(HA意地)", "ふいうち", {}),
        ("ミミッキュ(AS意地珠)", "かげうち", {}),
    ]:
        res = calculate_damage(ALL_META[aname], el, MOVES[mname], **kw)
        print(f"    被: {aname:20s} {mname:8s}: {res.summary()}")

    # [2] Mega Salamence
    mm = ELEKI_TEAM["メガボーマンダ"]
    mm1 = Pokemon(
        "メガボーマンダ(+1)", ("Dragon", "Flying"), (95, 145, 130, 120, 90, 120),
        (12, 22, 0, 0, 0, 32), "ようき", "スカイスキン", "ボーマンダナイト", stages={"atk": 1, "spe": 1}
    )
    print(f"\n[2] メガボーマンダ (ようき H12 A22 S32 / 182-187-150-126-110-189 / +1S={mm1.effective_speed()})")
    for atk, mname, tname in [
        (mm, "すてみタックル", "ゴリランダー(HAチョッキ)"),
        (mm, "じしん", "メガヒードラン(HC控えめ)"),
        (mm, "じしん", "サーフゴー(CS臆病眼鏡)"),
        (mm1, "すてみタックル", "ガブリアス(AS陽気)"),
        (mm1, "すてみタックル", "アシレーヌ(HC控チョッキ)"),
        (mm1, "すてみタックル", "カバルドン(HB腕白)"),
        (mm1, "すてみタックル", "メガラティアス(HB図太い)"),
        (mm1, "じしん", "サーフゴー(HB図太い)"),
        (mm1, "じしん", "ドドゲザン(HA意地)"),
    ]:
        tag = "+1" if atk.stages.get("atk", 0) == 1 else "+0"
        print(f"    {tag} {mname:8s} -> {tname:20s}: {calculate_damage(atk, ALL_META[tname], MOVES[mname]).summary()}")
    print(f"    被: 控えめ眼鏡レジエレキ 10まんボルト: {calculate_damage(ALL_META['レジエレキ(CS控眼鏡)'], mm, MOVES['10まんボルト']).summary()}")

    # [3] Hippowdon
    kaba = ELEKI_TEAM["カバルドン"]
    print("\n[3] カバルドン (わんぱく H32 B32 D2 / 215-132-187-79-94-67)")
    for aname, mname in [
        ("ガブリアス(AS鉢巻)", "じしん"),
        ("メガボーマンダ(AS意地+1)", "すてみタックル"),
        ("メガグソクムシャ(HA意地)", "インファイト"),
        ("ドドゲザン(HA意地)", "ドゲザン"),
        ("ミミッキュ(AS意地珠)", "じゃれつく"),
    ]:
        print(f"    被: {aname:20s} {mname:8s}: {calculate_damage(ALL_META[aname], kaba, MOVES[mname]).summary()}")
    for tname in ["レジエレキ(CS控眼鏡)", "メガヒードラン(HC控えめ)", "サーフゴー(CS臆病眼鏡)"]:
        print(f"    与: じしん -> {tname:20s}: {calculate_damage(kaba, ALL_META[tname], MOVES['じしん']).summary()}")

    # [4] Primarina
    prim = ELEKI_TEAM["アシレーヌ"]
    print("\n[4] アシレーヌ (ひかえめ H27 B19 C18 S2 / 182-84-113-180-136[実効204]-82)")
    for aname, mname in [
        ("ガブリアス(AS鉢巻)", "じしん"),
        ("メガボーマンダ(AS陽気)", "すてみタックル"),
        ("メガラティオス(CS臆病)", "ラスターパージ"),
        ("メガシャリタツ(CS臆病+1)", "ハイドロポンプ"),
        ("サーフゴー(CS臆病眼鏡)", "ゴールドラッシュ"),
    ]:
        print(f"    被: {aname:20s} {mname:8s}: {calculate_damage(ALL_META[aname], prim, MOVES[mname]).summary()}")
    for mname, tname in [
        ("ムーンフォース", "ガブリアス(AS陽気)"),
        ("ムーンフォース", "メガガブリアスZ(CS臆病)"),
        ("ムーンフォース", "メガボーマンダ(AS陽気)"),
        ("うたかたのアリア", "カバルドン(HB腕白)"),
        ("うたかたのアリア", "メガヒードラン(HC控えめ)"),
    ]:
        print(f"    与: {mname:8s} -> {tname:20s}: {calculate_damage(prim, ALL_META[tname], MOVES[mname]).summary()}")

    # [5] Heatran
    ht = ELEKI_TEAM["ヒードラン"]
    print("\n[5] ヒードラン (おだやか H27 D16 S23 / 193-99-126-150-156-120)")
    for aname, mname in [
        ("サーフゴー(CS臆病眼鏡)", "シャドーボール"),
        ("レジエレキ(CS控眼鏡)", "10まんボルト"),
        ("メガラティオス(CS臆病)", "りゅうせいぐん"),
    ]:
        print(f"    被: {aname:20s} {mname:8s}: {calculate_damage(ALL_META[aname], ht, MOVES[mname]).summary()}")
    for mname, tname in [
        ("だいちのちから", "メガヒードラン(HC控えめ)"),
        ("だいちのちから", "レジエレキ(CS控眼鏡)"),
        ("マグマストーム", "サーフゴー(CS臆病眼鏡)"),
        ("マグマストーム", "ゴリランダー(HAチョッキ)"),
    ]:
        print(f"    与: {mname:8s} -> {tname:20s}: {calculate_damage(ht, ALL_META[tname], MOVES[mname]).summary()}")

    # [6] Greninja
    gr = ELEKI_TEAM["ゲッコウガ"]
    gr1 = Pokemon(
        "ゲッコウガ(+1)", ("Water", "Dark"), (72, 95, 67, 103, 71, 122),
        (0, 0, 2, 32, 0, 32), "おくびょう", "きずなへんげ", "きあいのタスキ",
        stages={"atk": 1, "spa": 1, "spe": 1}
    )
    print(f"\n[6] ゲッコウガ (おくびょう B2 C32 S32 / 147-103-89-155-91-191 / +1S={gr1.effective_speed()})")
    for atk, mname, tname in [
        (gr, "れいとうビーム", "ガブリアス(AS陽気)"),
        (gr, "れいとうビーム", "メガボーマンダ(AS陽気)"),
        (gr, "ハイドロポンプ", "カバルドン(HB腕白)"),
        (gr, "あくのはどう", "サーフゴー(CS臆病眼鏡)"),
        (gr, "あくのはどう", "メガラティオス(CS臆病)"),
        (gr1, "あくのはどう", "メガラティオス(CS臆病)"),
        (gr1, "あくのはどう", "サーフゴー(HB図太い)"),
    ]:
        tag = "+1" if atk.stages.get("spa", 0) == 1 else "+0"
        print(f"    {tag} {mname:8s} -> {tname:20s}: {calculate_damage(atk, ALL_META[tname], MOVES[mname]).summary()}")


if __name__ == "__main__":
    run_verification()
