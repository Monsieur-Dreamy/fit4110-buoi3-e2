# Ticket - Lab buổi 3, nhóm E2

## T-01 - GET u-1 ra 404 do dấu chấm thừa ở cuối URL (đã xử lý)
- **Bước tái hiện:** `GET http://127.0.0.1:8000/v1/participants/u-1.` (có dấu chấm cuối)
- **Kỳ vọng → thực tế:** kỳ vọng 200 như u-1 → thực tế 404 `PARTICIPANT_NOT_FOUND`
- **Bằng chứng, ID:** log 19:25:11 `srv-252b37f0` và 19:25:50 `srv-4070d3fc`; bỏ dấu chấm gọi lại ra 200 (19:25:23, `srv-6e77ea37`)
- **Người xử lý, hạn:** người gõ URL ở E2, đã sửa 15/12/2026
- **Đã xác nhận:** Có

## T-02 - Lượt /health của E5 thiếu X-Request-Id (đã xử lý)
- **Bước tái hiện:** E5 gọi `GET http://26.142.160.196:8000/health` trong Postman, tab Headers chưa có `X-Request-Id`
- **Kỳ vọng → thực tế:** kỳ vọng requestId do E5 đặt → thực tế server tự sinh `srv-95c52f25`, không nối được với ảnh Postman
- **Bằng chứng, ID:** log 19:26:43, `srv-95c52f25`
- **Người xử lý, hạn:** E5; các lượt sau đã thêm `X-Request-Id` (`buoi3-E2-cross-01`, `buoi3-E2-err-01`), 15/12/2026
- **Đã xác nhận:** Có

## T-03 - Hợp đồng v1.0.0 chưa khai 401/403 (chưa xử lý)
- **Bước tái hiện:** mở `openapi.yaml` v1.0.0, tìm phản hồi 401 và 403 cho `POST /v1/participants`
- **Kỳ vọng → thực tế:** kỳ vọng có khai ca thiếu token và thiếu quyền → thực tế hợp đồng chỉ khai 201, 400, 409, 404; code chưa bật xác thực
- **Bằng chứng, ID:** `openapi.yaml` v1.0.0
- **Người xử lý, hạn:** E2, đề xuất bổ sung ở v1.0.1 trước buổi 4
- **Đã xác nhận:** Chưa
