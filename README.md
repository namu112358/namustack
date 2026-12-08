# namustack

コードを書く・直す・テストを書く・確かめる・レビューするときの原則を、場面ごとの Skill にまとめた Claude Code のプラグインです。

入口の `namustack` Skill に「どの場面で、どの原則を読むか」の表があります。作業の前にこの入口を読み、場面に当たる原則の Skill だけを読みます。原則の多くは pstack（cursor/plugins、MIT）を日本語にし、PoC の結果に合わせて足し引きしたものです（[plugin/NOTICE.md](plugin/NOTICE.md)）。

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

## pstack から入れなかったもの

| pstack のもの | 入れなかった理由 |
|---|---|
| `principle-experience-first` | 画面の作り方は、標準では `impeccable` Skill が受け持つ |
| `principle-exhaust-the-design-space` | 2〜3 案を作って比べる費用が大きい。比べるときは PoC として別に行う |
| `principle-guard-the-context-window` | Claude Code が自分で行う |
| `worker.md` の「PR はいつも Ready で出す」と、PR の本文の形 | 標準の規約（まだマージしてはいけない PR は draft にする、テンプレートの見出しに沿う）とぶつかる |
| `unslop`・`technical-writing` など文章の Skill | 標準では `docs/github-writing.md` と textlint が受け持つ |

## Skill を足す・直すとき

1. `plugin/skills/<名前>/SKILL.md` に書く。frontmatter は `name`（ディレクトリ名と同じ）と `description`（いつ使うか）だけにする。
2. `plugin/skills/<名前>/evals/evals.json`（評価ケース）と `evals/trigger.json`（発火すべき例・すべきでない例を 5 件以上ずつ）を置く。
3. 入口（`plugin/skills/namustack/SKILL.md`）の「場面と、読む Skill」の表に 1 行足す。
4. pstack から訳した中身なら、[plugin/NOTICE.md](plugin/NOTICE.md) の表に元の Skill の名前を足す。
5. 根拠の節に、もとにした記録へのリンクと、その文面で効き目を測ったかどうかを書く。
6. 次の 2 つを流して、エラーを 0 件にする。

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

- `test-behavior` の決まりの 1〜9 は、規約に置いた同じ文面で効き目を測った。時間がたつと落ちるテストの型（初期データの件数・エラーの文言）が、3 回中 3 回残る状態から 0 回になった（W35）。
- ほかの Skill の文面と、入口から読ませる作りの効き目は、まだ測っていない。標準を配るリポジトリの PoC で、規約なし・規約だけ・namustack を比べて確かめる予定。

## 出典とライセンス

- 出典: [plugin/NOTICE.md](plugin/NOTICE.md)（pstack の MIT ライセンスの表示を含む）。
- このリポジトリ自身のライセンスは、まだ決めていない。
