from src.mdm_workflow import standardize, match_score, resolve

def test_normalizes_email_phone_and_name():
    rows=[{"source_system":"CORE","source_customer_id":"1","full_name":" Jane  Doe ","email":"JANE@EXAMPLE.TEST","phone":"+1-212-555-0101"},
          {"source_system":"DIGITAL","source_customer_id":"2","full_name":"JANE DOE","email":"jane@example.test","phone":"2125550101"}]
    accepted,rejects=standardize(rows)
    assert len(accepted)==2 and not rejects
    assert accepted[0]["phone"]==accepted[1]["phone"]

def test_exact_match_candidate_is_merged():
    a={"source_system":"CORE","source_customer_id":"1","full_name":"JANE DOE","email":"jane@example.test","phone":"2125550101"}
    b={"source_system":"DIGITAL","source_customer_id":"2",**{k:v for k,v in a.items() if k not in ("source_system","source_customer_id")}}
    score,evidence=match_score(a,b); groups,matched,review=resolve([a,b])
    assert score==100 and len(groups)==1 and len(matched)==1 and not review

def test_missing_source_key_is_rejected():
    accepted,rejects=standardize([{"source_system":"","source_customer_id":"1","full_name":"Jane Doe"}])
    assert not accepted and len(rejects)==1
