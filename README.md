# Hướng dẫn tự động làm bài tập & xem video CLICK-Ed (Đại học Duy Tân)

Quy trình hoạt động dựa trên việc điều khiển giả lập Android thông qua **ADB (Android Debug Bridge)** và Python.

---

## 1. Yêu cầu môi trường cho người nhận

1. **Giả lập Android**:
   - Sử dụng **LDPlayer 9** hoặc **LDPlayer 14** (hoặc MuMu Player 12).
   - Thiết lập độ phân giải màn hình: **1080 x 1920 (Dọc / Mobile mode)**, DPI: 320 hoặc 480.
   - Bật tính năng **Gỡ lỗi ADB (ADB debugging)** trong cài đặt giả lập.
2. **Python**:
   - Cài đặt Python 3.8 trở lên.
   - Không cần cài thư viện bên ngoài nặng (chỉ sử dụng thư viện chuẩn `subprocess`, `time`, `re`, `xml.etree.ElementTree`).

---

## 2. Các file mã nguồn cần chia sẻ

Bạn có thể gửi trực tiếp file mã nguồn sau cho bạn bè hoặc upload lên GitHub/Google Drive:
- File script: [clicked_automation.py](file:///d:/shopee/clicked_automation.py)

---

## 3. Các tọa độ chuẩn trên màn hình 1080x1920

Người khác chỉ cần chỉnh đúng đường dẫn `ADB_PATH` trong file code (ví dụ `D:\LDPlayer\LDPlayer14\adb.exe` hoặc `C:\LDPlayer\LDPlayer9\adb.exe`).

Các tọa độ chuẩn đã đo đạc chính xác:
- **Chuyển Tab Video (Tab 1)**: `(200, 180)`
- **Chuyển Tab Bài tập (Tab 2)**: `(540, 180)`
- **Nút Back (Quay lại) trong bài/video**: `(50, 90)` hoặc `(50, 80)`
- **Nút "Tiếp tục" khi vào bài tập**: `(760, 1067)`
- **Vị trí chọn các đáp án A - B - C - D**:
  - Đáp án A: `y ~ 411`
  - Đáp án B: `y ~ 488`
  - Đáp án C: `y ~ 565`
  - Đáp án D: `y ~ 645`
- **Nút "Trả lời"**: `(500, 1857)`
- **Xác nhận nộp bài khi hết 10 câu**:
  - Pop-up "Chưa hết giờ làm bài": Bấm `(650, 1100)`
  - Modal "Hoàn thành Bài tập": Bấm `(698, 1047)`

---

## 4. Nguyên lý mở khóa bài tập môn học
- Mỗi bài tập trắc nghiệm đều có điều kiện đi kèm là **xem video tương ứng đạt tối thiểu 80% thời lượng**.
- Khi mở video và để phát đủ >= 80%, quay lại Tab Bài tập thì bài trắc nghiệm đó sẽ tự động chuyển từ trạng thái `Bắt buộc xem Video` sang mở khóa để bấm làm.
