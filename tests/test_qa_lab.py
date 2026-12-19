import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from checks import check_api_contract, latency_budget, analyse_network, analyse_console, check_page
from fake_api import handle
from fixtures import GOOD_HTML, BAD_HTML, NETWORK, CONSOLE

class TestApiQa(unittest.TestCase):
    def test_contract_all_pass(self):
        results=check_api_contract()
        self.assertTrue(all(ok for _,ok in results),results)
        self.assertGreaterEqual(len(results),10)
    def test_get_item_by_id(self):
        status,_,body=handle("GET","/items/2")
        self.assertEqual(status,200); self.assertEqual(body["name"],"gadget")
    def test_error_body_shape(self):
        _,_,body=handle("GET","/items/999"); self.assertIn("error",body)
    def test_latency_budget(self):
        ok,ms=latency_budget(lambda: handle("GET","/items"))
        self.assertTrue(ok); self.assertGreaterEqual(ms,0)
    def test_network_analysis(self):
        s=analyse_network(NETWORK)
        self.assertEqual(s["errors"],1); self.assertEqual(s["slowest_ms"],1500)
        self.assertTrue(any("404" in i for i in s["issues"]))
        self.assertTrue(any("slow" in i for i in s["issues"]))
    def test_network_clean(self):
        s=analyse_network([{"url":"/","status":200,"ms":50,"size":100}])
        self.assertEqual(s["issues"],[])
    def test_console_analysis(self):
        s=analyse_console(CONSOLE)
        self.assertEqual(len(s["errors"]),1); self.assertEqual(s["repeated_warnings"],["deprecated API"])
    def test_good_page_no_issues(self): self.assertEqual(check_page(GOOD_HTML),[])
    def test_bad_page_flags_known_issues(self):
        issues=check_page(BAD_HTML); joined="; ".join(issues)
        for needle in ("missing alt","missing label","heading level skips","missing <title>","placeholder link"):
            self.assertIn(needle,joined)
    def test_multiple_h1_flagged(self):
        self.assertTrue(any("exactly one h1" in i for i in check_page("<title>t</title><h1>a</h1><h1>b</h1>")))

if __name__=="__main__": unittest.main()
