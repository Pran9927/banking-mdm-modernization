AGENT_NAME = "Electronics and PCB Design Agent"
def respond(message):
    return f"""## Electronics and PCB workflow

Request: {message}

1. Establish input power, rails, peak current, thermal range and protection.
2. Select components against ratings, package, lifecycle and availability.
3. Draft block diagram, schematic hierarchy and preliminary BOM.
4. Review decoupling, return paths, grounding, impedance and thermal paths.
5. Define placement/routing constraints and test points.
6. Validate with ERC/DRC and circuit simulation where suitable.

Deliverables: power-tree diagram, interface map, BOM draft, schematic checklist and bring-up plan. Verify datasheets and safety standards before implementation.
"""
