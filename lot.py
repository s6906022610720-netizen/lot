# """ร้านสลากจำลอง (เวอร์ชัน Python)
# แอปตัวอย่างเพื่อการเรียนรู้ ไม่มีการชำระเงินหรือรางวัลจริง
# """
# import json
# import random
# from datetime import datetime

# PRICE = 80
# HISTORY_FILE = "history.json"


# def load_history():
#     try:
#         with open(HISTORY_FILE, "r", encoding="utf-8") as f:
#             return json.load(f)
#     except (FileNotFoundError, json.JSONDecodeError):
#         return []


# def save_history(history):
#     with open(HISTORY_FILE, "w", encoding="utf-8") as f:
#         json.dump(history, f, ensure_ascii=False, indent=2)


# def new_stock(n=300):
#     return {f"{random.randint(0, 999999):06d}" for _ in range(n)}


# def show_tickets(stock, query=""):
#     items = sorted(t for t in stock if query in t)[:20]
#     if not items:
#         print("ไม่พบเลขที่ค้นหา")
#         return
#     for i in range(0, len(items), 4):
#         print("  ".join(items[i:i + 4]))


# def show_cart(cart):
#     if not cart:
#         print("ตะกร้าว่าง")
#         return
#     print("ตะกร้า:", ", ".join(cart))
#     print(f"รวม {len(cart) * PRICE} บาท")


# def checkout(cart, stock, history):
#     if not cart:
#         print("ยังไม่มีสลากในตะกร้า")
#         return
#     history.append({
#         "time": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
#         "tickets": list(cart),
#         "total": len(cart) * PRICE,
#     })
#     save_history(history)
#     stock.difference_update(cart)
#     print(f"ซื้อแล้ว {len(cart)} ใบ รวม {len(cart) * PRICE} บาท (จำลอง)")
#     cart.clear()


# def show_history(history):
#     if not history:
#         print("ยังไม่มีประวัติการซื้อ")
#         return
#     for order in reversed(history):
#         print(f"{order['time']}  {order['total']} บาท")
#         print("   ", " · ".join(order["tickets"]))


# def draw(history):
#     bought = [t for o in history for t in o["tickets"]]
#     if not bought:
#         print("ยังไม่ได้ซื้อสลาก")
#         return
#     first = f"{random.randint(0, 999999):06d}"
#     last2 = f"{random.randint(0, 99):02d}"
#     print(f"รางวัลที่ 1: {first}  เลขท้าย 2 ตัว: {last2}")
#     wins = 0
#     for t in bought:
#         if t == first:
#             print(f"{t}: รางวัลที่ 1 🎉")
#             wins += 1
#         elif t[-2:] == last2:
#             print(f"{t}: ถูกเลขท้าย 2 ตัว")
#             wins += 1
#     if wins == 0:
#         print("ไม่ถูกรางวัล")


# MENU = """
# ===== ร้านสลากจำลอง (ใบละ 80 บาท) =====
# 1) ดูสลาก / ค้นหาเลข
# 2) เพิ่มลงตะกร้า
# 3) ดูตะกร้า
# 4) ชำระเงิน (จำลอง)
# 5) ประวัติการซื้อ
# 6) ออกรางวัลจำลอง
# 7) ล้างประวัติ
# 0) ออก
# """


# def main():
#     history = load_history()
#     stock = new_stock()
#     cart = []
#     while True:
#         print(MENU)
#         choice = input("เลือกเมนู: ").strip()
#         if choice == "1":
#             show_tickets(stock, input("เลขที่ต้องการค้นหา (เว้นว่าง = ทั้งหมด): ").strip())
#         elif choice == "2":
#             num = input("เลขสลาก 6 หลัก: ").strip()
#             if num not in stock:
#                 print("ไม่มีเลขนี้ในร้าน หรือขายไปแล้ว")
#             elif num in cart:
#                 print("เลขนี้อยู่ในตะกร้าแล้ว")
#             else:
#                 cart.append(num)
#                 print("เพิ่มแล้ว")
#         elif choice == "3":
#             show_cart(cart)
#         elif choice == "4":
#             checkout(cart, stock, history)
#         elif choice == "5":
#             show_history(history)
#         elif choice == "6":
#             draw(history)
#         elif choice == "7":
#             history.clear()
#             save_history(history)
#             print("ล้างประวัติแล้ว")
#         elif choice == "0":
#             print("ขอบคุณที่ใช้บริการ")
#             break
#         else:
#             print("เมนูไม่ถูกต้อง")


# if __name__ == "__main__":
#     main()