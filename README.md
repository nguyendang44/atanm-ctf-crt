# CTF CRT V3 — ATANM

Bản đầy đủ: challenge 1, challenge 2 chính thức chạy cục bộ với flag giả, phần mở rộng CRT và phòng thủ. Giải nén vào thư mục mới CTF_CRT_V3; không cần ghi đè V2.

## Windows PowerShell
Mở terminal tại thư mục có requirements.txt:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .\src\solve_challenge2_local.py
```

Kết quả mong đợi: oracle_queries=2, candidate_count=30, status=PASS.
Số lần đoán thay đổi theo bí mật ngẫu nhiên, không vượt quá 30.
Không cần chạy test để demo challenge 2. Không cần Docker, WSL, Sage hoặc pwntools.

## Cách giải challenge 2
Source in p và q (512 bit), chọn x trong [1,30pq], cho 2 truy vấn với modulus không vượt max(p,q), sau đó cho 30 lần đoán.
Hỏi x mod p và x mod q. Với p khác q, CRT xác định x0 trong [0,pq).
- Nếu x0 > 0: thử x0 + k*p*q, k=0..29.
- Nếu x0 = 0: thử k*p*q, k=1..30.
Trường hợp thứ hai bảo đảm không bỏ sót x=30pq. Không cần phân tích thừa số vì source công bố p,q.
Hai số nguyên tố bằng nhau là trường hợp cực hiếm; solver báo rõ và yêu cầu chạy lại, không tuyên bố xử lý trường hợp đó.

## Đọc code
- vendor/challenge2/chinese-lazy-theorem-2.py: source archive nguyên byte.
- src/challenge2_math.py: CRT và tạo 30 ứng viên.
- src/solve_challenge2_local.py: giao tiếp tiến trình challenge cục bộ.
- SOURCE.md và vendor/LICENSE_LACTF: nguồn, commit, checksum và giấy phép.

## Ảnh báo cáo
Chụp lệnh chạy và các dòng oracle_queries, candidate_count, guesses_used, result, status.
Ghi rõ tái hiện cục bộ bằng flag giả, không phải lấy flag thật từ server cuộc thi.

## Các lệnh tùy chọn
Chạy toàn bộ: `.\.venv\Scripts\python.exe .\run_all.py`.
Kiểm thử: `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`.
Fixture biên: `.\.venv\Scripts\python.exe .\src\solve_challenge2_local.py --boundary upper`.
Fixture này thay RNG có kiểm soát để x=30pq; output ghi controlled_rng_fixture, không phải một lần chạy ngẫu nhiên nguyên bản.
