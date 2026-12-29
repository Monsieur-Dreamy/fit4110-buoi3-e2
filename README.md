# E2 - API Người dự (FIT4110 EventHub, Đội A)

Chỉ cần Python 3, không cài thêm thư viện.

## Chạy (PowerShell)

    $env:PORT='8000'
    python participants_api.py

Dữ liệu lưu trong `e2.db` (SQLite, tự tạo), log ghi vào `e2.log`.

## API

| Method | Đường dẫn | Kết quả |
|---|---|---|
| GET | /health | 200 |
| GET | /v1/attendees | 200, danh sách |
| GET | /v1/attendees/{attendee_id} | 200 hoặc 404 NOT_FOUND |

Dữ liệu giả: `att-1` đến `att-3` đủ điều kiện, `att-4` không đủ (`eligible: false`), `att-999` không tồn tại.

## Thử

Import `postman/E2_collection.postman_collection.json`. Máy khác gọi qua Radmin: `http://26.142.160.196:8000`.

## Thử lỗi phụ thuộc

Báo bên gọi trước, nhấn `Ctrl + C` để tắt, bên gọi thử lại (timeout hoặc không kết nối được). Chạy lại server, kiểm `/health` rồi gọi `att-1`.

## Máy khác không gọi được

Kiểm tra Radmin, server đang chạy, firewall đã mở cổng 8000.
