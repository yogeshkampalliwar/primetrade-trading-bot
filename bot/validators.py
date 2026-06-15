def validate_symbol(s): return s.upper().strip()
def validate_side(s):
    s = s.upper().strip()
    if s not in ("BUY","SELL"): raise ValueError(f"Side must be BUY or SELL")
    return s
def validate_order_type(t):
    t = t.upper().strip()
    if t not in ("MARKET","LIMIT"): raise ValueError(f"Type must be MARKET or LIMIT")
    return t
def validate_quantity(q):
    q = float(q)
    if q <= 0: raise ValueError("Quantity must be > 0")
    return q
def validate_price(p):
    p = float(p)
    if p <= 0: raise ValueError("Price must be > 0")
    return p
