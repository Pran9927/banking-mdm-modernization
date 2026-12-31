# Agent Design

## Orchestrator
Accepts the engineer prompt, selects a specialist domain and returns structured results. The MVP uses keyword routing. A production design should add intent classification, an LLM provider adapter, conversation/project context and output schemas.

## Specialist agents
- Embedded firmware: MCU, peripherals, RTOS, boot, diagnostics.
- VLSI/RTL: specification, RTL, assertions, testbench, lint and synthesis review.
- Electronics/PCB: power, components, schematic, BOM, layout constraints.
- PLC automation: process sequence, I/O mapping, IEC 61131-3 logic, alarms and interlocks.
- Verification: traceability, simulation, coverage and evidence.

## Tool adapter requirements
Adapters should expose availability and version checks, pass arguments without shell interpolation, enforce timeouts, capture stdout/stderr, and save outputs to project workspaces. Never expose arbitrary shell execution to the model.
