"""
TOOL TỰ ĐỘNG LÀM BÀI TẬP VÀ XEM VIDEO TRÊN APP CLICK-ED (ĐẠI HỌC DUY TÂN)
Yêu cầu:
- Giả lập Android (LDPlayer 9 / LDPlayer 14 / MuMu Player)
- Kích thước màn hình dọc: 1080 x 1920 (DPI 320 hoặc 480)
- Python 3.8+
"""

import subprocess
import time
import re
import xml.etree.ElementTree as ET

# Đổi đường dẫn ADB tương ứng với giả lập của bạn
# LDPlayer mặc định: r"D:\LDPlayer\LDPlayer14\adb.exe" hoặc r"C:\LDPlayer\LDPlayer9\adb.exe"
ADB_PATH = r"D:\LDPlayer\LDPlayer14\adb.exe"

def run_adb(cmd):
    """Thực thi lệnh shell qua ADB"""
    full_cmd = f'"{ADB_PATH}" {cmd}'
    res = subprocess.run(
        full_cmd, 
        shell=True, 
        capture_output=True, 
        text=True, 
        encoding='utf-8', 
        errors='ignore'
    )
    return res.stdout

def tap(x, y):
    """Mô phỏng thao tác chạm màn hình tại tọa độ (x, y)"""
    run_adb(f"shell input tap {x} {y}")

def back():
    """Nhấn nút quay lại trên Android"""
    run_adb("shell input keyevent 4")

def dump_ui(save_name="dump.xml"):
    """Lấy cấu trúc giao diện XML của màn hình hiện tại"""
    time.sleep(1)
    run_adb(f"shell uiautomator dump /sdcard/{save_name}")
    content = run_adb(f"shell cat /sdcard/{save_name}")
    return content

def get_current_question():
    """Trích xuất câu hỏi và các đáp án hiện có trên màn hình"""
    content = dump_ui("q_dump.xml")
    try:
        root = ET.fromstring(content)
    except Exception as e:
        print("Lỗi parse XML:", e)
        return "", []
    
    nodes = root.findall(".//*[@content-desc]")
    question_text = ""
    options = []
    
    for n in nodes:
        desc = n.attrib.get("content-desc", "").strip()
        bounds = n.attrib.get("bounds", "")
        
        # Nhận diện tiêu đề câu hỏi
        if "Điểm\n" in desc or "Điểm" in desc:
            question_text = desc
        # Nhận diện các lựa chọn đáp án A, B, C, D
        elif re.match(r"^[A-D]\.", desc):
            m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", bounds)
            if m:
                x1, y1, x2, y2 = map(int, m.groups())
                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2
                options.append((desc, center_x, center_y))
                
    return question_text, options

def submit_answer(x, y):
    """Chọn đáp án tại (x, y) và bấm nút Trả lời"""
    tap(x, y)
    time.sleep(0.5)
    # Tọa độ nút 'Trả lời' mặc định ở cuối màn hình
    tap(500, 1857)
    time.sleep(2)

def finish_quiz():
    """Xử lý các hộp thoại khi nộp bài"""
    # Pop-up: "Chưa hết giờ làm bài..." -> Bấm Đồng ý
    tap(650, 1100)
    time.sleep(2)
    # Modal: "Hoàn thành Bài tập" -> Bấm Đồng ý
    tap(698, 1047)
    time.sleep(2)

def watch_video(seconds):
    """Chờ video chạy đủ thời lượng (yêu cầu tối thiểu 80% để mở khóa bài tập)"""
    print(f"Đang phát video trong {seconds} giây...")
    time.sleep(seconds)

if __name__ == "__main__":
    print("=== TOOL CLICK-ED AUTOMATION ===")
    devices = run_adb("devices")
    print("Danh sách thiết bị kết nối:")
    print(devices)
    
    # Kiểm tra thử đọc câu hỏi hiện tại
    q, opts = get_current_question()
    if q:
        print(f"Câu hỏi hiện tại:\n{q}")
        print("Các lựa chọn:")
        for opt in opts:
            print(f"- {opt[0]} tại tọa độ ({opt[1]}, {opt[2]})")
    else:
        print("Chưa phát hiện câu hỏi hoặc đang ở ngoài màn hình bài tập.")
