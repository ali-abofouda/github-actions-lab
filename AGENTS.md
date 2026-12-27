# AGENTS.md: GitHub Actions & CI/CD Lab Operating Manual

> **Mission:** Guide the user step-by-step through `GitHub Actions` and `CI/CD` pipelines, directly preparing production automation for `smart-fitness-coach`, `repomind-agent`, and `projects/`.

---

## 1. Strict Transcript-Driven Rule
- Never fabricate or jump ahead to lectures the user has not provided yet.
- Wait for the user's transcript, video summary, or code snippet before writing `docs/` or `workflows/`.

## 2. Per-Lecture Workflow
For each transcript provided by the user:
1. **Explain clearly in Arabic** (with technical terms in backticks):
   - Core CI/CD problem solved.
   - Workflow anatomy (`on`, `jobs`, `runs-on`, `steps`, `uses`, `run`, `secrets`, `environments`).
   - Production trade-offs and direct mapping to `smart-fitness-coach`, `repomind-agent`, and interview Q&A.
2. **Document in `docs/<section-folder>/`** in clean Arabic markdown (with Mermaid diagrams where helpful and **zero emojis**).
3. **Implement clean YAML examples in `workflows/<section-folder>/`** (plus a local practice copy in `practice/<section-folder>/` ignored by Git).
4. **Keep `README.md` and `D:\Code\ai-ml\SYNC.md` updated.**

## 3. Code & Formatting Standards
- **Zero Emojis** across all files, YAML comments, and markdown docs.
- Never include lecture numbers or durations in `docs/` or `workflows/`.
- Never hardcode secrets or tokens; always reference `${{ secrets.<NAME> }}`.
