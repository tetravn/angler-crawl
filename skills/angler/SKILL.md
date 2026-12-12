---
name: angler
description: Dùng khi người dùng nhắc Angler hoặc muốn dùng Angler để tìm kiếm web, đọc nội dung từ URL, crawl website hay khám phá các API đang có.
---

# Angler

Đọc hướng dẫn từ gateway đang chạy. Mặc định dùng Angler local; đặt `ANGLER_BASE_URL` nếu gateway chạy ở địa chỉ khác. Chỉ đặt `ANGLER_API_KEY` nếu gateway yêu cầu xác thực.

```bash
base="${ANGLER_BASE_URL:-http://localhost:17300}"
auth=()
if [[ -n "${ANGLER_API_KEY:-}" ]]; then
  auth=(-H "Authorization: Bearer $ANGLER_API_KEY")
fi
curl -fsS --max-time 15 "${auth[@]}" "${base%/}/llms.txt"
```

1. Chọn endpoint từ `/llms.txt`. Với API tương thích Firecrawl, tra `/openapi.json` để biết method, trường bắt buộc và kiểu dữ liệu; theo `$ref` đến schema nếu cần.
2. Gọi endpoint qua cùng gateway và dùng lại cấu hình xác thực ở trên. Chỉ gửi Bearer đến gateway đã cấu hình, không gửi đến URL nguồn. Nếu API trả job ID, theo hướng dẫn của endpoint để lấy kết quả cuối.
3. Kiểm tra lỗi và cảnh báo trước khi dùng kết quả. Khi trả lời dựa trên nội dung web, dẫn URL nguồn.
