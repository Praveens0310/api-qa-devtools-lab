GOOD_HTML="""<html><head><title>Shop</title></head><body>
<h1>Shop</h1><h2>Items</h2><img src="a.png" alt="Widget">
<label for="q">Search</label><input id="q" type="text">
<a href="/items">Items</a></body></html>"""
BAD_HTML="""<html><body><h1>Shop</h1><h3>Items</h3>
<img src="a.png"><input id="q" type="text"><a href="#">x</a></body></html>"""
NETWORK=[{"url":"/","status":200,"ms":120,"size":4000},
         {"url":"/app.js","status":200,"ms":1500,"size":9000},
         {"url":"/missing.png","status":404,"ms":40,"size":0}]
CONSOLE=[{"level":"error","text":"TypeError: x is undefined"},
         {"level":"warning","text":"deprecated API"},
         {"level":"warning","text":"deprecated API"}]
