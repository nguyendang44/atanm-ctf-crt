# Đánh giá và nội dung cập nhật báo cáo

## Những thay đổi V2
- Giữ source challenge 1 nguyên bản từ archive và bổ sung solver local xử lý prompt không xuống dòng, có thời hạn chờ và dọn tiến trình.
- Khôi phục qua giao diện stdin/stdout; solver không đọc target trong bộ nhớ challenge. Dùng flag giả, không kết nối máy chủ thi.
- Mở rộng CRT đếm chính xác số ứng viên sau mỗi truy vấn, xuất CSV cho 5 target × 7 truy vấn.
- Bổ sung 6 test biên, trong đó có đối chiếu phép đếm với vét cạn miền nhỏ và kiểm tra CRT trên toàn miền 0..104.
- Kết quả chạy tự động có ghi môi trường và thời gian UTC. Kết quả máy trợ lý nằm trong sample_evidence; khi bạn chạy, log mới ghi vào logs.

## Công thức cần dùng
Với target thuộc [0,N), CRT cho đại diện x thuộc [0,M). Các ứng viên là x+kM, k nguyên không âm, nhỏ hơn N.

Nếu x>=N: 0 ứng viên (dữ liệu không tương thích miền). Ngược lại:

C = 1 + floor((N-1-x)/M).

- M>=N bảo đảm nhiều nhất một ứng viên trong miền; dữ liệu từ oracle hợp lệ cho đúng một.
- M<N không bảo đảm duy nhất cho mọi target; một số kết quả cụ thể vẫn duy nhất. Ví dụ N=20,M=15,x=9 chỉ có 9; x=4 có 4 và 19.
- Không được phát biểu M<=N luôn không duy nhất.
- Một tập modulus nhỏ có thể rò rỉ đủ dữ liệu khi tích lớn; không nhất thiết cần số nguyên tố, chỉ cần đôi một nguyên tố cùng nhau với hàm CRT hiện tại.

## Đính chính trường hợp m=n
Với miền [1,n], m=n vẫn có thể giải đúng nếu ánh xạ phần dư 0 thành n. Vì vậy m=n không phải chiến lược vô dụng: chỉ cách lấy trực tiếp số dư làm dự đoán mới sai ở target=n. Chọn n+1 giúp không cần nhánh xử lý này. Không kể rằng bản thân từng gặp lỗi nếu chưa thực sự trải nghiệm.

## Phòng thủ và diễn giải
- m<=97 không bảo đảm m<=target: target=5, m=97 cho phần dư 5. Tuy nhiên người quan sát chỉ biết miền [0,N) vẫn chưa biết chắc target=5; còn các ứng viên 5+97k. Phân biệt số dư tình cờ bằng bí mật với khôi phục có bảo đảm.
- Giới hạn 6 lượt với bộ modulus và miền hiện tại còn nhiều ứng viên. Đây là kết quả cho cấu hình thí nghiệm, không chứng minh một cơ chế xác thực an toàn; có thể đoán ứng viên hoặc tích lũy qua phiên nếu secret không đổi.
- Tắt oracle chặn kênh rò rỉ phần dư nhưng mất chức năng; verify(guess) trong bản mẫu vẫn cho đoán, chưa có giới hạn. Không gọi đây là hệ thống xác thực an toàn hoàn chỉnh.
- Mẫu thử cố định có thể tái lập; 5 target không phải benchmark tổng quát hoặc bằng chứng cho tất cả cấu hình.

