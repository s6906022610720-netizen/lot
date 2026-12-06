"""จำลองความน่าจะเป็นของสลากกินแบ่ง (ใช้เฉพาะ library มาตรฐาน)
รางวัลที่ใส่ในโมเดลเป็นแบบ "ย่อ" เพื่อการเรียนรู้ ไม่ครบทุกรางวัลจริง
"""
import random
from collections import Counter

PRICE = 80
PRIZE_FIRST = 6_000_000   # รางวัลที่ 1 (1 รางวัล)
PRIZE_FRONT3 = 4_000      # เลขหน้า 3 ตัว (2 รางวัล)
PRIZE_LAST3 = 4_000       # เลขท้าย 3 ตัว (2 รางวัล)
PRIZE_LAST2 = 2_000       # เลขท้าย 2 ตัว (1 รางวัล)


def draw():
    """สุ่มผลออกรางวัล 1 งวด"""
    return {
        "first": random.randrange(1_000_000),
        "front3": {random.randrange(1000) for _ in range(2)},
        "last3": {random.randrange(1000) for _ in range(2)},
        "last2": random.randrange(100),
    }


def payout(ticket, result):
    """เงินรางวัลของสลาก 1 ใบ (ticket เป็นตัวเลข 0-999999)"""
    total = 0
    if ticket == result["first"]:
        total += PRIZE_FIRST
    if ticket // 1000 in result["front3"]:
        total += PRIZE_FRONT3
    if ticket % 1000 in result["last3"]:
        total += PRIZE_LAST3
    if ticket % 100 == result["last2"]:
        total += PRIZE_LAST2
    return total


def expected_value():
    ev = (PRIZE_FIRST / 1_000_000
          + PRIZE_FRONT3 * 2 / 1000
          + PRIZE_LAST3 * 2 / 1000
          + PRIZE_LAST2 / 100)
    return ev


def simulate_one_ticket(rounds=200_000):
    won = 0
    wins = Counter()
    for _ in range(rounds):
        result = draw()
        p = payout(random.randrange(1_000_000), result)
        won += p
        if p:
            wins[p] += 1
    spent = rounds * PRICE
    return spent, won, wins


def simulate_players(players=5_000, draws=24):
    """ผู้เล่นแต่ละคนซื้อ 1 ใบต่องวด รวม draws งวด แล้วดูกำไร/ขาดทุนสุทธิ"""
    nets = []
    for _ in range(players):
        net = 0
        for _ in range(draws):
            net += payout(random.randrange(1_000_000), draw()) - PRICE
        nets.append(net)
    return nets


def text_histogram(nets):
    """แบ่งช่วงกำไร/ขาดทุนแบบกำหนดเอง เพราะรางวัลที่ 1 ทำให้ข้อมูลเบ้มาก"""
    edges = [(-10**9, -1500), (-1500, -1000), (-1000, -500), (-500, 0),
             (0, 2000), (2000, 10000), (10000, 10**9)]
    counts = [sum(lo <= n < hi for n in nets) for lo, hi in edges]
    peak = max(counts)
    for (lo, hi), c in zip(edges, counts):
        label = f"< {hi:,}" if lo <= -10**9 else (f">= {lo:,}" if hi >= 10**9 else f"{lo:,} ถึง {hi:,}")
        print(f"{label:>16} | {'#' * int(40 * c / peak)} {c}")


def main():
    ev = expected_value()
    print(f"ราคาใบละ {PRICE} บาท")
    print(f"ค่าคาดหวังเงินรางวัลต่อใบ (ตามโมเดลย่อ): {ev:.2f} บาท "
          f"({ev / PRICE:.0%} ของราคา)")
    print(f"คาดว่าขาดทุนเฉลี่ยใบละ {PRICE - ev:.2f} บาท\n")

    spent, won, wins = simulate_one_ticket()
    print("--- จำลอง 200,000 งวด งวดละ 1 ใบ ---")
    print(f"จ่ายไป {spent:,} บาท ได้รางวัลคืน {won:,} บาท "
          f"({won / spent:.0%}) สุทธิ {won - spent:+,} บาท")
    for prize, c in sorted(wins.items()):
        print(f"  ถูกรางวัล {prize:>9,} บาท : {c} ครั้ง")

    draws, players = 24, 5_000
    nets = simulate_players(players, draws)
    print(f"\n--- ผู้เล่น {players:,} คน ซื้อ 1 ใบ/งวด นาน {draws} งวด ---")
    print(f"ผู้เล่นที่ได้กำไรสุทธิ: {sum(n > 0 for n in nets) / players:.1%}")
    print(f"ผู้เล่นที่ขาดทุนสุทธิ: {sum(n < 0 for n in nets) / players:.1%}")
    print(f"ค่ามัธยฐานสุทธิต่อคน: {sorted(nets)[players // 2]:+,} บาท")
    print(f"ค่าเฉลี่ยสุทธิต่อคน: {sum(nets) / players:+,.0f} บาท "
          f"(แกว่งมากถ้ามีคนถูกรางวัลที่ 1 ในกลุ่ม ให้ดูค่ามัธยฐานประกอบ)\n")
    text_histogram(nets)


if __name__ == "__main__":
    main()