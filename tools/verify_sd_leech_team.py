"""
Final Verification Script for the Swords Dance + Leech Life Mega Golisopod Team
(Pokémon Champions Regulation M-D Single Battle).
"""

from champions_calc import Pokemon, calculate_damage, type_effectiveness, TYPES
from optimize_team import META
from optimize_sd_leech import SD_MOVES

SD_TEAM = {
    "メガグソクムシャ": Pokemon(
        name="メガグソクムシャ",
        types=("Bug", "Steel"),
        base=(75, 150, 175, 70, 120, 40),
        sp=(21, 13, 0, 0, 32, 0),
        nature="しんちょう",
        ability="かたいツメ",
        item="グソクムシャナイト",
    ),
    "オーロンゲ": Pokemon(
        name="オーロンゲ",
        types=("Dark", "Fairy"),
        base=(95, 120, 65, 95, 75, 60),
        sp=(32, 0, 16, 0, 18, 0),
        nature="わんぱく",
        ability="いたずらごころ",
        item="ひかりのねんど",
    ),
    "ゴリランダー": Pokemon(
        name="ゴリランダー",
        types=("Grass",),
        base=(100, 125, 90, 60, 70, 85),
        sp=(17, 32, 0, 0, 15, 2),
        nature="いじっぱり",
        ability="グラスメイカー",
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
    "ガブリアス": Pokemon(
        name="ガブリアス",
        types=("Dragon", "Ground"),
        base=(108, 130, 95, 80, 85, 102),
        sp=(0, 32, 2, 0, 0, 32),
        nature="ようき",
        ability="さめはだ",
        item="きあいのタスキ",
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
}


def run_verification():
    print("=" * 78)
    print("SWORDS DANCE + LEECH LIFE MEGA GOLISOPOD TEAM — FINAL VERIFICATION")
    print("=" * 78)
    for name, mon in SD_TEAM.items():
        assert sum(mon.sp) == 66, f"{name}: SP sum != 66"
        assert all(0 <= x <= 32 for x in mon.sp), f"{name}: SP out of 0..32"
        st = mon.calc_stats()
        eff_s = mon.effective_speed()
        s_note = f" (実効S{eff_s})" if eff_s != st["spe"] else ""
        print(
            f"{name:10s} @ {mon.item:10s} | {mon.nature:5s} | SP: {mon.sp} (計{sum(mon.sp)}) | "
            f"実数値: {st['hp']}-{st['atk']}-{st['def']}-{st['spa']}-{st['spd']}-{st['spe']}{s_note}"
        )

    mg0 = SD_TEAM["メガグソクムシャ"]
    mg2 = Pokemon(
        "メガグソクムシャ(+2)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40),
        (21, 13, 0, 0, 32, 0), "しんちょう", "かたいツメ", "グソクムシャナイト", stages={"atk": 2}
    )

    print("\n[1] メガグソクムシャ (慎重 H21 A13 D32 / 171-183-195-81-189-60)")
    print("  --- +0 / +2 与ダメージ＆きゅうけつ回復量 ---")
    off_rows = [
        (mg0, "ドリルライナー", "ヒードラン(HD穏やか)"),
        (mg0, "ドリルライナー", "メガヒードラン(HC控えめ)"),
        (mg0, "きゅうけつ", "メガラティアス(HB図太い)"),
        (mg2, "きゅうけつ", "ガブリアス(AS陽気)"),
        (mg2, "きゅうけつ", "カバルドン(HB腕白)"),
        (mg2, "きゅうけつ", "アシレーヌ(HC控チョッキ)"),
        (mg2, "きゅうけつ", "レジドラゴ(CS控スカーフ)"),
        (mg2, "きゅうけつ", "ドドゲザン(HA意地)"),
        (mg2, "ドリルライナー", "サーフゴー(HB図太い)"),
        (mg2, "ドリルライナー", "ブリジュラス(HB持久力)"),
        (mg2, "ドリルライナー", "ミミッキュ(AS意地珠)"),
        (mg2, "ふいうち", "サーフゴー(CS臆病眼鏡)"),
        (mg2, "ふいうち", "メガラティオス(CS臆病)"),
        (mg2, "ふいうち", "レジエレキ(CS控眼鏡)"),
        (mg2, "ふいうち", "メガリザードンY(CS臆病)"),
        (mg2, "ふいうち", "メガボーマンダ(AS陽気)"),
    ]
    for atk, mname, tname in off_rows:
        t = META[tname]
        hp = t.calc_stats()["hp"]
        res = calculate_damage(atk, t, SD_MOVES[mname])
        heal_str = ""
        if mname == "きゅうけつ":
            hmin, hmax = min(hp, res.min_dmg) // 2, min(hp, res.max_dmg) // 2
            heal_str = f" [HP回復 {hmin}~{hmax} / {hmin/171*100:.1f}%~{hmax/171*100:.1f}%]"
        stage_lbl = "+2" if atk.stages.get("atk", 0) == 2 else "+0"
        print(f"    {stage_lbl} {mname:8s} -> {tname:18s}: {res.summary()}{heal_str}")

    print("  --- 被ダメージ（壁なし／壁下／グラスフィールド下） ---")
    def_rows = [
        ("サーフゴー(CS臆病眼鏡)", "シャドーボール", {}, "壁なし"),
        ("レジエレキ(CS控眼鏡)", "10まんボルト", {}, "壁なし"),
        ("アシレーヌ(HC控チョッキ)", "うたかたのアリア", {}, "壁なし"),
        ("ゲッコウガ(CS臆病珠)", "ハイドロポンプ", {}, "壁なし"),
        ("ガブリアス(AS鉢巻)", "じしん", {}, "壁なし"),
        ("ガブリアス(AS鉢巻)", "じしん", {"terrain": "grassy"}, "GF下"),
        ("メガボーマンダ(AS意地+1)", "すてみタックル", {"reflect": True}, "リフ下"),
        ("メガラティオス(CS臆病)", "マジカルフレイム", {"light_screen": True}, "光壁下"),
        ("メガボーマンダ(AS陽気)", "かえんほうしゃ", {"light_screen": True}, "光壁下"),
        ("ヒードラン(HC控えめ)", "マグマストーム", {"light_screen": True}, "光壁下"),
        ("メガヒードラン(HC控えめ)", "マグマストーム", {"light_screen": True}, "光壁下"),
    ]
    for aname, mname, kwargs, cond in def_rows:
        res = calculate_damage(META[aname], mg0, SD_MOVES[mname], **kwargs)
        print(f"    [{cond:4s}] {aname:18s} {mname:10s}: {res.summary()}")

    gr = SD_TEAM["オーロンゲ"]
    print("\n[2] オーロンゲ (わんぱく H32 B16 D18 / 202-140-111-103-113-80)")
    for aname, mname, kwargs, cond in [
        ("サーフゴー(CS臆病眼鏡)", "ゴールドラッシュ", {"light_screen": True}, "光壁下"),
        ("メガヒードラン(HC控えめ)", "ラスターカノン", {"light_screen": True}, "光壁下"),
        ("アシレーヌ(HC控チョッキ)", "ムーンフォース", {"light_screen": True}, "光壁下"),
        ("レジエレキ(CS控眼鏡)", "10まんボルト", {"light_screen": True}, "光壁下"),
        ("メガグソクムシャ(HA意地)", "アイアンヘッド", {"reflect": True}, "リフ下"),
        ("ガブリアス(AS鉢巻)", "じしん", {"reflect": True}, "リフ下"),
        ("メガボーマンダ(AS陽気)", "すてみタックル", {"reflect": True}, "リフ下"),
    ]:
        print(f"    [{cond:4s}] {aname:18s} {mname:10s}: {calculate_damage(META[aname], gr, SD_MOVES[mname], **kwargs).summary()}")

    rl = SD_TEAM["ゴリランダー"]
    print("\n[3] ゴリランダー (いじっぱり H17 A32 D15 S2 / 192-194-110-72-105-107 / チョッキ実質D157)")
    for mname, tname, kwargs in [
        ("ウッドハンマー", "ヘイラッシャ(HB腕白)", {"terrain": "grassy"}),
        ("グラススライダー", "ヘイラッシャ(HB腕白)", {"terrain": "grassy"}),
        ("ウッドハンマー", "カバルドン(HB腕白)", {"terrain": "grassy"}),
        ("グラススライダー", "アシレーヌ(HC控チョッキ)", {"terrain": "grassy"}),
        ("グラススライダー", "ゲッコウガ(CS臆病珠)", {"terrain": "grassy"}),
        ("グラススライダー", "レジエレキ(CS控眼鏡)", {"terrain": "grassy"}),
        ("10まんばりき", "メガヒードラン(HC控えめ)", {"terrain": "grassy"}),
        ("10まんばりき", "ヒードラン(HD穏やか)", {"terrain": "grassy"}),
    ]:
        print(f"    与: {mname:8s} -> {tname:18s}: {calculate_damage(rl, META[tname], SD_MOVES[mname], **kwargs).summary()}")
    for aname, mname in [
        ("レジエレキ(CS控眼鏡)", "10まんボルト"),
        ("アシレーヌ(HC控チョッキ)", "ムーンフォース"),
        ("メガラティオス(CS臆病)", "りゅうせいぐん"),
        ("サーフゴー(CS臆病眼鏡)", "ゴールドラッシュ"),
    ]:
        print(f"    被: {aname:18s} {mname:10s}: {calculate_damage(META[aname], rl, SD_MOVES[mname]).summary()}")


if __name__ == "__main__":
    run_verification()
