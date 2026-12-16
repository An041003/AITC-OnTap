# Day 23 · AI Gateway, MCP & A2A

Giai đoạn 2 · Track 2 · 20 trang PDF · 37 câu hỏi.

## Tổng quan {#overview}

Ngày 23 tập trung vào Function Calling vs MCP, Discovery & registry, OAuth audience & token scope, AI gateway governance, A2A task lifecycle, Durable runtime & approval, Multi-tenant boundaries.
Liên kết lộ trình: [Day 22](#knowledge/22) ← Day 23 → [Day 24](#knowledge/24).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Agent → AI/MCP gateway → discovered tool; agent → A2A task → durable state → approved action
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Function Calling vs MCP {#unit-01}

Model sinh lời gọi; client/host và MCP server thực thi theo lớp kết nối.

Function Calling là khả năng model; MCP là giao thức nối công cụ.

**Áp dụng:** Model đề xuất get_weather và ứng dụng cần lấy dữ liệu ngoài.

**Các nhận định SAI cần tránh:**

- MCP bắt model tự chạy trực tiếp mọi hàm Python.
- Function Calling loại bỏ nhu cầu validate arguments.
- Có MCP nghĩa là không còn HTTP/API ở phía dịch vụ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day23.pdf#page=3), [Slide PDF p.7](/docs/lecture/Day23.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md)

## Discovery & registry {#unit-02}

Dùng registry/discovery có schema, version, health và chính sách admission.

Có mô tả tool trong registry chưa chứng minh tool đáng tin.

**Áp dụng:** Agent cần tìm tool theo capability thay vì hard-code từng endpoint.

**Các nhận định SAI cần tránh:**

- Registry là kho credential công khai để mọi agent lấy key.
- Tool tự đăng ký là được phép chạy mọi quyền ngay.
- Discovery tự bảo đảm schema không thay đổi theo phiên bản.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day23.pdf#page=10), [Slide PDF p.12](/docs/lecture/Day23.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md)

## OAuth audience & token scope {#unit-03}

Kiểm issuer, audience, scope và không dùng pass-through token tùy tiện.

Xác thực đúng chữ ký chưa đủ nếu token không được cấp cho resource này.

**Áp dụng:** Một token được cấp cho dịch vụ khác bị chuyển tiếp tới MCP server.

**Các nhận định SAI cần tránh:**

- Bất kỳ JWT có chữ ký hợp lệ đều dùng được ở mọi server.
- Audience là chuỗi trang trí không cần kiểm.
- Đưa token người dùng vào mọi log để dễ debug auth.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day23.pdf#page=11), [Slide PDF p.15](/docs/lecture/Day23.pdf#page=15) · [Lab: 04-platform/README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/04-platform/README.md)

## AI gateway governance {#unit-04}

Đưa auth, virtual keys, budget, routing và telemetry vào cổng kiểm soát phù hợp.

Gateway tập trung kiểm soát nhưng không tự bảo đảm chất lượng mọi output.

**Áp dụng:** Nhiều team gọi nhiều model và khó theo dõi ngân sách/quota.

**Các nhận định SAI cần tránh:**

- Virtual key tự động cho phép bỏ qua budget tenant.
- Fallback không bao giờ thay đổi latency hay quality.
- Mọi client được tự chọn tenant bằng một field không xác thực.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.14](/docs/lecture/Day23.pdf#page=14) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md)

## A2A task lifecycle {#unit-05}

Lưu task state và chuyển trạng thái INPUT_REQUIRED với contract rõ.

Giao việc giữa agent cần trạng thái, định danh và output, không chỉ chat text.

**Áp dụng:** Agent cần thêm dữ liệu từ user trước khi tiếp tục một task dài.

**Các nhận định SAI cần tránh:**

- Agent Card chính là toàn bộ lịch sử của mọi task.
- INPUT_REQUIRED đồng nghĩa task đã thành công.
- Retry sau restart phải tạo task mới và side effect mới mọi lần.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.16](/docs/lecture/Day23.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md)

## Durable runtime & approval {#unit-06}

Dùng checkpoint bền và khóa idempotency gắn đúng hành động.

Resume/replay không được biến approval cũ thành quyền cho action khác.

**Áp dụng:** Một agent nhận approval rồi process restart ngay trước hành động.

**Các nhận định SAI cần tránh:**

- Có checkpoint đồng nghĩa mọi side effect đều tự exactly-once.
- Gọi side effect trước điểm interrupt luôn không có rủi ro replay.
- Approval chỉ cần một biến boolean dùng chung mọi tenant.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.16](/docs/lecture/Day23.pdf#page=16), [Slide PDF p.18](/docs/lecture/Day23.pdf#page=18) · [Lab: assignments/README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/assignments/README.md)

## Multi-tenant boundaries {#unit-07}

Cô lập key, data/memory, tool scope, quota và observability theo tenant.

Handle định danh không thay authorization; noisy neighbour cần admission riêng.

**Áp dụng:** Hai team dùng chung runtime và một team tạo tải lớn.

**Các nhận định SAI cần tránh:**

- Một namespace trong tên tool đủ thay mọi kiểm soát quyền.
- Quota tổng toàn hệ thống tự bảo đảm công bằng từng tenant.
- Chia sẻ memory mọi tenant giúp loại bỏ rủi ro rò rỉ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.17](/docs/lecture/Day23.pdf#page=17) · [Lab: 04-platform/README.md](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/04-platform/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Budgeted calls {#calculation-01}

Virtual key còn budget 0,3 USD; mỗi call tối đa 0,02 USD, không chi phí khác. Tối đa cho phép thêm bao nhiêu call?

**Kết quả:** 15 call. floor(0,3/0,02)=15, cần enforce trên đường call.

[Cụm slide tham khảo p.14](/docs/lecture/Day23.pdf#page=14)

### Admission allowlist {#calculation-02}

Registry có 12 tool; team được phép 5, trong 5 có 1 bị revoke. Team còn được gọi bao nhiêu tool?

**Kết quả:** 4 tool. 5−1=4; hiện diện trong registry không tự cấp quyền.

[Cụm slide tham khảo p.15](/docs/lecture/Day23.pdf#page=15)

### Tenant token quota {#calculation-03}

Tenant có 10.000 input token/phút; đã dùng 8.200. Request mới cần 2.000, không có refill trong lúc xét. Thiếu bao nhiêu token?

**Kết quả:** 200 token. Còn 1.800; 2.000−1.800=200, nên chưa admit.

[Cụm slide tham khảo p.17](/docs/lecture/Day23.pdf#page=17)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md)

```sh
python -m venv .venv && source .venv/bin/activate
python auth_server.py              # terminal 1
python auth_client.py              # terminal 2
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Function Calling vs MCP.
- Giải thích và áp dụng: Discovery & registry.
- Giải thích và áp dụng: OAuth audience & token scope.
- Giải thích và áp dụng: AI gateway governance.
- Giải thích và áp dụng: A2A task lifecycle.
- Giải thích và áp dụng: Durable runtime & approval.
- Giải thích và áp dụng: Multi-tenant boundaries.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day23.pdf](/docs/lecture/Day23.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY23-NguyenBinhAn-2A202603606-AI-Gateway-MCP-A2A/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
