"""Regenerate the Phase 02 static pages from the repository root with Python 3."""

from pathlib import Path
from urllib.parse import quote
from html import escape
import json

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://school-park-homepage.vercel.app"
EMU = "https://emu-for-schoolpark.vercel.app"
CAM = "https://camellia-beta.vercel.app/"
PAPER = "https://github.com/Wertask11/emu-realtime/blob/main/backend/founder/schoolpark-paper.txt"
projects = [
    (
        "inquiry",
        "探究学習の窓口",
        "学校と社会をつなぐ。",
        "教員と企業の間に立ち、現場の問いを授業に持ち込む。",
        "学校と企業の出会いから振り返りまで",
        "教員と一緒に学年・授業時間・ねらいを整理し、協力企業を探します。企業の技術や現場の困りごとを、生徒が自分で調べ、試せるテーマに組み直します。",
        "学校は授業の設計と調整を相談でき、企業は現場の知識を次の世代に伝えられます。生徒は提案を相手に届け、その反応から学びます。",
        "要望を聞く／協力先を探す／問いと授業を設計する／実施する／発表・振り返り／活動の記録・証明",
        "学校・企業連携",
    ),
    (
        "materials",
        "探究学習の提供",
        "問いをつくる教材へ。",
        "手を動かし、試して直すための教材と教具を開発する。",
        "問いを持ち帰れる道具",
        "問いのカードや実験キット、探究ノートを手に、身近な疑問から試作へ。学校・塾・家庭・地域で、失敗した理由まで話し合える教材を構想しています。",
        "教員向けの授業支援と、体験をEmuで共有して別の人が試せる仕組みを検討します。開発候補について、授業で使いたい場面をお聞かせください。",
        "問いのカード・探究ノート／地域探索・実験キット／社会・経済シミュレーション／企業課題・起業・DAO体験／教員向け授業支援",
        "教材・教具について",
    ),
    (
        "project",
        "SchoolPark Project",
        "経験が実績になり、実績が仕事になる。",
        "企業や地域の実際の課題に取り組み、制作物と活動の記録を残す。",
        "仕事を経験できる入り口",
        "実際の仕事を通じて学ぶWILを軸に、未経験から挑戦できる案件を構想しています。企業の課題を再現した無料シミュレーションや、商品開発を通じて役割を体験します。",
        "制作物と修了・活動証明を自分のポートフォリオに残し、次の仕事へつなぐ構想です。報酬付き案件や給付、参加支援は、原資の確保と法令・契約条件の確認が前提です。",
        "仕事のシミュレーション／起業・商品開発／地域課題・コンテスト／成果物の制作と振り返り／スポンサーによる参加支援",
        "企業プロジェクト",
    ),
    (
        "adventure",
        "SchoolPark Adventure",
        "街そのものが、遊びのワールドになる。",
        "公園から商店街へ。宝探しや謎解きで、いつもの街を遊び歩く。",
        "次の角を曲がってみたい",
        "宝の手がかりをたどって商店街を歩き、寄り道した店で次の謎に出会う。街や観光地を舞台に、ただ楽しいから参加できる遊びを企画します。",
        "店舗との共同企画やライブ、ファンイベントも候補です。将来は現実の探索とオンラインのクエストをつなぎ、SchoolPark Cityとの往来を目指します。",
        "街の宝探し／謎解き・探索ゲーム／デジタルスタンプラリー／店舗コラボ・ライブ／オンライン連動クエスト",
        "イベント・地域連携",
    ),
    (
        "meetup",
        "SchoolPark Meetup",
        "何かをしなくても、訪れていい場所。",
        "ふらっと立ち寄り、話したり、それぞれ好きなことをしたりする。",
        "目的を決めずに集まれる",
        "ゲームをする人の隣で本を読み、ものづくりを眺めるうちに会話が始まる。公園のように、それぞれの過ごし方を選べる集まりを構想しています。",
        "地域や企業と会場・企画を相談します。将来は、一定の条件を満たす参加者が、自分で集まりを企画・開催できる仕組みを目指します。",
        "雑談・趣味・ファン交流／ゲーム・ものづくり／勉強・作業／アイデアの共有／地域・企業イベント",
        "イベント・地域連携",
    ),
]
groups = [
    (
        "schools",
        "学校・教育機関",
        "授業に社会の問いを取り入れる",
        "学年・授業時数・育てたい力から、協力企業や教材、発表の場を一緒に考えます。",
        "探究学習の導入",
        "inquiry",
    ),
    (
        "companies",
        "企業・人事",
        "現場の課題をプロジェクトへ",
        "技術や業務を題材に、探究授業、仕事体験、商品開発のどこから連携できるか相談できます。",
        "企業プロジェクト",
        "project",
    ),
    (
        "local",
        "店舗・商店街・地域団体",
        "街の魅力を体験にする",
        "回遊企画や謎解き、立ち寄れる交流の場を、地域の人と訪れる人に合わせて設計します。",
        "イベント・地域連携",
        "adventure",
    ),
    (
        "cities",
        "自治体・行政機関",
        "公共の場を世代を越えてつなぐ",
        "地域課題や公共施設の使い方を起点に、学校・企業・住民が一緒に取り組む活動を検討します。",
        "イベント・地域連携",
        "meetup",
    ),
    (
        "people",
        "個人・クリエイター・技術者",
        "好きなことから関わる",
        "学生も社会人も、まずEmuで経験を共有できます。制作・技術・DAOの協力や企画参加も相談できます。",
        "Web3・技術連携",
        "project",
    ),
    (
        "sponsors",
        "協賛・スポンサー",
        "挑戦できる機会を支える",
        "教材、会場、参加費の支援など、支援したい対象と条件から共同企画を検討します。",
        "協賛・スポンサー",
        "materials",
    ),
]
nav = [
    ("about", "SchoolParkについて"),
    ("business", "事業"),
    ("services", "サービス"),
    ("infrastructure", "社会インフラ"),
    ("news", "ニュース"),
    ("partnership", "連携・協業"),
]
pages = []


def link(url, label, cls=""):
    return f'<a class="{cls}" href="{escape(url,quote=True)}">{label}</a>'


def url(slug):
    return slug + ".html"


def btn(slug, label):
    return link(url(slug), label + ' <span aria-hidden="true">↗</span>', "button")


def label(s):
    return f'<p class="kicker">{s}</p>'


def section(k, title, body, ident=""):
    return f'<section class="section" id="{ident or k.lower().replace(" ","-")}">{label(k)}<h2>{title}</h2>{body}</section>'


def lines(rows):
    return (
        '<dl class="lines">'
        + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
        + "</dl>"
    )


def slugname(p):
    return p[1] + ("（仮称）" if p[0] in ("project", "adventure", "meetup") else "")


def businesslist():
    return (
        '<div class="directory">'
        + "".join(
            link(
                url("business-" + p[0]),
                f"<small>0{i}</small><div><h3>{slugname(p)}</h3><p>{p[3]}</p></div><b>↗</b>",
            )
            for i, p in enumerate(projects, 1)
        )
        + "</div>"
    )


def contacts(topic):
    return link(
        "contact.html#" + quote(topic), "「" + topic + "」を相談する ↗", "button"
    )


def groupslist():
    return (
        '<div class="groups">'
        + "".join(
            link(url("partner-" + g[0]), f"<small>{g[1]}</small><h3>{g[2]} ↗</h3>")
            for g in groups
        )
        + "</div>"
    )


def intro(k, title, desc):
    return f'<div class="intro">{label(k)}<h1>{title}</h1><p>{desc}</p></div>'


def page(slug, title, desc, body):
    pages.append(slug)
    menu = "".join(link(url(s), n) for s, n in nav)
    brand = link(
        "index.html",
        '<img src="logo.jpg" alt="" width="44" height="44">SchoolPark',
        "brand",
    )
    header = f'<a class="skip" href="#main">本文へ移動</a><header>{brand}<nav aria-label="主要メニュー">{menu}</nav>{link("contact.html","お問い合わせ ↗","headcta")}<details><summary>メニュー</summary><nav aria-label="モバイルメニュー">{menu}</nav></details></header>'
    foot = f'<footer>{brand}<div>{menu}{link("future.html","将来構想")}{link("organization.html","組織情報")}{link("contact.html","お問い合わせ・資料請求")}{link("privacy.html","プライバシー")}{link("terms.html","利用規約")}{link("legal/tokusho.html","特定商取引法に基づく表記")}{link("https://x.com/DAO_SchoolPark","公式X ↗")}{link("archive-2026.html","2026 Archive · EN / 中文 / 한국어")}</div></footer>'
    canonical = BASE + ("/" if slug == "index" else "/" + url(slug))
    title = title + "｜SchoolPark"
    meta = f'<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{BASE}/assets/img/real-world.webp"><meta name="twitter:card" content="summary_large_image">'
    (ROOT / url(slug)).write_text(
        f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{meta}<link rel="icon" href="logo.jpg"><link rel="stylesheet" href="real-world.css"></head><body>{header}<main id="main">{body}</main>{foot}</body></html>\n'
    )


phases = (
    '<ol class="phases">'
    + "".join(
        f"<li>{label(k)}<h3>{t}</h3><p>{d}</p></li>"
        for k, t, d in [
            (
                "PHASE 01",
                "ONLINE",
                "2026年、EmuとCamelliaを中心に、オンラインの基盤を築く。",
            ),
            (
                "PHASE 02",
                "REAL WORLD",
                "2027年1月1日から現実社会での活動を本格化する予定。オンラインも共に育てる。",
            ),
            (
                "PHASE 03",
                "DXR",
                "将来、現実とオンラインを越えて知識・価値・意思決定が循環する社会へ。",
            ),
        ]
    )
    + "</ol>"
)
cycle = lines(
    [
        ("知識と知恵", "経験 → 知識 → 実践 → 知恵 → 次の人へ"),
        ("信用と機会", "挑戦 → 成果・貢献 → 実績証明 → 信用 → 次の機会"),
        ("経済と価値", "活動 → 価値の発生 → 報酬・便益 → 新しい体験 → 次の活動"),
    ]
)
services = (
    '<div class="products"><article>'
    + label("ONLINE / EMU")
    + "<h3>Emu for SchoolPark</h3><p>あなたの熱に、ついてこられる場所。</p>"
    + btn("service-emu", "Emuを知る")
    + "</article><article>"
    + label("ONLINE / CAMELLIA")
    + '<h3>Camellia</h3><p data-i18n="home.014">「知る」だけで終わらない。今日の自分に合う行動を選ぶ。</p>'
    + btn("service-camellia", "Camelliaを知る")
    + "</article></div>"
)
notice = link(
    "news.html#phase",
    '<time datetime="2027-01-01">2027.01.01 予定</time><strong>現実社会へ広がる、Phase 02 の事業構想</strong><b>↗</b>',
    "notice",
)
infra = lines(
    [
        ("EMUER", "参加や貢献で生まれた価値を、次の活動につなぐトークン。"),
        ("SchoolPark Passport", "制作物、経験、活動の証明を持ち運ぶための構想。"),
        (
            "公式パス・体験NFT",
            "会員証、参加資格、体験の証明に活用するデジタルのしるし。",
        ),
        ("DAO", "参加者が企画・改善・意思決定に関われる共同体へ。"),
    ]
)
mission = "自分で問いを見つけ、誰かと考え、試してみる。学校、企業、街、公園、オンラインを行き来しながら、遊びも仕事も次の人の学びになる。SchoolParkは、そんな「社会の練習場」をつくります。"
hero = (
    '<div class="hero"><div>'
    + label("SCHOOLPARK 2027　 /　 PHASE 02")
    + '<h1>学校より学べて、<br>公園より楽しく、<br>会社より稼げる場所。</h1><p>学び、遊び、仕事、交流、経済。<br>これまで別々だったものを、一つの世界へ。</p><div class="actions">'
    + btn("about", "SchoolParkを知る")
    + link("business.html", "事業を見る →")
    + link("partnership.html", "連携・協業 →")
    + '</div></div><figure><img fetchpriority="high" src="assets/img/real-world.webp" srcset="assets/img/real-world-small.webp 760w, assets/img/real-world.webp 1500w" sizes="(max-width:700px) 95vw, 55vw" alt="教室、工房、公園、商店街を小道で結んだ架空の街の俯瞰イラスト"><figcaption>REAL WORLD　／　街に広がるSchoolParkの構想図</figcaption></figure></div>'
)
page(
    "index",
    "学校より学べて、公園より楽しく、会社より稼げる場所。",
    "SchoolParkの理念、2027年の現実事業、オンラインサービス、学校・企業・地域との連携を紹介します。",
    hero
    + notice
    + section(
        "ABOUT",
        "社会は、試してみる場所。",
        f'<p class="lead">{mission}</p>' + btn("about", "理念と歩み"),
        "pillars",
    )
    + section("BUSINESS", "現実へ広がる、5つの事業。", businesslist())
    + section(
        "SERVICES",
        "オンラインで出会う。",
        services + link("Emu.html#plans", "Emuのプランを見る →"),
        "services",
    )
    + section("CIRCULATION", "経験から、次の機会へ。", cycle)
    + section(
        "INFRASTRUCTURE",
        "活動を支える仕組み。",
        infra + btn("infrastructure", "社会インフラを知る"),
        "emuer",
    )
    + section("ROADMAP", "オンラインから、現実へ。", phases)
    + section("ACTIVITIES", "活動を読む。", btn("news", "お知らせ・活動記録"))
    + section("PARTNERSHIP", "ともに取り組む。", groupslist())
    + section(
        "FUTURE",
        "CHESという世界。",
        "<p>家族、健康、愛、人とのつながり。ひとつの世界のなかで、生活のさまざまな時間を結びます。</p>"
        + btn("future", "CHESとDXRへ"),
        "world",
    )
    + section(
        "CONTACT",
        "ともに、社会をつくる。",
        btn("contact", "お問い合わせ・連携のご相談"),
    )
    + section(
        "ARCHIVE",
        "公式パス・映像アーカイブ",
        link("archive-2026.html#pass", "公式パスの紹介 →")
        + "　"
        + link("future.html", "CHESの映像を見る →"),
        "pass",
    ),
)
page(
    "about",
    "SchoolParkについて",
    mission,
    intro("ABOUT", "社会の練習場。", mission)
    + section(
        "MISSION",
        "学校から街へ、街から仕事へ。",
        "<p>社会では、問いも答えも自分たちでつくります。小さく試し、失敗から学び直せる場を、既にある学校、企業、店舗、公園、人々の活動をつなぐことで育てます。</p>",
    )
    + section("HISTORY", "SchoolParkの歩み", phases)
    + section(
        "VOICE",
        "創設の思想とメッセージ",
        "<blockquote>「自ら問いを立て、他者と暫定的な答えをつくり、安全に試し、失敗から学び直すための『社会の練習場』」</blockquote><p>School Park論文「要旨」より</p><p>「旺盛、冷静、時に激しく、本気で楽しもう。」<br>2026年7月、SchoolParkのCHES宣言より</p>"
        + link(PAPER, "SchoolPark論文を読む ↗", "button"),
    )
    + section("WORLD", "CHESとDXR", btn("future", "世界観と将来構想")),
)
page(
    "business",
    "5つの現実事業",
    "2027年から展開を予定する5つの事業と連携の入り口。",
    intro(
        "BUSINESS",
        "現実へ広がる、5つの事業。",
        "2027年1月1日から本格展開予定。学校・企業・地域とともに、探究、仕事、遊び、交流の場をつくります。",
    )
    + '<div id="themes">'
    + businesslist()
    + '</div><p id="faq">'
    + link("business-2026.html#faq", "従来の法人向けよくある質問 →")
    + '</p><div id="contact">'
    + btn("contact", "お問い合わせ・連携のご相談")
    + "</div>"
    + section("PARTNERSHIP", "連携のご相談", groupslist()),
)
for i, p in enumerate(projects, 1):
    page(
        "business-" + p[0],
        slugname(p),
        p[3],
        intro(f"BUSINESS / 0{i}　　2027年始動予定", slugname(p), p[2])
        + f'<figure class="project-scene scene-{i}"><img src="assets/img/real-world.webp" alt=""><figcaption>SchoolParkの街の構想図より</figcaption></figure>'
        + section("CONCEPT", p[4], f'<p class="lead">{p[5]}</p><p>{p[6]}</p>')
        + section(
            "PROGRAM",
            "企画・活動の内容",
            '<ul class="steps">'
            + "".join("<li>" + t + "</li>" for t in p[7].split("／"))
            + "</ul>",
        )
        + section(
            "CONNECT",
            "この事業について相談する",
            contacts(p[8])
            + (
                btn("partner-schools", "学校の方へ")
                + btn("partner-companies", "企業の方へ")
                if i == 1
                else ""
            ),
        )
        + btn("business", "事業一覧"),
    )
page(
    "services",
    "オンラインサービス",
    "Emu for SchoolParkとCamelliaの紹介。",
    intro(
        "SERVICES",
        "オンラインで出会う。",
        "経験を知恵につなぐEmuと、自分のための行動を選ぶCamellia。CHESを構成する二つの入り口です。",
    )
    + services,
)
for slug, name, tag, desc, img, rows, detail, app in [
    (
        "emu",
        "Emu for SchoolPark",
        "あなたの熱に、ついてこられる場所。",
        "人の実体験や問いに出会い、読んで、試して、自分の知恵を次の人に届けます。",
        "sp-hero-plaza.webp",
        [
            (
                "読む・試す",
                "ナレッジラボ、ナレッジテキストで、人が残した経験を次の実践に生かす。",
            ),
            ("一緒に動く", "ギルドとクエストを通して、関心を共有し、挑戦を重ねる。"),
            (
                "街と経済",
                "SchoolPark City、活動を助けるAI、EMUERがオンラインの活動を支えます。",
            ),
        ],
        "Emu.html",
        EMU,
    ),
    (
        "camellia",
        "Camellia",
        "今日は、自分のために何する？",
        "今日の状態に気づき、昨日や最近の自分との違いを知る。18〜45歳の女性に向けたウェルビーイングサービスです。",
        "camellia-2026-11/today-entry.webp",
        [
            (
                "Today",
                "今日のCheckからRecommendation、今日の一枚へ。自分のペースで行動を選べます。",
            ),
            (
                "振り返る",
                "Insight、Memory、My TreeやAIとの会話で、自分が残した記録を振り返ります。",
            ),
            (
                "外へ出る",
                "DiscoverからPlaceの公開情報へ。正式掲載の状況は各紹介ページで確認できます。",
            ),
            (
                "利用方法",
                "LINEまたはGoogleでログイン。基本機能は無料。有料プランの提供条件はアプリ内の最新案内をご覧ください。",
            ),
        ],
        "Camellia.html",
        CAM,
    ),
]:
    page(
        "service-" + slug,
        name,
        desc,
        intro("ONLINE SERVICE", name, tag)
        + f'<div class="service-feature {slug}"><img src="assets/screens/{img}" alt="{name}の既存サービス画面"><div><h2>{tag}</h2><p>{desc}</p>'
        + link(app, name + "を開く ↗", "button")
        + "</div></div>"
        + section(
            "EXPERIENCE",
            "サービスでできること",
            lines(rows) + link(detail, "サービス詳細・利用案内 →", "button"),
        ),
    )
page(
    "infrastructure",
    "Web3・社会インフラ",
    "活動・信用・価値をつなぐSchoolParkの仕組みと将来の技術構想。",
    intro(
        "INFRASTRUCTURE",
        "活動の証を、次の機会へ。",
        "誰が参加し、何をつくり、どんな貢献をしたのか。その経験を持ち運べる仕組みを考えています。",
    )
    + infra
    + section(
        "EMUER",
        "価値の循環",
        "<p>EMUERはSchoolPark独自のトークンです。活動による価値を利用機会へつなぐ設計や外部経済圏との接続を研究しています。</p>"
        + link(EMU + "/schoolpark/emuer-paper.html", "EMUER論文を読む ↗", "button"),
    )
    + section(
        "PASSPORT",
        "自分の経験を持ち運ぶ",
        "<p>一人1ID、本人確認（KYC）、ウォレット連携を軸に、学習証明とポートフォリオを持ち運ぶ構想です。ゼロ知識証明（ZK）や外部サービス利用も検討します。経験は文脈とともに記録します。</p>",
    )
    + section(
        "GUILDS",
        "活動を支える5つのギルド",
        lines(
            [
                ("LEARN", "学び・探究・実践"),
                ("WORK", "仕事・挑戦・貢献"),
                ("PLAY", "遊び・ゲーム・エンターテインメント"),
                ("CONNECT", "交流・地域との接続"),
                ("WEB3", "価値・信用・権利・共同運営"),
            ]
        )
        + "<p>たとえば街の探索企画には、PLAYとCONNECTの両方が関わります。</p>",
    )
    + section(
        "RESEARCH",
        "将来の研究領域",
        "<p>RWA、AIエージェント間の自動決済、ステーブルコイン連携、国際的な経済活動、オンチェーン取引と相互運用は検討段階です。</p>"
        + link("archive-2026.html#pass", "既存の公式パスと販売元 →")
        + "　"
        + link("terms.html", "利用条件 →"),
    ),
)
page(
    "partnership",
    "対象者別の連携・協業",
    "学校・企業・地域・自治体・個人・協賛の相談案内。",
    intro(
        "PARTNERSHIP",
        "ともに、社会をつくる。",
        "関わり方から、事業と相談窓口を探せます。",
    )
    + groupslist()
    + section("PRESS", "取材・メディアの方へ", contacts("取材・メディア")),
)
for slug, target, title, desc, topic, project in groups:
    p = next(p for p in projects if p[0] == project)
    page(
        "partner-" + slug,
        target + "の方へ",
        desc,
        intro("PARTNERSHIP / " + target, title, desc)
        + section(
            "BUSINESS",
            "関連する事業",
            f"<h3>{slugname(p)}</h3><p>{p[5]}</p>"
            + btn("business-" + project, "事業の詳細"),
        )
        + section(
            "CONTACT",
            "相談の始め方",
            "<p>関心のあるテーマ、ご希望の時期・場所、参加対象など、決まっている範囲でお知らせください。</p>"
            + contacts(topic),
        ),
    )
page(
    "news",
    "ニュース・活動実績",
    "SchoolParkの事業予定とオンラインサービスの活動記録。",
    intro(
        "NEWS & ACTIVITIES",
        "ニュース・活動記録",
        "予定のご案内と、これまでに公開したサービス・資料をご紹介します。",
    )
    + section(
        "PLANNED",
        "2027年1月1日　Phase 02 始動予定",
        "<p>学校、企業、自治体や地域と連携し、5つの現実事業を本格的に推進する予定です。個別の開催日は決まり次第ご案内します。</p>"
        + btn("business", "5つの事業へ"),
        "phase",
    )
    + section(
        "ACTIVITY",
        "cafe studio みや美での店頭紹介",
        "<p>cafe studio みや美にCamelliaの紹介資料を設置しました。店頭でサービスを知っていただくための取り組みです。Placeへの正式掲載は準備中です。</p>"
        + btn("camellia-place", "店舗向け案内"),
    )
    + section(
        "UPDATES",
        "活動のお知らせ",
        link("https://x.com/DAO_SchoolPark", "公式Xを見る ↗", "button"),
    ),
)
page(
    "future",
    "CHES・DXR・Heartoo",
    "CHESの世界観と分散型複合現実DXR、Heartooの将来構想。",
    intro(
        "FUTURE",
        "ひとつの世界、CHES。",
        "学び、仕事、遊び、家族、健康、愛、人間関係。異なる入り口から、同じ世界で人と関わる。",
    )
    + section(
        "CHES",
        "人の営みをつなぐ世界",
        '<video controls preload="none" poster="assets/img/bg-schoolpark-1.webp" aria-label="CHESの世界観を描くイメージ映像" src="uploads/ches-world.mp4"></video><p>SchoolPark、Emu、Camellia、そして将来構想のHeartooがこの世界を構成します。</p>',
    )
    + section(
        "DXR",
        "分散型複合現実",
        "<p>DXRは、その世界が目指す構造です。知識、信用、価値、活動、意思決定がオンラインと現実、組織や地域の境界を越えて循環する状態を目指します。</p>"
        + phases,
    )
    + section(
        "HEARTOO",
        "愛と人間関係の領域へ",
        "<p>Heartooは、人と人とのつながりを扱う将来構想です。</p>"
        + link("world.html", "CHESの世界観デモを見る →"),
    ),
)
page(
    "organization",
    "組織情報",
    "SchoolParkの運営概要、取材窓口と法的情報。",
    intro(
        "ORGANIZATION",
        "運営について。",
        "SchoolParkの事業・広報窓口と、運営者の公開情報です。",
    )
    + lines(
        [
            ("運営", "合同会社型DAO SchoolPark"),
            ("代表", "浅加天輝"),
            ("拠点", "福岡県福岡市"),
            ("事業者情報", link("legal/tokusho.html", "特定商取引法に基づく表記 →")),
            ("広報・取材", contacts("取材・メディア")),
            ("問い合わせ", btn("contact", "相談窓口へ")),
        ]
    ),
)
topics = [
    "学校・企業連携",
    "探究学習の導入",
    "教材・教具について",
    "企業プロジェクト",
    "イベント・地域連携",
    "協賛・スポンサー",
    "Web3・技術連携",
    "取材・メディア",
    "資料請求",
    "その他",
]
page(
    "contact",
    "お問い合わせ・資料請求",
    "SchoolParkへの相談、資料請求、取材の連絡先。",
    intro(
        "CONTACT",
        "お問い合わせ・連携のご相談",
        "ご相談内容を選ぶと、件名を入力したメールが開きます。所属と、ご相談の概要をお知らせください。",
    )
    + '<div class="contact-list">'
    + "".join(
        f'<div id="{t}">'
        + link(
            "mailto:takakiasaka1@gmail.com?subject=" + quote("SchoolPark｜" + t),
            t + " ↗",
        )
        + "</div>"
        for t in topics
    )
    + "</div>"
    + section(
        "RESOURCES",
        "公開資料と問い合わせフォーム",
        link(
            "assets/camellia-place-shop.pdf",
            "Camellia Place 店舗向け資料（PDF） ↗",
            "button",
        )
        + link(EMU + "/?contact=general", "Webフォームで相談 ↗", "button")
        + link(EMU + "/?contact=investor", "投資・事業連携の窓口 ↗", "button"),
    ),
)

# Keep existing public routes, including legal pages and service landing pages.
from xml.etree import ElementTree as ET

ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", ns)
tree = ET.parse(ROOT / "sitemap.xml")
existing = {item.text for item in tree.iter(f"{{{ns}}}loc")}
for item in tree.getroot():
    if item.findtext(f"{{{ns}}}loc") in (BASE + "/", BASE + "/business.html"):
        modified = item.find(f"{{{ns}}}lastmod")
        if modified is not None:
            item.remove(modified)
for slug in pages + ["camellia-place"]:
    path = BASE + ("/" if slug == "index" else "/" + url(slug))
    if path not in existing:
        item = ET.SubElement(tree.getroot(), f"{{{ns}}}url")
        ET.SubElement(item, f"{{{ns}}}loc").text = path
ET.indent(tree)
tree.write(ROOT / "sitemap.xml", encoding="utf-8", xml_declaration=True)
