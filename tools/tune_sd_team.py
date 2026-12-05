"""
Fine-tune Swords Dance + Leech Life Mega Golisopod (Careful HD vs Adamant HAD)
and verify the full 6-Pokemon Screens + Grassy Terrain Hybrid Team.
"""

from champions_calc import Pokemon, calculate_damage, type_effectiveness, TYPES
from optimize_team import META
from optimize_sd_leech import SD_MOVES


def tune_sd_golisopod():
    print("=" * 78)
    print("A. FINE-TUNING CAREFUL (しんちょう) vs ADAMANT (いじっぱり) SD+LEECH LIFE GOLISOPOD")
    print("=" * 78)
    candidates = [
        ("慎重 H27 A7  D32 (H177 A177 D189)", (27, 7, 0, 0, 32, 0), "しんちょう"),
        ("慎重 H25 A9  D32 (H175 A179 D189)", (25, 9, 0, 0, 32, 0), "しんちょう"),
        ("慎重 H21 A13 D32 (H171 A183 D189)", (21, 13, 0, 0, 32, 0), "しんちょう"),
        ("慎重 H19 A15 D32 (H169 A185 D189)", (19, 15, 0, 0, 32, 0), "しんちょう"),
        ("慎重 H17 A17 D32 (H167 A187 D189)", (17, 17, 0, 0, 32, 0), "しんちょう"),
        ("慎重 H27 A13 D26 (H177 A183 D182)", (27, 13, 0, 0, 26, 0), "しんちょう"),
        ("慎重 H19 A19 D28 (H169 A189 D184)", (19, 19, 0, 0, 28, 0), "しんちょう"),
        ("慎重 H17 A21 D28 (H167 A191 D184)", (17, 21, 0, 0, 28, 0), "しんちょう"),
        ("意地 H18 A32 D16 (H168 A222 D156)", (18, 32, 0, 0, 16, 0), "いじっぱり"),
    ]
    for label, sp, nat in candidates:
        mg0 = Pokemon("メガグソク(+0)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, nat, "かたいツメ", "グソクムシャナイト")
        mg2 = Pokemon("メガグソク(+2)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, nat, "かたいツメ", "グソクムシャナイト", stages={"atk": 2})
        st = mg0.calc_stats()
        # Defensive checks
        r_mht_ls = calculate_damage(META["メガヒードラン(HC控えめ)"], mg0, SD_MOVES["マグマストーム"], light_screen=True)
        r_ht_ls = calculate_damage(META["ヒードラン(HC控えめ)"], mg0, SD_MOVES["マグマストーム"], light_screen=True)
        r_gh = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], mg0, SD_MOVES["シャドーボール"])
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], mg0, SD_MOVES["10まんボルト"])
        r_chomp_gf = calculate_damage(META["ガブリアス(AS鉢巻)"], mg0, SD_MOVES["じしん"], terrain="grassy")
        r_mence_rf = calculate_damage(META["メガボーマンダ(AS意地+1)"], mg0, SD_MOVES["すてみタックル"], reflect=True)
        # Offensive checks
        o_ll_chomp = calculate_damage(mg2, META["ガブリアス(AS陽気)"], SD_MOVES["きゅうけつ"])
        o_dr_mht0 = calculate_damage(mg0, META["メガヒードラン(HC控えめ)"], SD_MOVES["ドリルライナー"])
        o_dr_hbgh2 = calculate_damage(mg2, META["サーフゴー(HB図太い)"], SD_MOVES["ドリルライナー"])
        o_dr_mim2 = calculate_damage(mg2, META["ミミッキュ(AS意地珠)"], SD_MOVES["ドリルライナー"])
        o_sp_zard2 = calculate_damage(mg2, META["メガリザードンY(CS臆病)"], SD_MOVES["ふいうち"])
        o_sp_gh2 = calculate_damage(mg2, META["サーフゴー(CS臆病眼鏡)"], SD_MOVES["ふいうち"])
        o_ll_kaba2 = calculate_damage(mg2, META["カバルドン(HB腕白)"], SD_MOVES["きゅうけつ"])
        print(f"\n[{label}] H{st['hp']} A{st['atk']} B{st['def']} D{st['spd']} S{st['spe']}")
        print(f"  被(光壁): HCメガドランマグスト={r_mht_ls.summary()} | HCドランマグスト={r_ht_ls.summary()}")
        print(f"  被(壁無): 臆病眼鏡サフゴ={r_gh.summary()} | 控眼鏡エレキ={r_eleki.summary()}")
        print(f"  被(支援): GF鉢巻ガブ地震={r_chomp_gf.summary()} | リフ+1マンダすてみ={r_mence_rf.summary()}")
        print(f"  与(+0):   ドリル->HCメガドラン={o_dr_mht0.summary()}")
        print(f"  与(+2):   きゅうけつ->ASガブ={o_ll_chomp.summary()} | ->HBカバ={o_ll_kaba2.summary()}")
        print(f"  与(+2):   ドリル->HBサフゴ={o_dr_hbgh2.summary()} | ->ミミッキュ={o_dr_mim2.summary()}")
        print(f"  与(+2):   ふいうち->リザY={o_sp_zard2.summary()} | ->CSサフゴ={o_sp_gh2.summary()}")


def check_6mon_synergy_and_rillaboom():
    print("\n" + "=" * 78)
    print("B. FINAL 6-MON TEAM VERIFICATION (SD+LEECH LIFE SCREENS + GRASSY HYBRID)")
    print("=" * 78)
    team = {
        "メガグソクムシャ": Pokemon("メガグソクムシャ", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (19, 15, 0, 0, 32, 0), "しんちょう", "かたいツメ", "グソクムシャナイト"),
        "オーロンゲ":     Pokemon("オーロンゲ", ("Dark", "Fairy"), (95, 120, 65, 95, 75, 60), (32, 0, 16, 0, 18, 0), "わんぱく", "いたずらごころ", "ひかりのねんど"),
        "ゴリランダー":   Pokemon("ゴリランダー", ("Grass",), (100, 125, 90, 60, 70, 85), (17, 32, 0, 0, 15, 2), "いじっぱり", "グラスメイカー", "とつげきチョッキ"),
        "ヒードラン":     Pokemon("ヒードラン", ("Fire", "Steel"), (91, 90, 106, 130, 106, 77), (27, 0, 0, 0, 16, 23), "おだやか", "もらいび", "たべのこし"),
        "ガブリアス":     Pokemon("ガブリアス", ("Dragon", "Ground"), (108, 130, 95, 80, 85, 102), (0, 32, 2, 0, 0, 32), "ようき", "さめはだ", "きあいのタスキ"),
        "ラティオス":     Pokemon("ラティオス", ("Dragon", "Psychic"), (80, 90, 80, 130, 110, 110), (0, 0, 2, 32, 0, 32), "おくびょう", "ふゆう", "こだわりスカーフ"),
    }
    for name, mon in team.items():
        st = mon.calc_stats()
        assert sum(mon.sp) == 66
        print(f"  {name:10s} @ {mon.item:10s} | {mon.nature:5s} | SP{mon.sp} | {st['hp']}-{st['atk']}-{st['def']}-{st['spa']}-{st['spd']}-{st['spe']}")

    print("\n--- Type Coverage Matrix ---")
    for atk_t in TYPES:
        weak, resist = [], []
        for name, mon in team.items():
            if mon.ability == "もらいび" and atk_t == "Fire":
                eff = 0.0
            elif mon.ability == "ふゆう" and atk_t == "Ground":
                eff = 0.0
            else:
                eff = type_effectiveness(atk_t, mon.types)
            if eff == 0.0:
                resist.append(f"{name}(0x)")
            elif eff < 1.0:
                resist.append(f"{name}({eff:g}x)")
            elif eff > 1.0:
                weak.append(f"{name}({eff:g}x)")
        print(f"  {atk_t:9s} | 弱点({len(weak)}): {', '.join(weak) or '-':34s} | 耐性({len(resist)}): {', '.join(resist)}")

    # Check Heatran under Grassy Terrain vs Garchomp EQ!
    ht = team["ヒードラン"]
    print("\n--- Bonus Synergy: Heatran under Grassy Terrain & Screens ---")
    print("  GF下 陽気ガブ地震 -> ヒードラン:", calculate_damage(META["ガブリアス(AS陽気)"], ht, SD_MOVES["じしん"], terrain="grassy").summary())
    print("  GF+リフ下 陽気ガブ地震 -> ヒードラン:", calculate_damage(META["ガブリアス(AS陽気)"], ht, SD_MOVES["じしん"], terrain="grassy", reflect=True).summary())
    # Check Grimmsnarl Soul Crash vs Garchomp / Latios / Salamence / Regidrago
    gr = team["オーロンゲ"]
    print("\n--- Grimmsnarl (A140) Soul Crash Calcs ---")
    for t in ["ガブリアス(AS陽気)", "メガラティオス(CS臆病)", "ゲッコウガ(CS臆病珠)", "レジドラゴ(CS控スカーフ)"]:
        print(f"  ソウルクラッシュ -> {t:18s}: {calculate_damage(gr, META[t], SD_MOVES['ソウルクラッシュ']).summary()}")
    # Check Grimmsnarl survivability vs Band Garchomp EQ under Reflect
    print("  リフ下 鉢巻ガブ地震 -> オーロンゲ:", calculate_damage(META["ガブリアス(AS鉢巻)"], gr, SD_MOVES["じしん"], reflect=True).summary())
    print("  光壁下 眼鏡エレキ10万 -> オーロンゲ:", calculate_damage(META["レジエレキ(CS控眼鏡)"], gr, SD_MOVES["10まんボルト"], light_screen=True).summary())


if __name__ == "__main__":
    tune_sd_golisopod()
    check_6mon_synergy_and_rillaboom()
