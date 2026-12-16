# Day 26 · LLMOps, AgentOps & Release

Giai đoạn 2 · Track 2 · 21 trang PDF · 37 câu hỏi.

## Tổng quan {#overview}

Ngày 26 tập trung vào Immutable bundle & digest, PASS, FAIL, INCONCLUSIVE, Shadow, canary, full rollout, Approval & override audit, OTel trace context, Drift & online eval, Rollback & reproducibility.
Liên kết lộ trình: [Day 25](#knowledge/25) ← Day 26 → [Day 27](#knowledge/27).

> Nguồn slide và lab có thể khác trọng tâm. Dùng repo K5-Track2-DAY26 đang có nội dung; không dùng thư mục K5-L3L4-Track2-DAY26 rỗng.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Bundle/digest → offline gate → shadow → canary → promote; traces + audit → rollback → regression tests
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Immutable bundle & digest {#unit-01}

Gói prompt, model, tham số và tool schema thành release unit có digest.

Alias production có thể di chuyển; nội dung version đã đăng ký phải bất biến.

**Áp dụng:** Prompt không đổi tên version nhưng model parameters đã bị sửa.

**Các nhận định SAI cần tránh:**

- Chỉ prompt text đủ định danh mọi hành vi của release.
- Sửa bundle đã đăng ký rồi giữ nguyên digest để dễ rollback.
- Nhãn production là hash bất biến của mọi lần deploy.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.1](/docs/lecture/Day26.pdf#page=1), [Slide PDF p.2](/docs/lecture/Day26.pdf#page=2) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## PASS, FAIL, INCONCLUSIVE {#unit-02}

Giữ INCONCLUSIVE khi bằng chứng chưa đủ; không biến thiếu dữ liệu thành PASS.

Gate so cả ngưỡng tuyệt đối và regression theo policy đã chốt.

**Áp dụng:** Candidate thiếu đủ sample để kết luận nhưng chưa thấy lỗi rõ.

**Các nhận định SAI cần tránh:**

- Không có report đồng nghĩa mọi metric đạt.
- Vượt ngưỡng tuyệt đối thì được phép tụt mạnh so baseline.
- INCONCLUSIVE chính là một cách viết khác của PASS.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day26.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day26.pdf#page=6) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## Shadow, canary, full rollout {#unit-03}

Đi theo stage, phân cohort ổn định và có điều kiện chuyển/rollback.

Đơn vị session có thể phù hợp hơn từng lượt chat phụ thuộc nhau.

**Áp dụng:** Muốn thử bản mới trước khi đưa toàn bộ user sang candidate.

**Các nhận định SAI cần tránh:**

- Shadow luôn gây side effect thật giống production.
- Mỗi request cùng session phải ngẫu nhiên đổi variant để cân bằng.
- Canary có ít traffic nên không cần quan sát hay thời gian tối thiểu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day26.pdf#page=6), [Slide PDF p.7](/docs/lecture/Day26.pdf#page=7) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## Approval & override audit {#unit-04}

Gắn approval với đúng digest, lý do, ticket, policy và evidence.

Override là quyết định có trách nhiệm và audit, không sửa kết quả gate.

**Áp dụng:** Hotfix cần override gate do sự cố nhưng rủi ro chưa biến mất.

**Các nhận định SAI cần tránh:**

- Đổi FAIL thành PASS trong report để biểu diễn đã override.
- Một chữ approved không gắn bundle cho phép mọi release sau.
- Xóa audit log sau rollback để tránh gây nhầm lẫn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day26.pdf#page=8) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## OTel trace context {#unit-05}

Truyền context và liên kết root/child span cùng version bundle.

Trace identity và parent relation giúp lần đường đi end-to-end.

**Áp dụng:** Một task đi qua queue và worker nhưng trace bị đứt thành nhiều cây.

**Các nhận định SAI cần tránh:**

- Mỗi span tự sinh trace ID mới để không trùng.
- Log timestamp gần nhau tự bảo đảm mọi event cùng request.
- OTel có nghĩa phải ghi nguyên secret vào span attributes.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day26.pdf#page=12), [Slide PDF p.13](/docs/lecture/Day26.pdf#page=13) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## Drift & online eval {#unit-06}

Theo dõi input/output drift và quality, chuyển case lỗi thành regression tests.

Drift là tín hiệu cần điều tra; không phải mọi drift đều chứng minh quality giảm.

**Áp dụng:** Metric hạ tầng ổn nhưng user feedback xấu đi ở một loại ticket.

**Các nhận định SAI cần tránh:**

- CPU không tăng nghĩa là không có model regression.
- Chỉ cần đổi version label để xóa quality drift.
- Dataset test không cần version nếu câu chữ ít thay đổi.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day26.pdf#page=18), [Slide PDF p.20](/docs/lecture/Day26.pdf#page=20) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## Rollback & reproducibility {#unit-07}

Xác minh digest thực chạy, thời hạn cache và chất lượng sau rollback.

Di chuyển alias không bảo đảm mọi client lập tức thấy cùng phiên bản.

**Áp dụng:** Production alias vừa rollback nhưng cache client còn trỏ bản cũ.

**Các nhận định SAI cần tránh:**

- Bấm rollback nghĩa là mọi request tương lai lập tức đúng.
- Rollback cho phép sửa âm thầm bundle bất biến đã công bố.
- Không cần lưu dataset/judge version vì đã có tên model.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day26.pdf#page=8), [Slide PDF p.21](/docs/lecture/Day26.pdf#page=21) · [Lab: README.md](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Baseline regression {#calculation-01}

Baseline 0,90, candidate 0,86; policy chỉ cho giảm tối đa 0,02. Candidate còn vượt floor 0,80. Gate regression có qua không?

**Kết quả:** Không; giảm 0,04. Delta=0,86−0,90=−0,04 < −0,02; qua floor không bù được regression.

[Cụm slide tham khảo p.5](/docs/lecture/Day26.pdf#page=5)

### Canary cohort {#calculation-02}

Phân canary 10% của 1.000 session độc lập, chọn đúng quota. Bao nhiêu session vào canary?

**Kết quả:** 100 session. 1.000×0,1=100; giữ cùng variant trong session.

[Cụm slide tham khảo p.7](/docs/lecture/Day26.pdf#page=7)

### Budget guardrail in release {#calculation-03}

Job dùng 20 compute-minute giá 0,1 USD/phút và token phí 3 USD. Tổng chi phí hai trục là bao nhiêu?

**Kết quả:** 5 USD. 20×0,1+3=5 USD; cần kiểm cả compute lẫn token.

[Cụm slide tham khảo p.10](/docs/lecture/Day26.pdf#page=10)

### Drift absolute delta {#calculation-04}

Tỷ lệ ticket priority=high đổi từ 10% lên 16%. Mức tăng theo điểm phần trăm là bao nhiêu?

**Kết quả:** 6 điểm phần trăm. 16%−10%=6 điểm phần trăm; tăng tương đối là 60%, khác đơn vị.

[Cụm slide tham khảo p.18](/docs/lecture/Day26.pdf#page=18)

## Lab thực hành {#lab}

**Lab gốc:** `K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Immutable bundle & digest.
- Giải thích và áp dụng: PASS, FAIL, INCONCLUSIVE.
- Giải thích và áp dụng: Shadow, canary, full rollout.
- Giải thích và áp dụng: Approval & override audit.
- Giải thích và áp dụng: OTel trace context.
- Giải thích và áp dụng: Drift & online eval.
- Giải thích và áp dụng: Rollback & reproducibility.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day26.pdf](/docs/lecture/Day26.pdf#page=1)
- [README lab](/docs/lab/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
