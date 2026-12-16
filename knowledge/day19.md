# Day 19 · Lakehouse & AI Data

Giai đoạn 2 · Track 2 · 9 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 19 tập trung vào Lakehouse & medallion, Snapshots & time travel, ACID & catalog, Logical và physical delete, Hash-based re-embedding, Embedding model migration, Manifest tái lập.
Liên kết lộ trình: [Day 18](#knowledge/18) ← Day 19 → [Day 20](#knowledge/20).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Bronze → Silver → Gold snapshot; content hash → changed/new/deleted → vector phiên bản mới
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Lakehouse & medallion {#unit-01}

Tách Bronze, Silver, Gold với vai trò và cổng công bố phù hợp.

Các lớp thể hiện mức tinh chế và hợp đồng, không chỉ ba tên thư mục.

**Áp dụng:** Đội cần raw evidence, dữ liệu chuẩn hóa và bảng phục vụ tiêu thụ.

**Các nhận định SAI cần tránh:**

- Gold luôn phải chứa toàn bộ dữ liệu raw không lọc.
- Có file Parquet đồng nghĩa đã có đủ transaction và catalog.
- Lakehouse cấm truy vấn bằng mọi engine khác nhau.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day19.pdf#page=2), [Slide PDF p.3](/docs/lecture/Day19.pdf#page=3) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/README.md)

## Snapshots & time travel {#unit-02}

Đọc đúng snapshot/version đã ghi trong manifest.

Snapshot tham chiếu metadata/file; không nhất thiết copy toàn bộ dữ liệu.

**Áp dụng:** Cần tái tạo dữ liệu đã dùng trong một lần đánh giá cũ.

**Các nhận định SAI cần tránh:**

- Mọi snapshot phải sao chép vật lý toàn bảng.
- Đọc version cũ tự thay con trỏ bảng hiện tại.
- Chỉ ghi ngày chạy là đủ nếu không lưu version dữ liệu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day19.pdf#page=3), [Slide PDF p.6](/docs/lecture/Day19.pdf#page=6) · [Lab: docs/student_guide.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/docs/student_guide.md)

## ACID & catalog {#unit-03}

Dùng table format và catalog để quản lý trạng thái/metadata nhất quán.

Object files, table format, catalog và query engine là các thành phần khác nhau.

**Áp dụng:** Hai engine cần đọc cùng bảng có version và schema quản lý thống nhất.

**Các nhận định SAI cần tránh:**

- Catalog chính là nơi chứa toàn bộ trọng số LLM.
- Parquet tự cung cấp mọi cơ chế transaction đa file.
- Hai engine đọc file bất kỳ luôn thấy cùng snapshot.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day19.pdf#page=3) · [Lab: docs/RUBRIC.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/docs/RUBRIC.md)

## Logical và physical delete {#unit-04}

Phân biệt loại khỏi snapshot đọc với xóa vật lý theo retention và vacuum.

Time travel và yêu cầu xóa vật lý có trade-off cần theo dõi.

**Áp dụng:** Chunk bị thu hồi không được xuất hiện trong query nhưng file cũ còn trên đĩa.

**Các nhận định SAI cần tránh:**

- Logical delete lập tức xóa mọi backup và vector phụ trợ.
- Vacuum không thể ảnh hưởng khả năng đọc snapshot cũ.
- Chỉ xóa metadata là chắc chắn không còn ghost trong retrieval.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day19.pdf#page=2), [Slide PDF p.6](/docs/lecture/Day19.pdf#page=6) · [Lab: docs/student_guide.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/docs/student_guide.md)

## Hash-based re-embedding {#unit-05}

Dùng hash nội dung và model version để chỉ embed lại phần thay đổi.

Incremental update phải phân biệt unchanged, changed, new và deleted.

**Áp dụng:** Corpus v2 chỉ thay đổi một phần nội dung đã có embedding.

**Các nhận định SAI cần tránh:**

- Mỗi lượt cập nhật phải tạo vector mới cho mọi chunk giống hệt.
- Chỉ tên file đủ phát hiện nội dung thay đổi.
- Giữ vector của nội dung đã bị thu hồi giúp retrieval chính xác hơn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day19.pdf#page=4), [Slide PDF p.8](/docs/lecture/Day19.pdf#page=8) · [Lab: docs/CHECKPOINTS.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/docs/CHECKPOINTS.md)

## Embedding model migration {#unit-06}

Version hóa không gian embedding và cutover có kiểm chứng.

Vector khác model/dimension không được trộn vào cùng phép so mặc nhiên.

**Áp dụng:** Đổi model hoặc dimension nhưng vẫn phải giữ truy vấn đang chạy.

**Các nhận định SAI cần tránh:**

- Cắt bớt chiều bất kỳ của mọi model luôn giữ đúng semantics.
- Ghi đè model_id cũ là đủ biến vector sang model mới.
- Một index có thể so trực tiếp mọi vector khác số chiều.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day19.pdf#page=4), [Slide PDF p.8](/docs/lecture/Day19.pdf#page=8) · [Lab: docs/CHECKPOINTS.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/docs/CHECKPOINTS.md)

## Manifest tái lập {#unit-07}

Lưu input hash, version, cấu hình và output evidence trong manifest.

Reproducibility cần biết dữ liệu lẫn logic và tham số đã dùng.

**Áp dụng:** Báo cáo có kết quả nhưng không ghi snapshot và config để tái tạo.

**Các nhận định SAI cần tránh:**

- Chỉ giữ screenshot terminal là đủ cho mọi lần tái lập.
- Sửa expected trong test thay thế được việc đối chiếu dữ liệu.
- Tái lập đồng nghĩa phải chạy lại toàn bộ benchmark không cần lý do.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day19.pdf#page=7), [Slide PDF p.9](/docs/lecture/Day19.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Incremental re-embed {#calculation-01}

Corpus mới có 100 chunk không đổi, 20 chunk đổi và 10 chunk mới; cùng model. Bao nhiêu chunk cần embed mới?

**Kết quả:** 30 chunk. 20 changed+10 new=30; 100 unchanged tái dùng vector.

[Cụm slide tham khảo p.8](/docs/lecture/Day19.pdf#page=8)

### Incremental cost {#calculation-02}

Mỗi lần embed một chunk tốn 0,002 USD. Incremental cần 30 chunk, full cần 130. Tiết kiệm bao nhiêu?

**Kết quả:** 0,2 USD. (130−30)×0,002=0,2 USD; cùng model và đơn vị.

[Cụm slide tham khảo p.8](/docs/lecture/Day19.pdf#page=8)

### Snapshot storage reuse {#calculation-03}

Snapshot gốc dùng 10 GB file; bản sau tái dùng 8 GB cũ và thêm 3 GB mới; chưa vacuum. Tổng file duy nhất chiếm bao nhiêu?

**Kết quả:** 13 GB. 10+3=13 GB; 8 GB tái dùng không tính lại.

[Cụm slide tham khảo p.3](/docs/lecture/Day19.pdf#page=3)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/README.md)

```sh
python -m venv .venv
python -m pip install -r lab/config/requirements.txt
python lab/src/template.py
python lab/tools/test_lab.py lab/tests/autograder -q -m "not stretch"
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Lakehouse & medallion.
- Giải thích và áp dụng: Snapshots & time travel.
- Giải thích và áp dụng: ACID & catalog.
- Giải thích và áp dụng: Logical và physical delete.
- Giải thích và áp dụng: Hash-based re-embedding.
- Giải thích và áp dụng: Embedding model migration.
- Giải thích và áp dụng: Manifest tái lập.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day19.pdf](/docs/lecture/Day19.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY19-NguyenBinhAn-2A202603606-Lakehouse-AI-Data/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
