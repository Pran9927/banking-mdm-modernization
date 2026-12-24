from src.standardize import normalize_name, normalize_email, normalize_phone, normalize_date

def test_normalize_name(): assert normalize_name("  Jane  O'Neil ") == "JANE O NEIL"
def test_normalize_email(): assert normalize_email(" JANE@EXAMPLE.COM ") == "jane@example.com"
def test_normalize_phone(): assert normalize_phone("+1 (212) 555-0188") == "2125550188"
def test_normalize_date(): assert normalize_date("12/31/1985") == "1985-12-31"
