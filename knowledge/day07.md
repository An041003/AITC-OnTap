# Day 07 · Retrieval & Context Engineering

Giai đoạn 1 · 18 trang PDF · 38 câu hỏi.

## Tổng quan {#overview}

Ngày 07 tập trung vào In-context, RAG, fine-tuning, Chunking theo ngữ nghĩa, Cosine & embedding space, Metadata filter & freshness, Hybrid & reranking, Grounding & abstention, Retrieval và memory.
Liên kết lộ trình: [Day 06](#knowledge/6) ← Day 07 → [Day 08](#knowledge/8).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Query + scope → keyword/dense retrieval → rerank/filter → context có nguồn → answer / abstain
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## In-context, RAG, fine-tuning {#unit-01}

Dùng retrieval để đưa bằng chứng liên quan vào context thay vì nhét cả corpus.

Fine-tuning không thay thế mặc nhiên việc truy cập tri thức cập nhật.

**Áp dụng:** Công ty có hàng trăm policy thường xuyên thay đổi.

**Các nhận định SAI cần tránh:**

- Fine-tuning là cách duy nhất để model đọc tài liệu riêng.
- Mọi tài liệu phải được đưa vào từng prompt dù không liên quan.
- RAG bảo đảm mọi câu trả lời đều đúng mà không cần eval.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day07.pdf#page=3) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/GUIDE.md)

## Chunking theo ngữ nghĩa {#unit-02}

Giữ đơn vị ý nghĩa và metadata, rồi kiểm tác động bằng benchmark.

Chunk quá nhỏ mất context; quá lớn gây nhiễu và tốn token.

**Áp dụng:** Đoạn truy xuất tách điều kiện ngoại lệ khỏi quy tắc hoàn tiền.

**Các nhận định SAI cần tránh:**

- Cắt đúng số ký tự luôn giữ được cấu trúc bảng và điều khoản.
- Tăng overlap vô hạn không có chi phí lưu trữ hoặc truy xuất.
- Một kích thước chunk tối ưu cho mọi tài liệu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day07.pdf#page=5), [Slide PDF p.7](/docs/lecture/Day07.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/README.md)

## Cosine & embedding space {#unit-03}

Dùng embedding phù hợp và so độ gần trong cùng không gian biểu diễn.

Cosine đo gần hướng vector; query và document phải tương thích model/dimensions.

**Áp dụng:** Một query tiếng Việt cần khớp đoạn policy diễn đạt khác từ.

**Các nhận định SAI cần tránh:**

- Mọi vector cùng số chiều đều so được dù từ model khác nhau.
- Cosine cao là bằng chứng quyền truy cập đã được cấp.
- Embedding chính là bản sao nguyên văn nhãn đúng của query.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day07.pdf#page=9), [Slide PDF p.11](/docs/lecture/Day07.pdf#page=11) · [Lab: docs/REPRODUCE_DAY07.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/docs/REPRODUCE_DAY07.md)

## Metadata filter & freshness {#unit-04}

Áp dụng filter đúng phạm vi, quyền và hiệu lực trước khi dùng kết quả.

Similarity không thay thế eligibility và governance của nguồn.

**Áp dụng:** Kết quả gần nghĩa nhất thuộc tài liệu cũ hoặc tenant khác.

**Các nhận định SAI cần tránh:**

- Lấy top-k toàn hệ thống rồi để model tự đoán tenant.
- Score cao cho phép bỏ qua quyền đọc tài liệu.
- Giữ mọi version cùng hiện hành để tăng recall có ích.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day07.pdf#page=12), [Slide PDF p.13](/docs/lecture/Day07.pdf#page=13) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/GUIDE.md)

## Hybrid & reranking {#unit-05}

Kết hợp keyword và dense, rồi đánh giá reranking trên dev.

Hybrid có thể bổ sung tín hiệu; rerank tăng chi phí và cần kiểm lợi ích.

**Áp dụng:** Dense retrieval bỏ lỡ mã sản phẩm chính xác trong một câu hỏi.

**Các nhận định SAI cần tránh:**

- Reranking luôn giảm cả latency và chi phí.
- Điểm raw của BM25 và cosine luôn cộng trực tiếp được mà không cân nhắc.
- Chọn R4 vì tên nâng cao dù dev không có bằng chứng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day07.pdf#page=13), [Slide PDF p.16](/docs/lecture/Day07.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/README.md)

## Grounding & abstention {#unit-06}

Nêu thiếu bằng chứng hoặc hỏi lại thay vì tạo câu trả lời và nguồn giả.

Đánh giá cả câu có đáp án lẫn câu không đủ dữ kiện.

**Áp dụng:** Không có chunk đủ bằng chứng nhưng agent vẫn có thể viết đáp án trôi chảy.

**Các nhận định SAI cần tránh:**

- Không có bằng chứng thì chỉ cần tăng temperature.
- Cite một trang bất kỳ là đủ để gọi là grounded.
- Mọi câu từ chối đều là lỗi, kể cả ngoài phạm vi corpus.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.16](/docs/lecture/Day07.pdf#page=16), [Slide PDF p.17](/docs/lecture/Day07.pdf#page=17) · [Lab: docs/REPRODUCE_DAY07.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/docs/REPRODUCE_DAY07.md)

## Retrieval và memory {#unit-07}

Tách retrieval tri thức khỏi memory lịch sử và hồ sơ user.

Context window không tự tạo long-term memory nếu thiếu cơ chế lưu/truy xuất.

**Áp dụng:** Agent cần vừa biết policy chung vừa nhớ lựa chọn của user qua phiên.

**Các nhận định SAI cần tránh:**

- Chuyển toàn bộ memory của mọi user vào một namespace chung.
- Memory thay thế được quyền truy cập và thời hạn lưu dữ liệu.
- Mở session mới tự bảo toàn toàn bộ context cũ của model.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day07.pdf#page=5), [Slide PDF p.16](/docs/lecture/Day07.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Cosine similarity {#calculation-01}

Hai vector a=(1,0), b=(1,1). Cosine xấp xỉ bao nhiêu?

**Kết quả:** 0,707. a·b=1; norm(a)=1, norm(b)=sqrt(2); cosine=1/sqrt(2).

[Cụm slide tham khảo p.11](/docs/lecture/Day07.pdf#page=11)

### Recall@k {#calculation-02}

Gold có 4 đoạn liên quan; top-5 chứa 3 đoạn gold. Recall@5 bằng bao nhiêu?

**Kết quả:** 75%. Recall=3/4; 3/5 là precision@5, không phải recall.

[Cụm slide tham khảo p.13](/docs/lecture/Day07.pdf#page=13)

### RRF score {#calculation-03}

Dùng RRF với hằng số k=60; tài liệu đứng hạng 1 và 4 ở hai danh sách. Điểm tổng xấp xỉ bao nhiêu?

**Kết quả:** 0,03202. 1/(60+1)+1/(60+4)≈0,032018; rank bắt đầu từ 1.

[Cụm slide tham khảo p.13](/docs/lecture/Day07.pdf#page=13)

### Context selection {#calculation-04}

Budget tài liệu 1.200 token, mỗi chunk đúng 350 token, không overhead. Có thể nhét nguyên tối đa bao nhiêu chunk?

**Kết quả:** 3 chunk. floor(1.200/350)=3, còn 150 token; không cắt giả sử nguyên chunk.

[Cụm slide tham khảo p.16](/docs/lecture/Day07.pdf#page=16)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/GUIDE.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: In-context, RAG, fine-tuning.
- Giải thích và áp dụng: Chunking theo ngữ nghĩa.
- Giải thích và áp dụng: Cosine & embedding space.
- Giải thích và áp dụng: Metadata filter & freshness.
- Giải thích và áp dụng: Hybrid & reranking.
- Giải thích và áp dụng: Grounding & abstention.
- Giải thích và áp dụng: Retrieval và memory.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day07.pdf](/docs/lecture/Day07.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY07-NguyenBinhAn-2A202603606-Retrieval-Context-Engineering/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
