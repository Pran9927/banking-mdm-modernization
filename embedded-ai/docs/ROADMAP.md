# Product Roadmap

## Phase 1 — engineering copilot
- [x] Domain router and five starter agents
- [x] Browser GUI and FastAPI service
- [ ] Provider-backed LLM and conversation memory
- [ ] Structured outputs and project workspaces

## Phase 2 — design generation
- [ ] MCU firmware project scaffolds
- [ ] Verilog/SystemVerilog and testbench generation
- [ ] PLC Structured Text and ladder design exports
- [ ] PCB block diagrams, BOM drafts and KiCad project export
- [ ] Requirements-to-design traceability

## Phase 3 — tool integration
- [ ] Yosys, Icarus Verilog and Verilator adapters
- [ ] KiCad ERC/DRC and ngspice adapters
- [ ] OpenPLC simulation adapter
- [ ] Waveform, schematic and report viewers
- [ ] Reproducible tool-run evidence

## Phase 4 — visual engineering platform
- [ ] Block-diagram and state-machine editor
- [ ] Pinout, timing, I/O map and BOM visual editors
- [ ] Multi-agent design review and change-impact analysis
- [ ] Team workspaces, roles and audit trail

Release gates: no live PLC write, safety-system modification, firmware flashing, fabrication release or chip sign-off without expert review, explicit approval and validated tool evidence.
