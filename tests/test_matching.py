from src.matching import match_score, are_candidates

def test_email_match_is_candidate():
    a={"email":"jane@example.com","phone":"","full_name":"JANE DOE"}
    b={"email":"jane@example.com","phone":"","full_name":"JANE DOE"}
    assert are_candidates(a,b) and match_score(a,b)==75

def test_non_matching_records():
    a={"email":"a@example.com","phone":"111","full_name":"ALPHA"}
    b={"email":"b@example.com","phone":"222","full_name":"BETA"}
    assert not are_candidates(a,b)
