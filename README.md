[![Livive](docs/assets/livive-banner.png)](https://www.livive.net/)

# Compiled Domain Expertise (CDE)

An architectural specification for the **Quantized Semantic Bottleneck Architecture (QSBA)** and **Domain Instruction Sets (DIS)**—decoupling build-time semantic extraction from deterministic, CPU-executable runtime inference.

- **Build Time:** Frontier models operate offline as an empirical knowledge compiler to explore a closed domain, extract candidate reasoning structures, and surface inferential dependencies.
- **Runtime:** Only surviving, empirically validated structures execute as a static, integer-only **Domain Instruction Set (DIS)** without an active language model.

## Documentation

- [Compiled Domain Expertise — Draft v1.1 (PDF)](docs/Compiled-Domain-Expertise-Draft-v1.1.pdf) — Published v1.1 draft manuscript.
- [Full Architectural Specification](docs/specification.md) — Complete CDE, EKC, QSBA, and DIS specification.
- [Bounded Arithmetic Universe](docs/cde_bounded_arithmetic_universe.md)
- [Compilation Is Not Generalization](docs/compilation_is_not_generalization.md)
- [Reflections: Steward & CDE](docs/reflections_steward_cde.md)
- [Set Theory Refresher](docs/set_theory_refresher.md)
- [Dialogues](dialogues/) & [Domain Workbenches](domains/)

## Quickstart

```bash
# Install pinned dependencies (Python 3.11 via uv)
make install

# Run the test suite
make test

# Build the container image
make build-docker
```

Run settings are stored in [`config/default.toml`](config/default.toml).

## Repository Layout

```text
.
├── .github/workflows/ci.yml  # CI pipeline running pytest
├── config/default.toml       # Default run configuration
├── dialogues/                # EKC & model session dialogues
├── docker/                   # Dockerfile and compose.yaml
├── docs/                     # Full specification, papers, and assets
├── domains/                  # Domain workbenches (e.g. algebra)
├── pptx/                     # Presentation decks and build scripts
├── tests/                    # Repository & configuration tests
├── Makefile                  # Common install, test, and Docker targets
└── pyproject.toml            # Pinned Python 3.11 project & dependencies
```

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/cde)](https://getaiatlas.com/projects/jpeckenpaugh/cde)
