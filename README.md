<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# cde

An architectural specification for compiling bounded expert reasoning into a
static, integer-only **Domain Instruction Set (DIS)** that runs deterministically
on a CPU without an active language model.

[![CI](https://github.com/jpeckenpaugh/cde/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/cde/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](#license)

**▶ [View the Livive project page](https://www.livive.net/p/cde/)** — visual
overview of the CDE thesis, the QSBA hourglass, and the DIS runtime target.

## What it is

- **Compilation, not generation.** CDE treats bounded domain competence as a
  build-time compilation target: frontier models explore a closed domain,
  propose reasoning structures, and surface inferential dependencies offline.
- **Five-tier taxonomy.** Theory (CDE) → method (Empirical Knowledge
  Compilation, EKC) → architecture (QSBA) → artifact (DIS) → reference
  instance (QSBC, demonstrated on the C3PA corpus).
- **Hourglass runtime.** Continuous language interfaces exist only at the
  build-time edges; the deployed waist is a discrete, language-agnostic core of
  integer opcodes and relational dependency graphs.
- **Deterministic and auditable.** The DIS target is sub-megabyte,
  integer-only, and CPU-executable, with exact attribution, loud syntax checks,
  and microsecond inference instead of runtime neural sampling.
- **Specification plus working surfaces.** The v1.1 manuscript and full
  specification ship alongside a bounded-arithmetic reference and a local
  FastAPI + React workbench for ingesting, reviewing, and exporting algebra
  samples.

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and Python 3.11.

```sh
make install       # uv sync — install pinned dependencies
make test          # run the config and repository-structure test suite
make build-docker  # build the cde:latest container image
```

The algebra EKC workbench is a separate app (Python 3.12 + Node):

```sh
cd domains/algebra/workbench
./install.sh       # create venv, install backend/frontend deps, build React SPA
./run.sh           # API on :8000, Vite dev server on :5173
```

## Documentation

| Doc | Contents |
| --- | --- |
| [Compiled Domain Expertise — Draft v1.1 (PDF)](docs/Compiled-Domain-Expertise-Draft-v1.1.pdf) | Published v1.1 manuscript: thesis, EKC pipeline, QSBA topology, DIS format |
| [Full architectural specification](docs/specification.md) | Complete CDE, EKC, QSBA, and DIS specification with the five-tier taxonomy |
| [Bounded arithmetic universe](docs/cde_bounded_arithmetic_universe.md) | Executable toy domain: accepted inputs, producible outputs, licensed reasoning paths |
| [Compilation is not generalization](docs/compilation_is_not_generalization.md) | Boundary document separating CDE compilation from ML generalization |
| [Reflections: Steward on CDE](docs/reflections_steward_cde.md) | A model's reflection on the CDE thesis (not a spec amendment) |
| [Set theory refresher](docs/set_theory_refresher.md) | Set-theoretic background for the bounded-domain construction ([HTML](docs/set_theory_refresher.html)) |
| [Epistemic failure analysis (PDF)](docs/experiment_Epistemic_Failure_Analysis_of_3_Frontier_Models.pdf) | Noise-injection stress test across three frontier models |
| [EKC dialogues](dialogues/) | Session transcripts demonstrating the empirical knowledge compilation process |
| [Algebra workbench](domains/algebra/) | EKC concept, ingestion controls, and the FastAPI + React implementation |

## Project layout

```text
config/     default run configuration (project paths, active domain)
dialogues/  EKC and model session transcripts
docker/     Python 3.11 image and compose service
docs/       specification, papers, notes, and banner asset
domains/    algebra EKC workbench (FastAPI + React) and source corpus
pptx/       presentation decks and build scripts (experimental)
tests/      config and repository-structure tests
Makefile    install, test, and Docker targets
pyproject.toml  pinned Python 3.11 project and dependencies
```

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for the
full text.

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/cde)](https://getaiatlas.com/projects/jpeckenpaugh/cde)
