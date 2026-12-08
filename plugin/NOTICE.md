# 出典とライセンスの表示

namustack の Skill の多くは、pstack の原則の Skill を日本語にし、PoC の結果に合わせて足し引きしたものです。

- 元にしたもの: pstack（[cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack) の `pstack/skills/`。commit `ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8`）
- ライセンス: MIT（下に全文）

| namustack の Skill | 元にした pstack の Skill |
|---|---|
| `namustack`（入口・`worker.md`） | `poteto-mode`・`poteto-mode/worker.md` |
| `small-change` | `principle-laziness-protocol`・`principle-subtract-before-you-add`・`principle-sequence-verifiable-units`・`principle-minimize-reader-load` |
| `boundaries-and-types` | `principle-boundary-discipline`・`principle-type-system-discipline`・`principle-model-the-domain`・`principle-foundational-thinking` |
| `redesign-and-migrate` | `principle-redesign-from-first-principles`・`principle-migrate-callers-then-delete-legacy-apis`・`principle-outcome-oriented-execution` |
| `concurrency-and-retries` | `principle-separate-before-serializing-shared-state`・`principle-make-operations-idempotent` |
| `test-behavior` | `principle-test-behavior-not-implementation` |
| `prove-it-works` | `principle-prove-it-works` |
| `root-cause` | `principle-fix-root-causes`・`principle-attack-the-premise` |
| `explain-the-number` | `principle-explain-the-number` |
| `keep-moving` | `principle-never-block-on-the-human` |
| `encode-lessons` | `principle-encode-lessons-in-structure`・`principle-build-the-lever` |

`design-review` は、[namu112358/skills-poc-20261109](https://github.com/namu112358/skills-poc-20261109) の `design-principles-review` を元にしています（pstack 由来ではありません）。

## pstack のライセンス

```text
MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
