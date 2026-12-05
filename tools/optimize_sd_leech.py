"""
Swords Dance + Leech Life Mega Golisopod (剣舞＋きゅうけつ型)
Moveset, SP spread, Healing-efficiency, Screens, and Grassy Terrain Optimizer.
"""

from champions_calc import Move, Pokemon, calculate_damage, type_effectiveness, TYPES
from optimize_team import META, MOVES

# Add extra moves needed for SD+Leech Life & Grimmsnarl / Rillaboom
SD_MOVES = {
    **MOVES,
    "ドリルライナー": Move("ドリルライナー", "Ground", "physical", 80, contact=True),
    "グラススライダー": Move("グラススライダー", "Grass", "physical", 55, contact=True),
    "ウッドハンマー": Move("ウッドハンマー", "Grass", "physical", 120, contact=True),
    "ドラムアタック": Move("ドラムアタック", "Grass", "physical", 80, contact=False),
    "とんぼがえり": Move("とんぼがえり", "Bug", "physical", 70, contact=True),
    "はたきおとす": Move("はたきおとす", "Dark", "physical", 97, contact=True),  # boosted vs item
    "10まんばりき": Move("10まんばりき", "Ground", "physical", 95, contact=True),
    "ソウルクラッシュ": Move("ソウルクラッシュ", "Fairy", "physical", 75, contact=True),
    "ウエーブタックル": Move("ウエーブタックル", "Water", "physical", 120, contact=True),
}


def compare_sd_golisopod_movesets():
    print("=" * 78)
    print("1. +2 MEGA GOLISOPOD (A222 Tough Claws) MOVESET & LEECH LIFE HEAL CALCS")
    print("=" * 78)
    mg2 = Pokemon("メガグソクムシャ(+2)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (20, 32, 0, 0, 14, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト", stages={"atk": 2})
    mg1 = Pokemon("メガグソクムシャ(+1)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (20, 32, 0, 0, 14, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト", stages={"atk": 1})
    mg0 = Pokemon("メガグソクムシャ(+0)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (20, 32, 0, 0, 14, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト")

    targets = [
        "ガブリアス(AS陽気)",
        "メガボーマンダ(AS陽気)",
        "アシレーヌ(HC控チョッキ)",
        "ヒードラン(HD穏やか)",
        "メガヒードラン(HC控えめ)",
        "サーフゴー(CS臆病眼鏡)",
        "サーフゴー(HB図太い)",
        "ブリジュラス(HB持久力)",
        "ヘイラッシャ(HB腕白)",
        "カバルドン(HB腕白)",
        "メガラティオス(CS臆病)",
        "メガラティアス(HB図太い)",
        "レジエレキ(CS控眼鏡)",
        "レジドラゴ(CS控スカーフ)",
        "ゲッコウガ(CS臆病珠)",
        "メガリザードンY(CS臆病)",
        "カイリュー(HA意地)",
        "ドドゲザン(HA意地)",
    ]
    test_moves = ["きゅうけつ", "アイアンヘッド", "ドリルライナー", "ふいうち", "アクアジェット", "アクアブレイク"]

    print(f"{'相手':20s} | {'きゅうけつ(+2/回復)':24s} | {'アイヘ(+2)':16s} | {'ドリル(+2)':16s} | {'ふいうち(+2)':16s} | {'アクジェ(+2)':16s}")
    print("-" * 120)
    for tname in targets:
        t = META[tname]
        hp = t.calc_stats()["hp"]
        # Note: vs Mega Salamence, Intimidate means +1 instead of +2 if SD on switch
        atk_mon = mg2
        r_ll = calculate_damage(atk_mon, t, SD_MOVES["きゅうけつ"])
        heal_min = min(hp, r_ll.min_dmg) // 2
        heal_max = min(hp, r_ll.max_dmg) // 2
        r_ih = calculate_damage(atk_mon, t, SD_MOVES["アイアンヘッド"])
        r_dr = calculate_damage(atk_mon, t, SD_MOVES["ドリルライナー"])
        r_sp = calculate_damage(atk_mon, t, SD_MOVES["ふいうち"])
        w = "sun" if "リザードンY" in tname else ""
        r_aj = calculate_damage(atk_mon, t, SD_MOVES["アクアジェット"], weather=w)

        def fmt(r):
            if r.max_dmg == 0:
                return "無効"
            return f"{r.min_pct:5.1f}~{r.max_pct:5.1f}%"

        print(f"{tname:20s} | {fmt(r_ll)} (回復{heal_min:2d}~{heal_max:2d}) | {fmt(r_ih):16s} | {fmt(r_dr):16s} | {fmt(r_sp):16s} | {fmt(r_aj):16s}")

    # Also check +2 Aqua Break vs Mega Heatran, Hippowdon, Gholdengo
    print("\n--- 参考: +2 アクアブレイク / +1 vs メガボーマンダ ---")
    for tname in ["メガヒードラン(HC控えめ)", "カバルドン(HB腕白)", "サーフゴー(HB図太い)", "メガボーマンダ(AS陽気)"]:
        r_ab = calculate_damage(mg2, META[tname], SD_MOVES["アクアブレイク"])
        print(f"  +2 アクアブレイク -> {tname:18s}: {r_ab.summary()}")
    print(f"  +1(威嚇込) アイヘ -> ASメガマンダ: {calculate_damage(mg1, META['メガボーマンダ(AS陽気)'], SD_MOVES['アイアンヘッド']).summary()}")
    print(f"  +1(威嚇込) ふいうち -> ASメガマンダ: {calculate_damage(mg1, META['メガボーマンダ(AS陽気)'], SD_MOVES['ふいうち']).summary()}")
    print(f"  +0 ドリルライナー -> HCメガドラン: {calculate_damage(mg0, META['メガヒードラン(HC控えめ)'], SD_MOVES['ドリルライナー']).summary()}")
    print(f"  +0 ドリルライナー -> HDヒードラン: {calculate_damage(mg0, META['ヒードラン(HD穏やか)'], SD_MOVES['ドリルライナー']).summary()}")
    print(f"  +0 ドリルライナー -> CSサーフゴー: {calculate_damage(mg0, META['サーフゴー(CS臆病眼鏡)'], SD_MOVES['ドリルライナー']).summary()}")
    print(f"  +0 きゅうけつ -> HBメガラティアス: {calculate_damage(mg0, META['メガラティアス(HB図太い)'], SD_MOVES['きゅうけつ']).summary()}")


def compare_sd_golisopod_spreads():
    print("\n" + "=" * 78)
    print("2. SD+LEECH LIFE MEGA GOLISOPOD SPREADS (BULK, SCREENS, GRASSY TERRAIN, SPEED)")
    print("=" * 78)
    # Compare HA, HAD, HD, and S-crept spreads!
    spreads = [
        ("H32 A32 B2 D0 S0 意地 (HA)", (32, 32, 2, 0, 0, 0), "いじっぱり"),
        ("H18 A32 B0 D16 S0 意地 (HAD)", (18, 32, 0, 0, 16, 0), "いじっぱり"),
        ("H16 A26 B0 D24 S0 意地 (HAD厚め)", (16, 26, 0, 0, 24, 0), "いじっぱり"),
        ("H14 A22 B0 D22 S8 意地 (カバ抜HAD)", (14, 22, 0, 0, 22, 8), "いじっぱり"),
        ("H16 A32 B0 D10 S8 意地 (カバ抜A特化)", (16, 32, 0, 0, 10, 8), "いじっぱり"),
        ("H22 A32 B0 D4 S8 意地 (カバ抜H厚)", (22, 32, 0, 0, 4, 8), "いじっぱり"),
        ("H16 A20 B0 D30 S0 慎重 (HD特化)", (16, 20, 0, 0, 30, 0), "しんちょう"),
        ("H24 A10 B0 D32 S0 慎重 (超HD)", (24, 10, 0, 0, 32, 0), "しんちょう"),
    ]
    for label, sp, nat in spreads:
        mg = Pokemon("メガグソクムシャ", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, nat, "かたいツメ", "グソクムシャナイト")
        mg2 = Pokemon("メガグソクムシャ(+2)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, nat, "かたいツメ", "グソクムシャナイト", stages={"atk": 2})
        st = mg.calc_stats()
        # Unscreened special/physical hits
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], mg, SD_MOVES["10まんボルト"])
        r_ghold = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], mg, SD_MOVES["シャドーボール"])
        r_chomp = calculate_damage(META["ガブリアス(AS鉢巻)"], mg, SD_MOVES["じしん"])
        # Screened (Light Screen) Fire hits!!
        r_mht_ms_ls = calculate_damage(META["メガヒードラン(HC控えめ)"], mg, SD_MOVES["マグマストーム"], light_screen=True)
        r_mlat_mf_ls = calculate_damage(META["メガラティオス(CS臆病)"], mg, SD_MOVES["マジカルフレイム"], light_screen=True)
        r_mence_ft_ls = calculate_damage(META["メガボーマンダ(AS陽気)"], mg, SD_MOVES["かえんほうしゃ"], light_screen=True)
        # Key +2 Offense benchmarks
        o_sp_gh = calculate_damage(mg2, META["サーフゴー(CS臆病眼鏡)"], SD_MOVES["ふいうち"])
        o_sp_el = calculate_damage(mg2, META["レジエレキ(CS控眼鏡)"], SD_MOVES["ふいうち"])
        o_ll_chomp = calculate_damage(mg2, META["ガブリアス(AS陽気)"], SD_MOVES["きゅうけつ"])
        o_ll_kaba = calculate_damage(mg2, META["カバルドン(HB腕白)"], SD_MOVES["きゅうけつ"])
        o_ih_mence1 = calculate_damage(
            Pokemon("mg+1", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, nat, "かたいツメ", "グソクムシャナイト", stages={"atk": 1}),
            META["メガボーマンダ(AS陽気)"], SD_MOVES["アイアンヘッド"]
        )
        print(f"\n[{label}] H{st['hp']} A{st['atk']} B{st['def']} D{st['spd']} S{st['spe']}")
        print(f"  壁なし 控眼鏡エレキ10万: {r_eleki.summary()} | 臆病眼鏡サフゴ: {r_ghold.summary()} | 鉢巻ガブ地震: {r_chomp.summary()}")
        print(f"  光壁下 メガドランマグスト: {r_mht_ms_ls.summary()} | メガラティマジフレ: {r_mlat_mf_ls.summary()} | マンダ放射: {r_mence_ft_ls.summary()}")
        print(f"  +2ふいうち->CSサフゴ: {o_sp_gh.summary()} | ->エレキ: {o_sp_el.summary()}")
        print(f"  +2きゅうけつ->ASガブ: {o_ll_chomp.summary()} | ->HBカバ: {o_ll_kaba.summary()} | +1アイヘ->ASマンダ: {o_ih_mence1.summary()}")


def explore_grimmsnarl_and_rillaboom():
    print("\n" + "=" * 78)
    print("3. GRIMMSNARL (オーロンゲ) & AV RILLABOOM (ゴリランダー) SP EXPLORATION")
    print("=" * 78)
    # Grimmsnarl Base: 95-120-65-95-75-60 (Dark/Fairy, Prankster, Light Clay)
    for label, sp, nat in [
        ("H32 B24 D10 わんぱく (物理寄せ両受け)", (32, 0, 24, 0, 10, 0), "わんぱく"),
        ("H32 B16 D18 わんぱく (両受け均衡)", (32, 0, 16, 0, 18, 0), "わんぱく"),
        ("H32 B32 D2 わんぱく (HB特化)", (32, 0, 32, 0, 2, 0), "わんぱく"),
    ]:
        gr = Pokemon("オーロンゲ", ("Dark", "Fairy"), (95, 120, 65, 95, 75, 60), sp, nat, "いたずらごころ", "ひかりのねんど")
        st = gr.calc_stats()
        r_gh = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], gr, SD_MOVES["ゴールドラッシュ"], light_screen=True)
        r_mht = calculate_damage(META["メガヒードラン(HC控えめ)"], gr, SD_MOVES["ラスターカノン"], light_screen=True)
        r_mg = calculate_damage(META["メガグソクムシャ(HA意地)"], gr, SD_MOVES["アイアンヘッド"], reflect=True)
        r_mence = calculate_damage(META["メガボーマンダ(AS陽気)"], gr, SD_MOVES["すてみタックル"], reflect=True)
        r_prim = calculate_damage(META["アシレーヌ(HC控チョッキ)"], gr, SD_MOVES["ムーンフォース"], light_screen=True)
        print(f"\n[オーロンゲ {label}] H{st['hp']} A{st['atk']} B{st['def']} D{st['spd']} S{st['spe']}")
        print(f"  光壁込 臆病眼鏡サフゴ ゴルラ: {r_gh.summary()}")
        print(f"  光壁込 HCメガドラン ラスカ:   {r_mht.summary()}")
        print(f"  光壁込 HCアシレーヌ ムンフォ: {r_prim.summary()}")
        print(f"  リフ込 意地メガグソク アイヘ: {r_mg.summary()}")
        print(f"  リフ込 陽気メガマンダ すてみ: {r_mence.summary()}")

    # Rillaboom Base: 100-125-90-60-70-85 (Grass, Grassy Surge, Assault Vest)
    for label, sp, nat in [
        ("H26 A32 B0 D6 S2 意地チョッキ", (26, 32, 0, 0, 6, 2), "いじっぱり"),
        ("H20 A32 B0 D12 S2 意地チョッキ", (20, 32, 0, 0, 12, 2), "いじっぱり"),
        ("H16 A32 B0 D16 S2 意地チョッキ", (16, 32, 0, 0, 16, 2), "いじっぱり"),
    ]:
        rl = Pokemon("ゴリランダー", ("Grass",), (100, 125, 90, 60, 70, 85), sp, nat, "グラスメイカー", "とつげきチョッキ")
        st = rl.calc_stats()
        o_dozo_wh = calculate_damage(rl, META["ヘイラッシャ(HB腕白)"], SD_MOVES["ウッドハンマー"], terrain="grassy")
        o_dozo_gg = calculate_damage(rl, META["ヘイラッシャ(HB腕白)"], SD_MOVES["グラススライダー"], terrain="grassy")
        o_prim_gg = calculate_damage(rl, META["アシレーヌ(HC控チョッキ)"], SD_MOVES["グラススライダー"], terrain="grassy")
        o_kaba_wh = calculate_damage(rl, META["カバルドン(HB腕白)"], SD_MOVES["ウッドハンマー"], terrain="grassy")
        o_el_gg = calculate_damage(rl, META["レジエレキ(CS控眼鏡)"], SD_MOVES["グラススライダー"], terrain="grassy")
        o_gren_gg = calculate_damage(rl, META["ゲッコウガ(CS臆病珠)"], SD_MOVES["グラススライダー"], terrain="grassy")
        o_mht_hh = calculate_damage(rl, META["メガヒードラン(HC控えめ)"], SD_MOVES["10まんばりき"], terrain="grassy")
        r_mlat = calculate_damage(META["メガラティオス(CS臆病)"], rl, SD_MOVES["りゅうせいぐん"])
        r_gh = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], rl, SD_MOVES["ゴールドラッシュ"])
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], rl, SD_MOVES["10まんボルト"])
        r_prim = calculate_damage(META["アシレーヌ(HC控チョッキ)"], rl, SD_MOVES["ムーンフォース"])
        print(f"\n[ゴリランダー {label}] H{st['hp']} A{st['atk']} B{st['def']} D{st['spd']} S{st['spe']}")
        print(f"  与(GF): ウドハン->HBラッシャ: {o_dozo_wh.summary()} | グラスラ->ラッシャ: {o_dozo_gg.summary()}")
        print(f"  与(GF): グラスラ->チョッキアシレ: {o_prim_gg.summary()} | ウドハン->HBカバ: {o_kaba_wh.summary()}")
        print(f"  与(GF): グラスラ->眼鏡エレキ: {o_el_gg.summary()} | ->珠ゲッコウガ: {o_gren_gg.summary()}")
        print(f"  与: 10万馬力->HCメガドラン: {o_mht_hh.summary()}")
        print(f"  被: 臆病メガラティ流星群: {r_mlat.summary()} | 臆病眼鏡サフゴゴルラ: {r_gh.summary()} | 眼鏡エレキ10万: {r_eleki.summary()} | アシレムンフォ: {r_prim.summary()}")


if __name__ == "__main__":
    compare_sd_golisopod_movesets()
    compare_sd_golisopod_spreads()
    explore_grimmsnarl_and_rillaboom()
