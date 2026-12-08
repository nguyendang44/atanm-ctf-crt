from math import gcd

p = int(input("Nhap p: "))
q = int(input("Nhap q: "))
rp = int(input("Nhap rp: "))
rq = int(input("Nhap rq: "))

if p <= 1 or q <= 1 or gcd(p, q) != 1:
    raise SystemExit("p, q phai lon hon 1 va nguyen to cung nhau.")
if not (0 <= rp < p and 0 <= rq < q):
    raise SystemExit("Phan du khong hop le. Kiem tra lai rp, rq.")

M = p * q
x0 = (rp + p * (((rq - rp) * pow(p, -1, q)) % q)) % M
first = x0 if x0 != 0 else M

for i in range(30):
    print(f"\nKet qua {i + 1}:")
    print(first + i * M)

    while True:
        reply = input("\nNhap n de xem so tiep, y de dung: ").strip().lower()
        if reply in ("n", "y"):
            break

    if reply == "y":
        print("Da dung.")
        break
else:
    print("Da het 30 ung vien.")
