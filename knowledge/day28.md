# Day 28 · Capstone · Tổng kết Track 2

Giai đoạn 2 · Track 2 · 24 trang PDF · 40 câu hỏi.

## Tổng quan {#overview}

Ngày 28 tập trung vào Platform end-to-end, Control plane & enforcement, CDC tới Gold version, Thread & user memory, Approval & idempotency, SRE & observability tích hợp, Evidence & reproducible capstone.
Liên kết lộ trình: [Day 27](#knowledge/27) ← Day 28.

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Request → agent/runtime → gateway → MCP tools → versioned data → approved commit → trace/eval/SLO
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Platform end-to-end {#unit-01}

Theo dõi đường request qua agent, gateway, tools và dữ liệu đến outcome.

Các thành phần chạy riêng không chứng minh hợp đồng tích hợp đã đúng.

**Áp dụng:** Capstone chạy nhiều container nhưng request vẫn thất bại ở điểm nối.

**Các nhận định SAI cần tránh:**

- Có đủ container Running nghĩa là tất cả case nghiệp vụ pass.
- Chỉ cần kiểm model endpoint để nghiệm thu toàn hệ thống.
- Mỗi service được tự đổi contract mà không báo consumer.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day28.pdf#page=2), [Slide PDF p.14](/docs/lecture/Day28.pdf#page=14) · [Lab: docs/PLATFORM-INTEGRATION.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/docs/PLATFORM-INTEGRATION.md)

## Control plane & enforcement {#unit-02}

Gateway/PEP kiểm tool scope và identity trước mỗi action.

Mô tả tool và prompt không phải nơi cấp quyền thực thi.

**Áp dụng:** Agent có thể chọn tool nhưng không được tự cấp quyền gọi mọi backend.

**Các nhận định SAI cần tránh:**

- Có tên tool trong prompt là đủ authorization.
- Agent tự khai role admin sẽ được phép ghi dữ liệu.
- Một lần auth thành công cho phép bỏ policy của mọi tool sau.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day28.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day28.pdf#page=6) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/README.md)

## CDC tới Gold version {#unit-03}

Giữ ingestion semantics, version Gold và lineage tới output của request.

Version dữ liệu giúp tái tạo và phân tích sự cố xuyên pipeline.

**Áp dụng:** Câu trả lời cần chỉ ra phiên bản dữ liệu mà query đã đọc.

**Các nhận định SAI cần tránh:**

- Chỉ ghi latest là đủ tái lập mọi câu trả lời cũ.
- Có snapshot nghĩa là không cần quality gate trước publish.
- Mọi vector cũ tự cập nhật khi Gold đổi version.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day28.pdf#page=11), [Slide PDF p.12](/docs/lecture/Day28.pdf#page=12) · [Lab: pseudocode/01-pipeline.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/pseudocode/01-pipeline.md)

## Thread & user memory {#unit-04}

Namespace state theo đúng tenant/user/thread và kiểm quyền khi truy cập.

Checkpointer lưu tiến trình; store dài hạn có phạm vi khác session state.

**Áp dụng:** Hai tenant có cùng user_id nhưng không được chia sẻ hội thoại.

**Các nhận định SAI cần tránh:**

- Trùng user_id nghĩa là được dùng chung memory giữa mọi tenant.
- Thread key tự là credential nên không cần authorization.
- Lưu state trong RAM một process đủ cho durable restart.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day28.pdf#page=9), [Slide PDF p.20](/docs/lecture/Day28.pdf#page=20) · [Lab: docs/API-SPEC.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/docs/API-SPEC.md)

## Approval & idempotency {#unit-05}

Gắn approval với action và dùng ledger idempotency cho commit.

Durable task phải giữ được tiến độ mà không nhân đôi side effect.

**Áp dụng:** Task duyệt hạn mức được resume sau restart và có nguy cơ ghi hai lần.

**Các nhận định SAI cần tránh:**

- Resume nghĩa là tự cấp lại mọi quyền đã từng thấy.
- Checkpoint bảo đảm ngân hàng ngoài không thể ghi trùng mà không cần key.
- Dùng key ngẫu nhiên mới mỗi lần retry vẫn chống trùng cùng task.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day28.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day28.pdf#page=8) · [Lab: docs/API-SPEC.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/docs/API-SPEC.md)

## SRE & observability tích hợp {#unit-06}

Nối trace, metric, version và SLO để khoanh bottleneck đúng tầng.

HTTP success, task quality và latency là các chiều phải đo riêng.

**Áp dụng:** Một câu trả lời chậm có thể do LLM, retrieval hoặc queue.

**Các nhận định SAI cần tránh:**

- Mọi timeout đều do model yếu nên chỉ cần tăng model size.
- Một dashboard CPU thay được trace tool và data lineage.
- Benchmark demo của đề luôn bằng kết quả máy đang chạy.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day28.pdf#page=13), [Slide PDF p.17](/docs/lecture/Day28.pdf#page=17) · [Lab: PLATFORM_README.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/PLATFORM_README.md)

## Evidence & reproducible capstone {#unit-07}

Ghi rõ profile, môi trường, lệnh, kết quả và giới hạn quan sát được.

Điều chỉnh kiến trúc phải được công bố; không biến giả định thành số đo.

**Áp dụng:** Profile giảm RAM chạy được nhưng không đạt một số SLO tham chiếu.

**Các nhận định SAI cần tránh:**

- Sửa SLO sau chạy để báo mọi tiêu chí đều đạt.
- Thay output measurement bằng số reference để dễ so báo cáo.
- Có Git push nghĩa là mọi bước demo và nộp bài đã được xác nhận.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.21](/docs/lecture/Day28.pdf#page=21), [Slide PDF p.23](/docs/lecture/Day28.pdf#page=23) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### E2E critical path {#calculation-01}

Request tuần tự qua gateway 20 ms, retrieve 80 ms, LLM 900 ms, commit 50 ms. Bỏ overhead khác, tổng là bao nhiêu?

**Kết quả:** 1.050 ms. 20+80+900+50=1.050 ms; đây là giả định tuần tự.

[Cụm slide tham khảo p.17](/docs/lecture/Day28.pdf#page=17)

### Compound task reliability {#calculation-02}

Ba bước độc lập có xác suất đúng 0,9; task cần cả ba đúng. Xác suất thành công là bao nhiêu?

**Kết quả:** 72,9%. 0,9^3=0,729; giả định độc lập là điều kiện của bài tập.

[Cụm slide tham khảo p.17](/docs/lecture/Day28.pdf#page=17)

### Bottleneck capacity {#calculation-03}

Ba service nối tiếp có capacity ổn định 100, 30, 80 req/s; không queue vô hạn. Trần throughput thô của chuỗi là bao nhiêu?

**Kết quả:** 30 req/s. min(100,30,80)=30; chưa khẳng định SLO tại trần này.

[Cụm slide tham khảo p.16](/docs/lecture/Day28.pdf#page=16)

### Quality-qualified demo {#calculation-04}

10 case tích hợp đều trả HTTP 200; 8 đúng rubric và 7 trong số 8 đạt SLO. Bao nhiêu case đạt cả ba điều kiện?

**Kết quả:** 7 case. Lấy giao các điều kiện; HTTP success một mình không phải task/SLO success.

[Cụm slide tham khảo p.22](/docs/lecture/Day28.pdf#page=22)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/docs/PLATFORM-INTEGRATION.md)

```sh
make test-platform
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Platform end-to-end.
- Giải thích và áp dụng: Control plane & enforcement.
- Giải thích và áp dụng: CDC tới Gold version.
- Giải thích và áp dụng: Thread & user memory.
- Giải thích và áp dụng: Approval & idempotency.
- Giải thích và áp dụng: SRE & observability tích hợp.
- Giải thích và áp dụng: Evidence & reproducible capstone.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day28.pdf](/docs/lecture/Day28.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY28-WAWC-Capstone-Lab/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
