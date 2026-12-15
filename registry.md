# Registry dịch vụ - nhóm E2 · Người dự (Đội A · EventHub)

| Mục | Giá trị |
|---|---|
| Dịch vụ | e2-participant |
| Provider | Nhóm E2 |
| Consumer buổi 3 | Nhóm E5 |
| IP Radmin | 26.142.160.196 |
| Cổng | 8000 |
| Base URL | http://26.142.160.196:8000 |
| Phiên bản hợp đồng | v1.0.0 (`openapi.yaml`) |

## Endpoint

| Method | Path | Thành công | Lỗi |
|---|---|---|---|
| GET | `/health` | 200 `{"status":"ok","service":"e2-participant"}` | không có |
| POST | `/v1/participants` | 201 Participant | 400 `INVALID_INPUT`, 409 `EMAIL_EXISTS` |
| GET | `/v1/participants/{participant_id}` | 200 Participant | 404 `PARTICIPANT_NOT_FOUND` |

Body lỗi luôn có dạng `{ "code", "message", "requestId" }`. Header `X-Request-Id` do consumer gửi sẽ được trả lại và ghi vào log.
