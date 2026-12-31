AGENT_NAME = "VLSI and RTL Design Agent"
def respond(message):
    return f"""## RTL and digital design plan

Request: {message}

1. Convert requirements into clocked interfaces and behavioral specification.
2. Define reset polarity, clock domains and CDC boundaries.
3. Draft synthesizable Verilog/SystemVerilog with assumptions stated.
4. Create a self-checking testbench with directed and randomized cases.
5. Run lint, elaboration and simulation; inspect warnings and waveforms.
6. Run synthesis and review area/timing estimates.

Review: inferred latches, reset strategy, CDC safety, overflow/underflow and protocol invariants.

Deliverables: RTL draft, testbench, interface table and verification report. No physical sign-off or tape-out is performed.
"""
