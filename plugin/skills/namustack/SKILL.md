---
name: namustack
description: コードを書く・直す・テストを書く・不具合を直す・レビューする・数を測って報告する作業の前に、最初に読む入口。今の場面で読むべき原則の Skill の表と、どの作業にも共通の決まりを持つ。「namustack で」「原則に沿って」と頼まれたとき、子エージェントや Routine に作業を頼むときにも使う。
---

# namustack

コードの作業で守る原則を、場面ごとの Skill に分けてまとめた入口です。原則の Skill は、名前を挙げられなくても自動で呼ばれるとは限りません。そのため、作業の前にこの表から読む Skill を選びます。

## 使い方

1. 作業を始める前に、下の表から今の場面に当たる Skill を選び、その `SKILL.md` を全部読む。当たる場面が無ければ、どれも読まなくてよい。
2. 作業の目的と、それを満たす一番小さな変更を、最初に 1〜2 文で書いてから始める。
3. 返答・PR の本文の最後に、判断を変えた Skill の名前と、変えた判断を 1 行ずつ書く（例: 「small-change: 設定で切り替える仕組みを作らず、CSV だけに対応した」）。読んでいない Skill の名前は挙げない。
   - 理由: 原則を使ったかどうかは、本文に書かれたときしか後から確かめられないため。
4. 子エージェント・Routine に作業を頼むときは、依頼の最初の行を「最初に `<このフォルダーの絶対パス>/worker.md` を読む」にする。

## 場面と、読む Skill

| 場面 | 読む Skill |
|---|---|
| 変更の大きさを決める。抽象・層・設定・汎用の仕組みを足したくなった。作業の順番やコミットの分け方を決める | [small-change](../small-change/SKILL.md) |
| 外から来る値の検証・エラー処理・型・状態の持ち方を決める。分岐やフラグが増えてきた | [boundaries-and-types](../boundaries-and-types/SKILL.md) |
| 既存の設計に新しい要件を入れる。内部の API・データの形を置き換える。段階を区切って移行する | [redesign-and-migrate](../redesign-and-migrate/SKILL.md) |
| 同時に動く処理が同じものを書く。途中で落ちてもやり直せる処理（コマンド・定期実行・キュー）を作る | [concurrency-and-retries](../concurrency-and-retries/SKILL.md) |
| テストを書く・直す・残すか消すかを決める。時間がたつと落ちるテストを直す | [test-behavior](../test-behavior/SKILL.md) |
| 「終わった」「直った」「動く」と言う前。PR を出す前 | [prove-it-works](../prove-it-works/SKILL.md) |
| 不具合を直す。テストや CI が落ちた原因を調べる。同じ前提の直しが 2 回失敗した | [root-cause](../root-cause/SKILL.md) |
| 時間・件数・費用・評価の結果などの数を測る・報告する・それで決める | [explain-the-number](../explain-the-number/SKILL.md) |
| 「やってよいか」と人に聞きたくなった。人の返事を待って止まりそう | [keep-moving](../keep-moving/SKILL.md) |
| 同じ注意や指摘を 2 回した。規約・手順書に決まりを足したくなった。手作業をくり返しそう | [encode-lessons](../encode-lessons/SKILL.md) |
| 変更（PR・差分・実装の方針）をレビューする | [design-review](../design-review/SKILL.md) |

1 つの作業で、いくつも当たってよい。例: 不具合を直す作業なら、`root-cause` → `test-behavior` → `prove-it-works` の順に読む。

## どの作業にも共通の決まり

- プロジェクトの規約（`AGENTS.md`・`CLAUDE.md` など）とぶつかるときは、プロジェクトの規約に従う。
  - 理由: このプラグインは、規約の違う多くのプロジェクトに配るため。たとえば PR を draft で出すか、何を人に確かめるかは、プロジェクトごとに決まっている。
- 原則の名前ではなく中身で判断する。守ること自体を目的にせず、今の変更で害（読みにくさ・変更のしにくさ・不具合の起きやすさ）が出るときだけ当てはめる。

## このプラグインについて

原則の多くは、pstack（cursor/plugins、MIT）の原則を日本語にし、PoC の結果に合わせて足し引きしたものです。出典は [NOTICE.md](../../NOTICE.md) にあります。
