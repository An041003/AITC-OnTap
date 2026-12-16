# Day 27 · FinOps & Unit Economics

Giai đoạn 2 · Track 2 · 13 trang PDF · 34 câu hỏi.

## Tổng quan {#overview}

Ngày 27 tập trung vào Unit economics cho agent, Visibility & attribution, Prompt và semantic cache, Model cascade & Pareto, Sampling & cost observability, Capacity economics, Budget & validated cost cuts.
Liên kết lộ trình: [Day 26](#knowledge/26) ← Day 27 → [Day 28](#knowledge/28).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Tagged ledger → attribution → cost/outcome → cache/cascade/capacity → quality gate → budget enforcement
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Unit economics cho agent {#unit-01}

Tính chi phí trên ticket thực sự giải quyết, gồm cả retry và human cost.

Token invoice không phản ánh đủ giá thành một outcome nghiệp vụ.

**Áp dụng:** Agent có cost/call thấp nhưng resolution thấp và review đắt.

**Các nhận định SAI cần tránh:**

- Cost/call thấp nhất luôn là cấu hình kinh tế tốt nhất.
- Ticket thất bại không đóng góp gì vào tổng chi phí.
- Đổi định nghĩa resolved sau chạy để cost/resolved đẹp hơn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day27.pdf#page=3), [Slide PDF p.4](/docs/lecture/Day27.pdf#page=4) · [Lab: exercises/README.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/exercises/README.md)

## Visibility & attribution {#unit-02}

Gắn tag bắt buộc và đối soát cost theo tenant, user, feature, model.

Thiếu attribution không thể showback hoặc kiểm budget chính xác.

**Áp dụng:** Hóa đơn tổng tăng mà đội không biết tenant hay feature nào gây ra.

**Các nhận định SAI cần tránh:**

- Chỉ tag tên model là đủ quy trách nhiệm mọi chi phí.
- Bỏ call thiếu tag ra khỏi ledger rồi báo tổng đã đối soát.
- Không cần kiểm đơn vị per-token hay per-million-token.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day27.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day27.pdf#page=6) · [Lab: exercises/README.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/exercises/README.md)

## Prompt và semantic cache {#unit-03}

Phân biệt exact prefix cache với semantic answer cache có scope và TTL.

Semantic hit cần kiểm equivalence, freshness và quyền, không chỉ similarity.

**Áp dụng:** Hai câu hỏi cùng ý nhưng token khác nhau cần cân nhắc reuse câu trả lời.

**Các nhận định SAI cần tránh:**

- Similarity cao cho phép dùng cache của tenant khác.
- Prompt caching trả lại toàn bộ đáp án cũ mà không gọi model.
- Cache không cần invalidation vì mọi policy giữ nguyên vĩnh viễn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day27.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day27.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/README.md)

## Model cascade & Pareto {#unit-04}

Quét routing threshold rồi chọn điểm rẻ nhất còn qua quality gate.

Confidence cần kiểm định; Pareto loại cấu hình bị trội cả cost và quality.

**Áp dụng:** Model nhỏ xử lý ca dễ, model lớn xử lý ca không chắc.

**Các nhận định SAI cần tránh:**

- Ngưỡng confidence tự bảo đảm model không bao giờ tự tin sai.
- Cấu hình rẻ nhất luôn phải chọn dù resolution thấp hơn chuẩn.
- Một điểm bị trội vẫn là Pareto chỉ vì tên model mới hơn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day27.pdf#page=7), [Slide PDF p.9](/docs/lecture/Day27.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/README.md)

## Sampling & cost observability {#unit-05}

Sampling có mục tiêu, giữ event quan trọng và biết cách ước lượng tổng.

Tổng raw của sample không mặc nhiên là tổng toàn bộ traffic.

**Áp dụng:** Log volume lớn nhưng lỗi hiếm cần được giữ để điều tra.

**Các nhận định SAI cần tránh:**

- Lấy 10% log rồi coi tổng sample là tổng chi phí thật.
- Sampling 0% mọi error vẫn đủ điều tra sự cố hiếm.
- Dùng user_id làm metric label luôn không có rủi ro cardinality.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day27.pdf#page=6) · [Lab: exercises/ANSWERS.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/exercises/ANSWERS.md)

## Capacity economics {#unit-06}

Tính interruption, checkpoint, retry và ảnh hưởng SLO trong lựa chọn capacity.

Giảm giá tài nguyên chưa chắc giảm cost trên một outcome đúng hạn.

**Áp dụng:** Đội chọn Spot để giảm tiền nhưng workload có thể bị ngắt.

**Các nhận định SAI cần tránh:**

- Spot luôn có cùng độ liên tục với capacity được giữ cố định.
- Giá giờ rẻ tự chứng minh chi phí mỗi việc thành công thấp hơn.
- Không cần recovery plan vì mọi batch có thể chạy lại miễn phí.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day27.pdf#page=10) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/README.md)

## Budget & validated cost cuts {#unit-07}

Chỉ chấp nhận tiết kiệm khi qua quality/SLO gate và được enforce ở runtime.

Forecast không thay hard limit; cắt cost phải kiểm cả tác động nghiệp vụ.

**Áp dụng:** Một thay đổi giảm token nhưng chất lượng trên nhóm khó giảm.

**Các nhận định SAI cần tránh:**

- Budget trong slide tự chặn được call thực tế.
- Mọi đề xuất tiết kiệm của agent được thực thi ngay không cần kiểm quyền.
- Chỉ so hóa đơn trước/sau mà bỏ thay đổi workload và resolution.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day27.pdf#page=11), [Slide PDF p.12](/docs/lecture/Day27.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Semantic cache expected cost {#calculation-01}

Hit 40% có phí lookup 0,001 USD; miss 60% tốn cả lookup 0,001 và LLM 0,02 USD. Expected cost/request là bao nhiêu?

**Kết quả:** 0,013 USD. 0,001+0,6×0,02=0,013; lookup áp dụng cả hit và miss.

[Cụm slide tham khảo p.7](/docs/lecture/Day27.pdf#page=7)

### Cascade expected cost {#calculation-02}

Mọi request gọi model nhỏ phí 0,002 USD; 25% còn gọi model lớn phí 0,02 USD. Expected token cost là bao nhiêu?

**Kết quả:** 0,007 USD. 0,002+0,25×0,02=0,007; chưa human/rework cost.

[Cụm slide tham khảo p.9](/docs/lecture/Day27.pdf#page=9)

### Cost per resolved {#calculation-03}

Tổng ledger là 50 USD, 200 ticket resolved đúng rubric. Unit cost bằng bao nhiêu?

**Kết quả:** 0,25 USD/ticket. 50/200=0,25; mẫu số là resolved, không phải calls.

[Cụm slide tham khảo p.3](/docs/lecture/Day27.pdf#page=3)

### Sampling estimate {#calculation-04}

Mẫu ngẫu nhiên đơn giản độc lập 10% chứa tổng cost 12 USD. Ước lượng tổng cost bằng inverse probability là bao nhiêu?

**Kết quả:** 120 USD. 12/0,1=120; là ước lượng cần phân biệt với tổng ledger thực.

[Cụm slide tham khảo p.6](/docs/lecture/Day27.pdf#page=6)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/exercises/README.md)

```sh
python3 -m venv .venv
python ex01_unit_economics/cost_calculator.py
pytest ex01_unit_economics -q      # một bài
pytest -q                          # tất cả các bài
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Unit economics cho agent.
- Giải thích và áp dụng: Visibility & attribution.
- Giải thích và áp dụng: Prompt và semantic cache.
- Giải thích và áp dụng: Model cascade & Pareto.
- Giải thích và áp dụng: Sampling & cost observability.
- Giải thích và áp dụng: Capacity economics.
- Giải thích và áp dụng: Budget & validated cost cuts.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day27.pdf](/docs/lecture/Day27.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-Day27-NguyenBinhAn-2A202603606-FinOps-Unit-Economics-For-Agents/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
