# Day 21 · Vector, Feature & Memory

Giai đoạn 2 · Track 2 · 10 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 21 tập trung vào Exact search & ANN, IVF & nprobe, Product quantization, HNSW & DiskANN, Tenant isolation & RLS, Freshness, delete & ghost, Memory history & feature serving.
Liên kết lộ trình: [Day 20](#knowledge/20) ← Day 21 → [Day 22](#knowledge/22).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Vector + tenant scope → exact/ANN index → filter/RLS → neighbors → downstream fraud/task metric
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Exact search & ANN {#unit-01}

Dùng ANN khi cần, đo recall và latency so với exact ground truth.

Index đổi tốc độ lấy tài nguyên và khả năng bỏ lỡ hàng xóm thật.

**Áp dụng:** Brute force vượt latency budget khi số vector tăng mạnh.

**Các nhận định SAI cần tránh:**

- ANN luôn trả đúng cùng top-k như exact search.
- Tên HNSW tự chứng minh đạt SLO trên mọi workload.
- Chỉ đo QPS mà không cần recall hoặc tác vụ downstream.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day21.pdf#page=3), [Slide PDF p.4](/docs/lecture/Day21.pdf#page=4) · [Lab: README.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md)

## IVF & nprobe {#unit-02}

Tăng số cluster được thăm và đo trade-off recall/latency.

nprobe tăng mở rộng vùng tìm; không phải thay số chiều embedding.

**Áp dụng:** Query gần ranh giới cluster khiến IVF bỏ sót hàng xóm.

**Các nhận định SAI cần tránh:**

- Tăng nprobe luôn giảm số distance computation.
- Chỉ thăm một cluster bảo đảm recall bằng một.
- Đổi nprobe tự thay được mọi quyền truy cập dữ liệu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day21.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day21.pdf#page=6) · [Lab: docs/GUIDE.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/docs/GUIDE.md)

## Product quantization {#unit-03}

PQ nén các subvector bằng codebook và cần đo sai số khoảng cách.

Nén giảm storage nhưng có thể mất recall; rerank cần dữ liệu phù hợp.

**Áp dụng:** RAM không đủ chứa toàn bộ vector float đầy đủ.

**Các nhận định SAI cần tránh:**

- PQ là mã hóa bảo mật có thể thay authorization.
- Nén luôn giữ nguyên mọi distance chính xác tuyệt đối.
- Mọi byte code của PQ là một token ngôn ngữ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day21.pdf#page=7) · [Lab: docs/GUIDE.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/docs/GUIDE.md)

## HNSW & DiskANN {#unit-04}

Đánh giá graph search, cấu hình build/query và khả năng dùng SSD.

Hiệu quả phụ thuộc workload, RAM, recall target và hành vi cập nhật.

**Áp dụng:** Vector index dùng đồ thị gần nhau nhưng bộ nhớ trở thành giới hạn.

**Các nhận định SAI cần tránh:**

- Tăng mọi tham số index không phát sinh chi phí RAM hoặc build.
- DiskANN nghĩa là mọi phép tính đều được chạy bên trong ổ đĩa.
- Một benchmark vendor thay thế được phép đo máy mình.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day21.pdf#page=8) · [Lab: README.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md)

## Tenant isolation & RLS {#unit-05}

Kiểm quyền/filter và RLS bằng ca rò rỉ thật, không chỉ truy vấn happy path.

Metadata do client tự khai chưa phải bằng chứng xác thực quyền tenant.

**Áp dụng:** Chi nhánh A không được thấy hàng xóm thuộc chi nhánh B.

**Các nhận định SAI cần tránh:**

- Đặt branch_id trong prompt là đủ chống truy cập chéo.
- Recall tốt cho phép trả thêm vector của chi nhánh khác.
- Một session handle tự chứng minh user có quyền đọc mọi memory.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day21.pdf#page=4), [Slide PDF p.9](/docs/lecture/Day21.pdf#page=9) · [Lab: docs/GUIDE.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/docs/GUIDE.md)

## Freshness, delete & ghost {#unit-06}

Đo freshness lag và kiểm ghost trên cả kết quả truy xuất, index và nguồn.

Đọc/ghi/xóa đồng thời có thể khác benchmark đọc tĩnh.

**Áp dụng:** Giao dịch mới cần tra được nhanh và dữ liệu xóa không còn hiện ra.

**Các nhận định SAI cần tránh:**

- Xóa dòng SQL luôn lập tức xóa mọi index ngoài không cần đồng bộ.
- Không có lỗi API nghĩa là delete đã lan tới mọi replica.
- Có TTL là không cần kiểm thời điểm thực sự hết quyền đọc.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day21.pdf#page=9), [Slide PDF p.10](/docs/lecture/Day21.pdf#page=10) · [Lab: README.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md)

## Memory history & feature serving {#unit-07}

Giữ lịch sử thay đổi đúng namespace và phân biệt state hiện tại với event history.

Upsert giá trị hiện tại không tự tái tạo số lần thay đổi trong quá khứ.

**Áp dụng:** Muốn đếm số lần user đổi địa chỉ nhưng store chỉ giữ giá trị hiện tại.

**Các nhận định SAI cần tránh:**

- Một trường last_address tự chứa toàn bộ lịch sử thay đổi.
- Dùng chung memory toàn ngân hàng là cách giữ nhất quán tenant.
- Feature nhanh có thể dùng dữ liệu tương lai vì chỉ là cache.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day21.pdf#page=9), [Slide PDF p.10](/docs/lecture/Day21.pdf#page=10) · [Lab: README.md](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Vector memory {#calculation-01}

Một triệu vector, 768 chiều, float32 bốn byte. Chỉ vector thô chiếm bao nhiêu GB thập phân?

**Kết quả:** 3,072 GB. 10^6×768×4/10^9=3,072 GB; chưa overhead index.

[Cụm slide tham khảo p.3](/docs/lecture/Day21.pdf#page=3)

### ANN recall {#calculation-02}

Exact top-10 có 10 ID; ANN top-10 trùng 8 ID. Recall@10 bằng bao nhiêu?

**Kết quả:** 80%. Số giao/10=8/10=80%.

[Cụm slide tham khảo p.6](/docs/lecture/Day21.pdf#page=6)

### QPS from run {#calculation-03}

Benchmark hoàn thành 600 query trong 30 giây. Throughput quan sát là bao nhiêu?

**Kết quả:** 20 QPS. 600/30=20 query/giây; cần đọc cùng recall và latency.

[Cụm slide tham khảo p.8](/docs/lecture/Day21.pdf#page=8)

### Latency budget {#calculation-04}

SLO tổng 25 ms; network 4 ms, feature 6 ms, overhead 3 ms tuần tự. Ngân sách search còn bao nhiêu?

**Kết quả:** 12 ms. 25−4−6−3=12 ms; budget chưa phải số đo thực tế.

[Cụm slide tham khảo p.2](/docs/lecture/Day21.pdf#page=2)

## Lab thực hành {#lab}

**Lab gốc:** `Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md) · [Tài liệu đối chiếu](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md)

```sh
python3 download_data.py
python3 -m venv .venv && . .venv/bin/activate
python3 check_setup.py
python lab.py prepare
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Exact search & ANN.
- Giải thích và áp dụng: IVF & nprobe.
- Giải thích và áp dụng: Product quantization.
- Giải thích và áp dụng: HNSW & DiskANN.
- Giải thích và áp dụng: Tenant isolation & RLS.
- Giải thích và áp dụng: Freshness, delete & ghost.
- Giải thích và áp dụng: Memory history & feature serving.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day21.pdf](/docs/lecture/Day21.pdf#page=1)
- [README lab](/docs/lab/Day21_NguyenBinhAn_Completion/K5-L3L4-Track2-DAY21-NguyenBinhAn-2A202603606-VectorFeatureMemory/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
