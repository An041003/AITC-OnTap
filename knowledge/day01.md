# Day 01 · AI & LLM Foundation

Giai đoạn 1 · 14 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 01 tập trung vào Next-token prediction, Positional encoding, Scaled dot-product attention, Causal mask, Token economy, Precision, recall và leakage, BoW, MLP, encoder và LLM.
Liên kết lộ trình: Day 01 → [Day 02](#knowledge/2).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Văn bản → tokenize → embedding + vị trí → attention → next token → output → đánh giá
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Next-token prediction {#unit-01}

LLM sinh token tiếp theo theo phân phối có điều kiện trên context.

Xác suất ngôn ngữ cao không chứng minh nội dung đúng với thế giới.

**Áp dụng:** Chatbot viết một câu nghe rất tự tin nhưng không có bằng chứng.

**Các nhận định SAI cần tránh:**

- Mọi token được lấy nguyên từ một cơ sở dữ liệu đã kiểm chứng.
- Câu trả lời tự tin luôn có xác suất đúng bằng một.
- LLM tự kiểm tra nguồn thực tế trước mỗi token.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day01.pdf#page=3), [Slide PDF p.7](/docs/lecture/Day01.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## Positional encoding {#unit-02}

Biểu diễn vị trí bổ sung thông tin thứ tự cho token embedding.

Embedding từ đơn thuần không xác định token đứng ở đâu trong chuỗi.

**Áp dụng:** Hai câu có cùng tập từ nhưng thứ tự chủ ngữ và tân ngữ khác nhau.

**Các nhận định SAI cần tránh:**

- Chỉ cần đếm tần suất là biết chính xác thứ tự mọi từ.
- Xóa thông tin vị trí không ảnh hưởng quan hệ giữa các từ.
- Vị trí token chính là nhãn spam của tập huấn luyện.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day01.pdf#page=4) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## Scaled dot-product attention {#unit-03}

Chia điểm attention cho căn bậc hai của d_k trước softmax.

Scaling giúp tránh softmax quá bão hòa khi độ lớn điểm tăng.

**Áp dụng:** Điểm tích vô hướng QK tăng mạnh khi kích thước head lớn.

**Các nhận định SAI cần tránh:**

- Nhân điểm attention với d_k để softmax càng nhọn càng tốt.
- Chia ma trận V cho tổng số nhãn của tập test.
- Thay toàn bộ trọng số attention bằng một hằng số bất kỳ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day01.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day01.pdf#page=6) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## Causal mask {#unit-04}

Mask ngăn vị trí hiện tại nhìn các token tương lai.

Huấn luyện và sinh văn bản phải giữ đúng ràng buộc nhân quả.

**Áp dụng:** Mô hình tự hồi quy đang dự đoán token ở vị trí hiện tại.

**Các nhận định SAI cần tránh:**

- Cho phép nhìn token đích để giảm loss mà không gây leakage.
- Mask xóa mọi token quá khứ khỏi context.
- Mask là cơ chế quyết định quyền ghi file trên hệ điều hành.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day01.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## Token economy {#unit-05}

Chi phí token bằng input nhân đơn giá input cộng output nhân đơn giá output.

Phải thống nhất đơn vị tính giá, chẳng hạn giá trên một triệu token.

**Áp dụng:** Nhóm so sánh hai API call có số input và output token khác nhau.

**Các nhận định SAI cần tránh:**

- Tính tiền chỉ theo số ký tự hiển thị trong câu trả lời.
- Bỏ output token vì chỉ input được tính phí.
- Một từ tiếng Việt luôn đúng bằng một token ở mọi tokenizer.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day01.pdf#page=8), [Slide PDF p.10](/docs/lecture/Day01.pdf#page=10) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## Precision, recall và leakage {#unit-06}

Cần xem precision, recall, F1 của spam và tách train/test không rò rỉ.

Accuracy trên dữ liệu lệch lớp có thể che việc bỏ sót toàn bộ spam.

**Áp dụng:** Tập SMS chủ yếu là ham; mô hình luôn dự đoán ham có accuracy cao.

**Các nhận định SAI cần tránh:**

- Accuracy cao đủ chứng minh mô hình bắt spam tốt.
- Đưa cùng tin nhắn vào train và test làm đánh giá đáng tin hơn.
- Chọn mô hình bằng nhãn test rồi báo đó là chất lượng chưa thấy.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day01.pdf#page=2), [Slide PDF p.13](/docs/lecture/Day01.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## BoW, MLP, encoder và LLM {#unit-07}

So cùng tập đánh giá và kiểm tra cả chất lượng, độ trễ, chi phí.

Encoder tạo biểu diễn; head phân loại, còn LLM có thể phân loại bằng prompt.

**Áp dụng:** Bạn cần so bốn cách lọc spam trong notebook trên một bài toán.

**Các nhận định SAI cần tránh:**

- Encoder đóng băng đồng nghĩa mọi head đều không được huấn luyện.
- MLP dùng BoW tự động hiểu mọi từ đồng nghĩa chưa xuất hiện.
- Mô hình lớn nhất luôn là phương án Pareto tốt nhất.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day01.pdf#page=2), [Slide PDF p.13](/docs/lecture/Day01.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Scaled attention {#calculation-01}

Điểm QK là 16 và d_k=64. Điểm sau scaling trước softmax bằng bao nhiêu?

**Kết quả:** 2. 16 / sqrt(64) = 2.

[Cụm slide tham khảo p.5](/docs/lecture/Day01.pdf#page=5)

### Token cost {#calculation-02}

Input 2.000 token giá 1 USD/triệu, output 500 token giá 4 USD/triệu. Tổng phí token là bao nhiêu?

**Kết quả:** 0,004 USD. 2.000×1/1.000.000 + 500×4/1.000.000 = 0,004 USD.

[Cụm slide tham khảo p.8](/docs/lecture/Day01.pdf#page=8)

### Precision spam {#calculation-03}

Bộ lọc báo spam cho 50 SMS, trong đó 40 thực sự là spam. Precision spam bằng bao nhiêu?

**Kết quả:** 80%. Precision = TP/(TP+FP) = 40/50 = 80%.

[Cụm slide tham khảo p.13](/docs/lecture/Day01.pdf#page=13)

### F1 spam {#calculation-04}

Precision là 0,8 và recall là 0,6. F1 xấp xỉ bao nhiêu?

**Kết quả:** 0,686. F1 = 2PR/(P+R) = 0,96/1,4 ≈ 0,686.

[Cụm slide tham khảo p.13](/docs/lecture/Day01.pdf#page=13)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Next-token prediction.
- Giải thích và áp dụng: Positional encoding.
- Giải thích và áp dụng: Scaled dot-product attention.
- Giải thích và áp dụng: Causal mask.
- Giải thích và áp dụng: Token economy.
- Giải thích và áp dụng: Precision, recall và leakage.
- Giải thích và áp dụng: BoW, MLP, encoder và LLM.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day01.pdf](/docs/lecture/Day01.pdf#page=1)
- [README lab](/docs/lab/K5-L3a-DAY01-NguyenBinhAn-2A202603606-AIFoundation-Lab/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
