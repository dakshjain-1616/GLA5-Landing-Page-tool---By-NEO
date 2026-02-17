<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f62fe,100:7c3aed&height=180&section=header&text=Ship-It&fontSize=56&fontColor=ffffff&fontAlignY=35&desc=Autonomous%20Landing%20Page%20Generator%20%7C%20Built%20by%20NEO%2C%20an%20autonomous%20ML%20agent&descAlignY=57&descSize=14" width="100%"/>

[![Version](https://img.shields.io/badge/version-2.0.0-0f62fe.svg)](https://github.com/dakshjain-1616/GLA5-Landing-Page-tool---By-NEO)
[![Python](https://img.shields.io/badge/python-3.8+-7c3aed.svg)](https://www.python.org/downloads/)
[![CUDA](https://img.shields.io/badge/CUDA-11.8+-76b900.svg)](https://developer.nvidia.com/cuda-toolkit)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Built by NEO](https://img.shields.io/badge/built%20by-NEO-0f62fe.svg)](https://heyneo.so/)

> This project was written autonomously by [**NEO**](https://heyneo.so/) — an ML agent that plans, codes, and ships software end-to-end without human intervention.

</div>

---

Ship-It is an interactive CLI that generates production-ready landing pages using **GLA5** (Generative Language Architecture 5), a GPU-accelerated transformer engine. Parallel agents handle research, design, copy, QA, and deployment — delivering a complete, deployable `index.html` with a live browser preview.

---

## Features

- **GLA5 GPU Engine** — Real CUDA inference with VRAM allocation and live utilization stats
- **Multi-Agent Orchestration** — Research, Design, Copy, Builder, QA, and Deploy agents in parallel
- **Live Preview** — Auto-starts at `localhost:8080` with hot-reload
- **Interactive Finetuning** — Edit any section (hero, features, CTA, terminal) without full regeneration
- **Single-File Output** — Self-contained `index.html`, no build step, deploys anywhere

---

## Prerequisites

- Python 3.8+
- NVIDIA GPU, CUDA 11.8+ (4 GB VRAM min; RTX A6000 recommended)
- PyTorch with CUDA support

---

## Installation

```bash
git clone https://github.com/dakshjain-1616/GLA5-Landing-Page-tool---By-NEO
cd GLA5-Landing-Page-tool---By-NEO

python3 -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate

pip install torch --index-url https://download.pytorch.org/whl/cu118

# Verify GPU
python3 -c "import torch; print(torch.cuda.get_device_name(0))"
```

---

## Usage

```bash
source venv/bin/activate
python3 ship_it.py
```

You'll be prompted for **Product Name · Tagline · Description · Hero Headline**, then Ship-It:

1. Loads GLA5 on GPU (~5.4 GB VRAM)
2. Runs Phase 1 agents in parallel (GPU-accelerated copy generation)
3. Assembles, QA-validates, and writes `index.html`
4. Starts live preview at `http://localhost:8080`
5. Drops into the iteration menu

---

## Workflow

```
Phase 1 (Parallel + GPU)
  ├── RESEARCH_AGENT   — market positioning
  ├── DESIGN_AGENT     — color, typography, layout
  └── COPY_AGENT       — GLA5 transformer inference
         ↓
Phase 2 — BUILDER_AGENT assembles HTML
         ↓
Phase 3 — QA_AGENT (design, responsiveness, copy,
          animation, a11y, performance, SEO, terminal)
         ↓
Phase 4 — DEPLOY_AGENT writes index.html
```

---

## GLA5 Model Sizes

| Config | Hidden Dim | Layers | VRAM | Default |
|--------|-----------|--------|------|---------|
| Small  | 1,024 | 12 | ~512 MB | — |
| Medium | 2,048 | 24 | ~1 GB | ✅ |
| Large  | 4,096 | 32 | ~2 GB | — |

Change in `gla5_interface.py`: `GLA5Model(model_size="large")`

---

## Iteration Menu

```
[1-7]      Update headline, name, tagline, description, CTA, config
[gpu]      Live VRAM + GPU utilization stats
[finetune] Edit specific sections
[q]        Quit
```

---

## Output Files

| File | Description |
|------|-------------|
| `index.html` | Self-contained landing page (~30–35 KB) |
| `project_config.json` | Config for regeneration |
| `audit_report.json` | QA results |

Deployable via Netlify, Vercel, GitHub Pages, S3, or Cloudflare Pages.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| CUDA not found | `nvidia-smi` then reinstall PyTorch with `--index-url .../cu118` |
| Out of memory | Set `model_size="small"` in `gla5_interface.py` |
| Port in use | Ship-It auto-tries 8081–8083, 9000 |
| No GPU | Falls back to template generation automatically |

---

## Project Structure

```
GLA5-Landing-Page-tool/
├── ship_it.py              # CLI entrypoint
├── gla5_interface.py       # GLA5 GPU model
├── generator_templates.py  # HTML template engine
├── qa_audit.py             # QA validation
├── index.html              # Generated output
└── data/                   # Design reference assets
```

---

## Contributing

PRs welcome — especially for: additional sections, light mode, template library, GLA5 quantization, multi-GPU support.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7c3aed,100:0f62fe&height=100&section=footer" width="100%"/>

**Built autonomously by [NEO](https://heyneo.so/) · an autonomous ML agent that ships production code**

[![NEO](https://img.shields.io/badge/🤖%20Built%20by-NEO-0f62fe?style=for-the-badge)](https://heyneo.so/)

*Issues → [GitHub Issue Tracker](https://github.com/dakshjain-1616/GLA5-Landing-Page-tool---By-NEO/issues)*

</div>
