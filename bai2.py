"""
Phân tích giải pháp:
- Sửa lỗi sập chương trình bằng cách dùng os.path.exists() kiểm tra thư mục media_vault trước khi tạo.
- Thay thế 'from datetime import *' sang 'import datetime' để tránh ô nhiễm bộ nhớ và đè luồng dữ liệu.
- Thay thế công thức tính khối thủ công bằng hàm math.ceil() để làm tròn lên chính xác theo Block phân vùng 4KB.
- Sử dụng cấu trúc try-except ValueError để tóm gọn các trường hợp biên tập viên nhập sai ngày (như ngày 31/06).
- Đổi các tên biến tối nghĩa f, up_date thành tiếng Anh rõ ràng chuẩn snake_case: file, upload_date.
"""

import math
import os
import datetime

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, 
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, 
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} 
]

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")

if not os.path.exists("media_vault"):
    os.mkdir("media_vault")

print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("-" * 75)

success_count = 0

for file in raw_files:
    filename = file["filename"]
    size_bytes = file["size_bytes"]
    upload_at = file["upload_at"]
    
    try:
        upload_date = datetime.datetime.strptime(upload_at, "%Y-%m-%d")
        blocks = math.ceil(size_bytes / 4096)
        file_type = "video" if filename.endswith(".mp4") else "audio"
        
        print(f"[TỆP TIN: {filename}]")
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f" + Trạng thái phân loại:  HỢP LỆ (Lưu trữ vào thư mục '{file_type}')\n")
        
        success_count = success_count + 1
        
    except ValueError:
        print(f"[TỆP TIN: {filename}]")
        print(f" + Trạng thái phân loại:  THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)\n")
        continue

print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")