# Nhật ký thực hành cá nhân

Đề tài: Phân tích oracle modulo và khôi phục bí mật bằng định lý số dư Trung Hoa.

Chỉ ghi hoạt động đã thực hiện, giữ cả thử nghiệm thất bại. Thời lượng thực tế do người thực hiện cung cấp; kết quả được đối chiếu với ảnh và nội dung trao đổi. Trong cột lệnh, python là cách viết gọn của .\.venv\Scripts\python.exe.

| Thời lượng thực tế | Mục tiêu/giả thuyết | Lệnh/thay đổi | Kết quả/lỗi | Giải thích/cách xử lý | File bằng chứng |
|---|---|---|---|---|---|
| 30 phút | Xác định môi trường chạy dự án V2 | python --version; python -m pip show pycryptodome | Python 3.14.5; PyCryptodome 3.23.0 | Dùng Python trong môi trường ảo .venv để thống nhất thư viện | 01_moi_truong_va_chay_tong_the(1).webp |
| 15 phút | Chạy tổng thể các thành phần của V2 | python run_all.py | Sáu tác vụ có exit_code=0; ALL_EXPERIMENTS_PASSED | Kết quả thuộc V2; Challenge 2 được ghi nhận riêng ở V3 | 01_moi_truong_va_chay_tong_the(1).webp |
| 30 phút | Thử nhập modulus dưới dạng biểu thức | Chạy Challenge 1; chọn 1; nhập m=p*q+1 | ValueError: invalid literal for int() | Challenge yêu cầu số nguyên cụ thể; tính biểu thức bằng công cụ hỗ trợ rồi dán kết quả | Traceback trong nội dung trao đổi; chưa lưu log riêng |
| 30 phút | Quan sát phản hồi với modulus nhỏ | Nhập modulus 16; sau đó thử dự đoán | Oracle trả về 14; dự đoán tiếp theo nhận nope | Một phần dư nhỏ chưa xác định duy nhất bí mật trong miền lớn; cần lựa chọn modulus dựa trên miền bí mật | Nội dung tương tác đã gửi; chưa lưu log riêng |
| 30 phút | Tính modulus lớn hơn miền bí mật của Challenge 1, gồm viết code tính pq+1 | Nhập p, q vào công cụ tính p*q+1 | Nhận modulus dạng số nguyên để gửi cho challenge | Dùng p và q của cùng phiên; khối tính phía dưới trong ảnh khớp với phiên giải tay thành công | pq(3).png |
| 1 giờ | Hoàn tất một lần dự đoán đúng ở Challenge 1 | Gửi phần dư làm dự đoán | FileNotFoundError: flag.txt khi chương trình mở tệp | Dự đoán đã được chấp nhận nhưng thiếu tệp flag; chuẩn bị flag cục bộ trong thư mục làm việc | Traceback trong nội dung trao đổi; chưa lưu log riêng |
| 2 giờ | Giải trực tiếp Challenge 1 bằng modulus pq+1, gồm chụp ảnh | Chạy vendor/challenge1/chinese-lazy-theorem-1.py; gửi modulus; gửi phần dư làm dự đoán | Chương trình in LOCAL_REPRODUCTION_ONLY | Vì x nhỏ hơn pq+1, phần dư bằng bí mật; thành công với một truy vấn và một lần đoán | chan1(3).png |
| 1 giờ | Tái hiện lời giải Challenge 1 bằng công cụ tự động | python src/solve_official_local.py | result=LOCAL_REPRODUCTION_ONLY; status=PASS | Công cụ ghi nhận kết quả khôi phục trong một phiên cục bộ | 02_giai_challenge1_local(1).png |
| 1 giờ | Khôi phục bí mật từ nhiều phần dư bằng CRT | python src/solve_crt_extension.py | original_target=recovered_target=922101066602; all_congruences_match=True | Tích bảy modulus là 19657257924641, lớn hơn giới hạn miền 1000036000099; khôi phục được ứng viên duy nhất | 03_khoi_phuc_bi_mat_CRT(1).webp |
| 30 phút | Quan sát tác dụng của việc từ chối oracle | python src/defense_local.py | Các yêu cầu ghi nhận đều nhận DENIED; không trả phần dư phụ thuộc vào bí mật | Chặn kênh rò rỉ đang xét nhưng đồng thời loại bỏ chức năng oracle | 04_thu_nghiem_phong_thu(1).png |
| 30 phút | Khảo sát số ứng viên khi tăng số truy vấn | python src/experiment_matrix.py | Ghi nhận 35 phép đo; năm giá trị khảo sát còn bốn ứng viên sau sáu truy vấn và một ứng viên sau bảy truy vấn | Số ứng viên phụ thuộc vào tích modulus, nghiệm đại diện và miền bí mật; kết quả thuộc cấu hình đã khảo sát | 05_so_sanh_so_truy_van_CRT(1).png |
| 15 phút | Chạy bộ kiểm thử bổ sung của dự án V2 | python -m unittest discover -s tests -v | Ran 16 tests in 0.009s; OK | 0.009s là thời gian chương trình báo, không phải thời lượng làm việc cá nhân; bộ kiểm thử thuộc phần triển khai bổ sung | 06_kiem_thu_tu_dong(1).png |
| 15 phút | Cài thư viện cho dự án V3 | python -m pip install -r requirements.txt | Successfully installed pycryptodome-3.23.0 | Cài thư viện vào môi trường ảo V3 để chạy Challenge 2 | Đầu ra PowerShell đã gửi; chưa có ảnh riêng trong bộ bằng chứng |
| 30 phút | Thử giải Challenge 2 bằng cách nhập ứng viên trực tiếp | Chạy vendor/challenge2/chinese-lazy-theorem-2.py; gửi truy vấn và dự đoán | Một số dự đoán nhận nope | Một ứng viên sai chưa chứng minh CRT sai; cần đối chiếu dữ liệu cùng phiên và xét đầy đủ tập ứng viên hợp lệ | Nội dung tương tác đã gửi; chưa lưu log riêng |
| 30 phút | Sử dụng công cụ CRT thủ công, gồm viết code | python tinh_crt_thu_cong.py; tại Nhap rp: để trống rồi nhấn Enter | ValueError do chuyển chuỗi rỗng thành số nguyên | Nhập đủ phần dư; dùng công cụ tự động để giảm thao tác nhập tay | Traceback trong nội dung trao đổi; chưa lưu log riêng |
| 30 phút | Tự động đọc dữ liệu, hỏi oracle và gửi ứng viên cho Challenge 2 | Chạy công cụ tự động có hiển thị toàn bộ hội thoại | Hai truy vấn; thành công sau 14 lần đoán; LOCAL_CHALLENGE2_REPRODUCTION_ONLY | Hai phần dư xác định lớp đồng dư modulo pq; duyệt ứng viên trong miền [1,30pq] đến khi đúng | giai c2 t1(2).webp; giai c2 t2(2).webp |
| 30 phút | Ghi nhận một phiên Challenge 2 bằng công cụ xuất tóm tắt | python src/solve_challenge2_local.py | candidate_count=30; guesses_used=26; all_congruences_match=True; status=PASS | Phiên độc lập với lần thành công sau 14 lượt; bí mật mới có vị trí khác trong danh sách ứng viên | tudongv3(2).webp |
| 6 giờ | Chuẩn bị nội dung báo cáo theo cấu trúc học phần | Soạn lần lượt 12 mục; tập hợp ảnh, lệnh và kết quả thực nghiệm | Đã có nội dung từ tóm tắt đến phụ lục và bộ ảnh bằng chứng | Đối chiếu bản Word cuối với nội dung đã soạn, chú thích ảnh và thông tin cá nhân trước khi nộp | Bản thảo atanm.docx và nội dung trao đổi |

**Tổng thời lượng thực tế theo 18 công việc: 16 giờ 45 phút (1.005 phút).**

## Kế hoạch dự kiến

Đọc và xác minh nguồn; dựng môi trường; chạy tay; triển khai công cụ giải; khảo sát CRT; so sánh phòng thủ; kiểm thử; viết báo cáo và luyện demo. Đề bài nêu khối lượng khoảng 30 giờ cá nhân; kế hoạch và thời lượng thực tế là hai thông tin khác nhau. Hoạt động luyện demo chưa được tính vào tổng thời lượng ở trên.
