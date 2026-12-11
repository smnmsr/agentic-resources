# OpenCode model frontiers

**AA Intelligence Index v5.0 · 2026-12-11 · 176 scored configurations**

Higher score, lower AA $/task is better. Each row is a non-dominated model/effort combination.
Point numbers match table rows. Both plots share numeric axes; task cost is logarithmic.
AA benchmark-task cost is a proxy—not your OpenCode bill or Go allowance usage. API version excludes patch numbers. [Methodology](README.md).

## Go frontier

**13/37 endpoints matched · 25 configurations · 12 frontier points**

![Go Pareto plot](plots/go.svg)

### Curated picks

Score bands: Nano <15, Small <25, Medium <40, Strong ≥40 (lower bounds inclusive). Log-cost upper hull within each band; largest slope drop per band. Candidates less than 3 score points apart keep the cheaper one. Empty bands are omitted; endpoint fallback uses the highest score. These are selection heuristics, not measured score uncertainty.

| Tier | Plot # | AA configuration | Score | AA $/task |
|---|---:|---|---:|---:|
| Nano | 1 | GPT-6 Luna (Low) | 10 | 0.0051 |
| Small | 4 | GPT-6 Luna (High) | 21 | 0.0729 |
| Medium | 9 | Claude Haiku 5.5 (Xhigh) | 35 | 0.2500 |
| Strong | 12 | Gemini 4 Argon (High) | 51 | 7.0600 |

### Full frontier

| # | OpenCode model | AA configuration | Score | AA $/task |
|---:|---|---|---:|---:|
| 1 | `gpt-6-luna` | [GPT-6 Luna (Low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | 10 | 0.0051 |
| 2 | `gpt-6-luna` | [GPT-6 Luna (Medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 18 | 0.0422 |
| 3 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Low)](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 19 | 0.0438 |
| 4 | `gpt-6-luna` | [GPT-6 Luna (High)](https://artificialanalysis.ai/models/gpt-6-luna-high) | 21 | 0.0729 |
| 5 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Medium)](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 25 | 0.0918 |
| 6 | `mimo-v2.6-flash` | [MiMo-V2.6-Flash](https://artificialanalysis.ai/models/mimo-v2-6-flash) | 27 | 0.1300 |
| 7 | `gpt-6-luna` | [GPT-6 Luna (Max)](https://artificialanalysis.ai/models/gpt-6-luna) | 28 | 0.1500 |
| 8 | `claude-haiku-5-5` | [Claude Haiku 5.5 (High)](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 30 | 0.1600 |
| 9 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Xhigh)](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 35 | 0.2500 |
| 10 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Max)](https://artificialanalysis.ai/models/claude-haiku-5-5) | 37 | 0.4100 |
| 11 | `kimi-k3.1-pro` | [Kimi K3.1 Pro](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 47 | 3.6800 |
| 12 | `gemini-4-argon` | [Gemini 4 Argon (High)](https://artificialanalysis.ai/models/gemini-4-argon) | 51 | 7.0600 |

Not ranked: 1 missing score/cost; 2 unmatched identity/pricing; 1 unsupported effort.

## Paid frontier

**26/117 endpoints matched · 66 configurations · 15 frontier points**

![Paid Pareto plot](plots/paid.svg)

### Curated picks

Score bands: Nano <15, Small <25, Medium <40, Strong <55, Flagship ≥55 (lower bounds inclusive). Log-cost upper hull within each band; largest slope drop per band. Candidates less than 3 score points apart keep the cheaper one. Empty bands are omitted; endpoint fallback uses the highest score. These are selection heuristics, not measured score uncertainty.

| Tier | Plot # | AA configuration | Score | AA $/task |
|---|---:|---|---:|---:|
| Nano | 1 | GPT-6 Luna (Low) | 10 | 0.0051 |
| Small | 4 | GPT-6 Luna (High) | 21 | 0.0729 |
| Medium | 7 | GPT-6.1 Sol (Low) | 35 | 0.1600 |
| Strong | 9 | GPT-6.1 Sol (High) | 50 | 0.5900 |
| Flagship | 14 | Claude Fable 5.2 (High, Default Fallback) | 62 | 9.0800 |

### Full frontier

| # | OpenCode model | AA configuration | Score | AA $/task |
|---:|---|---|---:|---:|
| 1 | `gpt-6-luna` | [GPT-6 Luna (Low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | 10 | 0.0051 |
| 2 | `gpt-6-luna` | [GPT-6 Luna (Medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 18 | 0.0422 |
| 3 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Low)](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 19 | 0.0438 |
| 4 | `gpt-6-luna` | [GPT-6 Luna (High)](https://artificialanalysis.ai/models/gpt-6-luna-high) | 21 | 0.0729 |
| 5 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Medium)](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 25 | 0.0918 |
| 6 | `gpt-6-luna` | [GPT-6 Luna (Max)](https://artificialanalysis.ai/models/gpt-6-luna) | 28 | 0.1500 |
| 7 | `gpt-6.1-sol` | [GPT-6.1 Sol (Low)](https://artificialanalysis.ai/models/gpt-6-1-sol-low) | 35 | 0.1600 |
| 8 | `gpt-6.1-sol` | [GPT-6.1 Sol (Medium)](https://artificialanalysis.ai/models/gpt-6-1-sol-medium) | 46 | 0.3600 |
| 9 | `gpt-6.1-sol` | [GPT-6.1 Sol (High)](https://artificialanalysis.ai/models/gpt-6-1-sol-high) | 50 | 0.5900 |
| 10 | `gpt-6.1-sol` | [GPT-6.1 Sol (Xhigh)](https://artificialanalysis.ai/models/gpt-6-1-sol-xhigh) | 52 | 0.7600 |
| 11 | `gpt-6.1-sol` | [GPT-6.1 Sol (Max)](https://artificialanalysis.ai/models/gpt-6-1-sol) | 55 | 1.2700 |
| 12 | `claude-fable-5-2` | [Claude Fable 5.2 (Medium, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-medium) | 56 | 3.8000 |
| 13 | `claude-opus-5-5` | [Claude Opus 5.5 (Xhigh, Default Fallback)](https://artificialanalysis.ai/models/claude-opus-5-5-xhigh) | 58 | 6.0500 |
| 14 | `claude-fable-5-2` | [Claude Fable 5.2 (High, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-high) | 62 | 9.0800 |
| 15 | `claude-fable-5-2` | [Claude Fable 5.2 (Max, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2) | 65 | 26.5400 |

Not ranked: 31 missing score/cost; 7 unmatched identity/pricing; 1 unsupported effort.

## Privacy filter

No request-data training; US/EU hosting only. Unknown endpoints excluded. Reviewed 2026-11-10.
- Go: `beam-contributor`, `deepseek-v4-pro`, `deepseek-v4.1-flash`, `gemini-decision-1`, `gemini-embedding-2`, `glm-5.4`, `gpt-6-luna-decision`, `hy4-flash`, `iceman-contributor-free`, `jev-1.14`, `longcat-2.5`, `minimax-m4`, `muse-ember-1.1-free`, `muse-spark-1.2-contributor`, `muse-spark-1.3-contributor`, `qwen3-embedding-8b`, `qwen4-max`, `step-5`, `subq-savant-1.4-free`, `text-embedding-3-small`.
- Paid: `amazon-ergo-1.0`, `bge-m3`, `big-pickle`, `codestral-embed`, `cohere-embed-v5-fast`, `cohere-embed-v5-pro`, `deepseek-v4.1-flash-ultra-fast`, `flint-v1.1-free`, `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-decision-1`, `gemini-embedding-001`, `gemini-embedding-2`, `gemini-nano-banana-2.1`, `gemini-nano-banana-3`, `gemini-omni-1.2-flash`, `gpt-6-luna-decision`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-image-2.5-sunburst`, `gpt-live-1`, `gpt-live-1.1`, `gpt-transcribe`, `grok-imagine-image-2.0`, `grok-imagine-video-1.5`, `grok-imagine-video-1.5-lite`, `grok-voice-transcribe-2.0`, `hy4-flash-free`, `iceman-free`, `jev-1.13`, `jev-1.13-free`, `jev-1.14`, `kimi-k3.1-pro`, `mimo-v2.6-flash-free`, `mistral-embed`, `muse-ember-1.1-free`, `nemotron-3.5-lightning-free`, `nemotron-3.5-super-vl-free`, `qwen3-embedding-8b`, `qwen3.8-omni-flash`, `seaglass-alpha-free`, `seedance-2.5`, `seedance-2.5-flash`, `subq-savant-1.4-free`, `text-embedding-3-large`, `text-embedding-3-small`, `veo-3.1`, `veo-3.1-fast`, `voyage-4`, `voyage-code-4`.
Policy sources: [Go](https://opencode.ai/docs/console/go#privacy) · [Paid](https://opencode.ai/docs/console/models#privacy).

## Special pricing

OpenCode input/output $ per million tokens; does not alter AA $/task.

| Model | Available on | Catalog rates | Regular rates / condition |
|---|---|---:|---|
| `claude-fable-5` | Paid | $10/$50 | ×{'text': 0.5} under catalog conditions |
| `claude-fable-5-1` | Paid | $10/$50 | ×{'text': 0.5} under catalog conditions |
| `claude-fable-5-2` | Paid | $8/$40 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `claude-haiku-4-5` | Paid | $1/$5 | ×{'text': 0.5} under catalog conditions |
| `claude-haiku-5-5` | Paid | $0.1/$0.5 | ×{'text': 0.5} under catalog conditions |
| `claude-opus-4-5` | Paid | $5/$25 | ×{'text': 0.5} under catalog conditions |
| `claude-opus-4-6` | Paid | $5/$25 | ×{'text': 0.5} under catalog conditions |
| `claude-opus-4-7` | Paid | $5/$25 | ×{'text': 0.5} under catalog conditions |
| `claude-opus-4-8` | Paid | $5/$25 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `claude-opus-5` | Paid | $5/$25 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `claude-opus-5-5` | Paid | $4/$20 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `claude-sonnet-4-6` | Paid | $3/$15 | ×{'text': 0.5} under catalog conditions |
| `claude-sonnet-5` | Paid | $2/$10 | ×{'text': 0.5} under catalog conditions |
| `claude-sonnet-5-5` | Paid | $2/$10 | ×{'text': 0.5} under catalog conditions |
| `gemini-3.5-flash-lite` | Paid | $0.3/$2.5 | ×{'text': {'input': {'price': 0.5, 'cache': {'read': 0.5}}, 'output': 0.5}} under catalog conditions |
| `gemini-3.6-flash` | Paid | $0.75/$3.75 | ×2 under catalog conditions; ×{'text': {'input': {'price': 0.5, 'cache': {'read': 0.5}}, 'output': 0.5}, 'audio': {'input': {'price': 0.5, 'cache': {'read': 0.5}}}} under catalog conditions |
| `gemini-3.7-flash` | Paid | $0.75/$3.75 | $1.5/$7.5 from 2027-01-01 |
| `gemini-3.8-flash` | Paid | $0.75/$3.75 | ×2 under catalog conditions; ×{'text': {'input': {'price': 0.5, 'cache': {'read': 0.5}}, 'output': 0.5}, 'audio': {'input': {'price': 0.5, 'cache': {'read': 0.5}}}} under catalog conditions |
| `gemini-4-argon` | Paid | $4/$20 | ×0.5 under catalog conditions; ×{'text': 0.5, 'audio': 0.5} under catalog conditions |
| `gpt-5` | Paid | $1.07/$8.5 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5-nano` | Paid | $0.05/$0.4 | ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.1` | Paid | $1.07/$8.5 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.2` | Paid | $1.75/$14 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.4` | Paid | $2.5/$15 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.4-mini` | Paid | $0.75/$4.5 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.4-nano` | Paid | $0.2/$1.25 | ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.4-pro` | Paid | $30/$180 | ×{'text': 0.5} under catalog conditions |
| `gpt-5.5` | Paid | $5/$30 | ×{'text': 2.5} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.5-pro` | Paid | $30/$180 | ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.6-luna` | Paid | $0.2/$1.2 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.6-sol` | Paid | $4/$20 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-5.6-terra` | Paid | $2/$12 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-6-astra` | Paid | $10/$50 | ×{'text': 2} under catalog conditions; ×{'text': 6} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-6-luna` | Paid | $0.1/$0.5 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-6-sol` | Paid | $2/$10 | ×{'text': 2} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `gpt-6.1-sol` | Paid | $2/$10 | ×{'text': 2} under catalog conditions; ×{'text': 6} under catalog conditions; ×{'text': 0.5} under catalog conditions; ×{'text': 0.5} under catalog conditions |
| `grok-4.5` | Paid | $2/$6 | ×{'text': 0.8} under catalog conditions |
| `grok-4.6` | Paid | $2/$6 | ×{'text': 0.8} under catalog conditions |
| `grok-4.7` | Paid | $2/$6 | ×{'text': 0.8} under catalog conditions |

Free endpoints excluded: 1 Paid.

Sources: [Artificial Analysis](https://artificialanalysis.ai/) · [Go catalog](https://opencode.ai/inference/go/v1/models) · [Paid catalog](https://opencode.ai/inference/v1/models), authenticated: workspace-enabled models only.
