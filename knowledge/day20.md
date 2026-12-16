# Day 20 · Data Quality & Governance

Giai đoạn 2 · Track 2 · 34 trang PDF · 38 câu hỏi.

## Tổng quan {#overview}

Ngày 20 tập trung vào Sáu chiều chất lượng, Quarantine & publish gate, Contract evolution & CI, Observability & lineage, Owner, steward & RACI, OPA, PEP và audit, Point-in-time & AI data.
Liên kết lộ trình: [Day 19](#knowledge/19) ← Day 20 → [Day 21](#knowledge/21).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Bronze gate → Silver gate → Gold gate → publish pointer; contract + lineage + policy bảo vệ consumer
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Sáu chiều chất lượng {#unit-01}

Đo completeness, validity, accuracy, consistency, uniqueness và timeliness đúng phạm vi.

Kiểu dữ liệu hợp lệ không chứng minh đúng nghiệp vụ hoặc đủ freshness.

**Áp dụng:** Từng dòng orders hợp kiểu nhưng bảng vẫn có duplicate và dữ liệu cũ.

**Các nhận định SAI cần tránh:**

- Validity cao nghĩa là mọi chiều chất lượng khác đều tốt.
- Tỷ lệ null toàn bảng luôn thay được mọi metric theo cột.
- Không cần định nghĩa mẫu số và thời điểm chốt khi đo consistency.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day20.pdf#page=4), [Slide PDF p.7](/docs/lecture/Day20.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

## Quarantine & publish gate {#unit-02}

Giữ bản tốt đã công bố, cách ly lỗi và chỉ promote khi các gate đạt.

Quarantine bảo toàn evidence cho sửa/replay; không phải xóa dấu vết.

**Áp dụng:** Batch lỗi có thể làm con trỏ Gold trỏ vào dữ liệu chưa đạt.

**Các nhận định SAI cần tránh:**

- Cứ chuyển con trỏ Gold rồi chạy test sau để không chậm pipeline.
- Bỏ qua cổng Bronze nếu Silver nhìn có vẻ đúng.
- Xóa mọi hàng lỗi mà không ghi lý do là đủ làm sạch dữ liệu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day20.pdf#page=8), [Slide PDF p.13](/docs/lecture/Day20.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

## Contract evolution & CI {#unit-03}

Kiểm semantic version, compatibility và tác động consumer trước release.

Bảng vẫn có dữ liệu hợp lệ không có nghĩa hợp đồng đọc vẫn tương thích.

**Áp dụng:** Producer đổi tên status trong khi dashboard và model còn phụ thuộc cột cũ.

**Các nhận định SAI cần tránh:**

- Đổi tên cột luôn là thay đổi patch không ảnh hưởng consumer.
- Chỉ chạy fixture mới là đủ bỏ qua diff contract.
- Data contract chỉ là tài liệu, không thể tham gia CI.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.14](/docs/lecture/Day20.pdf#page=14), [Slide PDF p.15](/docs/lecture/Day20.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

## Observability & lineage {#unit-04}

Theo dõi freshness, volume, distribution và lineage tới consumer.

Monitoring phát hiện thay đổi theo thời gian; lineage giúp khoanh phạm vi ảnh hưởng.

**Áp dụng:** Số đơn giảm bất thường và nhóm chưa biết dashboard hay model nào bị ảnh hưởng.

**Các nhận định SAI cần tránh:**

- Test schema xanh nghĩa là volume không thể giảm.
- Lineage chỉ cần tên người viết SQL, không cần input/output.
- Mọi bất thường phải tự động công bố vì chưa có exception.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.16](/docs/lecture/Day20.pdf#page=16), [Slide PDF p.18](/docs/lecture/Day20.pdf#page=18) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

## Owner, steward & RACI {#unit-05}

Ghi rõ người quyết định, người thực hiện và người được tham vấn/thông báo.

Governance cần quyền quyết định cụ thể, không chỉ một danh sách liên hệ.

**Áp dụng:** Nhiều đội dùng orders nhưng không ai quyết định có thể công bố lại hay không.

**Các nhận định SAI cần tránh:**

- Mọi thành viên cùng accountable cho một quyết định là luôn rõ nhất.
- Steward tự có mọi quyền admin dù policy không cấp.
- Chỉ người tạo bảng mới có thể chịu ảnh hưởng bởi schema change.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.21](/docs/lecture/Day20.pdf#page=21), [Slide PDF p.22](/docs/lecture/Day20.pdf#page=22) · [Lab: docs/templates/REPORT_TEMPLATE.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/docs/templates/REPORT_TEMPLATE.md)

## OPA, PEP và audit {#unit-06}

Thực thi policy ở PEP với scope và audit; mặc định từ chối khi không đủ quyền.

PDP quyết định; PEP bắt buộc thực thi ở đường truy cập thật.

**Áp dụng:** Agent được đọc view cho phép nhưng không được đọc raw PII.

**Các nhận định SAI cần tránh:**

- Một lời nhắc không đọc PII trong prompt thay thế PEP.
- Có entry trong catalog là đủ quyền đọc toàn bộ dữ liệu.
- Audit được ghi sau nhưng cho phép model tự bỏ qua quyết định deny.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.23](/docs/lecture/Day20.pdf#page=23), [Slide PDF p.25](/docs/lecture/Day20.pdf#page=25) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

## Point-in-time & AI data {#unit-07}

Chốt dữ liệu theo thời điểm hợp lệ và truy vết dataset/model/run.

Future leakage tạo điểm offline đẹp nhưng không khả dụng lúc inference.

**Áp dụng:** Feature huấn luyện dùng thông tin chỉ xuất hiện sau thời điểm dự đoán.

**Các nhận định SAI cần tránh:**

- Dùng mọi thông tin mới nhất cho cả lịch sử luôn đúng.
- Version corpus tự cho phép mọi user đọc mọi chunk.
- Không cần biết source version nếu model output đúng trên một ví dụ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.29](/docs/lecture/Day20.pdf#page=29), [Slide PDF p.31](/docs/lecture/Day20.pdf#page=31) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Completeness {#calculation-01}

Trong 200 hàng, trường bắt buộc có 10 giá trị null. Completeness trường này là bao nhiêu?

**Kết quả:** 95%. (200−10)/200=95%.

[Cụm slide tham khảo p.4](/docs/lecture/Day20.pdf#page=4)

### Uniqueness by key {#calculation-02}

Có 100 hàng và 90 khóa nghiệp vụ phân biệt. Nếu metric được định nghĩa distinct keys / rows, nó bằng bao nhiêu?

**Kết quả:** 90%. Theo định nghĩa đã cho: 90/100=90%; không tự đổi sang metric khác.

[Cụm slide tham khảo p.6](/docs/lecture/Day20.pdf#page=6)

### Freshness age {#calculation-03}

Lúc kiểm 10:00, dữ liệu mới nhất hợp lệ mang thời gian 09:53. Age là bao nhiêu và có qua ngưỡng tối đa 5 phút không?

**Kết quả:** 7 phút; không qua. 10:00−09:53=7 phút>5; kiểm cùng clock/timezone.

[Cụm slide tham khảo p.17](/docs/lecture/Day20.pdf#page=17)

### Compound publish gate {#calculation-04}

Ba cổng Bronze, Silver, Gold phải cùng PASS. Trạng thái lần lượt PASS, FAIL, PASS. Bao nhiêu trong một batch này được phép publish?

**Kết quả:** 0 batch. Điều kiện công bố là AND; có một FAIL nên giữ con trỏ bản tốt.

[Cụm slide tham khảo p.12](/docs/lecture/Day20.pdf#page=12)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)

```sh
python3 check_setup.py
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Sáu chiều chất lượng.
- Giải thích và áp dụng: Quarantine & publish gate.
- Giải thích và áp dụng: Contract evolution & CI.
- Giải thích và áp dụng: Observability & lineage.
- Giải thích và áp dụng: Owner, steward & RACI.
- Giải thích và áp dụng: OPA, PEP và audit.
- Giải thích và áp dụng: Point-in-time & AI data.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day20.pdf](/docs/lecture/Day20.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY20-NguyenBinhAn-2A202603606-Quality-Governance-Student/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
