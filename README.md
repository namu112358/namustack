# namustack

コードを書く・直す・テストを書く・確かめる・レビューするときの原則を、場面ごとの Skill にまとめた Claude Code のプラグインです。

入口の `namustack` Skill に「どの場面で、どの原則を読むか」の表があります。作業の前にこの入口を読み、場面に当たる原則の Skill だけを読みます。

どの Skill にも、根拠にした PoC の記録（無いものは無いと書く）と、その文面で効き目を測ったかどうかを書いています。効き目の分からない決まりを、記録から見直したり消したりできるようにするためです。

## 入っている Skill

| Skill | 使う場面 |
|---|---|
| `namustack`（入口） | コードの作業の前。子エージェント・Routine に作業を頼むとき（`worker.md` を読ませる） |
| `small-change` | 変更の大きさを決める。抽象・設定・汎用の仕組みを足したくなった。作業の順番やコミットの分け方を決める |
| `boundaries-and-types` | 外から来る値の検証・エラー処理・型・状態の持ち方を決める |
| `redesign-and-migrate` | 既存の設計に要件を入れる。内部の API を置き換える。段階を区切って移行する |
| `concurrency-and-retries` | 同時に動く処理が同じものを書く。途中で落ちてもやり直せる処理を作る |
| `test-behavior` | テストを書く・直す・残すか決める。時間がたつと落ちるテストを直す |
| `prove-it-works` | 「終わった」「直った」と言う前。PR を出す前 |
| `root-cause` | 不具合を直す。同じ前提の直しが 2 回失敗した |
| `explain-the-number` | 数を測る・報告する・それで決める |
| `keep-moving` | 人に聞きたくなった。人の返事を待って止まりそう |
| `encode-lessons` | 同じ注意を 2 回した。規約に決まりを足したくなった。手作業をくり返しそう |
| `design-review` | 変更をレビューする（指摘に重さを付けて、決まった形で返す） |

## 入れ方

自分の Claude Code に入れる（Claude Code 2.1.275 以降）:

```text
/plugin install namustack --marketplace namu112358/namustack
```

プロジェクトに入れて、チームの全員とクラウドのセッションで使う（`.claude/settings.json`）:

```json
{
  "extraKnownMarketplaces": {
    "namustack": {
      "source": { "source": "github", "repo": "namu112358/namustack" }
    }
  },
  "enabledPlugins": {
    "namustack@namustack": true
  }
}
```

## 使い方

原則の Skill は、名前を挙げなくても自動で呼ばれるとは限りません。そのため、プロジェクトの `CLAUDE.md` に次の 1 行を足し、入口を毎回読ませます。

```markdown
- コードを書く・直す・テストを書く・不具合を直す・レビューする前に、最初に `namustack:namustack` Skill を読み、その表から場面に当たる原則の Skill を読む。
```

- 子エージェントや Routine に作業を頼むときは、依頼の最初の行で、入口のフォルダーにある `worker.md` を読ませます（入口の Skill に書いてあります）。
- 入口の決まりで、返答や PR の本文の最後に「判断を変えた Skill と、変えた判断」が 1 行ずつ書かれます。原則が使われたかは、これで後から確かめられます。

## 作りの考え方

1. **入口から読ませる。** Skill は、依頼の文だけでは呼ばれないことが多い。`CLAUDE.md` から入口を名前で呼び、入口の表から原則を読ませる。
2. **いつも守らせたい数行は、Skill ではなくプロジェクトの規約に置く。** 規約に置いた決まりが効くことは、PoC で確かめてある（[skills-poc-20261109 の W35](https://github.com/namu112358/skills-poc-20261109/blob/main/poc/results/workflow/W35/report.md)）。
3. **モデルがもともとやることは入れない。** 推し量れる落とし穴は、決まりが無くても避けられた（[poc-software-factory-20261112 の 121](https://github.com/namu112358/poc-software-factory-20261112/blob/main/docs/results/121-rule-effect.md)）。
4. **プロジェクトの規約が優先する。** PR を draft で出すか、何を人に確かめるかは、プロジェクトごとの規約に従う。

## Skill を足す・直すとき

1. `plugin/skills/<名前>/SKILL.md` に書く。frontmatter は `name`（ディレクトリ名と同じ）と `description`（いつ使うか）だけにする。
2. `plugin/skills/<名前>/evals/evals.json`（評価ケース）と `evals/trigger.json`（発火すべき例・すべきでない例を 5 件以上ずつ）を置く。
3. 入口（`plugin/skills/namustack/SKILL.md`）の「場面と、読む Skill」の表に 1 行足す。
4. 他のソフトウェアの文面を写したり訳したりしたときは、そのライセンスが求める表示を [plugin/NOTICE.md](plugin/NOTICE.md) に足す。
5. 根拠の節に、もとにした記録へのリンクと、その文面で効き目を測ったかどうかを書く。
6. 次の 3 つを流して、エラーを 0 件にする。

```bash
python3 scripts/check-skills.py
```

```bash
claude plugin validate --strict plugin
```

```bash
claude plugin validate --strict .claude-plugin/marketplace.json
```

## 効き目

[skills-poc-20261109 の W36](https://github.com/namu112358/skills-poc-20261109/blob/main/poc/results/workflow/W36/report.md) で、この README の入れ方（`CLAUDE.md` の 1 行とプラグイン）のまま、規約なし・規約だけ・`design-principles-review` と比べた（各 3 回。Sonnet）。

- 入口は 11 本中 11 本で読まれ、場面に当たる原則の Skill が 3〜6 個読まれた。
- 時間がたつと落ちるテストの型（初期データの件数・エラーの文言）は、規約なしでは 3 回中 3 回残った。namustack では 0 回で、同じ決まりを規約に置いたときと同じだった（レビューの指摘で直すとき）。
- 新しくテストを書くとき、初期データの件数に頼るテストを書いた回は、規約なしの 3 回中 2 回から 0 回になった。
- 本体を壊したり、テストを弱めたりはしなかった。
- 費用は、レビュー → 直す流れで規約なしの約 1.8〜1.9 倍、テストを書くだけなら約 1.3 倍。Skill を読む分と、`prove-it-works` に沿った確かめ（本番ビルドの起動など）を足す分が増える。いつも守らせたい数行だけなら、規約に置く方が安い（作りの考え方 2）。
- 作りすぎ（1 項目のための汎用の仕組み）は 3 回とも消した。ただし、テストの決まりだけを規約に置いた設定でも 3 回とも消したので、namustack の中身の効き目とは言えない。
- 測った題材は作り物で、テストの決まりのもとになった題材と同じ種類。`root-cause`・`concurrency-and-retries`・`explain-the-number`・`keep-moving`・`encode-lessons`・`redesign-and-migrate` が当たる場面は、まだ測っていない。

## ライセンス

- このリポジトリのライセンスは、まだ決めていない。
- 他のソフトウェアのライセンスの表示: [plugin/NOTICE.md](plugin/NOTICE.md)。
