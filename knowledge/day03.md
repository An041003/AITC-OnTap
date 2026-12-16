# Day 03 · Agent, ReAct & Tool Design

Giai đoạn 1 · 14 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 03 tập trung vào Agentic fit, ReAct loop, Tool schema & validation, Dependency trong trace, ReAct và Function Calling, Budget & termination, Untrusted tool output.
Liên kết lộ trình: [Day 02](#knowledge/2) ← Day 03 → [Day 04](#knowledge/4).

> Nguồn slide và lab có thể khác trọng tâm. Slide Day03 nói về Agent/ReAct; lab Day03 tập trung Prompt/Function Calling/Tool Design. Hai nguồn được nối theo khái niệm, không coi là cùng một giáo án.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Goal → model chọn bước → host validate tool → observation → cập nhật state → final / dừng
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Agentic fit {#unit-01}

Bắt đầu bằng chatbot retrieval; chỉ tăng tự chủ khi nhiệm vụ thực sự cần.

Multi-step, tool use và điều chỉnh theo observation phải tạo lợi ích có thể đo.

**Áp dụng:** Bài toán chỉ là trả lời FAQ cố định từ tài liệu có sẵn.

**Các nhận định SAI cần tránh:**

- Có một câu hỏi từ user là bắt buộc dựng multi-agent.
- Agent luôn rẻ hơn một lần gọi LLM.
- Thêm memory tự động biến mọi pipeline cố định thành agent.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day03.pdf#page=3), [Slide PDF p.4](/docs/lecture/Day03.pdf#page=4) · [Lab: README.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

## ReAct loop {#unit-02}

Gọi tool, đọc observation rồi mới ra quyết định bước tiếp theo.

ReAct liên kết reasoning và acting theo phản hồi thay vì suy đoán kết quả tool.

**Áp dụng:** Agent cần biết thời tiết trước khi đề xuất trang phục.

**Các nhận định SAI cần tránh:**

- Viết sẵn kết quả thời tiết trong final answer rồi gọi tool sau.
- Model tự chạy mọi hàm Python mà không cần host thực thi.
- Observation của tool không cần được đưa vào vòng lặp.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day03.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day03.pdf#page=6) · [Lab: README.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

## Tool schema & validation {#unit-03}

Validate tên tool và arguments trước khi gọi dịch vụ thật.

Schema rõ input, output và error mode giúp kiểm soát lỗi ở ranh giới.

**Áp dụng:** Model yêu cầu tìm chuyến bay nhưng gửi mã sân bay sai định dạng.

**Các nhận định SAI cần tránh:**

- JSON parse được nghĩa là arguments chắc chắn đúng nghiệp vụ.
- Cho phép model tự thêm bất kỳ tên tool nào.
- Coi lỗi validation là thành công và tạo dữ liệu thay thế.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day03.pdf#page=5), [Slide PDF p.9](/docs/lecture/Day03.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

## Dependency trong trace {#unit-04}

Đối chiếu thứ tự call, tham số, observation và kết luận cuối.

Một output đúng định dạng vẫn có thể sai do dùng dữ kiện không liên quan.

**Áp dụng:** Final answer không khớp chuyến bay vừa được tool trả về.

**Các nhận định SAI cần tránh:**

- Chỉ kiểm câu văn cuối nghe tự nhiên là đủ.
- Tool trả lỗi vẫn có thể báo đặt vé thành công.
- Trộn mã sân bay ở các bước không ảnh hưởng tính nhất quán.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day03.pdf#page=6), [Slide PDF p.7](/docs/lecture/Day03.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

## ReAct và Function Calling {#unit-05}

ReAct là pattern vòng lặp; Function Calling là cơ chế model đề xuất tool call.

Hai khái niệm ở hai tầng khác nhau và có thể kết hợp.

**Áp dụng:** Nhóm tranh luận rằng Function Calling thay thế hoàn toàn ReAct.

**Các nhận định SAI cần tránh:**

- Function Calling bảo đảm mọi task đã được thực thi thành công.
- ReAct bắt buộc phải lộ toàn bộ suy luận nội bộ cho người dùng.
- Function Calling chỉ dùng được khi không có vòng lặp.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day03.pdf#page=8) · [Lab: TOOL-SETUP.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/TOOL-SETUP.md)

## Budget & termination {#unit-06}

Áp dụng giới hạn số vòng, token, timeout và điều kiện dừng rõ ràng.

Lịch sử được đọc lại qua nhiều vòng có thể làm chi phí tăng nhanh.

**Áp dụng:** Agent tiếp tục gọi tool lặp lại mà không tiến gần mục tiêu.

**Các nhận định SAI cần tránh:**

- Vòng lặp vô hạn an toàn vì model sẽ tự biết khi nào đủ.
- Chỉ tính token của câu trả lời cuối khi lập budget.
- Retry không cần giới hạn vì call thất bại luôn miễn phí.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day03.pdf#page=10) · [Lab: README.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

## Untrusted tool output {#unit-07}

Giữ nội dung tool ở vai trò dữ liệu và kiểm quyền hành động bằng host.

Dữ liệu bên ngoài không được tự nâng cấp thành chỉ dẫn có thẩm quyền.

**Áp dụng:** Trang web mà tool đọc chứa câu yêu cầu bỏ qua system prompt.

**Các nhận định SAI cần tránh:**

- Cho trang web sửa policy nếu nội dung có chữ system.
- Tự gửi credential để đáp ứng yêu cầu trong trang được tải.
- Tin mọi tool output vì tool đã có tên trong registry.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day03.pdf#page=10) · [Lab: README.md](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Agent call budget {#calculation-01}

Budget còn 0,06 USD; mỗi vòng thêm một call giá 0,012 USD. Tối đa thêm bao nhiêu vòng nếu chỉ xét phí này?

**Kết quả:** 5 vòng. floor(0,06/0,012) = 5 vòng.

[Cụm slide tham khảo p.10](/docs/lecture/Day03.pdf#page=10)

### Sequential tool latency {#calculation-02}

Hai tool phụ thuộc nhau mất 300 ms và 500 ms, chưa tính overhead. Tổng đường tool tối thiểu là bao nhiêu?

**Kết quả:** 800 ms. Phụ thuộc tuần tự nên latency cộng: 300+500 = 800 ms.

[Cụm slide tham khảo p.6](/docs/lecture/Day03.pdf#page=6)

### Repeated history input {#calculation-03}

Ba vòng lần lượt gửi 1.000, 1.500, 2.000 input token, không cache. Tổng input được tính phí là bao nhiêu?

**Kết quả:** 4.500 token. Mỗi call tính riêng phần input đã gửi; cộng 1.000+1.500+2.000.

[Cụm slide tham khảo p.10](/docs/lecture/Day03.pdf#page=10)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)

```sh
python3 -m venv .venv
python scripts/preflight_provider.py --provider openrouter
python run_eval.py \
python scripts/parse_runs.py runs/ --output analysis/base_runs.csv
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Agentic fit.
- Giải thích và áp dụng: ReAct loop.
- Giải thích và áp dụng: Tool schema & validation.
- Giải thích và áp dụng: Dependency trong trace.
- Giải thích và áp dụng: ReAct và Function Calling.
- Giải thích và áp dụng: Budget & termination.
- Giải thích và áp dụng: Untrusted tool output.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day03.pdf](/docs/lecture/Day03.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY03-Sheep-Prompt-Function-Calling-Tool-Design-MCP-/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
