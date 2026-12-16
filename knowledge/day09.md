# Day 09 · Multi-Agent & Evaluation

Giai đoạn 1 · 18 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 09 tập trung vào Supervisor-worker & shared state, MCP và A2A, Failure taxonomy, Judge-the-judge, Trajectory assertions, Paired bootstrap & CI gate, Integrity & slice regression.
Liên kết lộ trình: [Day 08](#knowledge/8) ← Day 09 → [Day 10](#knowledge/10).

> Nguồn slide và lab có thể khác trọng tâm. Slide thiên về Multi-Agent/MCP/A2A; lab đi sâu Evaluation & Failure Analysis. Cả hai mạch được giữ trong tài liệu.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Case + gold → chạy baseline/candidate → trace/assertions → judge audit → paired CI → gate
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Supervisor-worker & shared state {#unit-01}

Định nghĩa ownership của state, message contract và quyền tổng hợp của supervisor.

Chia vai trò phải đi kèm ranh giới dữ liệu, trách nhiệm và điều kiện dừng.

**Áp dụng:** Hai worker sửa cùng trường kết quả mà không có quy tắc hợp nhất.

**Các nhận định SAI cần tránh:**

- Tách thành nhiều prompt tự bảo đảm không xung đột state.
- Mỗi worker ghi đè mọi trường để luôn có dữ liệu mới.
- Supervisor không cần biết worker thất bại hay timeout.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day09.pdf#page=4), [Slide PDF p.6](/docs/lecture/Day09.pdf#page=6) · [Lab: src/README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/src/README.md)

## MCP và A2A {#unit-02}

MCP chuẩn hóa bề mặt tool; A2A tổ chức giao tiếp và task giữa các agent.

Hai lớp giải quyết hai loại kết nối khác nhau trong kiến trúc.

**Áp dụng:** Agent vừa cần gọi dịch vụ dữ liệu vừa cần giao task cho agent chuyên biệt.

**Các nhận định SAI cần tránh:**

- MCP chính là thuật toán chọn model tối ưu.
- A2A chỉ là tên mới của một hàm Python cục bộ.
- Có MCP server đồng nghĩa đã có orchestration nhiều agent.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day09.pdf#page=8), [Slide PDF p.9](/docs/lecture/Day09.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)

## Failure taxonomy {#unit-03}

Phân loại failure mode từ trace để thiết kế case và metric riêng.

Taxonomy giúp tìm phạm vi tác động thay vì chỉ nhìn điểm tổng.

**Áp dụng:** Một bản agent sai ở nhiều cách nhưng báo cáo chỉ ghi fail chung chung.

**Các nhận định SAI cần tránh:**

- Một điểm trung bình đủ thay mọi phân tích nguyên nhân.
- Gắn nhãn failure theo tên model thay vì hành vi quan sát được.
- Xóa các ca tiền tệ nguy hiểm để tăng pass rate chung.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day09.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)

## Judge-the-judge {#unit-04}

Đối chiếu judge với gold, xem P/R, kappa và audit bất đồng.

Judge cũng là thành phần cần đánh giá, không phải nguồn chân lý mặc định.

**Áp dụng:** LLM judge có thể đồng ý với output sai của agent.

**Các nhận định SAI cần tránh:**

- Judge mạnh hơn agent thì không cần nhãn người.
- Judge và agent dùng cùng prompt nên độ đồng ý đủ chứng minh đúng.
- Bất đồng phải được xóa khỏi tập đánh giá.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day09.pdf#page=13), [Slide PDF p.14](/docs/lecture/Day09.pdf#page=14) · [Lab: README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)

## Trajectory assertions {#unit-05}

Chấm cả đường đi bằng assertion về approval, số tiền và side effect.

Một hệ thống có thể trả lời đúng nhưng vi phạm invariant trong quá trình chạy.

**Áp dụng:** Final answer đúng nhưng trace cho thấy refund đã bỏ qua approval.

**Các nhận định SAI cần tránh:**

- Chỉ kiểm văn phong cuối cùng vì trace không ảnh hưởng an toàn.
- Host kiểm xong thì mọi đề xuất sai của agent đều được bỏ khỏi taxonomy.
- ApprovalBypass chỉ cần tìm chữ approved trong final answer.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day09.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)

## Paired bootstrap & CI gate {#unit-06}

So candidate và baseline theo cặp case, đọc CI và không suy PASS từ thiếu bằng chứng.

Cùng case giúp kiểm soát độ khó; gate cần luật quyết định trước khi đo.

**Áp dụng:** Candidate tăng trung bình nhẹ nhưng khoảng tin cậy còn chạm vùng không chắc.

**Các nhận định SAI cần tránh:**

- Bootstrap biến mọi mẫu nhỏ thành bằng chứng chắc chắn.
- Đổi baseline mỗi khi candidate trượt để gate xanh.
- Chỉ giữ seed mà candidate thắng baseline.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.14](/docs/lecture/Day09.pdf#page=14) · [Lab: README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)

## Integrity & slice regression {#unit-07}

Giữ gate theo slice và kiểm integrity dataset, nhãn, metric.

Cải thiện trung bình không bù được regression ở nhóm rủi ro bị cấm.

**Áp dụng:** Điểm tổng tăng nhưng money_movement và adversarial giảm rõ.

**Các nhận định SAI cần tránh:**

- Tăng điểm nhóm dễ đủ cho phép bỏ qua lỗi chuyển tiền.
- Cho evaluator đọc expected làm input để tăng accuracy.
- Sửa trace sau chạy rồi báo đó là evidence nguyên gốc.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.14](/docs/lecture/Day09.pdf#page=14), [Slide PDF p.16](/docs/lecture/Day09.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Judge precision {#calculation-01}

Judge gắn positive 50 case; 40 đúng positive theo gold. Precision của judge bằng bao nhiêu?

**Kết quả:** 80%. TP/(TP+FP)=40/50; chưa đủ suy recall nếu thiếu số actual positive.

[Cụm slide tham khảo p.13](/docs/lecture/Day09.pdf#page=13)

### Paired delta {#calculation-02}

Chênh candidate−baseline theo ba case là 0,2; −0,1; 0,2. Delta trung bình bằng bao nhiêu?

**Kết quả:** 0,1. (0,2−0,1+0,2)/3=0,1; giữ cả ca âm.

[Cụm slide tham khảo p.14](/docs/lecture/Day09.pdf#page=14)

### Agreement expected {#calculation-03}

A chấm positive 60%, B chấm positive 50%. Pe theo marginal là bao nhiêu?

**Kết quả:** 0,5. Pe=0,6×0,5+0,4×0,5=0,5.

[Cụm slide tham khảo p.13](/docs/lecture/Day09.pdf#page=13)

### Rogan–Gladen {#calculation-04}

Observed positive 0,7; sensitivity 0,9, specificity 0,8. Tỷ lệ hiệu chỉnh xấp xỉ bao nhiêu?

**Kết quả:** 0,7143. (0,7+0,8−1)/(0,9+0,8−1)=0,5/0,7≈0,7143.

[Cụm slide tham khảo p.14](/docs/lecture/Day09.pdf#page=14)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/src/README.md)

```sh
python3 -m venv .venv
python -m pip install -r requirements.txt
python -m lab8.smoke
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Supervisor-worker & shared state.
- Giải thích và áp dụng: MCP và A2A.
- Giải thích và áp dụng: Failure taxonomy.
- Giải thích và áp dụng: Judge-the-judge.
- Giải thích và áp dụng: Trajectory assertions.
- Giải thích và áp dụng: Paired bootstrap & CI gate.
- Giải thích và áp dụng: Integrity & slice regression.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day09.pdf](/docs/lecture/Day09.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY09-NguyenBinhAn-2A202603606-Evaluation-and-Failure-Analysis/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
