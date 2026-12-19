"""Synthetic in-process API under test. Returns (status, headers, body_dict)."""
ITEMS=[{"id":1,"name":"widget","price":9.5},{"id":2,"name":"gadget","price":19.0}]
def handle(method,path,body=None):
    headers={"Content-Type":"application/json","X-Request-Id":"synthetic-req-1"}
    if method=="GET" and path=="/items":
        return 200,headers,{"items":ITEMS,"count":len(ITEMS)}
    if method=="GET" and path.startswith("/items/"):
        try: item_id=int(path.rsplit("/",1)[1])
        except ValueError: return 400,headers,{"error":"id must be an integer"}
        for it in ITEMS:
            if it["id"]==item_id: return 200,headers,dict(it)
        return 404,headers,{"error":"item not found"}
    if method=="POST" and path=="/items":
        body=body or {}
        if not body.get("name") or not isinstance(body.get("price"),(int,float)) or body["price"]<0:
            return 422,headers,{"error":"name and non-negative numeric price required"}
        return 201,headers,{"id":3,"name":body["name"],"price":body["price"]}
    return 405,headers,{"error":"method/path not supported"}
