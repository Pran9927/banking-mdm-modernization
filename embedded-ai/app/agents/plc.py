AGENT_NAME = "PLC and Industrial Automation Agent"
def respond(message):
    return f"""## PLC and industrial automation plan

Request: {message}

1. Define process sequence, operating modes and safe-state behavior.
2. Build I/O map with signal types, normal states and diagnostics.
3. Draft IEC 61131-3 Structured Text or ladder-logic design description.
4. Define permissives, interlocks, alarms, timeouts and fault recovery.
5. Prepare cause-and-effect matrix and operator/HMI messages.
6. Simulate with a test harness and document commissioning review.

Never bypass emergency stops, guards, safety relays or safety PLC functions. No direct writes to live PLCs or machinery.
"""
