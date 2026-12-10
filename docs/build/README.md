# Rebuilding the diagram

1. `node archify/bin/archify.mjs finalize architecture ../career-partner-architecture.spec.json out.html --quality showcase`
2. `python3 live_default.py out.html`: opens in Live by default, the Still choice is remembered, and the OS "reduce motion" setting no longer locks the button.
3. `python3 signal_inject.py out.html`: one small dot travels along each arrow, with no box glow. Still pauses and hides the dots.
