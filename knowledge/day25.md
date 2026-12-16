# Day 25 · SRE cho dịch vụ AI

Giai đoạn 2 · Track 2 · 14 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 25 tập trung vào SLI, SLO và SLA, Error budget & burn rate, Retry, backoff, jitter, Circuit breaker & fallback, Token bucket & load shedding, Open-loop load & Little's law, Runbook & postmortem.
Liên kết lộ trình: [Day 24](#knowledge/24) ← Day 25 → [Day 26](#knowledge/26).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
SLI/SLO → error budget → admission/retry/breaker → load test → burn alert → runbook/postmortem
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## SLI, SLO và SLA {#unit-01}

SLI là phép đo; SLO là mục tiêu; SLA là cam kết có điều khoản hệ quả.

Phải định nghĩa good/total events và cửa sổ áp dụng trước khi diễn giải tỷ lệ.

**Áp dụng:** Dịch vụ cần xác định mức chấp nhận được và cách đo trải nghiệm user.

**Các nhận định SAI cần tránh:**

- SLO chính là mọi sample CPU đã thu thập.
- Một SLA luôn giống hoàn toàn SLO nội bộ về ngưỡng và hệ quả.
- Availability cao tự chứng minh quality của mọi câu trả lời.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day25.pdf#page=4), [Slide PDF p.5](/docs/lecture/Day25.pdf#page=5) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)

## Error budget & burn rate {#unit-02}

So tốc độ lỗi với phần lỗi được phép của SLO và dùng nhiều cửa sổ.

Burn rate nối lỗi ngắn hạn với nguy cơ tiêu hết budget dài hạn.

**Áp dụng:** Dịch vụ tiêu hao ngân sách lỗi nhanh trong một giờ dù tháng chưa hết.

**Các nhận định SAI cần tránh:**

- Burn rate bằng error rate mà không cần biết SLO.
- Error budget không thay đổi khi đổi SLO.
- Một giờ lỗi nhẹ không bao giờ ảnh hưởng ngân sách tháng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day25.pdf#page=6), [Slide PDF p.7](/docs/lecture/Day25.pdf#page=7) · [Lab: docs/GUIDE.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/docs/GUIDE.md)

## Retry, backoff, jitter {#unit-03}

Giới hạn retry, tôn trọng retry-after và dùng backoff có jitter.

Retry có thể khuếch đại tải khi upstream đang quá tải.

**Áp dụng:** Provider trả 429 cùng retry-after và client đồng loạt gọi lại.

**Các nhận định SAI cần tránh:**

- Retry càng dồn dập càng giúp provider hồi phục nhanh.
- Mọi lỗi 4xx đều retry vô hạn.
- Không cần idempotency cho thao tác ghi vì đang xử lý lỗi.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day25.pdf#page=8), [Slide PDF p.9](/docs/lecture/Day25.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)

## Circuit breaker & fallback {#unit-04}

Mở circuit để ngắt call tạm thời, thăm dò half-open và kiểm fallback.

Fallback là đường suy giảm có kiểm soát, cần đo quality lẫn latency.

**Áp dụng:** Upstream lỗi liên tiếp và retry không còn tạo giá trị.

**Các nhận định SAI cần tránh:**

- Circuit open nghĩa là tiếp tục gửi mọi request như cũ.
- Half-open cho phép tải vô hạn để kiểm recovery nhanh hơn.
- Fallback luôn có chất lượng giống hệt model chính.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day25.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)

## Token bucket & load shedding {#unit-05}

Áp rate limit và admission theo tenant, shed khi không còn khả năng đạt SLO.

Rate limit kiểm quyền dùng tài nguyên; load shedding bảo vệ service quá tải.

**Áp dụng:** Một tenant dùng gần hết input-token budget khiến tenant khác bị đói.

**Các nhận định SAI cần tránh:**

- Từ chối tenant nhỏ để tenant lớn luôn đạt throughput tối đa.
- Chỉ cần một bucket dùng chung là luôn bảo đảm fairness.
- Nhận mọi request rồi để timeout luôn tốt hơn từ chối sớm có lý do.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day25.pdf#page=9), [Slide PDF p.13](/docs/lecture/Day25.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)

## Open-loop load & Little's law {#unit-06}

Dùng open-loop để quan sát overload và đọc L bằng lambda nhân W đúng điều kiện.

Closed-loop có thể che coordinated omission; cần kiểm knee và goodput.

**Áp dụng:** Benchmark client chờ response mới gửi request kế khiến tải tự giảm lúc service chậm.

**Các nhận định SAI cần tránh:**

- Mọi closed-loop benchmark đều mô phỏng đúng arrival rate ngoài đời.
- Little's law dùng lambda tính theo phút với W theo giây mà không đổi đơn vị.
- Tăng queue vô hạn giúp giảm end-to-end latency.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day25.pdf#page=10), [Slide PDF p.13](/docs/lecture/Day25.pdf#page=13) · [Lab: docs/GUIDE.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/docs/GUIDE.md)

## Runbook & postmortem {#unit-07}

Gắn alert với runbook, owner, kiểm chứng phục hồi và postmortem không đổ lỗi.

Observability có giá trị khi dẫn tới chẩn đoán và hành động cụ thể.

**Áp dụng:** Alert page liên tục nhưng người trực không biết phải làm gì.

**Các nhận định SAI cần tránh:**

- Chỉ cần dashboard đỏ là người trực tự biết mọi root cause.
- Postmortem tập trung tìm người để quy trách nhiệm là mục tiêu chính.
- Sau rollback không cần theo dõi chất lượng hoặc budget còn lại.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day25.pdf#page=11), [Slide PDF p.12](/docs/lecture/Day25.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Monthly error budget {#calculation-01}

SLO availability 99,9% theo thời gian, cửa sổ đúng 30 ngày. Downtime budget là bao nhiêu phút?

**Kết quả:** 43,2 phút. 30×24×60×(1−0,999)=43,2 phút.

[Cụm slide tham khảo p.6](/docs/lecture/Day25.pdf#page=6)

### Burn rate {#calculation-02}

SLO 99%, error rate quan sát 5%. Burn rate bằng bao nhiêu?

**Kết quả:** 5 lần. 0,05/(1−0,99)=5; error allowance là 1%.

[Cụm slide tham khảo p.7](/docs/lecture/Day25.pdf#page=7)

### Little's law {#calculation-03}

Steady state có arrival lambda=20 req/s và W=0,4s. L trung bình là bao nhiêu request?

**Kết quả:** 8 request. L=lambda×W=20×0,4=8; cần hệ ổn định và cùng đơn vị.

[Cụm slide tham khảo p.10](/docs/lecture/Day25.pdf#page=10)

### Retry amplification {#calculation-04}

100 request gốc gây 160 upstream attempts. Retry amplification là bao nhiêu?

**Kết quả:** 1,6 lần. 160/100=1,6; 60 là số attempts tăng thêm, không phải hệ số.

[Cụm slide tham khảo p.9](/docs/lecture/Day25.pdf#page=9)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)

```sh
python3 -m venv .venv && . .venv/bin/activate   # tuỳ chọn; lab chỉ dùng stdlib
python3 check_setup.py                          # phải in "Sẵn sàng."
python3 lab.py baseline                         # ~20 s, sinh results/baseline.json
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: SLI, SLO và SLA.
- Giải thích và áp dụng: Error budget & burn rate.
- Giải thích và áp dụng: Retry, backoff, jitter.
- Giải thích và áp dụng: Circuit breaker & fallback.
- Giải thích và áp dụng: Token bucket & load shedding.
- Giải thích và áp dụng: Open-loop load & Little's law.
- Giải thích và áp dụng: Runbook & postmortem.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day25.pdf](/docs/lecture/Day25.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-Day25-NguyenBinhAn-2A202603606-Site-Reliability-Engineering-for-AI/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
