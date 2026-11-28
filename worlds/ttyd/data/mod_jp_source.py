"""Japanese text of the mod's message table (data/mod.txt), for the Japanese release (G8MJ01).

Written in the JP game's own style: mostly kana, phrases separated by full-width spaces, numbers full-width in 『』,
no 、 or 。, kanji only where the JP font has them (f/papermarioset_JPN.bfn holds 176), names as the JP game spells
them. <NUM> is filled in by evt_msg_fmt_int; there's no <S> (no plurals). build_mod_jp() writes data/mod_jp.txt
(cp932, the format of mod.txt) and refuses any character the JP font can't draw.

    python -c "from worlds.ttyd.data.mod_jp_source import build_mod_jp; build_mod_jp()"
"""

S = "　"  # full-width space, the JP text's phrase separator

MOD_JP = {
    "jolene_fukidashi": "あら<wait 100>　しつれい\n<k>",
    "jolene_fukidashi_end": "では<wait 100>　まいりましょうか\n<k>",

    # ガンス (Grubba): loud, rough, calls Mario ゴンザレス
    "grubba_bribe": (
        "おおっ！　だれかと　おもえば\nウチの　スター<r>選手<Rせんしゅ>じゃねえか！\n<k>\n<p>\n"
        "いいか　よく　きけよ\nオマエが　ランクを　あげていくのを\nずっと　<r>見<Rみ>てたんだがな・・・\n<k>\n<p>\n"
        "オマエには　さいのうが　ある！\nホンモノの　チャンピオンの　うつわだ\nだがな　ランクって　やつは・・・\n<k>\n<p>\n"
        "これが　なかなか\nあがらねえもんでな　わかるだろ？\n<k>\n<p>\n"
        "そこでだ　ここだけの　ハナシ\nこの　ガンスさまには\nちょいと　カオが　きくのさ\n<k>\n<p>\n"
        "どうだ？　ひとつ　オトコどうしの\nヤクソクを　しようじゃねえか\n<k>\n<p>\n"
        "ランクを　いくつ　うごかしたい？\n<r>上<Rうえ>でも　<r>下<Rした>でも　かまわねえ！\nすきな　かずを　えらびな！\n<o>"),
    "grubba_rank_same": (
        "<p>\nおいおい　ゴンザレス！\nオマエは　もう　そのランクだぜ！\n<k>\n<p>\n"
        "なにを　たくらんでるんだ？\nへへへ・・・\n<k>\n<p>\n"
        "ホントに　うごきたく　なったら\nまた　きな！\n<k>"),
    "grubba_pay": (
        "<p>\nそれだけ　ランクを\nうごかしたいって　ことか\n<k>\n<p>\n"
        "そうだな　『<NUM>』コインって\nところだ　この　ガンスさまに\nかかれば　かんたんな　こった！\n<k>\n<p>\n"
        "ドカンを　のぼる　メットより\nはやく　うごけるぜ！\n<k>\n<p>\n"
        "この　ヤクソクは　だれにも\nナイショだ　わかったな？\n<o>"),
    "grubba_pay_prompt": "<select 0 2 330 60>\nその　ハナシ　のった！\nそれは　ダメだよ　ガンスさん",
    "grubba_no_coins": (
        "<p>\nなんでえ！　オマエ\nコインが　たりねえじゃ\nねえか！\n<k>\n<p>\n"
        "へへへ・・・　ないものは\nだせねえ　よなあ！\n<k>\n<p>\n"
        "よし　コインを　かせいで\nまた　この　ガンスさまの\nところへ　きな！\n<k>\n<p>\n"
        "こんな　うまい　ハナシ\nいつまでも　あると　おもうなよ！\n<k>"),
    "grubba_pay_free": (
        "<p>\nそれに　ここが　いちばんの\nポイントだ　こんかいは\nタダに　してやる！\n<k>\n<p>\n"
        "きょうの　ガンスさまは\nきぶんが　いいんだ！\n<k>\n<p>\n"
        "さあ　どうする？\nランクを　うごかすか？\n<o>"),
    "grubba_pay_accept_free": (
        "<p>\nそうこなくっちゃ！\nオマエ　なかなか　わかってるな！\n<k>\n<p>\n"
        "しかも　コインは　１まいも\nいらねえんだ　こいつは\nとんだ　おかいどくだぜ！\n<k>\n<p>\n"
        "さあ　リングに　もどって\n<r>見<Rみ>せつけてやれ！\n<k>"),
    "grubba_pay_accept": (
        "<p>\nそうこなくっちゃ！\nその　ことばを　まってたぜ！\n<k>\n<p>\n"
        "コインを　わたしたら・・・\nドーン！　あっというまに\nランクが　うごくって　わけだ\n<k>\n<p>\n"
        "『グレート・ゴンザレス』と\nいうより　はやいぜ！\nどうだ　すげえだろ？\n<k>\n<p>\n"
        "いい　とりひきだったぜ！\nさあ　リングに　もどって\n<r>見<Rみ>せつけてやれ！\n<k>"),
    "grubba_pay_accept_no": (
        "<p>\nなんでえ・・・　へへへ\nオマエ　ずいぶん\nマジメな　ヤツだな！\n<k>\n<p>\n"
        "スジを　とおす　<r>選手<Rせんしゅ>は\nきらいじゃ　ねえぜ・・・\nもうけには　ならねえけどな！\n<k>\n<p>\n"
        "きが　かわったら　いつでも\nこの　ハナシは　いきてるぜ\nわかったな？\n<k>\n<p>\n"
        "さあ　リングに　もどって\nグレート・ゴンザレスの\nチカラを　<r>見<Rみ>せてやれ！\n<k>"),
    "grubba_pay_reject": (
        "<p>\nおいおい！　そんなに\nケチケチ　するなよ！\n<k>\n<p>\n"
        "おおきく　なりたいなら\n<r>選手<Rせんしゅ>も　じぶんに\nとうしを　しなくちゃな！\n<k>\n<p>\n"
        "まあ　いい　いまは　どこも\nふけいきだからな　コインが\nたまったら　また　きな！\n<k>"),

    # キノシコワ (Jolene): cool, formally polite
    "jolene_bribe": (
        "ああ<wait 100>　ゴンザレスさん\nすこし　よろしいかしら\n<k>\n<p>\n"
        "わたしが　ここを\nまかされてから　ちょうぼを\nしらべていたのですが・・・\n<k>\n<p>\n"
        "まえの　オーナーの　やりかたは\nずいぶんと・・・\nユニークでした\n<k>\n<p>\n"
        "ガンスは　<r>選手<Rせんしゅ>たちと\nある　とりきめを　していました\nもちろん　ナイショで\n<k>\n<p>\n"
        "わたしは　げんじつてきな　<r>女<Rおんな>です\nゴンザレスさん　とうぎじょうは\nもうけを　ださなくては　なりません\n<k>\n<p>\n"
        "ですから　その　とりきめを\nひきつぐ　つもりです\n<k>\n<p>\n"
        "どの　ランクに　なりたいですか？\n<r>上<Rうえ>でも　<r>下<Rした>でも　わたしは\nかまいませんよ\n<o>"),
    "jolene_rank_same": (
        "<p>\nゴンザレスさん　あなたは\nもう　その　ランクです\n<k>\n<p>\n"
        "あそんでいる　ヒマは\nありません\n<k>\n<p>\n"
        "きちんと　きめてから\nまた　きてください\n<k>"),
    "jolene_pay": (
        "<p>\nなるほど　その　へんこうには\nそれなりの・・・\n<k>\n<p>\n"
        "『<NUM>』コインが　ひつようです\nだとうな　ねだんだと\nおもいますよ\n<k>\n<p>\n"
        "てつづきは　ひそかに\nすすめます　この　かいわは\nなかった　ことに\n<k>\n<p>\n"
        "それで　よろしいですね？\n<o>"),
    "jolene_pay_prompt": "<select 0 2 230 60>\nそれで　かまわない\nえんりょしておくよ",
    "jolene_no_coins": (
        "<p>\nゴンザレスさん\nコインを　かぞえましたが\n<k>\n<p>\n"
        "たりません　ずいぶんと\n<k>\n<p>\n"
        "ツケは　ききませんし\nねびきも　いたしません\n<k>\n<p>\n"
        "おかねの　じゅんびが\nできたら　また　どうぞ\n<k>"),
    "jolene_pay_free": (
        "<p>\nちょうど　その　へんこうなら\nコインは　いりません\n<k>\n<p>\n"
        "とくべつな　サービスです\nすすめても　よろしいですね？\n<o>"),
    "jolene_pay_accept_free": (
        "<p>\nけっこう\nへんこうは　すみました\n<k>\n<p>\n"
        "コインも　しょるいも\nかいわも　ありません\n<k>\n<p>\n"
        "あたらしい　ランクを\nきに　いって　いただけると\nうれしいですわ\n<k>"),
    "jolene_pay_accept": (
        "<p>\nけっこう\nでは　コインを\n<k>\n<p>\n"
        "・・・どうも　へんこうは\nこうしきの　きろくに\nのこしておきました\n<k>\n<p>\n"
        "いえ　のこして　いません\nそこが　だいじな　ところです\n<k>\n<p>\n"
        "ありがとう　ゴンザレスさん\nまた　へんこうが　ひつようなら\nいつでも　どうぞ\n<k>"),
    "jolene_pay_accept_no": (
        "<p>\nそうですか\nスジを　とおすのですね\n<k>\n<p>\n"
        "ずいぶんと　すなおな　かたですこと\n<k>\n<p>\n"
        "きが　かわったら\nいつでも　どうぞ\n<k>\n<p>\n"
        "では　ごきげんよう　ゴンザレスさん\n<k>"),
    "jolene_pay_reject": (
        "<p>\nざんねんです\nおかねの　ことが　わかる\n<r>人<Rひと>だと　おもっていましたのに\n<k>\n<p>\n"
        "まあ　いいでしょう\nきが　かわったら\nいつでも　どうぞ\n<k>\n<p>\n"
        "では　ごきげんよう\n<k>"),

    "pit_checkpoint_explain": (
        "<system>\n１００階ダンジョンで　１０かい\nすすむごとに　チェックポイントが\nつかえるように　なる\n<k>\n<p>\n"
        "チェックポイントを　えらぶと\nつぎに　ドカンに　入ったとき\nその　かいへ　いける\n<k>"),
    "pit_checkpoint": (
        "<system>\nつぎに　ダンジョンに　入るとき\nどの　かいから　はじめますか？\n<o>"),
    "pit_checkpoint_deny": "<system>\nまだ　チェックポイントが\nありません\n<k>",
    "pit_checkpoint_set": "<p>\nチェックポイントを\nきめました\n<k>",
    "madam_abort": "<p>あら　いやだ　ゆびわは\nもう　もってたわ\n<k>",
    "keelhaul_return": "トロピコアイランドに\nもどりますか？\n<o>",
    "keelhaul_return_yn": "<select 0 0 150 40>は　い\nいいえ",
    "keelhaul_return_yes": "<p>じゃあ　しゅっぱつだ<k>",
    "keelhaul_return_no": "<p>もどりたく　なったら\nいつでも　いいな\n<k>",
    "goldbob_guide": "<r>大砲<Rたいほう>を　つかうなら\n使用きょかしょを\n<r>見<Rみ>せてもらおうか\n<k>",
    "no_goldbob_guide": "わるいな　きょかしょが\nなけりゃ　<r>大砲<Rたいほう>は　ダメだ\n<k>",
    "give_goldbob_guide": "よし　じゃあ　はじめるぞ\n<k>",
    "no_diary": "<p><col 000000a0><shake>わたしの　にっきが　ほしい・・・\n</shake></col>\n<k>",
    "no_paper": "<p>あの　<r>紙<Rかみ>が　ひつようだ\n<k>",
    "no_blanket": "<p>どうしても　もうふが　ほしいの\n<k>",
    "raise_text": "<system>ろうかの　ゆかを\nあげますか？\n<o>",
    "raise_text2": "<system><p>ゆかが　あがった\n<k>",
    "raise_text_yn": "<select 0 1 150 40>は　い\nいいえ",
    "lower_text": "<system>ろうかの　ゆかを\nさげますか？\n<o>",
    "lower_text2": "<system><p>ゆかが　さがった\n<k>",
    "lower_text_yn": "<select 0 1 150 40>は　い\nいいえ",

    # item names and descriptions
    "ap_item": "APアイテム",
    "ap_item_desc": "APアイテム",
    "return_pipe": "もどりドカン",
    "return_pipe_desc": "とおくからでも\nゴロツキタウンへ　もどれるドカン",
    "10_coins": "コイン『１０』まい",
    "10_coins_desc": "ひとにぎりの　コイン",
    "plane_mode": "ヒコーキモード",
    "plane_mode_desc": "ヒコーキモード",
    "paper_mode": "ペーパーモード",
    "paper_mode_desc": "ペーパーモード",
    "tube_mode": "ロールモード",
    "tube_mode_desc": "ロールモード",
    "boat_mode": "ボートモード",
    "boat_mode_desc": "ボートモード",
    "walrus_whiskers_name": "セイウチのヒゲ",
    "walrus_whiskers_desc": "セイウチの　ヒゲ\nおいしそう・・・かも？",
    "shell_pack_name": "カチカチコウラセット",
    "shell_pack_desc": "カチカチコウラの　セット\n<r>店<Rみせ>で　ほしがられそう",
    "trunk_pack_name": "選手のパンツセット",
    "trunk_pack_desc": "選手のパンツの　セット\nキノシコワが　かたづけたがっている",

    # the sailor Bob-omb: rough sailor's speech
    "suifubomb_a_walrus": (
        "・・・じょうだんだろ？\n<wait 250>\nホンモノの　セイウチの　ヒゲだ！\n<k>\n<p>\n"
        "イヤミで　いったんだぜ\n<wait 250>\nこの　フジツボやろう！\n<wait 250>\nでも　タダめしは　ことわらねえ！\n<k>\n<p>\n"
        "モグ　モグ　バリ　ボリ・・・\n<wait 250>\nうめえ！　はらが　ふくれたぜ！\n<k>\n<p>\n"
        "まさか　だったな！\nほら　ほうびだ！\n<k>"),

    # the Crystal Star messages: the stars come in any order, so no star power count (vanilla JP names it)
    "stg1_gon_33_18": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『デッカクドッカン』を　おぼえた！！\n<k>",
    "stg2_mri_e25_03": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『ジカンヨトマレ』を　おぼえた！！\n<k>",
    "stg3_tou_475": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『ムキムキボディ』を　おぼえた！！\n<k>",
    "stg4_jin_39": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『カコンデポン』を　おぼえた！！\n<k>",
    "stg5_dou_29_01": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『チョーゲンキ』を　おぼえた！！\n<k>",
    "stg6_pik_20": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『イチゲキコロリ』を　おぼえた！！\n<k>",
    "stg7_aji_42_02": "<system>\n＿\nスターストーンを　ゲットした！\n<k>\n<p>\nさらに　マリオは　スペシャル<r>技<Rわざ>\n『ズバットスター』を　おぼえた！！\n<k>",

    # キラロ (Dazzle): drawn-out vowels, ぼぉ～く, calls Mario おじさぁ～ん
    "starmaniac_evt_00": (
        "ぼぉ～くの　なまえはぁ　キラロ～\n<wait 250>\n『ほしのかけら』を　あつめてるのぉ～\n<wait 250>\nたぁ～くさん　あつまるとぉ　うれしいなぁ\n<k>\n<p>\n"
        "おじさぁ～ん～\n<wait 250>\n『ほしのかけら』を　もってるんだったらぁ\nアイテムとぉ　こうかん　しようよぉ～\n<k>\n<p>\n"
        "ねぇ～<wait 250>　こうかん　しよぉ～\n<o>"),
    "starmaniac_evt_01": "ぼぉ～くの　なまえはぁ　キラロ～\n<wait 250>\n『ほしのかけら』を　もってるんだったらぁ\nアイテムとぉ　こうかん　しようよぉ～\n<o>",
    "starmaniac_evt_02": (
        "『ほしのかけら』とぉ　アイテムを\nこうかん　したいのぉ～？\n<k>\n<p>\n"
        "でもぉ　もう　ボク～\nアイテムを　もっていないんだぁ～\n<wait 250>\nごぉ～めぇ～ん～ねぇ～\n<k>"),
    "starmaniac_evt_07": "<p>\nこの　アイテムはぁ\n『ほしのかけら』　『<NUM>』こと\nこうかん　だよぉ～\n<k>\n<p>\nこれで　いいのぉ～？\n<o>",
    "starmaniac_evt_08": "<select 0 1 150 40>\nいいよ！\nやめとく",
    "starmaniac_evt_09": "<p>\nえぇ～？<wait 250>　やめちゃうのぉ～？\n<wait 250>\nおじさぁ～ん　なかなか\nきめられないんだねぇ～\n<k>",
    "starmaniac_evt_10": (
        "<p>\nやったぁ～！<wait 250>　おじさんの　おかげでぇ\n『ほしのかけら』が　まぁ～た\nふえちゃったぁ～！<wait 250>　うれしいなぁ～\n<k>\n<p>\n"
        "はい　アイテムだよぉ～\n<k>"),
    "starmaniac_evt_11": (
        "おじさぁ～ん　ありがとぉ～\n<wait 250>\nまた　こうかん　しよぉ～？\n<k>\n<p>\n"
        "つぎの　アイテムはぁ\n『ほしのかけら』　『<NUM>』こと　だよぉ～\nこれで　いいのぉ～？\n<o>"),
    "starmaniac_evt_12": (
        "つぎの　アイテムにはぁ\n『ほしのかけら』が\nたりないみたいだよぉ～\n<k>\n<p>\n"
        "『ほしのかけら』を　『<NUM>』こ\nあつめたら　また　きてねぇ～\n<k>"),
    "starmaniac_evt_13": (
        "<p>\nその　アイテムにはぁ\n『ほしのかけら』が\nたりないみたいだよぉ～\n<k>\n<p>\n"
        "『ほしのかけら』を　『<NUM>』こ\nあつめたら　また　きてねぇ～\n<k>"),
    "starmaniac_evt_14": (
        "やったぁ～！<wait 250>　おじさん\nぜぇ～んぶ　こうかん　したよぉ～\n<wait 250>\nコレクションが　かんせい　したぁ～！\n<k>\n<p>\n"
        "おじさんの　おかげでぇ　ボクのは\nいちばん　すごい　『ほしのかけら』\nコレクションに　なったよぉ～！\n<k>\n<p>\n"
        "おじさん　さいこぉ～！\n<wait 250>\nいつでも　あそびに　きてねぇ～\n<k>"),

    "save_block": "セーブブロック",
    "save_block_desc": "ゲームの　きろくを\nセーブできる　ブロック",
    "menu_monosiri_tattle": "ものしりノート",
    "menu_map_tattle": "クリスチーヌの　ものしりノート",
    "menu_monosiri_cook": "レシピノート",
    "menu_map_cook": "ナンシーの　レシピノート",

    # ナンシー (Zess T.): brusque, アタシ / アンタ
    "ap_cook_mode": "<p>\nさあ　なにを　つかって\nりょうり　しようか？\n<o>",
    "ap_cook_mode_select": "<select 0 1 290 40>てに　入れた　ざいりょう\nじぶんの　アイテム",
    "ap_cook_full": (
        "<p>\nちょっと　アンタ！\nアイテムが　いっぱいじゃないか！\n<k>\n<p>\n"
        "アタシの　りょうりの\nおきばが　ないだろ？\nまず　あきを　つくっておいで！\n<k>"),

    "elevator_key_station": "駅のエレベーターキー",  # 10 wide: the item list's right column (11 ran past it)
    "card_key_1": "カードキー１",
    "card_key_2": "カードキー２",
    "card_key_3": "カードキー３",
    "card_key_4": "カードキー４",
    "palace_key_tower": "とうのカギ",  # 「きゅうでんのカギ（とう）」 ran past the item list's right column
    "elevator_key_1": "エレベーターキー１",
    "elevator_key_2": "エレベーターキー２",
    "station_key_1": "駅のカギ１",
    "station_key_2": "駅のカギ２",
    "storage_key_1": "そうこのカギ１",
    "storage_key_2": "そうこのカギ２",
    "black_key_plane": "黒いカギ（ヒコーキ）",
    "black_key_paper": "黒いカギ（ペーパー）",
    "black_key_tube": "黒いカギ（ロール）",
    "black_key_boat": "黒いカギ（ボート）",
    "progressive_boots": "ブーツ（だんかい）",
    "progressive_hammer": "ハンマー（だんかい）",
    "menu_monosiri_rsh": "リッチリッチエクスプレス",
    "menu_monosiri_las_09": "なぞなぞの　とう",
    "menu_map_rsh": "さいこうの　きしゃの　たび\n<r>見<Rみ>た<r>目<Rめ>の　すばらしさだけでなく\nのりごこちの　よさでも\nゆうめいな　きしゃ",
    "menu_map_las_09": "やみのきゅうでんの　中にある\nふしぎな　とう\nたくさんの　へやには\nそれぞれ　なぞなぞが　ある",
}


def build_mod_jp(out: str = None) -> bytes:
    """data/mod_jp.txt: key, NUL, cp932 text, NUL per message (mod.txt's format), keys and order as mod.txt."""
    import json
    import re
    from pathlib import Path
    here = Path(__file__).parent
    keys = [k for k in (here / "mod.txt").read_bytes().decode("cp1252").split("\x00")[0::2] if k]
    missing = [k for k in keys if k not in MOD_JP]
    extra = [k for k in MOD_JP if k not in keys]
    if missing or extra:
        raise SystemExit(f"mod_jp: missing {missing}, extra {extra}")
    # the font's characters, plus ＿: vanilla JP system messages open with a "＿" line (the Crystal Star messages)
    allowed = set(json.loads((here / "jp_font_chars.json").read_text(encoding="utf-8"))) | {"\n", "＿"}
    bad = {}
    for k in keys:
        text = re.sub(r"<[^>]*>", "", MOD_JP[k])  # tags are ASCII commands, not drawn
        for ch in text:
            if ch not in allowed:
                bad.setdefault(k, set()).add(ch)
        # the furigana tags' kanji are drawn too
        for kanji in re.findall(r"<r>([^<]*)<R", MOD_JP[k]):
            for ch in kanji:
                if ch not in allowed:
                    bad.setdefault(k, set()).add(ch)
    if bad:
        raise SystemExit("mod_jp: characters the JP font can't draw: " +
                         "; ".join(f"{k}: {''.join(sorted(v))}" for k, v in bad.items()))
    data = b"".join(k.encode("ascii") + b"\x00" + MOD_JP[k].encode("cp932") + b"\x00" for k in keys) + b"\x00"
    (Path(out) if out else here / "mod_jp.txt").write_bytes(data)
    return data
