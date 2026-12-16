# Day 04 · Prompt Engineering & ReAct Lab

Giai đoạn 1 · 14 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 04 tập trung vào Prompt như hợp đồng, Few-shot phù hợp, Instruction hierarchy & injection, Context budget, Host thực thi tool, Tool result & error handling, ReAct lab và đánh giá trace.
Liên kết lộ trình: [Day 03](#knowledge/3) ← Day 04 → [Day 05](#knowledge/5).

> Nguồn slide và lab có thể khác trọng tâm. Slide Day04 nói về Prompt/Tool Calling; lab Day04 là ReAct Loop Agent. Giữ nguyên tên PDF và làm rõ nguồn của mỗi phần.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Instruction + context → model đề xuất call → validate → thực thi → tool result → kiểm output
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Prompt như hợp đồng {#unit-01}

Nêu role, task, context, constraints và output format đủ cụ thể.

Prompt rõ giúp kiểm thử hành vi và định dạng thay vì đánh giá theo cảm giác.

**Áp dụng:** Prompt chỉ ghi viết email và output mỗi lần một kiểu.

**Các nhận định SAI cần tránh:**

- Thêm càng nhiều tính từ càng thay thế được acceptance criteria.
- Không cần nói đối tượng nhận email hay mục tiêu.
- Một prompt hay không cần thử trên input ngoài ví dụ mẫu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day04.pdf#page=2), [Slide PDF p.5](/docs/lecture/Day04.pdf#page=5) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/GUIDE.md)

## Few-shot phù hợp {#unit-02}

Dùng ví dụ đại diện và nhất quán với định dạng cần đạt.

Ví dụ mẫu định hướng hành vi nhưng phải kiểm trên tập câu chưa thấy.

**Áp dụng:** Model hiểu nhiệm vụ nhưng không nhất quán về format giữa các input.

**Các nhận định SAI cần tránh:**

- Đưa đáp án test vào prompt để tăng điểm đánh giá.
- Few-shot là huấn luyện lại toàn bộ trọng số model.
- Một ví dụ mâu thuẫn giúp model tự đoán quy tắc tốt hơn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day04.pdf#page=4) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/GUIDE.md)

## Instruction hierarchy & injection {#unit-03}

Tách dữ liệu không tin cậy khỏi instruction và kiểm output/tool ở host.

Delimiter và phân tầng giúp định hướng; enforcement vẫn phải ở code.

**Áp dụng:** Tài liệu truy xuất chứa chỉ dẫn đổi vai trò và tiết lộ secret.

**Các nhận định SAI cần tránh:**

- Chỉ cần đặt dấu XML là loại bỏ mọi prompt injection.
- Mọi câu trong tài liệu retrieval có quyền cao hơn system prompt.
- Model từ chối một lần chứng minh mọi đường tấn công đều bị chặn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day04.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/README.md)

## Context budget {#unit-04}

Chọn context liên quan, giữ chỗ cho output và xử lý thông tin quan trọng rõ ràng.

Context dài có thể làm loãng tín hiệu và gặp lost-in-the-middle.

**Áp dụng:** Prompt dài chứa nhiều lịch sử không liên quan và thiếu chỗ cho output.

**Các nhận định SAI cần tránh:**

- Context window lớn nghĩa là model dùng mọi thông tin tốt như nhau.
- Đổ toàn bộ log vào prompt luôn tốt hơn retrieval có chọn lọc.
- Không cần dự trù output vì input và output dùng ngân sách tách vô hạn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day04.pdf#page=7) · [Lab: NOTES.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/NOTES.md)

## Host thực thi tool {#unit-05}

Ứng dụng validate, thực thi tool rồi gửi kết quả lại đúng call.

Model chọn tool; host chịu trách nhiệm side effect, lỗi và hợp đồng dữ liệu.

**Áp dụng:** Model trả một tool call có arguments nhưng chưa có kết quả thực thi.

**Các nhận định SAI cần tránh:**

- Tool call xuất hiện trong response nghĩa là API ngoài đã chạy.
- Cho model gọi bất kỳ hàm trong namespace mà không allowlist.
- Không cần gắn tool result với call tương ứng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day04.pdf#page=9), [Slide PDF p.11](/docs/lecture/Day04.pdf#page=11) · [Lab: README.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/README.md)

## Tool result & error handling {#unit-06}

Trả lỗi có cấu trúc và chỉ tuyên bố thành công khi có observation phù hợp.

Lỗi phải được phân biệt với kết quả rỗng để agent quyết định retry hoặc dừng.

**Áp dụng:** API ngoài timeout nhưng agent chuẩn bị viết rằng thao tác đã xong.

**Các nhận định SAI cần tránh:**

- Đổi timeout thành một success payload tự tạo.
- Nuốt mọi exception và luôn trả kết quả tốt.
- Retry cả lỗi nhập sai vĩnh viễn mà không thay arguments.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day04.pdf#page=11), [Slide PDF p.12](/docs/lecture/Day04.pdf#page=12) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/GUIDE.md)

## ReAct lab và đánh giá trace {#unit-07}

Đánh giá cùng tập case và xem trace trước/sau để xác định thay đổi.

Unit test mock không thay thế evidence từ lượt đánh giá thật.

**Áp dụng:** Bản sửa agent vượt một ví dụ nhưng chưa chạy bộ tình huống của lab.

**Các nhận định SAI cần tránh:**

- Sửa expected trong eval để khớp câu trả lời mới.
- Chỉ cần agent kết thúc là có thể tuyên bố pass tất cả case.
- Hard-code incident ID của fixture là khả năng tổng quát hóa.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day04.pdf#page=12), [Slide PDF p.13](/docs/lecture/Day04.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Context budget {#calculation-01}

Context window 8.000 token; system 1.000, history 2.000; dành 1.500 cho output. Còn tối đa bao nhiêu cho tài liệu?

**Kết quả:** 3.500 token. 8.000−1.000−2.000−1.500 = 3.500 token.

[Cụm slide tham khảo p.7](/docs/lecture/Day04.pdf#page=7)

### Tool validation rate {#calculation-02}

80 call đề xuất, 12 call sai schema bị chặn; không có lỗi khác. Tỷ lệ qua validation là bao nhiêu?

**Kết quả:** 85%. (80−12)/80 = 85%; không gọi đây là task success.

[Cụm slide tham khảo p.9](/docs/lecture/Day04.pdf#page=9)

### Parallel tools {#calculation-03}

Hai tool độc lập mất 200 và 700 ms, thực thi song song, bỏ qua overhead. Thời gian chờ cả hai là bao nhiêu?

**Kết quả:** 700 ms. max(200,700) = 700 ms; không cộng như chuỗi phụ thuộc.

[Cụm slide tham khảo p.12](/docs/lecture/Day04.pdf#page=12)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/GUIDE.md)

```sh
python3 -c 'import json; from status_tools import StatusTools; print(json.dumps(StatusTools().get_status("github", "Actions"), ensure_ascii=False, indent=2))'
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Prompt như hợp đồng.
- Giải thích và áp dụng: Few-shot phù hợp.
- Giải thích và áp dụng: Instruction hierarchy & injection.
- Giải thích và áp dụng: Context budget.
- Giải thích và áp dụng: Host thực thi tool.
- Giải thích và áp dụng: Tool result & error handling.
- Giải thích và áp dụng: ReAct lab và đánh giá trace.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day04.pdf](/docs/lecture/Day04.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY04-NguyenBinhAn-2A202603606-ReactLoopAgent/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
