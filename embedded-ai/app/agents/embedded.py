AGENT_NAME = "Embedded Firmware Agent"
def respond(message):
    return f"""## Firmware engineering plan

Request: {message}

1. Capture MCU/SoC, clock, memory, power, temperature and interface constraints.
2. Define firmware modules, drivers, state machines and error handling.
3. Specify UART, SPI, I2C, CAN or Ethernet communication contracts.
4. Define timing budgets, watchdog, boot/update path and diagnostics.
5. Prepare unit, integration, fault-injection and hardware-in-the-loop tests.

Deliverables: architecture, pin/peripheral allocation, RTOS task table where applicable, interface specification and test matrix.

This is a planning draft, not compiled or hardware-tested firmware.
"""
