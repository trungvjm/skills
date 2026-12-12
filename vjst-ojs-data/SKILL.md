---
name: vjst-ojs-data
description: Lấy dữ liệu từ OJS của VJST (vjs.ac.vn/jst, OJS 3.3) mà không cần trình duyệt hay admin. Dùng khi cần danh sách bài nộp, trạng thái bài, Section editor của từng bài, phản biện quá hạn theo SE, hoặc thống kê số bài mỗi SE phụ trách theo năm. Alias /vjst-ojs-data.
---

# VJST OJS data

Công cụ chỉ đọc. Mọi lệnh chạy qua lệnh `vjst-ojs`:
- **Windows (PowerShell / CMD)**: gọi `vjst-ojs` (từ `%USERPROFILE%\.local\bin\vjst-ojs.cmd`) hoặc gọi thẳng `powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.gemini\config\skills\vjst-ojs-data\run.ps1"`.
- **macOS / Linux**: gọi `vjst-ojs` hoặc `~/.gemini/config/skills/vjst-ojs-data/run.sh`.

Mỗi lần chạy, công cụ tự đăng nhập bằng tài khoản trong `~/.config/ojs/.env` (trên Windows là `%USERPROFILE%\.config\ojs\.env`). Không bao giờ in hay đọc nội dung file này ra hội thoại.

## Lệnh

| Mục đích | Lệnh | Thời gian | File kết quả (trong `OJS_DOWNLOADS_DIR`, mặc định `G:\My Drive\VJST\05-OJS-data`) |
|---|---|---|---|
| Báo cáo phản biện | `vjst-ojs reviews` | vài giây | `reviews-YYYYMMDD.csv` |
| Danh sách mọi bài (qua API) | `vjst-ojs articles` | ~3 phút | `articles-api-YYYYMMDD.{json,csv}` |
| SE của các bài đang xử lý | `vjst-ojs editors` | ~5 phút | `editors-YYYYMMDD.csv` |
| SE của bài nộp theo năm | `vjst-ojs editors --years 2025,2026` | ~1 giây/bài | `editors-y2025-2026-YYYYMMDD.csv` |
| Phản biện quá hạn theo SE (chạy đủ các bước) | `vjst-ojs overdue` | ~10 phút | `overdue-YYYYMMDD.csv` |
| Thống kê số bài theo SE và năm (chạy đủ các bước) | `vjst-ojs workload 2025,2026` | 15–25 phút | `se-workload-YYYYMMDD.csv` |
| Chỉ tạo lại báo cáo từ dữ liệu đã tải | `vjst-ojs report-overdue` / `report-workload` | vài giây | như trên |

Lệnh nào chạy lâu thì cho chạy nền và chờ thông báo hoàn tất. Không hỏi lại trạng thái liên tục.

## Quy tắc

- Chỉ đọc: chỉ gửi yêu cầu GET tới API `/api/v1/submissions` và bảng Participants. Mọi việc ghi lên OJS (mời phản biện, ra quyết định...) vẫn làm qua trình duyệt, dùng `vjst-ojs-manager` và `vjst-invite-reviewer-on-ojs`.
- Báo cáo Articles của OJS (`ojs articles fetch`) đang lỗi 500 ở phía máy chủ, nên lệnh `articles` lấy dữ liệu qua API.
- Section editor được đọc ở bảng Participants của vòng Submission (stageId=1). Ở VJST, nhóm SE không có quyền vào Copyediting và Production.
- Khi trình bày kết quả, nêu rõ các giới hạn:
  - Chỉ thấy người đang được gán vào bài tại thời điểm hiện tại.
  - Bài có 2 SE được tính cho cả hai.
  - "Gửi phản biện" nghĩa là bài có ít nhất một lượt mời phản biện.
  - Danh sách quá hạn có cả các bài cũ (2022–2024) vẫn treo ở Queued/Review.
- Các file CSV có tên và email phản biện, là dữ liệu bảo mật. Chỉ trích những cột cần thiết khi báo cáo.

## Lỗi thường gặp

- `Login failed`: sai hoặc đã đổi mật khẩu. Bảo người dùng tự sửa:
  - Windows: `notepad "$env:USERPROFILE\.config\ojs\.env"`
  - macOS: `open -e ~/.config/ojs/.env`
  Không tự nhập mật khẩu.
- Không tìm thấy `ojs`: cài lại bằng `uv tool install ojs==0.11.3`.
- Muốn đổi nơi lưu dữ liệu: sửa `OJS_DOWNLOADS_DIR` trong `.config/ojs/.env`.
