"""ร้านสลากจำลอง (เว็บ Flask) - เพื่อการเรียนรู้ ไม่มีการชำระเงิน/รางวัลจริง
รัน:  pip install flask   แล้ว   python app.py   เปิด http://127.0.0.1:5000
"""
import json
import random
from datetime import datetime

from flask import Flask, redirect, render_template_string, request, session, url_for

PRICE = 80
HISTORY_FILE = "history.json"

app = Flask(__name__)
app.secret_key = "change-me-for-class-demo"
STOCK = {f"{random.randint(0, 999999):06d}" for _ in range(400)}


def load_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_history(h):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(h, f, ensure_ascii=False, indent=2)


PAGE = """
<!doctype html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ร้านสลากจำลอง</title>
<style>
body{font-family:"Sarabun","Noto Sans Thai",sans-serif;max-width:760px;margin:auto;padding:16px;background:#fff8e7;color:#2b2118}
.card{background:#fff;border:1px solid #ecdcb8;border-radius:10px;padding:12px;margin:12px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px}
.t{text-align:center;border:1px solid #ecdcb8;border-radius:10px;padding:10px}
.num{font-size:1.5rem;font-weight:700;letter-spacing:4px}
button,input{font:inherit;padding:8px 12px;border-radius:8px;border:1px solid #ecdcb8}
button{background:#c0392b;color:#fff;border:0;cursor:pointer}
.sec{background:#fff;color:#c0392b;border:1px solid #c0392b}
.row{display:flex;justify-content:space-between;align-items:center;gap:8px}
.msg{font-weight:600}.mut{color:#7a6a58;font-size:.9rem}
</style></head><body>
<h1>🎟️ ร้านสลากจำลอง</h1>
<div class="mut">เพื่อการเรียนรู้ ไม่มีการชำระเงินหรือรางวัลจริง · ใบละ {{price}} บาท</div>
{% if msg %}<div class="card msg">{{msg|safe}}</div>{% endif %}

<div class="card">
  <form method="get" action="{{url_for('index')}}">
    <input name="q" value="{{q}}" inputmode="numeric" maxlength="6" placeholder="ค้นหาเลข เช่น 99">
    <button>ค้นหา</button>
  </form>
  <div class="grid" style="margin-top:10px">
  {% for n in tickets %}
    <div class="t"><div class="num">{{n}}</div>
      <form method="post" action="{{url_for('add', n=n)}}"><button>เพิ่มลงตะกร้า</button></form></div>
  {% else %}<div>ไม่พบเลขที่ค้นหา</div>{% endfor %}
  </div>
</div>

<div class="card"><b>ตะกร้า</b>
  {% for n in cart %}
  <div class="row"><span class="num" style="font-size:1.1rem">{{n}}</span>
    <form method="post" action="{{url_for('remove', n=n)}}"><button class="sec">ลบ</button></form></div>
  {% else %}<div class="mut">ยังไม่มีสลาก</div>{% endfor %}
  <div class="row"><span>รวม</span><b>{{cart|length * price}} บาท</b></div>
  <div class="row">
    <form method="post" action="{{url_for('checkout')}}"><button>ชำระเงิน (จำลอง)</button></form>
    <form method="post" action="{{url_for('draw')}}"><button class="sec">ออกรางวัลจำลอง</button></form>
  </div>
</div>

<div class="card"><div class="row"><b>ประวัติการซื้อ</b>
  <form method="post" action="{{url_for('clear')}}"><button class="sec">ล้างประวัติ</button></form></div>
  {% for o in history|reverse %}
  <div style="border-top:1px solid #ecdcb8;padding:8px 0">
    <div class="row"><span>{{o.time}}</span><b>{{o.total}} บาท</b></div>
    <div class="mut">{{o.tickets|join(' · ')}}</div></div>
  {% else %}<div class="mut">ยังไม่มีประวัติการซื้อ</div>{% endfor %}
</div>
</body></html>
"""


def render(msg=None, q=""):
    tickets = sorted(t for t in STOCK if q in t)[:24]
    return render_template_string(
        PAGE, msg=msg, q=q, tickets=tickets, cart=session.get("cart", []),
        history=load_history(), price=PRICE,
    )


@app.get("/")
def index():
    return render(q=request.args.get("q", "").strip())


@app.post("/add/<n>")
def add(n):
    cart = session.get("cart", [])
    if n in STOCK and n not in cart:
        cart.append(n)
    session["cart"] = cart
    return redirect(url_for("index"))


@app.post("/remove/<n>")
def remove(n):
    session["cart"] = [x for x in session.get("cart", []) if x != n]
    return redirect(url_for("index"))


@app.post("/checkout")
def checkout():
    cart = [n for n in session.get("cart", []) if n in STOCK]
    if not cart:
        return render("ยังไม่มีสลากในตะกร้า")
    history = load_history()
    history.append({
        "time": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "tickets": cart,
        "total": len(cart) * PRICE,
    })
    save_history(history)
    STOCK.difference_update(cart)
    session["cart"] = []
    return render(f"ซื้อแล้ว {len(cart)} ใบ รวม {len(cart) * PRICE} บาท (จำลอง)")


@app.post("/draw")
def draw():
    bought = [t for o in load_history() for t in o["tickets"]]
    if not bought:
        return render("ยังไม่ได้ซื้อสลาก")
    first = f"{random.randint(0, 999999):06d}"
    last2 = f"{random.randint(0, 99):02d}"
    lines = [f"รางวัลที่ 1: {first} · เลขท้าย 2 ตัว: {last2}"]
    wins = [f"{t}: รางวัลที่ 1 🎉" if t == first else f"{t}: ถูกเลขท้าย 2 ตัว"
            for t in bought if t == first or t[-2:] == last2]
    lines += wins or ["ไม่ถูกรางวัล"]
    return render("<br>".join(lines))


@app.post("/clear")
def clear():
    save_history([])
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)