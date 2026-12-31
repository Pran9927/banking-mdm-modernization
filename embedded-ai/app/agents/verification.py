AGENT_NAME = "Hardware and Firmware Verification Agent"
def respond(message):
    return f"""## Verification plan

Request: {message}

1. Requirements traceability and acceptance criteria.
2. Static analysis and lint.
3. Unit tests for boundary and error conditions.
4. RTL/firmware simulation and protocol tests.
5. Hardware-in-the-loop and environmental tests.
6. Regression, release evidence and defect triage.

Report fields: requirement ID, test ID, setup, stimulus, expected and observed result, pass/fail, evidence and reviewer.

A test is not passed unless a real tool run and its output are recorded.
"""
