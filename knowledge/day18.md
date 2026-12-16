# Day 18 · Data Pipelines

Giai đoạn 2 · Track 2 · 10 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 18 tập trung vào Batch, stream và CDC, WAL & replication position, Kafka key & partitions, At-least-once & dedup, Schema compatibility, Replication slot hygiene, Crash replay proof.
Liên kết lộ trình: [Day 17](#knowledge/17) ← Day 18 → [Day 19](#knowledge/19).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
OLTP commit → WAL/CDC → Kafka key/partition → consumer → dedup sink → commit offset
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Batch, stream và CDC {#unit-01}

Chọn ingestion mode theo freshness, volume và semantics của nguồn.

CDC đọc thay đổi từ log khác polling snapshot toàn bảng.

**Áp dụng:** Dashboard cần thấy thay đổi trạng thái đơn thay vì nạp lại toàn bảng.

**Các nhận định SAI cần tránh:**

- CDC chỉ là chạy SELECT toàn bảng với chu kỳ ngắn hơn.
- Streaming tự động bảo đảm không bao giờ có duplicate.
- Batch không thể được dùng trong hệ thống có CDC.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day18.pdf#page=2), [Slide PDF p.3](/docs/lecture/Day18.pdf#page=3) · [Lab: docs/student_guide.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/student_guide.md)

## WAL & replication position {#unit-02}

Lưu vị trí log và xử lý replay theo hợp đồng checkpoint.

WAL/LSN cho phép theo dõi thứ tự thay đổi; restart vẫn cần chống trùng.

**Áp dụng:** Connector restart sau khi đã đọc một phần transaction log.

**Các nhận định SAI cần tránh:**

- Chỉ ghi giờ hệ thống là đủ thay mọi offset.
- Xóa replication position để luôn không có duplicate.
- Commit offset trước mọi side effect luôn bảo đảm không mất dữ liệu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day18.pdf#page=3) · [Lab: docs/student_guide.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/student_guide.md)

## Kafka key & partitions {#unit-03}

Đặt key ổn định để các event cùng shipment đi cùng partition.

Kafka bảo đảm thứ tự trong partition, không có tổng thứ tự mặc định toàn topic.

**Áp dụng:** Các trạng thái liên tiếp của cùng shipment bị xử lý không đúng thứ tự.

**Các nhận định SAI cần tránh:**

- Mọi partition trong topic có chung thứ tự toàn cục.
- Key ngẫu nhiên mỗi event giúp giữ order theo shipment.
- Thêm consumer vượt số partition luôn tăng song song vô hạn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day18.pdf#page=4) · [Lab: docs/student_guide.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/student_guide.md)

## At-least-once & dedup {#unit-04}

Chấp nhận replay và deduplicate/idempotent write tại sink.

Delivery semantics phải xét cả broker, xử lý và side effect ngoài transaction.

**Áp dụng:** Consumer crash sau ghi sink nhưng trước commit offset.

**Các nhận định SAI cần tránh:**

- Producer idempotence tự bảo đảm exactly-once ở mọi database ngoài.
- At-least-once nghĩa là không bao giờ nhận trùng.
- Mỗi duplicate phải được cộng lại để bảo toàn doanh thu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day18.pdf#page=5) · [Lab: docs/CHECKPOINTS.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/CHECKPOINTS.md)

## Schema compatibility {#unit-05}

Kiểm backward/forward/full theo hướng tương thích writer-reader.

Có default và quy tắc schema cụ thể quyết định reader nào đọc được dữ liệu nào.

**Áp dụng:** Producer thêm field hoặc thay kiểu trong schema đang được consumer đọc.

**Các nhận định SAI cần tránh:**

- Đổi tên field bất kỳ luôn backward-compatible.
- Schema Registry tự cập nhật code business của mọi consumer.
- FULL chỉ kiểm dữ liệu mới bằng đúng reader mới.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day18.pdf#page=6) · [Lab: docs/exercises.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/exercises.md)

## Replication slot hygiene {#unit-06}

Giám sát WAL bị giữ, heartbeat và quy trình phục hồi slot có kiểm chứng.

Slot không được consume có thể giữ WAL làm đầy đĩa nguồn; drop slot cần xét khả năng nối lại dữ liệu.

**Áp dụng:** Connector dừng lâu nhưng PostgreSQL vẫn phát sinh WAL.

**Các nhận định SAI cần tránh:**

- Tắt connector tự động giải phóng mọi WAL mà không cần giám sát.
- Drop slot luôn nối tiếp đúng offset cũ mà không cần resnapshot.
- CDC không tạo bất kỳ áp lực nào lên database nguồn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day18.pdf#page=3), [Slide PDF p.9](/docs/lecture/Day18.pdf#page=9) · [Lab: docs/student_guide.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/student_guide.md)

## Crash replay proof {#unit-07}

So trạng thái trước/sau replay, khóa dedup và kết quả aggregate.

Chạy không lỗi một lần không chứng minh semantics khi tiến trình bị ngắt.

**Áp dụng:** Lab yêu cầu chứng minh không mất hoặc cộng trùng dữ liệu sau crash.

**Các nhận định SAI cần tránh:**

- Sửa file kết quả bằng tay để khớp số kỳ vọng.
- Chỉ cần đếm message đã nhận, không kiểm sink.
- Bỏ ca crash khỏi kiểm thử để giảm nhiễu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day18.pdf#page=8), [Slide PDF p.9](/docs/lecture/Day18.pdf#page=9) · [Lab: docs/exercises.md](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/exercises.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Replay dedup {#calculation-01}

Log nhận 1.000 event gồm 150 bản replay trùng khóa; không có trùng khác. Sink dedup đúng còn bao nhiêu event duy nhất?

**Kết quả:** 850. 1.000−150=850; dedup trước aggregate.

[Cụm slide tham khảo p.5](/docs/lecture/Day18.pdf#page=5)

### Partition parallelism {#calculation-02}

Topic có 4 partition, một group có 6 consumer, mỗi partition chỉ một consumer của group xử lý. Tối đa bao nhiêu consumer có việc?

**Kết quả:** 4 consumer. min(4,6)=4; hai consumer dư không nhận partition.

[Cụm slide tham khảo p.4](/docs/lecture/Day18.pdf#page=4)

### CDC lag {#calculation-03}

Event có source time 12:00:00, được sink thấy lúc 12:00:07; clock đã đồng bộ. End-to-end lag là bao nhiêu?

**Kết quả:** 7 giây. 12:00:07−12:00:00=7 giây.

[Cụm slide tham khảo p.3](/docs/lecture/Day18.pdf#page=3)

### Backlog drain {#calculation-04}

Backlog 1.000 event; arrival 80/s, xử lý 100/s không đổi. Bao lâu hết backlog?

**Kết quả:** 50 giây. Net drain=100−80=20/s; 1.000/20=50 giây.

[Cụm slide tham khảo p.8](/docs/lecture/Day18.pdf#page=8)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/docs/student_guide.md)

```sh
python lab/tools/test_lab.py lab/tests/autograder/test_lab.py -k "m1" -v
python lab/tools/test_lab.py lab/tests/autograder/test_lab.py -k "m2" -v
python lab/tools/test_lab.py lab/tests/autograder/test_lab.py -k "m3" -v
python lab/tools/test_lab.py lab/tests/autograder/test_lab.py -k "m4" -v
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Batch, stream và CDC.
- Giải thích và áp dụng: WAL & replication position.
- Giải thích và áp dụng: Kafka key & partitions.
- Giải thích và áp dụng: At-least-once & dedup.
- Giải thích và áp dụng: Schema compatibility.
- Giải thích và áp dụng: Replication slot hygiene.
- Giải thích và áp dụng: Crash replay proof.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day18.pdf](/docs/lecture/Day18.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY18-NguyenBinhAn-2A202603606-Data-Pipelines/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
