# Embedded AI Engineering Workbench

A ChatGPT-style multi-agent workspace for embedded engineers, electronics design, VLSI/RTL and PLC automation.

## Specialist domains
- Embedded firmware: MCU selection, drivers, RTOS tasks, interfaces and debugging.
- VLSI / RTL: Verilog/SystemVerilog drafts, testbench plans, synthesis and timing-review checklists.
- Electronics / PCB: power-tree planning, component/BOM drafts, schematic and layout reviews.
- PLC automation: IEC 61131-3 Structured Text, ladder-logic plans, I/O maps, sequences, alarms and interlocks.
- Verification: test plans, edge cases, simulation steps and traceability.

## Architecture
```mermaid
flowchart TB
 U[Engineer] --> GUI[Workbench GUI]
 GUI --> API[FastAPI]
 API --> O[Agent Orchestrator]
 O --> E[Embedded Agent]
 O --> V[VLSI RTL Agent]
 O --> P[PCB Electronics Agent]
 O --> L[PLC Agent]
 O --> T[Verification Agent]
 E --> X[Tool Adapters]
 V --> X
 P --> X
 L --> X
 T --> X
 X --> Y[Yosys / Icarus / Verilator]
 X --> K[KiCad / ngspice]
 X --> Q[OpenPLC]
```

## Run locally
Python 3.11+:
```bash
cd embedded-ai
python -m venv .venv
# Activate environment
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000.

## Current status
This is an MVP scaffold with a browser GUI, FastAPI backend and deterministic specialist templates. It is not yet connected to a live LLM. Add a provider adapter and secret configuration before calling it a ChatGPT-like production agent.

## Engineering safety
Generated firmware, RTL, PCB and PLC logic are drafts. Require expert review, simulation, hardware-in-the-loop tests and documented release approval. Never connect this assistant directly to live machinery, safety PLCs, actuators, production programming interfaces or chip fabrication/sign-off flows. Never bypass emergency stops, guards or protection interlocks.

See docs/ROADMAP.md and docs/AGENT_DESIGN.md.
