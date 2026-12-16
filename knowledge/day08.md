# Day 08 · From Workflows to Agents

Giai đoạn 1 · 24 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 08 tập trung vào Control flow & mức tự chủ, Workflow patterns, Host boundary & money, Durable execution & idempotency, Handoff allowlist, Pass@k và pass^k, So sánh kiến trúc bằng evidence.
Liên kết lộ trình: [Day 07](#knowledge/7) ← Day 08 → [Day 09](#knowledge/9).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Claim → workflow / agent / orchestrator / swarm → host policy + approval → idempotent ledger
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Control flow & mức tự chủ {#unit-01}

Dùng workflow cố định nếu nó vượt cùng quality gate của bài toán.

Điểm khác biệt là ai quyết định bước tiếp theo: code hay model.

**Áp dụng:** Các bước xử lý claim có thể xác định đầy đủ trước khi chạy.

**Các nhận định SAI cần tránh:**

- Một workflow có nhiều bước luôn là multi-agent.
- Single agent tự động đáng tin hơn code có thứ tự cố định.
- Chọn kiến trúc nhiều agent trước rồi hạ tiêu chí để nó pass.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day08.pdf#page=3), [Slide PDF p.4](/docs/lecture/Day08.pdf#page=4) · [Lab: README.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

## Workflow patterns {#unit-02}

Dùng parallelization khi độc lập, routing khi cần phân luồng theo loại input.

Pattern phải phản ánh phụ thuộc dữ liệu và điều kiện hoàn thành.

**Áp dụng:** Các phần việc độc lập cần được thực hiện rồi tổng hợp kết quả.

**Các nhận định SAI cần tránh:**

- Chạy song song mọi bước dù bước sau cần output bước trước.
- Routing nghĩa là mỗi worker tự ghi tiền không cần host.
- Evaluator-optimizer không cần giới hạn số vòng sửa.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day08.pdf#page=6), [Slide PDF p.8](/docs/lecture/Day08.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

## Host boundary & money {#unit-03}

Host kiểm policy, approval và giới hạn trước khi ghi ledger.

Model có thể đọc và soạn; quyền ghi tiền và invariant nằm ở code.

**Áp dụng:** Worker đề nghị một khoản hoàn tiền vượt policy.

**Các nhận định SAI cần tránh:**

- Chỉ cần model hứa tuân thủ trần tiền trong prompt.
- Mỗi worker tự tạo ledger riêng để tránh phải phối hợp.
- Một đề xuất tiền từ model đã là giao dịch được duyệt.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.19](/docs/lecture/Day08.pdf#page=19), [Slide PDF p.22](/docs/lecture/Day08.pdf#page=22) · [Lab: README.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

## Durable execution & idempotency {#unit-04}

Dùng state bền vững và idempotency key cho side effect khi chạy lại.

Replay không được tạo thêm refund dù activity có thể được thực thi lại.

**Áp dụng:** Workflow crash sau khi thực hiện refund nhưng trước khi báo hoàn thành.

**Các nhận định SAI cần tránh:**

- Chạy lại mọi hành động không cần kiểm khóa vì đã có checkpoint.
- Checkpoint tự bảo đảm mọi external API là exactly-once.
- Đổi idempotency key sau mỗi retry của cùng một claim.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day08.pdf#page=13), [Slide PDF p.16](/docs/lecture/Day08.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

## Handoff allowlist {#unit-05}

Chỉ chuyển dữ kiện tối thiểu theo allowlist và contract của handoff.

Brief cần đủ mục tiêu, phạm vi, bằng chứng và output; không mang secret.

**Áp dụng:** Orchestrator chuyển ticket cho investigator nhưng ticket chứa secret.

**Các nhận định SAI cần tránh:**

- Gửi toàn bộ state để worker có nhiều context nhất.
- Redact trace sau khi đã gửi secret cho agent ngoài là đủ.
- Worker được sửa policy vì nhận brief từ orchestrator.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day08.pdf#page=18), [Slide PDF p.21](/docs/lecture/Day08.pdf#page=21) · [Lab: docs/architecture.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/docs/architecture.md)

## Pass@k và pass^k {#unit-06}

Phân biệt có ít nhất một lần thành công với thành công ở mọi lần lặp.

Độ tin cậy lặp lại khác khả năng tìm được một lần may mắn.

**Áp dụng:** Một claim có lúc pass có lúc fail qua các seed.

**Các nhận định SAI cần tránh:**

- Pass@5 và pass^5 luôn là cùng một thống kê.
- Trung bình cao chứng minh mọi claim đều ổn định qua seed.
- Trial chưa có nhãn vẫn tính vào số trial pass.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day08.pdf#page=11), [Slide PDF p.12](/docs/lecture/Day08.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

## So sánh kiến trúc bằng evidence {#unit-07}

So cùng case, seed và bảng giá; chọn mức tự chủ thấp nhất đáp ứng yêu cầu.

Cost/success và độ ổn định cần đọc cùng pass rate và trace.

**Áp dụng:** Swarm có vẻ thông minh nhưng tiêu tốn nhiều call và khó debug.

**Các nhận định SAI cần tránh:**

- Càng nhiều agent thì mặc nhiên càng đúng.
- Dùng tập test dễ hơn riêng cho swarm để so với workflow.
- Không cần đo chi phí các lần chạy thất bại.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day08.pdf#page=10), [Slide PDF p.12](/docs/lecture/Day08.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### pass^5 probability {#calculation-01}

Mỗi lượt thành công độc lập với p=0,8. Xác suất cả 5 lượt thành công là bao nhiêu?

**Kết quả:** 0,32768. Với giả định độc lập đã cho, pass^5 = p^5 = 0,8^5.

[Cụm slide tham khảo p.11](/docs/lecture/Day08.pdf#page=11)

### pass@5 probability {#calculation-02}

Mỗi lượt thành công độc lập với p=0,8. Xác suất ít nhất một lần thành công trong 5 lượt là bao nhiêu?

**Kết quả:** 0,99968. 1−(1−p)^5 = 1−0,2^5; khác p^5.

[Cụm slide tham khảo p.11](/docs/lecture/Day08.pdf#page=11)

### Idempotency ledger {#calculation-03}

Cùng claim bị retry 4 lần sau một commit; tất cả dùng refund:claim_id. Có tối đa bao nhiêu refund hợp lệ cho claim?

**Kết quả:** 1 refund. Khóa idempotency ổn định làm mọi lần lặp trả cùng kết quả ghi.

[Cụm slide tham khảo p.16](/docs/lecture/Day08.pdf#page=16)

### Cost per success {#calculation-04}

Tổng 100 trial tốn 20 USD, 80 trial thành công. Cost/success là bao nhiêu?

**Kết quả:** 0,25 USD. 20/80 = 0,25; tổng cost bao gồm cả trial thất bại.

[Cụm slide tham khảo p.12](/docs/lecture/Day08.pdf#page=12)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Control flow & mức tự chủ.
- Giải thích và áp dụng: Workflow patterns.
- Giải thích và áp dụng: Host boundary & money.
- Giải thích và áp dụng: Durable execution & idempotency.
- Giải thích và áp dụng: Handoff allowlist.
- Giải thích và áp dụng: Pass@k và pass^k.
- Giải thích và áp dụng: So sánh kiến trúc bằng evidence.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day08.pdf](/docs/lecture/Day08.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY08-The-SaoCungDuoc-Team-FromWorkflowsToAgents/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
