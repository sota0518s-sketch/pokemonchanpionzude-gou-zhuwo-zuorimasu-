"""
Fine-grained SP optimization & combo calculation script for the 6-Pokemon Mega Golisopod team.
"""

from champions_calc import Move, Pokemon, calculate_damage
from optimize_team import META, MOVES


def check_golisopod_final():
    print("=" * 72)
    print("A. MEGA GOLISOPOD FINAL SP TUNING & COMBO CALCS")
    print("=" * 72)
    # Test H31 A32 B1 D2 S0 vs H32 A32 B2 D0 S0 vs H29 A32 B2 D3 S0 vs H31 A32 B2 D1 S0
    for label, sp in [
        ("H31 A32 B2 D1 S0 (HP181奇数)", (31, 32, 2, 1, 0, 0)),
        ("H32 A32 B2 D0 S0 (HP182)", (32, 32, 2, 0, 0, 0)),
        ("H31 A32 B0 D3 S0 (HP181奇数)", (31, 32, 0, 0, 3, 0)),
        ("H27 A32 B0 D7 S0 (HP177奇数)", (27, 32, 0, 0, 7, 0)),
        ("H25 A32 B0 D9 S0 (HP175)", (25, 32, 0, 0, 9, 0)),
        ("H23 A32 B0 D11 S0 (HP173)", (23, 32, 0, 0, 11, 0)),
    ]:
        mg = Pokemon("メガグソクムシャ", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, "いじっぱり", "かたいツメ", "グソクムシャナイト")
        st = mg.calc_stats()
        sr = st["hp"] // 8  # Stealth Rock is 1/8 on Bug/Steel
        r_mence = calculate_damage(META["メガボーマンダ(AS意地+1)"], mg, MOVES["すてみタックル"])
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], mg, MOVES["10まんボルト"])
        r_ghold = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], mg, MOVES["シャドーボール"])
        r_ghold_m = calculate_damage(
            Pokemon("サーフゴー(CS控眼鏡)", ("Steel", "Ghost"), (87, 60, 95, 133, 91, 84), (2, 0, 0, 32, 0, 32), "ひかえめ", "おうごんのからだ", "こだわりメガネ"),
            mg, MOVES["シャドーボール"]
        )
        r_mlat_t = calculate_damage(META["メガラティオス(CS臆病)"], mg, MOVES["10まんボルト"])
        r_chomp = calculate_damage(META["ガブリアス(AS鉢巻)"], mg, MOVES["じしん"])
        print(f"\n[{label}] H{st['hp']} A{st['atk']} B{st['def']} D{st['spd']} S{st['spe']} (SR={sr}, rem={st['hp']-sr})")
        print(f"  +1意地メガマンダ すてみ: {r_mence.summary()}  | SR込最大={r_mence.max_dmg + sr}/{st['hp']}")
        print(f"  控眼鏡レジエレキ 10万:   {r_eleki.summary()}  | SR込最大={r_eleki.max_dmg + sr}/{st['hp']}")
        print(f"  臆病眼鏡サフゴ シャドボ: {r_ghold.summary()}")
        print(f"  控眼鏡サフゴ シャドボ:   {r_ghold_m.summary()}")
        print(f"  臆病メガラティ 10万:     {r_mlat_t.summary()}")
        print(f"  意地鉢巻ガブ 地震:       {r_chomp.summary()}")

    # Combo calcs: First Impression + Sucker Punch / Aqua Jet
    mg = Pokemon("メガグソクムシャ", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (31, 32, 2, 0, 1, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト")
    print("\n--- First Impression + Sucker Punch / Aqua Jet Combos ---")
    for tname in ["ガブリアス(AS陽気)", "レジドラゴ(CS控スカーフ)", "メガラティアス(HB図太い)", "カイリュー(HA意地)"]:
        t = META[tname]
        hp = t.calc_stats()["hp"]
        r_fi = calculate_damage(mg, t, MOVES["であいがしら"])
        r_sp = calculate_damage(mg, t, MOVES["ふいうち"])
        r_aj = calculate_damage(mg, t, MOVES["アクアジェット"])
        print(f"  vs {tname} (HP{hp}):")
        print(f"    であいがしら: {r_fi.summary()}")
        print(f"    ふいうち:     {r_sp.summary()} | 計最小={r_fi.min_dmg + r_sp.min_dmg}/{hp}")
        print(f"    アクジェ:     {r_aj.summary()} | 計最小={r_fi.min_dmg + r_aj.min_dmg}/{hp}")

    # Stealth Rock (1/8) + Sucker Punch vs Gholdengo (1/16 SR)
    gh = META["サーフゴー(CS臆病眼鏡)"]
    gh_hp = gh.calc_stats()["hp"]
    r_sp_gh = calculate_damage(mg, gh, MOVES["ふいうち"])
    sr_gh = gh_hp // 16
    print(f"  vs CSサーフゴー(HP{gh_hp}, SR={sr_gh}): ふいうち={r_sp_gh.summary()} | SR込={r_sp_gh.min_dmg+sr_gh}~{r_sp_gh.max_dmg+sr_gh}")

    # Close Combat vs +0 and +1 Archaludon
    arch = META["ブリジュラス(HB持久力)"]
    r_cc0 = calculate_damage(mg, arch, MOVES["インファイト"])
    arch_p1 = Pokemon("ブリジュラス(HB+1)", ("Steel", "Dragon"), (90, 105, 130, 125, 65, 85), (32, 0, 32, 0, 2, 0), "ずぶとい", "じきゅうりょく", "オボンのみ", stages={"def": 1})
    r_cc1 = calculate_damage(mg, arch_p1, MOVES["インファイト"])
    print(f"  vs HB持久力ブリジュラス(HP{arch.calc_stats()['hp']}): 1発目={r_cc0.summary()}, B+1後={r_cc1.summary()}")


def check_primarina_final():
    print("\n" + "=" * 72)
    print("B. PRIMARINA (AV) EXACT BREAKPOINT SEARCH")
    print("=" * 72)
    # Goal:
    # 1. Survive A32 Adamant Band Garchomp EQ (100%)
    # 2. Survive A32 Jolly Mega Salamence Double-Edge (100%)
    # 3. Survive C32 Modest Specs Regieleki Thunderbolt (100% if possible!)
    # 4. OHKO AS Garchomp & AS Mega Salamence with Moonblast (100% if possible!)
    # 5. Speed creep S2 (S82)
    best = []
    for sh in range(24, 33):
        for sb in range(12, 22):
            for sd in range(0, 14):
                sc = 66 - sh - sb - sd - 2
                if sc < 14 or sc > 32:
                    continue
                pr = Pokemon("アシレーヌ", ("Water", "Fairy"), (80, 74, 74, 126, 116, 60), (sh, 0, sb, sc, sd, 2), "ひかえめ", "げきりゅう", "とつげきチョッキ")
                r_bchomp = calculate_damage(META["ガブリアス(AS鉢巻)"], pr, MOVES["じしん"])
                r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], pr, MOVES["10まんボルト"])
                o_chomp = calculate_damage(pr, META["ガブリアス(AS陽気)"], MOVES["ムーンフォース"])
                o_mence = calculate_damage(pr, META["メガボーマンダ(AS陽気)"], MOVES["ムーンフォース"])
                if r_bchomp.ohko_chance == 0 and r_eleki.ohko_chance == 0 and o_chomp.ohko_chance == 100 and o_mence.ohko_chance == 100:
                    best.append((sh, sb, sc, sd, pr, r_bchomp, r_eleki, o_chomp, o_mence))
    print(f"Found {len(best)} spreads meeting ALL 4 hard constraints simultaneously!")
    for sh, sb, sc, sd, pr, r_bc, r_el, o_ch, o_me in best[:10]:
        st = pr.calc_stats()
        r_mence = calculate_damage(META["メガボーマンダ(AS陽気)"], pr, MOVES["すてみタックル"])
        r_gh = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], pr, MOVES["ゴールドラッシュ"])
        print(f"  H{sh} B{sb} C{sc} D{sd} S2 -> H{st['hp']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']} | "
              f"鉢巻ガブ:{r_bc.max_pct:.1f}% 眼鏡エレキ:{r_el.max_pct:.1f}% マンダ:{r_mence.max_pct:.1f}% 眼鏡サフゴ:{r_gh.max_pct:.1f}% "
              f"ムンフォガブ:{o_ch.min_pct:.1f}%")


def check_heatran_final():
    print("\n" + "=" * 72)
    print("C. HEATRAN FINAL SP TUNING")
    print("=" * 72)
    # Check H27 (193 = 16n+1) with S23 (120, outspeeds max neutral Mega Heatran 119) vs S15 (112) vs S24
    for label, sp, nat in [
        ("H27 B0 C0 D16 S23 穏やか (HP193, S120)", (27, 0, 0, 0, 16, 23), "おだやか"),
        ("H27 B0 C0 D20 S19 穏やか (HP193, S116)", (27, 0, 0, 0, 20, 19), "おだやか"),
        ("H27 B0 C2 D14 S23 穏やか (HP193, S120)", (27, 0, 0, 2, 14, 23), "おだやか"),
        ("H27 B4 C0 D12 S23 穏やか (HP193, S120)", (27, 0, 4, 0, 12, 23), "おだやか"),
    ]:
        tr = Pokemon("ヒードラン", ("Fire", "Steel"), (91, 90, 106, 130, 106, 77), sp, nat, "もらいび", "たべのこし")
        st = tr.calc_stats()
        r_gh = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], tr, MOVES["シャドーボール"])
        r_gh_m = calculate_damage(
            Pokemon("サーフゴー(CS控眼鏡)", ("Steel", "Ghost"), (87, 60, 95, 133, 91, 84), (2, 0, 0, 32, 0, 32), "ひかえめ", "おうごんのからだ", "こだわりメガネ"),
            tr, MOVES["シャドーボール"]
        )
        r_mlat_lp = calculate_damage(META["メガラティオス(CS臆病)"], tr, MOVES["ラスターパージ"])
        r_mht_ep = calculate_damage(tr, META["メガヒードラン(HC控えめ)"], MOVES["だいちのちから"])
        r_zard_fb = calculate_damage(META["メガリザードンY(CS臆病)"], tr, MOVES["ソーラービーム"], weather="sun")
        print(f"\n[{label}] H{st['hp']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']}")
        print(f"  臆病眼鏡サフゴ シャドボ: {r_gh.summary()}")
        print(f"  控眼鏡サフゴ シャドボ:   {r_gh_m.summary()}")
        print(f"  臆病メガラティ ラスパ:   {r_mlat_lp.summary()}")
        print(f"  晴メガリザY ソラビ:      {r_zard_fb.summary()}")
        print(f"  だいち -> HCメガドラン:  {r_mht_ep.summary()}")


def check_mimikyu_final():
    print("\n" + "=" * 72)
    print("D. MIMIKYU COMBO CALCS (PLAY ROUGH + SHADOW SNEAK, +2 SWORDS DANCE)")
    print("=" * 72)
    for label, nat, sp in [
        ("ようき H1 A32 B1 S32 (H131 A142 S162)", "ようき", (1, 32, 1, 0, 0, 32)),
        ("いじっぱり H1 A32 B1 S32 (H131 A156 S148)", "いじっぱり", (1, 32, 1, 0, 0, 32)),
    ]:
        mk = Pokemon("ミミッキュ", ("Ghost", "Fairy"), (55, 90, 80, 50, 105, 96), sp, nat, "ばけのかわ", "いのちのたま")
        mk2 = Pokemon("ミミッキュ(+2)", ("Ghost", "Fairy"), (55, 90, 80, 50, 105, 96), sp, nat, "ばけのかわ", "いのちのたま", stages={"atk": 2})
        print(f"\n[{label}]")
        for tname in ["メガボーマンダ(AS陽気)", "メガボーマンダ(H32B0)", "ガブリアス(AS陽気)", "サーフゴー(CS臆病眼鏡)", "メガラティオス(CS臆病)", "レジエレキ(CS控眼鏡)"]:
            t = META[tname]
            hp = t.calc_stats()["hp"]
            r_pr = calculate_damage(mk, t, MOVES["じゃれつく"])
            r_sc = calculate_damage(mk, t, MOVES["シャドークロー"])
            r_ss = calculate_damage(mk, t, MOVES["かげうち"])
            r_ss2 = calculate_damage(mk2, t, MOVES["かげうち"])
            if "サーフゴー" in tname:
                print(f"  vs {tname:18s}(HP{hp}): シャドクロ+かげうち = {r_sc.min_dmg+r_ss.min_dmg}~{r_sc.max_dmg+r_ss.max_dmg} | +2かげうち={r_ss2.summary()}")
            else:
                print(f"  vs {tname:18s}(HP{hp}): じゃれ+かげうち = {r_pr.min_dmg+r_ss.min_dmg}~{r_pr.max_dmg+r_ss.max_dmg} | +2かげうち={r_ss2.summary()}")


def check_speed_tiers():
    print("\n" + "=" * 72)
    print("E. REGULATION M-D SPEED TIER TABLE (Champions Lv50 SP System)")
    print("=" * 72)
    entries = [
        ("最速レジエレキ (S200 補正32)", 200, 32, "おくびょう", ""),
        ("スカーフ最速ラティオス [採用] (S110 補正32)", 110, 32, "おくびょう", "こだわりスカーフ"),
        ("+1準速メガボーマンダ (S120 無補正32)", 120, 32, "いじっぱり", ""),
        ("スカーフ最速ガブリアス (S102 補正32)", 102, 32, "ようき", "こだわりスカーフ"),
        ("準速レジエレキ (S200 無補正32)", 200, 32, "ひかえめ", ""),
        ("スカーフ準速レジドラゴ (S80 無補正32)", 80, 32, "ひかえめ", "こだわりスカーフ"),
        ("最速ゲッコウガ (S122 補正32)", 122, 32, "おくびょう", ""),
        ("最速メガボーマンダ (S120 補正32)", 120, 32, "ようき", ""),
        ("最速メガラティオス/アス (S110 補正32)", 110, 32, "おくびょう", ""),
        ("最速ガブリアス [採用] (S102 補正32)", 102, 32, "ようき", ""),
        ("最速メガリザードンY (S100 補正32)", 100, 32, "おくびょう", ""),
        ("最速ミミッキュ [採用] (S96 補正32)", 96, 32, "ようき", ""),
        ("準速ガブリアス (S102 無補正32)", 102, 32, "いじっぱり", ""),
        ("最速ブリジュラス (S85 補正32)", 85, 32, "おくびょう", ""),
        ("最速サーフゴー (S84 補正32)", 84, 32, "おくびょう", ""),
        ("準速ミミッキュ (S96 無補正32)", 96, 32, "いじっぱり", ""),
        ("最速ヒードラン (S77 補正32)", 77, 32, "おくびょう", ""),
        ("準速サーフゴー (S84 無補正32)", 84, 32, "ひかえめ", ""),
        ("準速カイリュー (S80 無補正32)", 80, 32, "いじっぱり", ""),
        ("ヒードラン [採用] (S77 無補正23)", 77, 23, "おだやか", ""),
        ("準速メガヒードラン (S67 無補正32)", 67, 32, "ひかえめ", ""),
        ("無振りサーフゴー (S84 無補正0)", 84, 0, "ずぶとい", ""),
        ("アシレーヌ [採用] (S60 無補正2)", 60, 2, "ひかえめ", ""),
        ("無振りアシレーヌ (S60 無補正0)", 60, 0, "ひかえめ", ""),
        ("無振りメガグソクムシャ [採用] (S40 無補正0)", 40, 0, "いじっぱり", ""),
        ("無振りヘイラッシャ (S35 無補正0)", 35, 0, "わんぱく", ""),
    ]
    rows = []
    for label, base_s, sp_s, nat, item in entries:
        stages = {"spe": 1} if "+1" in label else {}
        p = Pokemon(label, ("Normal",), (80, 80, 80, 80, 80, base_s), (0, 0, 0, 0, 0, sp_s), nat, "", item, stages=stages)
        rows.append((p.effective_speed(), label))
    rows.sort(key=lambda x: -x[0])
    for spd, label in rows:
        print(f"  S{spd:3d} : {label}")


if __name__ == "__main__":
    check_golisopod_final()
    check_primarina_final()
    check_heatran_final()
    check_mimikyu_final()
    check_speed_tiers()
