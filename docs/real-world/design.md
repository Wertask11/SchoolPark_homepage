# SchoolPark 2027 ｜ デザイン・運用引き継ぎ

## ブランドとメインビジュアル

コンセプトは「街をひらく事業案内」。訪問者が街の小道をたどるように、自分の関心から事業と相談窓口を選べる。架空の街の構想図には学校、工房、公園、店舗、作業する人と遊ぶ人を同居させた。生成イラストは事業構想の表現として使用する。実施報告に転用するときは実際の記録写真に差し替える。

紙色 #faf8f1 に濃紺 #172c35、日付や見出しの小見出しに赤土色 #b23c26 を使用。Emuには橙、Camelliaには椿色を薄く引く。ロゴは既存の logo.jpg。和文は端末の日本語サンセリフ、英字の資料見出しはモノスペース。外部フォントの取得を前提としない。本文は17px以上を基本に、長い段落は47em以内。リンクにはフォーカス輪郭を付ける。

## 情報設計とサイトマップ

| 入り口 | 目的と遷移 |
|---|---|
| index.html | 理念 → 事業・サービス → 循環と段階 → 自分の立場から相談 |
| about.html | 社会の練習場、歩み、論文の引用と原文への導線 |
| business.html | 同じ面積・見出し階層で5事業を並べ、business-inquiry / materials / project / adventure / meetup の各HTMLへ |
| services.html | service-emu.html と service-camellia.html → 既存のサービス詳細または本体 |
| infrastructure.html | EMUER論文、Passport、パス、体験NFT、DAO・ギルド、技術研究 |
| partnership.html | partner-schools / companies / local / cities / people / sponsors の各HTML → 関連事業と相談種別 |
| news.html | 始動予定と公開済みの店舗案内・資料、公式X |
| future.html | CHES・DXR・Heartoo、既存の映像と世界観デモ |
| organization.html / contact.html | 運営者、取材、資料請求、相談目的別のメールと既存Webフォーム |

## 実装と更新

公開物は静的HTMLと real-world.css。ビルドサーバーは不要。更新時は docs/real-world/build.py 内の projects、groups、各ページ本文を編集し、リポジトリ直下で `python3 docs/real-world/build.py` を実行する。生成されたHTML・sitemap.xmlもコミットする。事業詳細、相談導線は同じ配列を参照する。サイトの主要部分はJavaScriptを無効にしても読める。

共通部品はヘッダー、本文スキップ、モバイルメニュー、フッター、段階図、事業目次、対象者ディレクトリ、リンクボタン、問い合わせ件名。大見出しはページにつき一つ。新規のニュースでは日付が開催日・掲載日・予定日のどれかを明記する。予定を実績へ移す際は実施記録と公開許可を確認する。

## 移行・資料の扱い

index.html、business.htmlの入口を維持。旧版の言語切替、動画、公式パスの外部販売先・SNSなどはarchive-2026.htmlとbusiness-2026.htmlにも保存した。アーカイブはnoindex。新しい組織案内の本文は日本語。翻訳追加時は共通ナビと各ページ本文を同じ単位で翻訳し、言語別URL、lang、hreflangを付ける。

既存のEmu、Camellia、法的表示、利用プラン比較、Vercelの外部APIリライトは引き続き元のURLで利用できる。問い合わせは公開済みの運営窓口へ件名付きメールを作成する。メールアプリを使わない場合はEmuのWebフォームを選択できる。個人情報をこのサイトで保存する処理はない。

根拠は今回の指示書、emu-realtime の backend/founder/schoolpark-paper.txt と frontend/public/schoolpark/emuer-paper.html、現行サービスのソース、ホームページ内の法的表示・案内、営業キット。旧営業資料の登録不要という記載は引き継がない。Placeの公開紹介、正式掲載、デモ画面は区別する。指定の2027年度計画・収支資料等の独立した添付は確認できていない。報酬、契約、価格、正式掲載、個別イベントの日程を公開判断で補わない。

## 検証と公開

ローカルで `python3 -m http.server 8080`、回帰テストは `node --test tests/*.test.cjs`。スクリーンショットは390px・1440pxを代表例とする。VercelではPRのPreviewを使用。公開承認まではmainにマージしない。

ローカルの実ブラウザ確認は `python3 docs/real-world/check_browser.py --port 8080 --output /tmp/schoolpark-review`。開発用にPython版PlaywrightとChromiumを使用する。全23ページを7画面幅で開き、画像・内部リンク・見出し・横幅・コンソールエラーを検査する。スクリーンショットは指定先に保存する。
