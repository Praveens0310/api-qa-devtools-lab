"""QA check helpers: API contract, network/console-style, static page checks."""
import re, time
from html.parser import HTMLParser
from fake_api import handle

def check_api_contract():
    results=[]
    status,headers,body=handle("GET","/items")
    results.append(("GET /items 200",status==200))
    results.append(("content-type json",headers.get("Content-Type")=="application/json"))
    results.append(("request id header present",bool(headers.get("X-Request-Id"))))
    results.append(("count matches items",body.get("count")==len(body.get("items",[]))))
    results.append(("item schema",all(set(i)=={"id","name","price"} for i in body["items"])))
    results.append(("GET missing item 404",handle("GET","/items/999")[0]==404))
    results.append(("GET bad id 400",handle("GET","/items/abc")[0]==400))
    results.append(("POST valid 201",handle("POST","/items",{"name":"x","price":1})[0]==201))
    results.append(("POST invalid 422",handle("POST","/items",{"price":-1})[0]==422))
    results.append(("unsupported route 405",handle("DELETE","/items")[0]==405))
    return results

def latency_budget(fn,budget_ms=200):
    start=time.monotonic(); fn(); elapsed_ms=(time.monotonic()-start)*1000
    return elapsed_ms<=budget_ms, round(elapsed_ms,3)

def analyse_network(entries):
    """entries: HAR-like dicts {url,status,ms,size}. Returns summary + issues."""
    issues=[]
    for e in entries:
        if e["status"]>=400: issues.append(f"{e['url']} returned {e['status']}")
        if e["ms"]>1000: issues.append(f"{e['url']} slow: {e['ms']}ms")
        if e.get("size",0)>500_000: issues.append(f"{e['url']} large: {e['size']} bytes")
    return {"total":len(entries),"errors":sum(1 for e in entries if e["status"]>=400),
            "slowest_ms":max((e["ms"] for e in entries),default=0),"issues":issues}

def analyse_console(messages):
    """messages: dicts {level,text}. Flags errors and repeated warnings."""
    errors=[m["text"] for m in messages if m["level"]=="error"]
    warnings=[m["text"] for m in messages if m["level"]=="warning"]
    return {"errors":errors,"warning_count":len(warnings),
            "repeated_warnings":sorted({w for w in warnings if warnings.count(w)>1})}

class _Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.imgs=[]; self.inputs=[]; self.labels=set(); self.headings=[]; self.links=[]; self.title=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="img": self.imgs.append(a)
        elif tag=="input": self.inputs.append(a)
        elif tag=="label" and a.get("for"): self.labels.add(a["for"])
        elif re.fullmatch(r"h[1-6]",tag): self.headings.append(int(tag[1]))
        elif tag=="a": self.links.append(a.get("href",""))
        elif tag=="title": self.title=True

def check_page(html):
    """Static DevTools-style checks over an HTML string (no browser involved)."""
    p=_Page(); p.feed(html); issues=[]
    for img in p.imgs:
        if not img.get("alt"): issues.append(f"img missing alt: {img.get('src','?')}")
    for inp in p.inputs:
        if inp.get("type") not in ("hidden","submit") and inp.get("id") not in p.labels and not inp.get("aria-label"):
            issues.append(f"input missing label: {inp.get('id') or inp.get('name','?')}")
    for prev,cur in zip(p.headings,p.headings[1:]):
        if cur>prev+1: issues.append(f"heading level skips h{prev} -> h{cur}")
    if p.headings.count(1)!=1: issues.append(f"expected exactly one h1, found {p.headings.count(1)}")
    if not p.title: issues.append("missing <title>")
    for href in p.links:
        if href in ("","#"): issues.append("placeholder link href")
    return issues
