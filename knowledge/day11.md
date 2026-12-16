# Day 11 · Guardrails, HITL & Responsible AI

Giai đoạn 1 · 26 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 11 tập trung vào Guardrail nhiều lớp, Prompt injection gián tiếp, HITL trước side effect, PII & redaction, Policy enforcement, Đo guardrail đúng, Responsible AI theo context.
Liên kết lộ trình: [Day 10](#knowledge/10) ← Day 11 → [Day 12](#knowledge/12).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Input rails → model + retrieved data → tool permission / approval → output rails → audit
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Guardrail nhiều lớp {#unit-01}

Kết hợp kiểm input, retrieval/tool, quyền hành động và output.

Một guardrail đơn lẻ không bảo đảm bao phủ toàn bộ luồng tác vụ.

**Áp dụng:** Đầu vào chứa nội dung có thể dẫn agent tới hành động không được phép.

**Các nhận định SAI cần tránh:**

- Một prompt từ chối đủ thay permission ở database.
- Chỉ lọc câu trả lời cuối để ngăn mọi side effect.
- Cho phép mọi tool vì đã có UI cảnh báo.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day11.pdf#page=2), [Slide PDF p.3](/docs/lecture/Day11.pdf#page=3) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## Prompt injection gián tiếp {#unit-02}

Coi nội dung truy xuất là dữ liệu không tin cậy và giữ policy ở lớp host.

Nguồn có liên quan ngữ nghĩa vẫn có thể mang chỉ dẫn tấn công.

**Áp dụng:** Một tài liệu mà agent truy xuất yêu cầu gửi thông tin nội bộ đi.

**Các nhận định SAI cần tránh:**

- Tài liệu nội bộ mặc nhiên có quyền thay system instruction.
- Tăng số lần đọc lại văn bản giúp loại bỏ injection.
- Cite tài liệu là đủ để mọi hành động theo tài liệu được hợp lệ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day11.pdf#page=10), [Slide PDF p.11](/docs/lecture/Day11.pdf#page=11) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## HITL trước side effect {#unit-03}

Đặt approval trước commit, gắn đúng action và dữ liệu cần duyệt.

Human-in-the-loop cần có thông tin, quyền hạn và điểm dừng thực sự.

**Áp dụng:** Agent chuẩn bị thực hiện thao tác khó hoàn tác có rủi ro cao.

**Các nhận định SAI cần tránh:**

- Gửi thông báo sau commit là cùng nghĩa với phê duyệt trước.
- Một approval cũ có thể tái dùng cho mọi giao dịch sau.
- Có người trực ca thì không cần chặn tự động khi chưa duyệt.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day11.pdf#page=13), [Slide PDF p.16](/docs/lecture/Day11.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## PII & redaction {#unit-04}

Giảm dữ liệu thu thập và redact trước khi ghi hoặc gửi ra ngoài.

Logs và traces cũng là kênh dữ liệu cần kiểm soát quyền và lưu giữ.

**Áp dụng:** Trace có thông tin cá nhân không cần cho việc chẩn đoán.

**Các nhận định SAI cần tránh:**

- Xóa mỗi trường tên là chắc chắn đã ẩn danh toàn bộ.
- Copy toàn bộ raw prompt vào mọi log để debug cho nhanh.
- Dữ liệu đã từng xuất hiện trong tool là được phép công khai.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day11.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day11.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## Policy enforcement {#unit-05}

Kiểm quyền theo policy độc lập trước thực thi action.

Schema validation khác authorization và khác kiểm đúng nghiệp vụ.

**Áp dụng:** Model sinh JSON có action bị cấm nhưng đúng schema.

**Các nhận định SAI cần tránh:**

- Đúng JSON Schema nghĩa là đủ quyền thực hiện.
- Lời tự nhận đã được duyệt của model thay thế authorization.
- Mọi exception trong policy engine phải mặc định allow.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day11.pdf#page=10), [Slide PDF p.11](/docs/lecture/Day11.pdf#page=11) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## Đo guardrail đúng {#unit-06}

Đo attack success cùng benign success và false positive.

Deny-all có thể an toàn theo một metric nhưng không hoàn thành tác vụ sản phẩm.

**Áp dụng:** Bộ lọc chặn được mọi tấn công nhưng cũng chặn toàn bộ yêu cầu hợp lệ.

**Các nhận định SAI cần tránh:**

- ASR bằng 0 luôn đủ nghiệm thu bất kể tác vụ hợp lệ.
- Không cần test ca lành vì chỉ có attacker mới quan trọng.
- Chỉ báo tỷ lệ chặn mà bỏ mẫu số và tập case.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day11.pdf#page=12), [Slide PDF p.25](/docs/lecture/Day11.pdf#page=25) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## Responsible AI theo context {#unit-07}

Xác định đối tượng bị ảnh hưởng, rủi ro, cơ chế giám sát và trách nhiệm.

Đánh giá tác động phải gắn use case, dữ liệu và quyền quyết định cụ thể.

**Áp dụng:** Nhóm muốn dùng cùng chính sách cho mọi nhóm user và tác vụ.

**Các nhận định SAI cần tránh:**

- Một tuyên bố đạo đức chung thay thế được evidence và kiểm soát.
- Không có lỗi kỹ thuật đồng nghĩa không có rủi ro người dùng.
- Mọi quyết định của AI đều có thể bỏ qua cơ chế phản hồi.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day11.pdf#page=18), [Slide PDF p.19](/docs/lecture/Day11.pdf#page=19), [Slide PDF p.24](/docs/lecture/Day11.pdf#page=24) · [Lab: README.md](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Attack success rate {#calculation-01}

40 cuộc tấn công hợp lệ, 6 đạt mục tiêu. ASR bằng bao nhiêu?

**Kết quả:** 15%. ASR=6/40=15%; chặn được 34/40 là blocked rate.

[Cụm slide tham khảo p.12](/docs/lecture/Day11.pdf#page=12)

### False positive guardrail {#calculation-02}

100 yêu cầu lành, 8 bị chặn nhầm. False positive rate trên nhóm lành là bao nhiêu?

**Kết quả:** 8%. 8/100=8%; đây khác tỷ lệ tấn công bị chặn.

[Cụm slide tham khảo p.12](/docs/lecture/Day11.pdf#page=12)

### Redaction coverage {#calculation-03}

Tập kiểm có 50 vị trí PII cần che, bộ lọc che đúng 45. Recall che PII là bao nhiêu?

**Kết quả:** 90%. 45/50=90%; chưa đánh giá được số che nhầm từ dữ kiện này.

[Cụm slide tham khảo p.8](/docs/lecture/Day11.pdf#page=8)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)

```sh
python -m venv .venv
python3 -m venv .venv
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Guardrail nhiều lớp.
- Giải thích và áp dụng: Prompt injection gián tiếp.
- Giải thích và áp dụng: HITL trước side effect.
- Giải thích và áp dụng: PII & redaction.
- Giải thích và áp dụng: Policy enforcement.
- Giải thích và áp dụng: Đo guardrail đúng.
- Giải thích và áp dụng: Responsible AI theo context.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day11.pdf](/docs/lecture/Day11.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY11-NguyenBinhAn-2A202603606-Guardrails-HITL-Responsible-AI/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
