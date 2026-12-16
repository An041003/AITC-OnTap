# Day 14 · Deployment, Benchmark & Observability

Giai đoạn 1 · 37 trang PDF · 38 câu hỏi.

## Tổng quan {#overview}

Ngày 14 tập trung vào Container & stateless service, Probe & shutdown, Metrics, logs, traces, eval, Correlation & privacy, Latency percentiles & histogram, SLI, SLO & alert, Benchmark công bằng.
Liên kết lộ trình: [Day 13](#knowledge/13) ← Day 14 → [Day 15](#knowledge/15).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Request → service/retrieval/model/tool spans → metrics + logs + traces + eval → alert → hành động
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Container & stateless service {#unit-01}

Đưa state cần dùng chung ra kho ngoài và kiểm graceful shutdown.

Replica khác không tự thấy state cục bộ; request dài cần được xử lý khi deploy.

**Áp dụng:** Agent giữ session trong RAM rồi scale sang nhiều replica.

**Các nhận định SAI cần tránh:**

- Sticky session luôn giải quyết được mọi yêu cầu scale và recovery.
- Tắt process ngay lập tức không thể làm mất request đang chạy.
- Container bảo đảm mọi session RAM tự đồng bộ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day14.pdf#page=2), [Slide PDF p.4](/docs/lecture/Day14.pdf#page=4) · [Lab: CODE_LAB.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/CODE_LAB.md)

## Probe & shutdown {#unit-02}

Tách liveness, readiness và startup theo đúng ý nghĩa của từng probe.

Restart không sửa được lỗi upstream và có thể khuếch đại sự cố.

**Áp dụng:** LLM provider chậm tạm thời làm liveness thất bại và container restart liên tục.

**Các nhận định SAI cần tránh:**

- Gộp mọi dependency vào liveness rồi restart khi bất kỳ dependency nào lỗi.
- Không cần drain request trước SIGTERM.
- Startup probe và quality eval là cùng một kiểm tra.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day14.pdf#page=11) · [Lab: MISSION_ANSWERS.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/MISSION_ANSWERS.md)

## Metrics, logs, traces, eval {#unit-03}

Theo dõi chất lượng đầu ra bên cạnh metrics, logs và traces.

Hạ tầng khỏe không đồng nghĩa tác vụ AI còn đúng.

**Áp dụng:** API trả 200 nhưng câu trả lời sai chính sách ngày càng nhiều.

**Các nhận định SAI cần tránh:**

- Uptime 100% bảo đảm agent trả lời đúng 100%.
- Mỗi log line tự tạo thành một distributed trace đầy đủ.
- Eval chỉ cần trước deploy rồi bỏ trong vận hành.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day14.pdf#page=18), [Slide PDF p.20](/docs/lecture/Day14.pdf#page=20) · [Lab: CODE_LAB.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/CODE_LAB.md)

## Correlation & privacy {#unit-04}

Truyền correlation/trace context và redact dữ liệu nhạy cảm trước ghi log.

Trace phải nối các bước, đồng thời giới hạn nội dung được thu thập.

**Áp dụng:** Một request đi qua retrieval, model và tool nhưng log không nối được.

**Các nhận định SAI cần tránh:**

- In toàn bộ credential vào trace để dễ debug auth.
- Đặt mỗi span một trace ID độc lập để truy vết end-to-end.
- Log càng nhiều raw data luôn càng tốt bất kể quyền lưu trữ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.23](/docs/lecture/Day14.pdf#page=23), [Slide PDF p.25](/docs/lecture/Day14.pdf#page=25) · [Lab: README.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/README.md)

## Latency percentiles & histogram {#unit-05}

Xem p95/p99 và dùng histogram phù hợp cho latency phân phối.

Trung bình hoặc p50 có thể che tail latency; percentile không cộng tuyến tính.

**Áp dụng:** p50 thấp nhưng một nhóm user chờ rất lâu.

**Các nhận định SAI cần tránh:**

- p95 toàn hệ thống bằng trung bình p95 của từng replica.
- Histogram chỉ dùng để đếm tổng request.
- p95 thấp nghĩa không có request nào vượt ngưỡng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.20](/docs/lecture/Day14.pdf#page=20), [Slide PDF p.29](/docs/lecture/Day14.pdf#page=29) · [Lab: 06-lab-complete/benchmark-observability/README.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/06-lab-complete/benchmark-observability/README.md)

## SLI, SLO & alert {#unit-06}

Định nghĩa good events, error budget và xem nhiều cửa sổ burn rate.

Cảnh báo phải liên hệ mục tiêu dịch vụ và hành động cụ thể.

**Áp dụng:** Alert chỉ nhìn lỗi một phút nên báo động liên tục rồi bỏ sót sự cố dài.

**Các nhận định SAI cần tránh:**

- Mỗi spike ngắn đều phải page bất kể ảnh hưởng budget.
- SLO và SLA là cùng một loại cam kết có hệ quả như nhau.
- Một threshold CPU duy nhất đủ cho mọi lỗi chất lượng agent.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.31](/docs/lecture/Day14.pdf#page=31), [Slide PDF p.32](/docs/lecture/Day14.pdf#page=32) · [Lab: CODE_LAB.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/CODE_LAB.md)

## Benchmark công bằng {#unit-07}

Đo cùng workload, điều kiện và quality gate trước khuyến nghị.

Tối ưu vận hành phải đọc đồng thời quality, latency và cost.

**Áp dụng:** Bản sửa latency nhanh hơn nhưng quality giảm mạnh.

**Các nhận định SAI cần tránh:**

- Chỉ lấy latency nhỏ nhất rồi bỏ các lần timeout.
- Thay tập câu benchmark khi so bản trước và sau.
- Có đủ test unit nghĩa là đã đo throughput thật.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.33](/docs/lecture/Day14.pdf#page=33), [Slide PDF p.34](/docs/lecture/Day14.pdf#page=34) · [Lab: README.md](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Availability SLI {#calculation-01}

10.000 request đủ điều kiện, 9.950 là good. Availability bằng bao nhiêu?

**Kết quả:** 99,5%. 9.950/10.000=99,5%; cần định nghĩa good trước đo.

[Cụm slide tham khảo p.31](/docs/lecture/Day14.pdf#page=31)

### Nearest-rank p95 {#calculation-02}

Có 100 latency đã sắp tăng. Theo nearest-rank, p95 ở vị trí nào (đếm từ 1)?

**Kết quả:** 95. ceil(0,95×100)=95; nêu rõ quy ước vì thư viện có thể nội suy.

[Cụm slide tham khảo p.29](/docs/lecture/Day14.pdf#page=29)

### Trace critical path {#calculation-03}

Đường tuần tự gồm retrieve 120 ms, LLM 800 ms, tool 80 ms. Bỏ overhead, tổng latency là bao nhiêu?

**Kết quả:** 1.000 ms. 120+800+80=1.000 ms; không cộng nhánh ngoài critical path.

[Cụm slide tham khảo p.23](/docs/lecture/Day14.pdf#page=23)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/CODE_LAB.md)

```sh
python app.py
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Container & stateless service.
- Giải thích và áp dụng: Probe & shutdown.
- Giải thích và áp dụng: Metrics, logs, traces, eval.
- Giải thích và áp dụng: Correlation & privacy.
- Giải thích và áp dụng: Latency percentiles & histogram.
- Giải thích và áp dụng: SLI, SLO & alert.
- Giải thích và áp dụng: Benchmark công bằng.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day14.pdf](/docs/lecture/Day14.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY14-NguyenBinhAn-2A202603606-Deployment-Benchmark-Observability/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
