# Day 06 · Data Engineering & Ingestion

Giai đoạn 1 · 31 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 06 tập trung vào Identity & supersession, Idempotent ingestion, Extraction & fact ledger, Contract & quality gate, Chunk lineage & embedding version, Dev/test cho ingestion, Gold set & kappa.
Liên kết lộ trình: [Day 05](#knowledge/5) ← Day 06 → [Day 07](#knowledge/7).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Nguồn + identity/version → extraction → clean → contract/gate → chunk/embed → store + lineage
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Identity & supersession {#unit-01}

Giữ doc_id, version, effective date, hash và trạng thái hiện hành.

Tên file hay mtime không đủ định danh nội dung và hiệu lực nghiệp vụ.

**Áp dụng:** Corpus có ba phiên bản chính sách và agent trích nhầm bản cũ.

**Các nhận định SAI cần tránh:**

- Mỗi lần tải lại đổi doc_id ngẫu nhiên là truy vết tốt.
- Mọi bản cũ phải được gắn is_current như bản mới.
- Chỉ giữ URL rồi bỏ toàn bộ version và hash.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day06.pdf#page=4), [Slide PDF p.8](/docs/lecture/Day06.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Idempotent ingestion {#unit-02}

Merge theo khóa ổn định thay vì append mù làm nhân đôi record.

Chạy lại cùng input cần giữ kết quả tương đương về dữ liệu đã công bố.

**Áp dụng:** Pipeline load lại cùng một tài liệu sau khi tiến trình bị ngắt.

**Các nhận định SAI cần tránh:**

- Append lại mọi dòng là bắt buộc để bảo toàn idempotency.
- Dùng timestamp chạy làm khóa duy nhất chống trùng nội dung.
- Xóa toàn bộ lịch sử không kiểm tra rồi gọi đó là merge.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day06.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Extraction & fact ledger {#unit-03}

Đánh giá parser trên fact ledger của corpus và kiểm lỗi reading order.

Trích được một chuỗi text không chứng minh bảo toàn thông tin nguồn.

**Áp dụng:** PDF scan có bảng gộp khiến text trích xuất thiếu số liệu.

**Các nhận định SAI cần tránh:**

- Không thấy exception nghĩa là OCR đúng mọi bảng.
- Chọn parser theo benchmark vendor mà không đo corpus thật.
- Tự điền số liệu bị mất rồi báo đó là dữ liệu trích xuất.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day06.pdf#page=10), [Slide PDF p.12](/docs/lecture/Day06.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Contract & quality gate {#unit-04}

Chặn lỗi critical trước công bố và giữ bằng chứng để sửa hoặc replay.

Contract bao gồm ràng buộc ngữ nghĩa, không chỉ kiểu dữ liệu từng field.

**Áp dụng:** Batch mới có hai version cùng được gắn hiện hành cho một tài liệu.

**Các nhận định SAI cần tránh:**

- Hai dòng cùng is_current không sao nếu JSON parse thành công.
- Cứ index trước; retrieval tự sửa được mọi lỗi upstream.
- Warning và critical luôn có cùng cách xử lý.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day06.pdf#page=13), [Slide PDF p.15](/docs/lecture/Day06.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Chunk lineage & embedding version {#unit-05}

Lưu nguồn, vị trí, version và model/revision embedding cùng record.

Phải lần ngược câu trả lời tới dữ liệu đã được xử lý và phiên bản cụ thể.

**Áp dụng:** Query trúng chunk nhưng không biết nó lấy từ trang và version nào.

**Các nhận định SAI cần tránh:**

- Chỉ lưu vector rồi xóa text và metadata nguồn.
- Đổi embedding model mà giữ nguyên vector cũ cho query mới.
- Một ID ngẫu nhiên thay thế được lineage của điều khoản.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day06.pdf#page=18), [Slide PDF p.21](/docs/lecture/Day06.pdf#page=21) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Dev/test cho ingestion {#unit-06}

Chọn trên dev rồi khóa cấu hình trước khi đánh giá test.

Cùng corpus, model và câu hỏi giúp phân biệt tác động của chiến lược.

**Áp dụng:** Nhóm thử ba cấu hình chunking và định chọn bằng điểm test.

**Các nhận định SAI cần tránh:**

- Tinh chỉnh trên test lặp lại vẫn là đánh giá chưa thấy.
- Mỗi cấu hình dùng một gold set riêng vẫn so công bằng.
- Hit retrieval và grounding của câu trả lời là cùng một phép đo.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day06.pdf#page=12), [Slide PDF p.24](/docs/lecture/Day06.pdf#page=24) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Gold set & kappa {#unit-07}

Xem bảng counts và kappa bên cạnh tỷ lệ đồng ý thô.

Kappa hiệu chỉnh phần đồng ý kỳ vọng do phân bố nhãn; cần đọc cùng cỡ mẫu.

**Áp dụng:** Hai người đồng ý 90% nhưng phân bố nhãn rất lệch.

**Các nhận định SAI cần tránh:**

- Đồng ý 90% luôn tương đương kappa bằng 0,9.
- Kappa luôn nằm trong khoảng từ 0 đến 1 nên không thể âm.
- Một nhãn do model tự sinh đã là human-verified gold.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.24](/docs/lecture/Day06.pdf#page=24), [Slide PDF p.25](/docs/lecture/Day06.pdf#page=25) · [Lab: README.md](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Cohen kappa {#calculation-01}

Hai người chấm: cùng có 12, A có/B không 3, A không/B có 3, cùng không 12. Kappa bằng bao nhiêu?

**Kết quả:** 0,6. Po=24/30=0,8; hai marginal đều 0,5 nên Pe=0,5; kappa=(0,8−0,5)/(1−0,5)=0,6.

[Cụm slide tham khảo p.29](/docs/lecture/Day06.pdf#page=29)

### Hit@3 {#calculation-02}

20 query có gold; 15 query có ít nhất một chunk gold trong top-3. Hit@3 bằng bao nhiêu?

**Kết quả:** 75%. Hit@3 = số query có hit / số query được chấm = 15/20.

[Cụm slide tham khảo p.18](/docs/lecture/Day06.pdf#page=18)

### Critical gate rate {#calculation-03}

Fixture có 12 lỗi critical; gate bắt 11. Critical recall là bao nhiêu và có đạt mục tiêu bắt đủ không?

**Kết quả:** 91,67%; chưa đạt. 11/12≈91,67%; mục tiêu bắt 100% critical nên còn một miss.

[Cụm slide tham khảo p.15](/docs/lecture/Day06.pdf#page=15)

### Ingestion idempotency {#calculation-04}

Nạp 100 record khóa riêng, sau đó replay đúng 30 record đã có bằng merge đúng khóa. Tổng record cuối là bao nhiêu?

**Kết quả:** 100. Replay cùng khóa không tạo dòng mới; 100+0=100.

[Cụm slide tham khảo p.7](/docs/lecture/Day06.pdf#page=7)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)

```sh
python -m venv starter/.venv
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Identity & supersession.
- Giải thích và áp dụng: Idempotent ingestion.
- Giải thích và áp dụng: Extraction & fact ledger.
- Giải thích và áp dụng: Contract & quality gate.
- Giải thích và áp dụng: Chunk lineage & embedding version.
- Giải thích và áp dụng: Dev/test cho ingestion.
- Giải thích và áp dụng: Gold set & kappa.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day06.pdf](/docs/lecture/Day06.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY06-NguyenBinhAn-2A202603606-DataIngestion/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
