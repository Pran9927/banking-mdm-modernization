from app.orchestrator import route_request, detect_domain

def test_routes_vlsi():
    assert detect_domain("Write Verilog RTL for a FIFO") == "vlsi"

def test_routes_plc():
    assert detect_domain("Create a PLC ladder sequence for conveyor") == "plc"

def test_routes_embedded():
    assert detect_domain("Plan STM32 firmware with I2C and RTOS") == "embedded"

def test_response_has_review_boundary():
    result = route_request("Plan firmware architecture", "embedded")
    assert result["agent"] == "Embedded Firmware Agent"
    assert "validate" in result["validation_note"]
