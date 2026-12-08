# Nguồn và đối chiếu
- Repository: https://github.com/uclaacm/lactf-archive
- Commit: 3379d4a7b36680764a34e7dc817cc3c94c244764
- File: 2023/crypto/chinese-lazy-theorem-1/chinese-lazy-theorem-1.py
- SHA256: fc612286ac4cdf69316fcf9949becbb8cd3fd349420fb6ed72fb19e6f4f169b5
- File vendor giữ nguyên byte từ archive. Solver mới chỉ chạy cục bộ; đặt flag giả trong thư mục tạm, không sửa source gốc.
- Archive có solve.py cũng chọn n+1. Solver trong gói này tự viết bằng thư viện chuẩn, không dùng địa chỉ máy chủ cuộc thi.
- Source gốc tạo p,q 512-bit; target thuộc [1,n]; một truy vấn modulus dương; mở flag.txt khi đoán đúng.
- Source mô phỏng cũ dùng p,q cố định nhỏ, marker giao diện có xuống dòng và flag DEMO.
- Phần CRT là mở rộng riêng, không phải challenge-2 chính thức.
- Chạy thành công nghĩa là tái hiện cục bộ source archive, không phải đã truy cập máy chủ cuộc thi.

## V3 bổ sung challenge 2
- Cùng commit archive 3379d4a7b36680764a34e7dc817cc3c94c244764.
- File 2023/crypto/chinese-lazy-theorem-2/chinese-lazy-theorem-2.py
- SHA256: fe2f98d8dd4902932a7a134c1bedc9ab9ba883a4d4a17a100666a048112929e2
- vendor giữ nguyên byte; LICENSE_LACTF kèm theo. Không phân phối flag archive.
- Solver mới dùng subprocess và Python chuẩn; không cần pwntools, Sage, Docker hoặc kết nối máy chủ.
- Lời giải archive dùng x0+i*p*q với i=0..29; V3 sửa miền ứng viên khi x0=0 thành p*q..30*p*q.
- Test biên chạy source qua runpy với randint được thay bằng fixture, ghi rõ controlled_rng_fixture. Lần chạy mặc định không thay RNG.
