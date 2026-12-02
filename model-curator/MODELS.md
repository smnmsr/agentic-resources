# OpenCode model frontiers

**AA Intelligence Index v5.0 · 2026-12-02 · 161 scored configurations**

Higher score, lower AA $/task is better. Each row is a non-dominated model/effort combination.
Point numbers match table rows. Both plots share numeric axes; task cost is logarithmic.
AA benchmark-task cost is a proxy—not your OpenCode bill or Go allowance usage. API version excludes patch numbers. [Methodology](README.md).

## Go frontier

**13/35 endpoints matched · 25 configurations · 12 frontier points**

![Go Pareto plot](plots/go.svg)

### Curated picks

Score bands: Small <25, Medium <40, Strong ≥40 (lower bounds inclusive). Log-cost upper hull within each band; largest slope drop per band. Candidates less than 3 score points apart keep the cheaper one. Empty bands are omitted; endpoint fallback uses the highest score. These are selection heuristics, not measured score uncertainty.

| Tier | Plot # | AA configuration | Score | AA $/task |
|---|---:|---|---:|---:|
| Small | 5 | Claude Haiku 5.5 (Medium) | 24.6 | 0.0918 |
| Medium | 9 | Claude Haiku 5.5 (Xhigh) | 34.6 | 0.2484 |
| Strong | 12 | Gemini 4 Argon (High) | 50.5 | 7.0616 |

### Full frontier

| # | OpenCode model | AA configuration | Score | AA $/task |
|---:|---|---|---:|---:|
| 1 | `gpt-6-luna` | [GPT-6 Luna (Low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | 9.7 | 0.0051 |
| 2 | `gpt-6-luna` | [GPT-6 Luna (Medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 18.5 | 0.0422 |
| 3 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Low)](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 18.6 | 0.0438 |
| 4 | `gpt-6-luna` | [GPT-6 Luna (High)](https://artificialanalysis.ai/models/gpt-6-luna-high) | 21.5 | 0.0729 |
| 5 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Medium)](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 24.6 | 0.0918 |
| 6 | `mimo-v2.6-flash` | [MiMo-V2.6-Flash](https://artificialanalysis.ai/models/mimo-v2-6-flash) | 26.8 | 0.1285 |
| 7 | `gpt-6-luna` | [GPT-6 Luna (Max)](https://artificialanalysis.ai/models/gpt-6-luna) | 27.9 | 0.1520 |
| 8 | `claude-haiku-5-5` | [Claude Haiku 5.5 (High)](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 30 | 0.1586 |
| 9 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Xhigh)](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 34.6 | 0.2484 |
| 10 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Max)](https://artificialanalysis.ai/models/claude-haiku-5-5) | 36.5 | 0.4110 |
| 11 | `kimi-k3.1-pro` | [Kimi K3.1 Pro](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 46.6 | 3.6812 |
| 12 | `gemini-4-argon` | [Gemini 4 Argon (High)](https://artificialanalysis.ai/models/gemini-4-argon) | 50.5 | 7.0616 |

Not ranked: 2 missing score/cost; 3 unmatched identity/pricing; 1 unsupported effort.

## Paid frontier

**26/108 endpoints matched · 66 configurations · 19 frontier points**

![Paid Pareto plot](plots/paid.svg)

### Curated picks

Score bands: Small <25, Medium <40, Strong <55, Flagship ≥55 (lower bounds inclusive). Log-cost upper hull within each band; largest slope drop per band. Candidates less than 3 score points apart keep the cheaper one. Empty bands are omitted; endpoint fallback uses the highest score. These are selection heuristics, not measured score uncertainty.

| Tier | Plot # | AA configuration | Score | AA $/task |
|---|---:|---|---:|---:|
| Small | 5 | Claude Haiku 5.5 (Medium) | 24.6 | 0.0918 |
| Medium | 8 | GPT-6.1 Sol (Low) | 34.8 | 0.1615 |
| Strong | 11 | GPT-6.1 Sol (Xhigh) | 52.4 | 0.7640 |
| Flagship | 17 | Claude Fable 5.2 (High, Default Fallback) | 61.9 | 9.0784 |

### Full frontier

| # | OpenCode model | AA configuration | Score | AA $/task |
|---:|---|---|---:|---:|
| 1 | `gpt-6-luna` | [GPT-6 Luna (Low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | 9.7 | 0.0051 |
| 2 | `gpt-6-luna` | [GPT-6 Luna (Medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 18.5 | 0.0422 |
| 3 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Low)](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 18.6 | 0.0438 |
| 4 | `gpt-6-luna` | [GPT-6 Luna (High)](https://artificialanalysis.ai/models/gpt-6-luna-high) | 21.5 | 0.0729 |
| 5 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Medium)](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 24.6 | 0.0918 |
| 6 | `gpt-6-luna` | [GPT-6 Luna (Max)](https://artificialanalysis.ai/models/gpt-6-luna) | 27.9 | 0.1520 |
| 7 | `claude-haiku-5-5` | [Claude Haiku 5.5 (High)](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 30 | 0.1586 |
| 8 | `gpt-6.1-sol` | [GPT-6.1 Sol (Low)](https://artificialanalysis.ai/models/gpt-6-1-sol-low) | 34.8 | 0.1615 |
| 9 | `gpt-6.1-sol` | [GPT-6.1 Sol (Medium)](https://artificialanalysis.ai/models/gpt-6-1-sol-medium) | 46.3 | 0.3594 |
| 10 | `gpt-6.1-sol` | [GPT-6.1 Sol (High)](https://artificialanalysis.ai/models/gpt-6-1-sol-high) | 50.3 | 0.5910 |
| 11 | `gpt-6.1-sol` | [GPT-6.1 Sol (Xhigh)](https://artificialanalysis.ai/models/gpt-6-1-sol-xhigh) | 52.4 | 0.7640 |
| 12 | `gpt-6.1-sol` | [GPT-6.1 Sol (Max)](https://artificialanalysis.ai/models/gpt-6-1-sol) | 54.7 | 1.2721 |
| 13 | `gpt-6-astra` | [GPT-6 Astra (High)](https://artificialanalysis.ai/models/gpt-6-astra-high) | 54.9 | 3.2386 |
| 14 | `gpt-6-astra` | [GPT-6 Astra (Xhigh)](https://artificialanalysis.ai/models/gpt-6-astra-xhigh) | 55.4 | 3.6589 |
| 15 | `claude-fable-5-2` | [Claude Fable 5.2 (Medium, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-medium) | 56.3 | 3.8026 |
| 16 | `claude-opus-5-5` | [Claude Opus 5.5 (Xhigh, Default Fallback)](https://artificialanalysis.ai/models/claude-opus-5-5-xhigh) | 57.5 | 6.0472 |
| 17 | `claude-fable-5-2` | [Claude Fable 5.2 (High, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-high) | 61.9 | 9.0784 |
| 18 | `claude-fable-5-2` | [Claude Fable 5.2 (Xhigh, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-xhigh) | 62.2 | 14.8286 |
| 19 | `claude-fable-5-2` | [Claude Fable 5.2 (Max, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2) | 64.8 | 26.5386 |

Not ranked: 31 missing score/cost; 8 unmatched identity/pricing; 1 unsupported effort.

## Privacy filter

No request-data training; US/EU hosting only. Unknown endpoints excluded. Reviewed 2026-11-10.
- Go: `beam-contributor`, `deepseek-v4-pro`, `deepseek-v4.1-flash`, `gemini-decision-1`, `gemini-embedding-2`, `gpt-6-luna-decision`, `hy4-flash`, `iceman-contributor-free`, `jev-1.14`, `longcat-2.5`, `muse-spark-1.2-contributor`, `muse-spark-1.3-contributor`, `qwen3-embedding-8b`, `qwen4-max`, `step-5`, `text-embedding-3-small`.
- Paid: `bge-m3`, `big-pickle`, `codestral-embed`, `cohere-embed-v5-fast`, `cohere-embed-v5-pro`, `flint-40b-free`, `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-decision-1`, `gemini-embedding-001`, `gemini-embedding-2`, `gemini-nano-banana-2.1`, `gemini-omni-1.2-flash`, `gpt-6-luna-decision`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-image-2.5-sunburst`, `gpt-live-1`, `gpt-live-1.1`, `gpt-transcribe`, `grok-imagine-image-2.0`, `grok-imagine-video-1.5`, `grok-imagine-video-1.5-lite`, `grok-voice-transcribe-2.0`, `hy4-flash-free`, `iceman-free`, `jev-1.13`, `jev-1.13-free`, `jev-1.14`, `kimi-k3.1-pro`, `mimo-v2.6-flash-free`, `mistral-embed`, `nemotron-3.5-lightning-free`, `nemotron-3.5-super-vl-free`, `qwen3-embedding-8b`, `seaglass-alpha-free`, `text-embedding-3-large`, `text-embedding-3-small`, `voyage-4`, `voyage-code-4`.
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
