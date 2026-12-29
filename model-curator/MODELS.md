# OpenCode model frontiers

**AA Intelligence Index v5.1 · 2026-12-29 · 118 scored configurations**

Higher score, lower AA $/task is better. Each row is a non-dominated model/effort combination.
Point numbers match table rows. Both plots share numeric axes; task cost is logarithmic.
AA benchmark-task cost is a proxy—not your OpenCode bill or Go allowance usage. API version excludes patch numbers. [Methodology](README.md).

## Go frontier

**6/42 endpoints matched · 16 configurations · 9 frontier points**

![Go Pareto plot](plots/go.svg)

### Curated picks

Score bands: Nano <15, Small <25, Medium <40, Strong ≥40 (lower bounds inclusive). Log-cost upper hull within each band; largest slope drop per band. Candidates less than 3 score points apart keep the cheaper one. Empty bands are omitted; endpoint fallback uses the highest score. These are selection heuristics, not measured score uncertainty.

| Tier | Plot # | AA configuration | Score | AA $/task |
|---|---:|---|---:|---:|
| Nano | 1 | GPT-6 Luna (Low) | 9 | 0.0048 |
| Small | 5 | GPT-6 Luna (Max) | 24 | 0.2700 |
| Medium | 8 | Claude Haiku 5.5 (Max) | 34 | 2.2800 |
| Strong | 9 | Kimi K3.1 Pro (Max) | 43 | 4.5500 |

### Full frontier

| # | OpenCode model | AA configuration | Score | AA $/task |
|---:|---|---|---:|---:|
| 1 | `gpt-6-luna` | [GPT-6 Luna (Low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | 9 | 0.0048 |
| 2 | `gpt-6-luna` | [GPT-6 Luna (Medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 16 | 0.0524 |
| 3 | `gpt-6-luna` | [GPT-6 Luna (High)](https://artificialanalysis.ai/models/gpt-6-luna-high) | 19 | 0.1100 |
| 4 | `gpt-6-luna` | [GPT-6 Luna (Xhigh)](https://artificialanalysis.ai/models/gpt-6-luna-xhigh) | 21 | 0.1600 |
| 5 | `gpt-6-luna` | [GPT-6 Luna (Max)](https://artificialanalysis.ai/models/gpt-6-luna) | 24 | 0.2700 |
| 6 | `mimo-v2.6-pro` | [MiMo-V2.6-Pro](https://artificialanalysis.ai/models/mimo-v2-6-pro) | 27 | 0.3200 |
| 7 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Xhigh)](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 31 | 1.3300 |
| 8 | `claude-haiku-5-5` | [Claude Haiku 5.5 (Max)](https://artificialanalysis.ai/models/claude-haiku-5-5) | 34 | 2.2800 |
| 9 | `kimi-k3.1-pro` | [Kimi K3.1 Pro (Max)](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 43 | 4.5500 |

Not ranked: 9 missing score/cost; 2 unmatched identity/pricing.

## Paid frontier

**10/145 endpoints matched · 36 configurations · 15 frontier points**

![Paid Pareto plot](plots/paid.svg)

### Curated picks

Score bands: Nano <15, Small <25, Medium <40, Strong <55, Flagship ≥55 (lower bounds inclusive). Log-cost upper hull within each band; largest slope drop per band. Candidates less than 3 score points apart keep the cheaper one. Empty bands are omitted; endpoint fallback uses the highest score. These are selection heuristics, not measured score uncertainty.

| Tier | Plot # | AA configuration | Score | AA $/task |
|---|---:|---|---:|---:|
| Nano | 1 | GPT-6 Luna (Low) | 9 | 0.0048 |
| Small | 5 | GPT-6 Luna (Max) | 24 | 0.2700 |
| Medium | 7 | DeepSeek V4.1 Flash 1214 (Low) | 35 | 0.7700 |
| Strong | 12 | Claude Fable 5.2 (Medium, Default Fallback) | 54 | 4.5700 |
| Flagship | 15 | Claude Fable 5.2 (Max, Default Fallback) | 62 | 32.6700 |

### Full frontier

| # | OpenCode model | AA configuration | Score | AA $/task |
|---:|---|---|---:|---:|
| 1 | `gpt-6-luna` | [GPT-6 Luna (Low)](https://artificialanalysis.ai/models/gpt-6-luna-low) | 9 | 0.0048 |
| 2 | `gpt-6-luna` | [GPT-6 Luna (Medium)](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 16 | 0.0524 |
| 3 | `gpt-6-luna` | [GPT-6 Luna (High)](https://artificialanalysis.ai/models/gpt-6-luna-high) | 19 | 0.1100 |
| 4 | `gpt-6-luna` | [GPT-6 Luna (Xhigh)](https://artificialanalysis.ai/models/gpt-6-luna-xhigh) | 21 | 0.1600 |
| 5 | `gpt-6-luna` | [GPT-6 Luna (Max)](https://artificialanalysis.ai/models/gpt-6-luna) | 24 | 0.2700 |
| 6 | `deepseek-v4.1-flash` | [DeepSeek V4.1 Flash 1214 (Non-reasoning)](https://artificialanalysis.ai/models/deepseek-v4-1-flash-non-reasoning) | 25 | 0.7200 |
| 7 | `deepseek-v4.1-flash` | [DeepSeek V4.1 Flash 1214 (Low)](https://artificialanalysis.ai/models/deepseek-v4-1-flash-low) | 35 | 0.7700 |
| 8 | `deepseek-v4.1-flash` | [DeepSeek V4.1 Flash 1214 (High)](https://artificialanalysis.ai/models/deepseek-v4-1-flash-1214-high) | 37 | 1.1400 |
| 9 | `deepseek-v4.1-flash` | [DeepSeek V4.1 Flash 1214 (Max)](https://artificialanalysis.ai/models/deepseek-v4-1-flash) | 40 | 1.1700 |
| 10 | `claude-opus-5-5` | [Claude Opus 5.5 (Medium, Default Fallback)](https://artificialanalysis.ai/models/claude-opus-5-5-medium) | 45 | 2.9100 |
| 11 | `claude-fable-5-2` | [Claude Fable 5.2 (Low, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-low) | 51 | 3.7400 |
| 12 | `claude-fable-5-2` | [Claude Fable 5.2 (Medium, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-medium) | 54 | 4.5700 |
| 13 | `claude-fable-5-2` | [Claude Fable 5.2 (High, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-high) | 58 | 11.0000 |
| 14 | `claude-fable-5-2` | [Claude Fable 5.2 (Xhigh, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2-xhigh) | 59 | 18.2200 |
| 15 | `claude-fable-5-2` | [Claude Fable 5.2 (Max, Default Fallback)](https://artificialanalysis.ai/models/claude-fable-5-2) | 62 | 32.6700 |

Not ranked: 47 missing score/cost; 7 unmatched identity/pricing.

## Privacy filter

No request-data training; US/EU hosting only. Unknown endpoints excluded. Reviewed 2026-11-10.
- Go: `beam-contributor`, `deepseek-v4-pro`, `deepseek-v4.1-flash`, `deepseek-v4.1-flash-fast`, `gemini-decision-1`, `gemini-decision-2`, `gemini-embedding-2`, `glm-5.3-fast`, `glm-5.4`, `gpt-6-luna-decision`, `hy4-flash`, `iceman-contributor-free`, `jev-1.14`, `jev-1.16`, `kimi-k3.1-pro-fast`, `kimi-k3.2-flash`, `longcat-2.5`, `minimax-m4`, `muse-ember-1.1`, `qwen3-embedding-8b`, `qwen4-max`, `step-5`, `subq-savant-1.4`, `subq-savant-1.5`, `text-embedding-3-small`.
- Paid: `amazon-ergo-1.0`, `bge-m3`, `big-pickle`, `claude-opus-5-6`, `claude-sonnet-5-6`, `codestral-embed`, `cohere-embed-v5-fast`, `cohere-embed-v5-pro`, `deepseek-v4.1-flash-fast`, `deepseek-v4.1-flash-ultra-fast`, `flint-v1.1-free`, `gemini-3.8-flash-lite-tts`, `gemini-3.8-flash-tts`, `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-decision-1`, `gemini-decision-2`, `gemini-embedding-001`, `gemini-embedding-2`, `gemini-helium`, `gemini-nano-banana-2.1`, `gemini-nano-banana-3`, `gemini-omni-1.2-flash`, `gemini-transcribe-1`, `glm-5.3-fast`, `gpt-6-luna-decision`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.3-astra`, `gpt-image-2.5-sunburst`, `gpt-live-1`, `gpt-live-1.1`, `gpt-transcribe`, `grok-imagine-image-2.0`, `grok-imagine-video-1.5`, `grok-imagine-video-1.5-lite`, `grok-voice-transcribe-2.0`, `grok-voice-tts-1.0`, `hy4`, `hy4-flash-free`, `iceman-free`, `jev-1.13`, `jev-1.13-free`, `jev-1.14`, `jev-1.16`, `kimi-k3.1-pro`, `kimi-k3.1-pro-fast`, `kokoro-82m`, `mimo-v2.6-flash-free`, `minimax-h3-highspeed`, `minimax-h3-image`, `minimax-h3-lite`, `minimax-h3-video`, `minimax-m3.1-flash`, `mistral-embed`, `muse-ember-1.1`, `muse-ember-1.1-free`, `muse-image-2.0`, `muse-video-2.0`, `nemotron-3.5-lightning-free`, `nemotron-3.5-super-vl`, `nemotron-3.5-super-vl-free`, `qwen3-embedding-8b`, `qwen3.8-omni-flash`, `seedance-2.5`, `seedance-2.5-flash`, `seedream-5.5`, `sonic-3`, `text-embedding-3-large`, `text-embedding-3-small`, `veo-3.1`, `veo-3.1-fast`, `voxtral-mini-transcribe-3`, `voxtral-small-transcribe-3`, `voxtral-tts-3`, `voyage-4`, `voyage-code-4`, `whisper-large-v3`, `whisper-large-v3-turbo`.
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
