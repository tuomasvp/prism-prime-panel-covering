# AI usage and provenance

Tuomas Peronvuo directed the research. The text is primarily AI-generated. A human has checked and understood some parts of the contribution. OpenAI Astra 6.3 and Google Gemini assisted with proof exploration, derivations for the companion manuscripts, analytical checks, C++ and Python replay scripts, and LaTeX drafting. OpenAI Codex assisted with publication editing, checking references against the companion manuscripts and replaying the supplied computations. The finite computations check identities and examples. The asymptotic proofs await independent review.

## Verification scope

All five replay suites completed with assertions enabled. The arithmetic covering, barrier, frontiers and odds suites reproduced their archived output byte for byte. On macOS, two quadrature error estimates in the transport log differed from the archive by less than 2 × 10⁻¹⁷ in absolute value. Both remained within their diagnostic bounds. The archived reference log is preserved.

The SHA-256 manifest records file integrity. Mathematical claims, hypotheses, and the remaining open question are described in the [paper](hexagon_upload/main.tex) and [companion notes](manuscripts/).
