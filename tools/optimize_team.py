"""
Comprehensive Regulation M-D Single Battle Optimization & Damage Calculation Script
for the Mega Golisopod Core Team in Pokémon Champions.
"""

from champions_calc import Move, Pokemon, calculate_damage

# =============================================================================
# 1. STANDARD REGULATION M-D META THREATS (Benchmarks)
# =============================================================================
META = {
    # Top Tier 1-2 Reg M-D Singles threats
    "ガブリアス(AS陽気)": Pokemon("ガブリアス(AS陽気)", ("Dragon", "Ground"), (108, 130, 95, 80, 85, 102), (2, 32, 0, 0, 0, 32), "ようき", "さめはだ", "きあいのタスキ"),
    "ガブリアス(AS鉢巻)": Pokemon("ガブリアス(AS意地鉢巻)", ("Dragon", "Ground"), (108, 130, 95, 80, 85, 102), (2, 32, 0, 0, 0, 32), "いじっぱり", "さめはだ", "こだわりハチマキ"),
    "メガボーマンダ(AS陽気)": Pokemon("メガボーマンダ(AS陽気)", ("Dragon", "Flying"), (95, 145, 130, 120, 90, 120), (2, 32, 0, 0, 0, 32), "ようき", "スカイスキン", "ボーマンダナイト"),
    "メガボーマンダ(AS意地+1)": Pokemon("メガボーマンダ(AS意地+1)", ("Dragon", "Flying"), (95, 145, 130, 120, 90, 120), (2, 32, 0, 0, 0, 32), "いじっぱり", "スカイスキン", "ボーマンダナイト", stages={"atk": 1, "spe": 1}),
    "メガボーマンダ(H32B0)": Pokemon("メガボーマンダ(H32)", ("Dragon", "Flying"), (95, 145, 130, 120, 90, 120), (32, 32, 2, 0, 0, 0), "いじっぱり", "スカイスキン", "ボーマンダナイト"),
    "メガグソクムシャ(HA意地)": Pokemon("メガグソクムシャ(HA意地)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (32, 32, 0, 0, 2, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト"),
    "アシレーヌ(HC控チョッキ)": Pokemon("アシレーヌ(HC控チョッキ)", ("Water", "Fairy"), (80, 74, 74, 126, 116, 60), (32, 0, 2, 32, 0, 0), "ひかえめ", "げきりゅう", "とつげきチョッキ"),
    "ヒードラン(HD穏やか)": Pokemon("ヒードラン(HD穏やか)", ("Fire", "Steel"), (91, 90, 106, 130, 106, 77), (32, 0, 2, 0, 32, 0), "おだやか", "もらいび", "たべのこし"),
    "ヒードラン(HC控えめ)": Pokemon("ヒードラン(HC控えめ)", ("Fire", "Steel"), (91, 90, 106, 130, 106, 77), (32, 0, 0, 32, 2, 0), "ひかえめ", "もらいび", "たべのこし"),
    "メガヒードラン(HC控えめ)": Pokemon("メガヒードラン(HC控えめ)", ("Fire", "Steel"), (91, 120, 106, 175, 141, 67), (32, 0, 2, 32, 0, 0), "ひかえめ", "みずがため", "ヒードランナイト"),
    "ラティオス(CS臆病)": Pokemon("ラティオス(CS臆病)", ("Dragon", "Psychic"), (80, 90, 80, 130, 110, 110), (2, 0, 0, 32, 0, 32), "おくびょう", "ふゆう", "こだわりスカーフ"),
    "メガラティオス(CS臆病)": Pokemon("メガラティオス(CS臆病)", ("Dragon", "Psychic"), (80, 130, 100, 160, 120, 110), (2, 0, 0, 32, 0, 32), "おくびょう", "ふゆう", "ラティオスナイト"),
    "メガラティアス(HB図太い)": Pokemon("メガラティアス(HB図太い)", ("Dragon", "Psychic"), (80, 100, 120, 140, 150, 110), (32, 0, 32, 0, 0, 2), "ずぶとい", "ふゆう", "ラティアスナイト"),
    "ヘイラッシャ(HB腕白)": Pokemon("ヘイラッシャ(HB腕白)", ("Water",), (150, 100, 115, 65, 65, 35), (32, 0, 32, 0, 2, 0), "わんぱく", "てんねん", "たべのこし"),
    "レジエレキ(CS控眼鏡)": Pokemon("レジエレキ(CS控眼鏡)", ("Electric",), (80, 100, 50, 100, 50, 200), (2, 0, 0, 32, 0, 32), "ひかえめ", "トランジスタ", "こだわりメガネ"),
    "レジエレキ(CS臆病珠)": Pokemon("レジエレキ(CS臆病珠)", ("Electric",), (80, 100, 50, 100, 50, 200), (2, 0, 0, 32, 0, 32), "おくびょう", "トランジスタ", "いのちのたま"),
    "レジドラゴ(CS控スカーフ)": Pokemon("レジドラゴ(CS控スカーフ)", ("Dragon",), (200, 100, 50, 100, 50, 80), (2, 0, 0, 32, 0, 32), "ひかえめ", "りゅうのあぎと", "こだわりスカーフ"),
    "レジドラゴ(CS控眼鏡)": Pokemon("レジドラゴ(CS控眼鏡)", ("Dragon",), (200, 100, 50, 100, 50, 80), (2, 0, 0, 32, 0, 32), "ひかえめ", "りゅうのあぎと", "こだわりメガネ"),
    "ゲッコウガ(CS臆病珠)": Pokemon("ゲッコウガ(CS臆病珠)", ("Water", "Dark"), (72, 95, 67, 103, 71, 122), (2, 0, 0, 32, 0, 32), "おくびょう", "きずなへんげ", "いのちのたま"),
    "サーフゴー(CS臆病眼鏡)": Pokemon("サーフゴー(CS臆病眼鏡)", ("Steel", "Ghost"), (87, 60, 95, 133, 91, 84), (2, 0, 0, 32, 0, 32), "おくびょう", "おうごんのからだ", "こだわりメガネ"),
    "サーフゴー(HB図太い)": Pokemon("サーフゴー(HB図太い)", ("Steel", "Ghost"), (87, 60, 95, 133, 91, 84), (32, 0, 32, 0, 2, 0), "ずぶとい", "おうごんのからだ", "おんみつマント"),
    "ブリジュラス(HB持久力)": Pokemon("ブリジュラス(HB持久力)", ("Steel", "Dragon"), (90, 105, 130, 125, 65, 85), (32, 0, 32, 0, 2, 0), "ずぶとい", "じきゅうりょく", "オボンのみ"),
    "ブリジュラス(CS頑丈)": Pokemon("ブリジュラス(CS頑丈)", ("Steel", "Dragon"), (90, 105, 130, 125, 65, 85), (2, 0, 0, 32, 0, 32), "おくびょう", "がんじょう", "イバンのみ"),
    "ミミッキュ(AS意地珠)": Pokemon("ミミッキュ(AS意地珠)", ("Ghost", "Fairy"), (55, 90, 80, 50, 105, 96), (2, 32, 0, 0, 0, 32), "いじっぱり", "ばけのかわ", "いのちのたま"),
    "カバルドン(HB腕白)": Pokemon("カバルドン(HB腕白)", ("Ground",), (108, 112, 118, 68, 72, 47), (32, 0, 32, 0, 2, 0), "わんぱく", "すなおこし", "ゴツゴツメット"),
    "メガリザードンY(CS臆病)": Pokemon("メガリザードンY(CS臆病)", ("Fire", "Flying"), (78, 104, 78, 159, 115, 100), (2, 0, 0, 32, 0, 32), "おくびょう", "ひでり", "リザードナイトY"),
    "ドドゲザン(HA意地)": Pokemon("ドドゲザン(HA意地)", ("Dark", "Steel"), (100, 135, 120, 60, 85, 50), (32, 32, 0, 0, 2, 0), "いじっぱり", "そうだいしょう", "とつげきチョッキ"),
    "カイリュー(HA意地)": Pokemon("カイリュー(HA意地)", ("Dragon", "Flying"), (91, 134, 95, 100, 100, 80), (32, 32, 0, 0, 2, 0), "いじっぱり", "マルチスケイル", "あつぞこブーツ"),
}

# Common Moves
MOVES = {
    "であいがしら": Move("であいがしら", "Bug", "physical", 90, contact=True),
    "きゅうけつ": Move("きゅうけつ", "Bug", "physical", 80, contact=True),
    "アイアンヘッド": Move("アイアンヘッド", "Steel", "physical", 80, contact=True),
    "インファイト": Move("インファイト", "Fighting", "physical", 120, contact=True),
    "アクアジェット": Move("アクアジェット", "Water", "physical", 40, contact=True),
    "ふいうち": Move("ふいうち", "Dark", "physical", 70, contact=True),
    "アクアブレイク": Move("アクアブレイク", "Water", "physical", 85, contact=True),
    "じしん": Move("じしん", "Ground", "physical", 100, contact=False),
    "スケイルショット4": Move("スケイルショット(4発)", "Dragon", "physical", 25, contact=False, hits=4),
    "スケイルショット5": Move("スケイルショット(5発)", "Dragon", "physical", 25, contact=False, hits=5),
    "がんせきふうじ": Move("がんせきふうじ", "Rock", "physical", 60, contact=False),
    "げきりん": Move("げきりん", "Dragon", "physical", 120, contact=True),
    "すてみタックル": Move("すてみタックル", "Normal", "physical", 120, contact=True),
    "マグマストーム": Move("マグマストーム", "Fire", "special", 100),
    "だいちのちから": Move("だいちのちから", "Ground", "special", 90),
    "ラスターカノン": Move("ラスターカノン", "Steel", "special", 80),
    "うたかたのアリア": Move("うたかたのアリア", "Water", "special", 90, sound=True),
    "ムーンフォース": Move("ムーンフォース", "Fairy", "special", 95),
    "サイコノイズ": Move("サイコノイズ", "Psychic", "special", 75, sound=True),
    "クイックターン": Move("クイックターン", "Water", "physical", 60, contact=True),
    "れいとうビーム": Move("れいとうビーム", "Ice", "special", 90),
    "りゅうせいぐん": Move("りゅうせいぐん", "Dragon", "special", 130),
    "ラスターパージ": Move("ラスターパージ", "Psychic", "special", 95),
    "10まんボルト": Move("10まんボルト", "Electric", "special", 90),
    "シャドーボール": Move("シャドーボール", "Ghost", "special", 80),
    "ゴールドラッシュ": Move("ゴールドラッシュ", "Steel", "special", 120),
    "ドラゴンエナジー": Move("ドラゴンエナジー", "Dragon", "special", 150),
    "ハイドロポンプ": Move("ハイドロポンプ", "Water", "special", 110),
    "あくのはどう": Move("あくのはどう", "Dark", "special", 80),
    "じゃれつく": Move("じゃれつく", "Fairy", "physical", 90, contact=True),
    "シャドークロー": Move("シャドークロー", "Ghost", "physical", 70, contact=True),
    "かげうち": Move("かげうち", "Ghost", "physical", 40, contact=True),
    "マジカルフレイム": Move("マジカルフレイム", "Fire", "special", 75),
    "かえんほうしゃ": Move("かえんほうしゃ", "Fire", "special", 90),
    "オーバーヒート": Move("オーバーヒート", "Fire", "special", 130),
    "ソーラービーム": Move("ソーラービーム", "Grass", "special", 120),
    "ウェザーボール炎": Move("ウェザーボール(晴)", "Fire", "special", 100),
    "ボディプレス": Move("ボディプレス", "Fighting", "physical", 80, contact=True, is_body_press=True),
    "ドゲザン": Move("ドゲザン", "Dark", "physical", 85, contact=True),
}


def explore_mega_golisopod():
    print("=" * 72)
    print("1. MEGA GOLISOPOD SPREAD EXPLORATION (A32 Adamant, remaining 34 SP)")
    print("=" * 72)
    candidates = [
        ("H31 A32 B0 D3 S0", (31, 32, 0, 0, 3, 0)),
        ("H29 A32 B0 D5 S0", (29, 32, 0, 0, 5, 0)),
        ("H25 A32 B0 D9 S0", (25, 32, 0, 0, 9, 0)),
        ("H21 A32 B0 D13 S0", (21, 32, 0, 0, 13, 0)),
        ("H32 A32 B0 D2 S0", (32, 32, 0, 0, 2, 0)),
        ("H27 A32 B0 D3 S4", (27, 32, 0, 0, 3, 4)),
    ]
    for label, sp in candidates:
        mg = Pokemon("メガグソクムシャ", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), sp, "いじっぱり", "かたいツメ", "グソクムシャナイト")
        st = mg.calc_stats()
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], mg, MOVES["10まんボルト"])
        r_eleki_orb = calculate_damage(META["レジエレキ(CS臆病珠)"], mg, MOVES["10まんボルト"])
        r_ghold = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], mg, MOVES["シャドーボール"])
        r_chomp = calculate_damage(META["ガブリアス(AS鉢巻)"], mg, MOVES["じしん"])
        r_mence = calculate_damage(META["メガボーマンダ(AS意地+1)"], mg, MOVES["すてみタックル"])
        r_gren = calculate_damage(META["ゲッコウガ(CS臆病珠)"], mg, MOVES["ハイドロポンプ"])
        r_prim = calculate_damage(META["アシレーヌ(HC控チョッキ)"], mg, MOVES["うたかたのアリア"])
        print(f"\n[{label}] Stats: H{st['hp']} A{st['atk']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']}")
        print(f"  vs 控眼鏡レジエレキ 10万:     {r_eleki.summary()}")
        print(f"  vs 臆病珠レジエレキ 10万:     {r_eleki_orb.summary()}")
        print(f"  vs 臆病眼鏡サーフゴー シャドボ: {r_ghold.summary()}")
        print(f"  vs 意地鉢巻ガブリアス 地震:    {r_chomp.summary()}")
        print(f"  vs +1意地メガマンダ すてみ:    {r_mence.summary()}")
        print(f"  vs 臆病珠ゲッコウガ ドロポン:   {r_gren.summary()}")
        print(f"  vs 控アシレーヌ アリア:        {r_prim.summary()}")

    # Offensive calcs for A32 Adamant Mega Golisopod
    mg = Pokemon("メガグソクムシャ", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (25, 32, 0, 0, 9, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト")
    print("\n--- Mega Golisopod (A222 Tough Claws) Offensive Calcs ---")
    off_tests = [
        ("ガブリアス(AS陽気)", "であいがしら"),
        ("ラティオス(CS臆病)", "であいがしら"),
        ("メガラティオス(CS臆病)", "であいがしら"),
        ("メガラティアス(HB図太い)", "であいがしら"),
        ("ゲッコウガ(CS臆病珠)", "であいがしら"),
        ("レジエレキ(CS控眼鏡)", "であいがしら"),
        ("レジドラゴ(CS控スカーフ)", "であいがしら"),
        ("アシレーヌ(HC控チョッキ)", "アイアンヘッド"),
        ("ミミッキュ(AS意地珠)", "アイアンヘッド"),
        ("ガブリアス(AS陽気)", "アイアンヘッド"),
        ("ヒードラン(HD穏やか)", "インファイト"),
        ("メガヒードラン(HC控えめ)", "インファイト"),
        ("ブリジュラス(HB持久力)", "インファイト"),
        ("ドドゲザン(HA意地)", "インファイト"),
        ("ヘイラッシャ(HB腕白)", "きゅうけつ"),
        ("カバルドン(HB腕白)", "きゅうけつ"),
        ("カバルドン(HB腕白)", "アクアブレイク"),
        ("メガヒードラン(HC控えめ)", "アクアジェット"),
        ("ヒードラン(HC控えめ)", "アクアジェット"),
        ("ガブリアス(AS陽気)", "アクアジェット"),
        ("サーフゴー(CS臆病眼鏡)", "ふいうち"),
        ("サーフゴー(HB図太い)", "ふいうち"),
        ("メガボーマンダ(AS陽気)", "であいがしら"),
    ]
    for target, mname in off_tests:
        res = calculate_damage(mg, META[target], MOVES[mname])
        print(f"  {mname:8s} -> {target:18s}: {res.summary()}")

    # Also test after Intimidate (-1 Atk) vs Mega Salamence
    mg_m1 = Pokemon("メガグソクムシャ(-1)", ("Bug", "Steel"), (75, 150, 175, 70, 120, 40), (25, 32, 0, 0, 9, 0), "いじっぱり", "かたいツメ", "グソクムシャナイト", stages={"atk": -1})
    print(f"  であいがしら(-1) -> メガボーマンダ(AS陽気): {calculate_damage(mg_m1, META['メガボーマンダ(AS陽気)'], MOVES['であいがしら']).summary()}")
    print(f"  アイアンヘッド(-1) -> メガボーマンダ(AS陽気): {calculate_damage(mg_m1, META['メガボーマンダ(AS陽気)'], MOVES['アイアンヘッド']).summary()}")


def explore_teammates():
    print("\n" + "=" * 72)
    print("2. HEATRAN SPREAD EXPLORATION")
    print("=" * 72)
    # Heatran Base: 91-90-106-130-106-77
    # Mega Heatran max neutral Spe = 67+20+32 = 119. Heatran needs S=23 (77+20+23=120) to outspeed neutral S32 Mega Heatran!
    # Or S=11 (108) to outspeed 4-SP base 85/84? Wait: Gholdengo 0 SP = 104, Archaludon 0 SP = 105, Dragonite 0 SP = 100.
    # Let's check Calm HD vs Calm H27 D16 S23 (HP 193 = 16n+1 for Leftovers + Sub/burn efficiency!)
    for label, sp, nat in [
        ("H27 B0 C0 D16 S23 穏やか (HP193, S120)", (27, 0, 0, 0, 16, 23), "おだやか"),
        ("H27 B0 C4 D24 S11 穏やか (HP193, S108)", (27, 0, 0, 4, 24, 11), "おだやか"),
        ("H27 B0 C0 D28 S11 穏やか (HP193, S108)", (27, 0, 0, 0, 28, 11), "おだやか"),
        ("H27 B0 C0 D32 S7  穏やか (HP193, S104)", (27, 0, 0, 0, 32, 7), "おだやか"),
        ("H27 B0 C0 D15 S24 臆病  (HP193, S133)", (27, 0, 0, 0, 15, 24), "おくびょう"),
    ]:
        tr = Pokemon("ヒードラン", ("Fire", "Steel"), (91, 90, 106, 130, 106, 77), sp, nat, "もらいび", "たべのこし")
        st = tr.calc_stats()
        r_ghold = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], tr, MOVES["シャドーボール"])
        r_mlat = calculate_damage(META["メガラティオス(CS臆病)"], tr, MOVES["りゅうせいぐん"])
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], tr, MOVES["10まんボルト"])
        r_prim = calculate_damage(META["アシレーヌ(HC控チョッキ)"], tr, MOVES["うたかたのアリア"])
        r_mg_cc = calculate_damage(META["メガグソクムシャ(HA意地)"], tr, MOVES["インファイト"])
        r_ep_mht = calculate_damage(tr, META["メガヒードラン(HC控えめ)"], MOVES["だいちのちから"])
        r_ms_gh = calculate_damage(tr, META["サーフゴー(CS臆病眼鏡)"], MOVES["マグマストーム"])
        r_ms_hbgh = calculate_damage(tr, META["サーフゴー(HB図太い)"], MOVES["マグマストーム"])
        print(f"\n[{label}] Stats: H{st['hp']} A{st['atk']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']}")
        print(f"  vs 控眼鏡レジエレキ 10万:       {r_eleki.summary()}")
        print(f"  vs 臆病眼鏡サーフゴー シャドボ:  {r_ghold.summary()}")
        print(f"  vs 臆病メガラティオス 流星群:    {r_mlat.summary()}")
        print(f"  vs 控アシレーヌ アリア:          {r_prim.summary()}")
        print(f"  vs 意地メガグソク インファ:      {r_mg_cc.summary()}")
        print(f"  だいち -> メガヒードラン(HC):    {r_ep_mht.summary()}")
        print(f"  マグスト -> CSサーフゴー:        {r_ms_gh.summary()}")
        print(f"  マグスト -> HBサーフゴー:        {r_ms_hbgh.summary()}")

    print("\n" + "=" * 72)
    print("3. PRIMARINA (ASSAULT VEST) SPREAD EXPLORATION")
    print("=" * 72)
    # Primarina Base: 80-74-74-126-116-60
    for label, sp, nat in [
        ("H31 B15 C18 D0 S2 控えめ", (31, 0, 15, 18, 0, 2), "ひかえめ"),
        ("H31 B22 C11 D0 S2 控えめ", (31, 0, 22, 11, 0, 2), "ひかえめ"),
        ("H27 B19 C18 D0 S2 控えめ", (27, 0, 19, 18, 0, 2), "ひかえめ"),
        ("H25 B20 C19 D0 S2 控えめ", (25, 0, 20, 19, 0, 2), "ひかえめ"),
        ("H31 B11 C22 D0 S2 控えめ", (31, 0, 11, 22, 0, 2), "ひかえめ"),
    ]:
        pr = Pokemon("アシレーヌ", ("Water", "Fairy"), (80, 74, 74, 126, 116, 60), sp, nat, "げきりゅう", "とつげきチョッキ")
        st = pr.calc_stats()
        r_chomp = calculate_damage(META["ガブリアス(AS陽気)"], pr, MOVES["じしん"])
        r_bchomp = calculate_damage(META["ガブリアス(AS鉢巻)"], pr, MOVES["じしん"])
        r_mence = calculate_damage(META["メガボーマンダ(AS陽気)"], pr, MOVES["すてみタックル"])
        r_mg_ih = calculate_damage(META["メガグソクムシャ(HA意地)"], pr, MOVES["アイアンヘッド"])
        r_eleki = calculate_damage(META["レジエレキ(CS控眼鏡)"], pr, MOVES["10まんボルト"])
        r_eleki_orb = calculate_damage(META["レジエレキ(CS臆病珠)"], pr, MOVES["10まんボルト"])
        r_ghold = calculate_damage(META["サーフゴー(CS臆病眼鏡)"], pr, MOVES["ゴールドラッシュ"])
        r_mlat = calculate_damage(META["メガラティオス(CS臆病)"], pr, MOVES["ラスターパージ"])
        r_mht = calculate_damage(META["メガヒードラン(HC控えめ)"], pr, MOVES["ラスターカノン"])
        # Offense
        o_chomp = calculate_damage(pr, META["ガブリアス(AS陽気)"], MOVES["ムーンフォース"])
        o_mence = calculate_damage(pr, META["メガボーマンダ(AS陽気)"], MOVES["ムーンフォース"])
        o_mht = calculate_damage(pr, META["メガヒードラン(HC控えめ)"], MOVES["うたかたのアリア"])
        o_kaba = calculate_damage(pr, META["カバルドン(HB腕白)"], MOVES["うたかたのアリア"])
        o_dozo = calculate_damage(pr, META["ヘイラッシャ(HB腕白)"], MOVES["ムーンフォース"])
        print(f"\n[{label}] Stats: H{st['hp']} A{st['atk']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']}")
        print(f"  被: 陽気ガブ 地震:        {r_chomp.summary()}")
        print(f"  被: 意地鉢巻ガブ 地震:    {r_bchomp.summary()}")
        print(f"  被: 陽気メガマンダ すてみ: {r_mence.summary()}")
        print(f"  被: メガグソク アイヘ:    {r_mg_ih.summary()}")
        print(f"  被: 控眼鏡エレキ 10万:    {r_eleki.summary()}")
        print(f"  被: 臆病珠エレキ 10万:    {r_eleki_orb.summary()}")
        print(f"  被: 臆病眼鏡サフゴ ゴルラ: {r_ghold.summary()}")
        print(f"  被: メガラティ ラスパ:    {r_mlat.summary()}")
        print(f"  被: メガドラン ラスカ:    {r_mht.summary()}")
        print(f"  与: ムンフォ -> ASガブ:    {o_chomp.summary()}")
        print(f"  与: ムンフォ -> ASマンダ:  {o_mence.summary()}")
        print(f"  与: アリア -> HCメガドラン: {o_mht.summary()}")
        print(f"  与: アリア -> HBカバ:      {o_kaba.summary()}")
        print(f"  与: ムンフォ -> HBラッシャ: {o_dozo.summary()}")

    print("\n" + "=" * 72)
    print("4. SCARF LATIOS CALCS")
    print("=" * 72)
    lat = Pokemon("ラティオス", ("Dragon", "Psychic"), (80, 90, 80, 130, 110, 110), (0, 0, 2, 32, 0, 32), "おくびょう", "ふゆう", "こだわりスカーフ")
    st = lat.calc_stats()
    print(f"[B2 C32 S32 臆病スカーフ] Stats: H{st['hp']} A{st['atk']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']} (Scarf S={lat.effective_speed()})")
    for target, mname in [
        ("ガブリアス(AS陽気)", "りゅうせいぐん"),
        ("メガボーマンダ(AS陽気)", "りゅうせいぐん"),
        ("メガボーマンダ(H32B0)", "りゅうせいぐん"),
        ("メガラティオス(CS臆病)", "りゅうせいぐん"),
        ("レジドラゴ(CS控スカーフ)", "りゅうせいぐん"),
        ("レジエレキ(CS控眼鏡)", "りゅうせいぐん"),
        ("ゲッコウガ(CS臆病珠)", "りゅうせいぐん"),
        ("ゲッコウガ(CS臆病珠)", "10まんボルト"),
        ("ヘイラッシャ(HB腕白)", "10まんボルト"),
        ("ヘイラッシャ(HB腕白)", "ラスターパージ"),
        ("アシレーヌ(HC控チョッキ)", "10まんボルト"),
        ("メガリザードンY(CS臆病)", "りゅうせいぐん"),
        ("メガリザードンY(CS臆病)", "10まんボルト"),
        ("ブリジュラス(CS頑丈)", "りゅうせいぐん"),
    ]:
        print(f"  {mname:8s} -> {target:18s}: {calculate_damage(lat, META[target], MOVES[mname]).summary()}")

    print("\n" + "=" * 72)
    print("5. FOCUS SASH GARCHOMP CALCS")
    print("=" * 72)
    gc = Pokemon("ガブリアス", ("Dragon", "Ground"), (108, 130, 95, 80, 85, 102), (0, 32, 2, 0, 0, 32), "ようき", "さめはだ", "きあいのタスキ")
    st = gc.calc_stats()
    print(f"[A32 B2 S32 陽気タスキ] Stats: H{st['hp']} A{st['atk']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']}")
    for target, mname in [
        ("ヒードラン(HD穏やか)", "じしん"),
        ("メガヒードラン(HC控えめ)", "じしん"),
        ("サーフゴー(CS臆病眼鏡)", "じしん"),
        ("サーフゴー(HB図太い)", "じしん"),
        ("ブリジュラス(HB持久力)", "じしん"),
        ("ブリジュラス(CS頑丈)", "じしん"),
        ("ドドゲザン(HA意地)", "じしん"),
        ("レジエレキ(CS控眼鏡)", "じしん"),
        ("メガリザードンY(CS臆病)", "がんせきふうじ"),
        ("メガリザードンY(CS臆病)", "スケイルショット4"),
        ("メガボーマンダ(AS陽気)", "スケイルショット4"),
        ("ガブリアス(AS陽気)", "スケイルショット4"),
        ("カイリュー(HA意地)", "スケイルショット4"),
        ("ミミッキュ(AS意地珠)", "じしん"),
    ]:
        res = calculate_damage(gc, META[target], MOVES[mname])
        print(f"  {mname:10s} -> {target:18s}: {res.summary()}")

    print("\n" + "=" * 72)
    print("6. LIFE ORB MIMIKYU: JOLLY vs ADAMANT")
    print("=" * 72)
    for label, sp, nat in [
        ("H1 A32 B1 S32 陽気珠 (HP131, S162)", (1, 32, 1, 0, 0, 32), "ようき"),
        ("H1 A32 B1 S32 意地珠 (HP131, S148)", (1, 32, 1, 0, 0, 32), "いじっぱり"),
        ("H1 A32 D1 S32 陽気珠 (HP131, S162)", (1, 32, 0, 0, 1, 32), "ようき"),
    ]:
        mk = Pokemon("ミミッキュ", ("Ghost", "Fairy"), (55, 90, 80, 50, 105, 96), sp, nat, "ばけのかわ", "いのちのたま")
        st = mk.calc_stats()
        print(f"\n[{label}] Stats: H{st['hp']} A{st['atk']} B{st['def']} C{st['spa']} D{st['spd']} S{st['spe']} (LO={st['hp']//10}, Disguise={st['hp']//8})")
        for target, mname in [
            ("ガブリアス(AS陽気)", "じゃれつく"),
            ("メガボーマンダ(AS陽気)", "じゃれつく"),
            ("メガラティオス(CS臆病)", "じゃれつく"),
            ("ラティオス(CS臆病)", "かげうち"),
            ("サーフゴー(CS臆病眼鏡)", "シャドークロー"),
            ("サーフゴー(CS臆病眼鏡)", "かげうち"),
            ("ゲッコウガ(CS臆病珠)", "じゃれつく"),
            ("レジドラゴ(CS控スカーフ)", "じゃれつく"),
            ("レジエレキ(CS控眼鏡)", "じゃれつく"),
        ]:
            print(f"  {mname:8s} -> {target:18s}: {calculate_damage(mk, META[target], MOVES[mname]).summary()}")


if __name__ == "__main__":
    explore_mega_golisopod()
    explore_teammates()
