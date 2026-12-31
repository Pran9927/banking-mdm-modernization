from app.agents import embedded, rtl, pcb, plc, verification

AGENTS = {"embedded": embedded, "vlsi": rtl, "electronics": pcb, "plc": plc, "verification": verification}
KEYWORDS = {
 "vlsi": ("verilog", "systemverilog", "rtl", "asic", "fpga", "synthesis", "timing"),
 "electronics": ("pcb", "schematic", "bom", "resistor", "capacitor", "power supply", "spice"),
 "plc": ("plc", "ladder", "structured text", "iec 61131", "motor", "conveyor", "hmi"),
 "verification": ("testbench", "verification", "test plan", "coverage", "simulation", "debug"),
 "embedded": ("firmware", "microcontroller", "mcu", "rtos", "i2c", "spi", "uart", "can bus")
}

def detect_domain(message):
    text = message.lower()
    scores = {key: sum(term in text for term in terms) for key, terms in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "embedded"

def route_request(message, domain="auto"):
    selected = detect_domain(message) if domain == "auto" else domain
    if selected not in AGENTS:
        selected = "embedded"
    agent = AGENTS[selected]
    return {"agent": agent.AGENT_NAME, "domain": selected, "response": agent.respond(message),
            "validation_note": "Engineering draft only. Review and validate with qualified engineers and domain tools before use."}
