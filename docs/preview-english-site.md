# 英語版サイト(`english-site` ブランチ)を自分のPCで見る

このブランチには、JAIR・MJIR サイトの**英語版(`/en/`)**と、日本語・英語の**両方で投稿できる仕組み**が入っています。
`main`(本番 https://jairweb.jp/ )には**まだ反映されていません**。確認が終わってから `main` に統合します。

自分のPCでこのブランチを動かして、画面で確認する手順です。**本番サイトには何も影響しません**(PCの中だけで動き、インターネットには公開されません)。

---

## 1. 準備(初回だけ)

必要なものは2つです。

### ① Git
すでに入っていれば不要です。ターミナル(Windows は PowerShell)で `git --version` と打って、バージョンが出れば入っています。

- Mac: ターミナルで `git --version` と打つと、入っていなければインストールを案内されます。
- Windows: https://git-scm.com/download/win からインストールします。

### ② Hugo(サイトを動かすソフト)
**バージョン 0.170 以上**が必要です。`hugo version` で確認できます。

- Mac(Homebrew): `brew install hugo`
- Windows(winget): `winget install Hugo.Hugo.Extended`
- Windows(Scoop): `scoop install hugo-extended`
- その他: https://gohugo.io/installation/

入れたあと、ターミナルを開き直して `hugo version` を実行し、`hugo v0.170` 以上と表示されれば準備完了です。

---

## 2. サイトを取ってくる(初回だけ)

メディアファイルが約300MBあるため、少し時間がかかります。

```bash
git clone --branch english-site --single-branch https://github.com/masaomori/jair-mjir.git
cd jair-mjir
```

- GitHub のアカウントやログインは不要です(公開リポジトリです)。
- すでにこのサイトを clone したことがある人は、次のようにしてブランチを切り替えます。
  ```bash
  cd jair-mjir
  git fetch origin
  git switch english-site
  ```

---

## 3. 画面で見る

```bash
hugo server
```

数秒後に `Web Server is available at http://localhost:1313/` と表示されたら、ブラウザで開きます。

| 見たいもの | URL |
|---|---|
| 日本語版トップ | http://localhost:1313/ |
| **英語版トップ** | http://localhost:1313/en/ |
| 英語版 お知らせ一覧 | http://localhost:1313/en/news/ |
| 英語版 協会について | http://localhost:1313/en/about/ |
| 日本語版 沿革(新規) | http://localhost:1313/history/ |

- 画面右上の **「English / 日本語」** リンクで、日本語と英語を切り替えられます。
- 止めるときは、ターミナルで `Ctrl + C` を押します。
- 「address already in use」と出るときは、1313番が使用中です。次のようにポートを変えて起動してください。
  ```bash
  hugo server --port 1314 --baseURL http://localhost:1314/
  ```
  この場合のURLは `http://localhost:1314/` になります。

---

## 4. 最新の状態に更新する

ブランチが更新されたと連絡を受けたら、次のコマンドで取り込みます(`hugo server` は止めておきます)。

```bash
git pull
hugo server
```

---

## 5. 確認してほしいところ

次の点を見て、気づいたことを連絡してください。

- [ ] **英語の表現**: 協会について、組織、沿革、入会案内、定款(参考訳)など、固定ページの英文は自然か。
- [ ] **役員・所属の英語表記**: 役員の所属・役職の英訳が正しいか(`/en/organization/`)。氏名は、森 雅生以外は漢字のままで、ローマ字表記を入れる予定です。
- [ ] **団体名・住所の英語表記**: "Japan Association for Institutional Research (JAIR)"、住所 "Conotora Building 7F, 1-1-14 Shimomeguro, Meguro-ku, Tokyo"(「コノトラビル」の英語表記は未確認)。
- [ ] **日英の切り替え**: 各ページで「English / 日本語」を押して、対応するページに移るか。
- [ ] **お知らせの英訳**: 2019年10月以降のお知らせ(62件)と、北海道大学のシンポジウムの英訳に、誤訳・数字(日付・料金・定員)の間違いがないか。外部団体の案内メールは、定型文を省いた要約です。
- [ ] **見た目**: 英語の長いメニュー名やタイトルが、PC・スマホの幅で崩れていないか(ブラウザの幅を狭めて確認できます)。
- [ ] **リンク**: 英語ページからのリンクが切れていないか。日本語のPDFやフォームへのリンクには「(Japanese)」と付いています。

英語版が無いお知らせは、日本語サイトにだけ表示されます(英語サイトの一覧には出ません)。

---

## 6. 気づいたことの連絡方法

次のいずれかで、**ページのURLと、直したい点**を伝えてください。

- GitHub の Issues: https://github.com/masaomori/jair-mjir/issues (GitHub のアカウントが必要です)
- メールやチャットで、スクリーンショットとURLを送る

---

## 7. 注意

- **このブランチを `main` に統合すると、本番サイト https://jairweb.jp/ に公開されます**(数分後)。確認が終わるまで、統合しないでください。統合は管理者が行います。
- ローカルで確認するだけなら、ファイルを編集する必要はありません。編集した場合は `git status` で変更が表示されます。元に戻したいときは、管理者に相談してください。
- 新しい投稿を日本語・英語で作る方法は、リポジトリの `README.md`(「日本語版・英語版の両方で投稿する」)を参照してください。
