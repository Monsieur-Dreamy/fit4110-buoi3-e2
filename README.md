# FIT4110 - Lab buổi 3 - Nhóm E2 · Người dự (Đội A · EventHub)

Lớp KHMT18-01. Thành viên: Lê Minh Hoàng, Nguyễn Tấn Đạt, Phạm Đăng Quốc Dũng, Nguyễn Tuấn Vũ, Ngô Việt Anh.

**Provider:** nhóm E2, chạy API người dự trên máy Radmin `26.142.160.196:8000`.
**Consumer:** nhóm E5, gọi bằng Postman qua mạng Radmin (máy `26.206.47.15`).
Ngày thử: 15/12/2026.

## Chạy server

```powershell
cd src
$env:PORT='8000'
python participants_api.py
```

Cửa sổ phải hiện `Serving participants API on 0.0.0.0:8000`. Python 3, chỉ dùng thư viện chuẩn.

## Kết quả thật

| Lượt thử | URL | Kết quả | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| /health tại provider | `http://127.0.0.1:8000/health` | 200 | `evidence/01-health-provider.png`, `evidence/03-log-provider.png` | Đạt |
| Endpoint v1 tại provider | `http://127.0.0.1:8000/v1/participants/u-1` | 200 | `evidence/03-log-provider.png` | Đạt |
| /health từ consumer qua Radmin | `http://26.142.160.196:8000/health` | 200 | `evidence/02a-health-consumer.png`, `evidence/03-log-provider.png` | Đạt |
| Endpoint v1 từ consumer qua Radmin | `http://26.142.160.196:8000/v1/participants/u-1` | 200, id u-1 | `evidence/02-endpoint-consumer.png`, `evidence/03-log-provider.png` | Đạt |

### Ca thành công và ca lỗi

| | Ca thành công | Ca lỗi |
|---|---|---|
| Request | `GET /v1/participants/u-1` | `POST /v1/participants`, body `{"email":"c@example.com"}` (thiếu `full_name`) |
| Kết quả | 200 Participant | 400 `INVALID_INPUT`, "Thiếu full_name" |
| X-Request-Id | `buoi3-E2-cross-01` | `buoi3-E2-err-01` |
| Log provider | `[19:31:00] 26.206.47.15 GET /v1/participants/u-1 -> 200 requestId=buoi3-E2-cross-01` | `[19:35:00] 26.206.47.15 POST /v1/participants -> 400 requestId=buoi3-E2-err-01` |
| Ảnh | `evidence/02-endpoint-consumer.png` | `evidence/04-ca-loi.png` |

### Chưa thử

404 và 409 qua Radmin, ca thiếu token và thiếu quyền (hợp đồng v1 chưa khai 401/403, xem T-03), BE phụ thuộc tạm dừng, FE gọi hai BE.

## Tệp trong kho

`openapi.yaml` (v1.0.0), `src/participants_api.py`, `postman/collection.json`, `postman/environment.example.json`, `registry.md`, `tickets.md`, `evidence/`.

Mọi dữ liệu thử là dữ liệu giả. Kho không chứa mật khẩu mạng hay token thật.
