from pathlib import Path
from math import gcd
import subprocess
import sys
import tempfile
import threading
import queue

BASE = Path(__file__).resolve().parent
CHALLENGE = BASE / "vendor/challenge2/chinese-lazy-theorem-2.py"


def giai_tu_dong():
    if not CHALLENGE.is_file():
        raise SystemExit(f"Khong tim thay: {CHALLENGE}")

    # Flag gia cho lan thuc hanh, khong ghi de flag.txt cua ban.
    with tempfile.TemporaryDirectory() as folder:
        flag = "LOCAL_CHALLENGE2_REPRODUCTION_ONLY"
        Path(folder, "flag.txt").write_text(flag + "\n", encoding="ascii")

        process = subprocess.Popen(
            [sys.executable, "-u", str(CHALLENGE)],
            cwd=folder,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )

        output = queue.Queue()

        def doc_dau_ra():
            while True:
                char = process.stdout.read(1)
                output.put(char)
                if char == "":
                    break

        threading.Thread(target=doc_dau_ra, daemon=True).start()

        def doc_den(marker):
            """Doc va hien nguyen van dau ra cua challenge."""
            text = ""
            while not text.endswith(marker):
                try:
                    char = output.get(timeout=60)
                except queue.Empty:
                    raise RuntimeError("Qua thoi gian cho challenge.")

                if char == "":
                    raise RuntimeError("Challenge da dung bat ngo.")

                print(char, end="", flush=True)
                text += char
            return text

        def nhap(value):
            """Hien so len man hinh va gui that vao challenge."""
            print(value, flush=True)
            process.stdin.write(str(value) + "\n")
            process.stdin.flush()

        try:
            print("GIAI TU DONG CHALLENGE 2")

            p = int(doc_den("\n").strip())
            q = int(doc_den("\n").strip())

            if gcd(p, q) != 1:
                raise RuntimeError("p va q khong nguyen to cung nhau. Chay lai.")

            # Hoi phan du theo p.
            doc_den(">> ")
            nhap(1)
            doc_den("Type your modulus here: ")
            nhap(p)
            rp = int(doc_den("\n").strip())

            # Hoi phan du theo q.
            doc_den(">> ")
            nhap(1)
            doc_den("Type your modulus here: ")
            nhap(q)
            rq = int(doc_den("\n").strip())

            # CRT: tim nghiem trong [0, p*q).
            M = p * q
            x0 = (rp + p * (((rq - rp) * pow(p, -1, q)) % q)) % M

            # Mien bi mat la [1, 30*p*q], khong bao gom 0.
            first = x0 if x0 != 0 else M

            doc_den(">> ")
            nhap(2)

            for i in range(30):
                candidate = first + i * M

                doc_den("Type your guess here: ")
                nhap(candidate)
                response = doc_den("\n").strip()

                if response == flag:
                    process.wait(timeout=5)
                    if process.returncode != 0:
                        raise RuntimeError("Challenge ket thuc voi ma loi.")

                    print(f"\nThanh cong sau {i + 1} lan doan.")
                    print("oracle_queries=2")
                    print("status=PASS")
                    return

                if response != "nope":
                    raise RuntimeError(f"Phan hoi bat thuong: {response}")

            raise RuntimeError("Da thu het 30 ung vien nhung chua thanh cong.")

        finally:
            if process.poll() is None:
                process.kill()
            process.wait()


if __name__ == "__main__":
    giai_tu_dong()