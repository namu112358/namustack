# AGENTS.md

このリポジトリで作業する AI エージェント（Claude Code・Codex・GitHub Copilot など）に共通の規約です。Claude Code に固有の事項は `CLAUDE.md` に書きます。

「規約」の節は、標準を配るリポジトリ（[namu112358/skills-poc-20261109](https://github.com/namu112358/skills-poc-20261109)）の雛形 `templates/agents/AGENTS.md` の共通規約と同じ内容です。自作の Skill の評価ケースの形式の参照先だけを、このリポジトリに skill-creator が無いので、上流の場所に変えています。

## このリポジトリについて

namustack は、コードを書く・直す・テストを書く・確かめる・レビューするときの原則を、場面ごとの Skill にまとめた Claude Code のプラグインです。中身と使い方は [README.md](README.md) にあります。

| 作業 | 読むもの |
|---|---|
| Skill を足す・直す | [README.md](README.md) の「Skill を足す・直すとき」と、下の「このリポジトリの罠」 |
| 他のソフトウェアのライセンスの表示を確かめる | [plugin/NOTICE.md](plugin/NOTICE.md) |
| Issue・PR を作る | [docs/github-writing.md](docs/github-writing.md) |

### コマンド

- `python3 scripts/check-skills.py`: Skill の形式・参照先・評価ケースと、入口の表・プラグインの設定を確かめる（標準ライブラリだけで動く）
- `claude plugin validate --strict plugin`・`claude plugin validate --strict .claude-plugin/marketplace.json`: Claude Code がプラグインとマーケットプレイスの設定を読めるかを確かめる
- `claude --plugin-dir plugin`: 手元でこのプラグインを読み込んで Claude Code を起動する

## 規約

- 応答・ドキュメントは日本語で書く。
  - 理由: 読み手のチームが日本語で判断・レビューするため。
- 設定ファイル（`.mcp.json`、`.claude/settings.json` など）のトークンは、環境変数（`${VAR}`）で参照する。
  - 理由: 設定ファイルはコミットされ、リポジトリを読める全員に見えるため。
- 本番環境への反映、データの削除、セキュリティ上重要な設定の変更は、実行する前に必ずユーザーの承認を得る。
  - 理由: 取り消せない、または影響が広い操作だから。
- Issue・PR は [docs/github-writing.md](docs/github-writing.md) の記述ルールに沿って書く。
- ドキュメントと既存のコードが食い違うときは、既存のコードの書き方に従い、見つけた食い違いを最後の返答ですべて挙げる。
  - 理由: エージェントは、指示ファイルに書かれた古い説明を、目の前のコードより優先しやすい。この一文を足すと、コードに従う割合が 4.2% から 91.4% に上がったという報告がある（[arXiv:2610.30571](https://arxiv.org/abs/2610.30571)）。
- PR を出す前に、このファイルと下位の `CLAUDE.md`・`AGENTS.md` の案内が変更後の実態と合っているかを確かめ、ずれていれば同じ PR で直す。
  - 理由: 案内が実態とずれると、エージェントは古い案内を正しいものとして読んでしまうため。
- PR を出す前に `python3 scripts/check-skills.py` を実行し、エラーを 0 件にする。
  - 理由: Skills の形式・参照先・評価ケースの定義と、vendored Skills が手で編集されていないことを、モデルを呼ばずに確かめられるため。
- 自作の Skill には、`evals/evals.json`（評価ケース）と `evals/trigger.json`（発火すべき例・発火すべきでない例）を Skill のディレクトリに置く。形式は skill-creator（[anthropics/skills](https://github.com/anthropics/skills) の `skills/skill-creator/references/schemas.md`）に合わせる。
  - 理由: 評価の入力と合格条件を Skill の隣に置くと、Skill を変えたときに同じケースで確かめ直せるため（withastro/astro の形）。
- 失敗の再発防止は、型・Lint・単体テスト・結合テスト・E2E テストの順に、その失敗を検出できる一番手前の段に置き、置いた段と理由を PR に書く。
  - 理由: 手前の段ほど速く安定していて、落ちたときの場所がはっきりするため。構造や書き方の決まりをテストで固めると、遅く、落ちた理由も分かりにくくなる。
- テストでは、受入条件に関わる振る舞いだけを確かめる。画面全体の文字・HTML・スクリーンショットをまとめて比べる検査は足さない。
  - 理由: 関係のない文言やレイアウトの変更でも落ちるようになり、本当の不具合と見分けられなくなるため。
- 不安定なテストを見つけたら Issue に記録して報告し、`skip`・隔離・再試行の追加・アサーションの緩和は行わない。
  - 理由: 隔離するかどうかは人が決める。テストを外すと、そのテストが守っていた不具合を見逃すため。
- 警告やテストの失敗は、変更前の状態でも起きるかを再現して確かめてから、もとからあった問題として扱う。
  - 理由: 確かめずに既存の問題として扱うと、自分の変更が起こした不具合を見逃すため。
<!-- 共通規約ここまで -->

## このリポジトリの罠

- 配る中身（Skill・`NOTICE.md`・`plugin.json`）は `plugin/` に置き、Skill は `plugin/skills/<名前>/` に置く。リポジトリの開発のためのもの（この `AGENTS.md`・`scripts/`・`docs/`・`.github/`）は `plugin/` の外に置く。
  - 理由: マーケットプレイスは `plugin/` だけを配る。`.claude/skills/` に置いた Skill はこのリポジトリの中でだけ効き、配った先に届かない。直下の `CLAUDE.md` をプラグインに入れると、配った先では読まれないのに、プラグインの検査が警告を出す。
- Skill を足したら、入口（`plugin/skills/namustack/SKILL.md`）の「場面と、読む Skill」の表に 1 行足す。
  - 理由: 原則の Skill は、名前を挙げられなくても自動で呼ばれるとは限らない。入口の表から読ませる作りにしている。`scripts/check-skills.py` が、表に載っていない Skill をエラーにする。
- 他のソフトウェアの文面を写したり訳したりしたときは、そのライセンスが求める表示を `plugin/NOTICE.md` に足す。
  - 理由: MIT などのライセンスは、写しや改変に著作権の表示と許諾の文を残すことを求めるため。
- Skill の決まりは、配った先のプロジェクトの規約に従う形で書く。プロジェクトごとに決まっていること（PR を draft で出すか、何を人に確かめるか、など）を、Skill の中で決め打ちにしない。
  - 理由: このプラグインは、規約の違う多くのプロジェクトに配るため。たとえば Skill に「PR はいつも Ready で出す」と書くと、「まだマージしてはいけない PR は draft にする」と決めているプロジェクト（標準を配るリポジトリなど）の規約とぶつかる。
- Skill の「根拠」には、もとにした記録（PoC の結果など）へのリンクと、その Skill の文面そのもので効き目を測ったかどうかを書く。
  - 理由: 推し量れることを書いた決まりは効き目が測れず、古くなっても気づけない（namu112358/poc-software-factory-20261112 の `docs/results/121-rule-effect.md`）。測ったかどうかが分かれば、消すかどうかを記録から決められる。
