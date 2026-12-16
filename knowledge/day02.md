# Day 02 · Discovery & Problem Framing

Giai đoạn 1 · 30 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 02 tập trung vào Problem first & Double Diamond, Automate hay augment, Kiểm chứng hành vi, Success metric & baseline, Chi phí FP và FN, Feasibility & stakeholder, Gate 0 & acceptance tests.
Liên kết lộ trình: [Day 01](#knowledge/1) ← Day 02 → [Day 03](#knowledge/3).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Actor / quy trình → pain evidence → baseline → success metric → feasibility → Gate 0
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Problem first & Double Diamond {#unit-01}

Khảo sát actor, quy trình và bottleneck trước khi chọn giải pháp.

Discover mở rộng hiểu biết; Define hội tụ về vấn đề được kiểm chứng.

**Áp dụng:** Brief yêu cầu làm chatbot nhưng chưa chỉ ra bước công việc bị nghẽn.

**Các nhận định SAI cần tránh:**

- Chọn model trước rồi tìm một vấn đề để dùng model đó.
- Bỏ qua quy trình vì tên chatbot đã mô tả đủ nhu cầu.
- Ý kiến đồng ý của nhóm thay thế được hành vi người dùng thật.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day02.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day02.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md)

## Automate hay augment {#unit-02}

Ưu tiên hỗ trợ con người và giữ quyền phê duyệt ở bước rủi ro.

Mức tự chủ được chọn theo bản chất từng tác vụ và hậu quả khi sai.

**Áp dụng:** Một tác vụ quyết định có chi phí sai cao và cần người chịu trách nhiệm.

**Các nhận định SAI cần tránh:**

- Tự động hóa toàn bộ chỉ vì model có benchmark ngôn ngữ cao.
- Đặt cùng mức tự chủ cho mọi bước bất kể rủi ro.
- Có người trong quy trình thì không cần tiêu chí chất lượng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day02.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day02.pdf#page=6) · [Lab: docs/02-deliverable-example.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/docs/02-deliverable-example.md)

## Kiểm chứng hành vi {#unit-03}

Hỏi về lần gần nhất họ gặp vấn đề và cách xử lý đã xảy ra.

Lời hứa sử dụng không tương đương bằng chứng về pain và tần suất.

**Áp dụng:** Người được hỏi nói rằng họ chắc chắn sẽ dùng công cụ trong tương lai.

**Các nhận định SAI cần tránh:**

- Coi lời khen giao diện là số đo thời gian được tiết kiệm.
- Dùng AI đóng người dùng thay phỏng vấn rồi gọi đó là dữ liệu thật.
- Bỏ mọi phản hồi trái với giả thuyết của nhóm.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day02.pdf#page=8), [Slide PDF p.11](/docs/lecture/Day02.pdf#page=11) · [Lab: README.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md)

## Success metric & baseline {#unit-04}

Ghi hướng cải thiện, ngưỡng định lượng và cách đo so với baseline.

Thiếu định nghĩa đo sẽ không có acceptance test nhất quán.

**Áp dụng:** PRD ghi cải thiện trải nghiệm nhưng không có ngưỡng hay dữ liệu đo.

**Các nhận định SAI cần tránh:**

- Chỉ cần ghi model mới có vẻ trả lời tốt hơn.
- Đo xong mới đặt ngưỡng bằng đúng kết quả vừa đạt.
- Số lượt mở ứng dụng tự chứng minh giá trị nghiệp vụ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day02.pdf#page=13), [Slide PDF p.18](/docs/lecture/Day02.pdf#page=18) · [Lab: docs/02-deliverable-example.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/docs/02-deliverable-example.md)

## Chi phí FP và FN {#unit-05}

Chọn ngưỡng theo chi phí hai loại sai thay vì mặc định 0,5.

FP và FN có hậu quả kinh tế khác nhau nên một accuracy chung chưa đủ.

**Áp dụng:** Chặn nhầm đơn COD hợp lệ và bỏ sót đơn từ chối có thiệt hại khác nhau.

**Các nhận định SAI cần tránh:**

- Ngưỡng 0,5 luôn tối ưu với mọi phân bố và chi phí.
- Tăng recall luôn giảm mọi chi phí dù chặn nhầm tăng mạnh.
- Chỉ đếm các ca dự đoán đúng rồi bỏ qua toàn bộ ca sai.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.14](/docs/lecture/Day02.pdf#page=14), [Slide PDF p.15](/docs/lecture/Day02.pdf#page=15) · [Lab: docs/01-worksheet.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/docs/01-worksheet.md)

## Feasibility & stakeholder {#unit-06}

Kiểm dữ liệu, khả năng chịu lỗi, quy trình và người chịu rủi ro.

Value, Usability, Feasibility và Viability là các chiều cần cân nhắc riêng.

**Áp dụng:** Giải pháp có demo đẹp nhưng chưa ai nhận trách nhiệm dữ liệu và vận hành.

**Các nhận định SAI cần tránh:**

- Chỉ technical lead có liên quan; người duyệt và người chịu rủi ro không cần tham gia.
- Có API key đồng nghĩa đã đủ tính khả thi vận hành.
- Không có dữ liệu vẫn có thể xác nhận chắc chất lượng production.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day02.pdf#page=12), [Slide PDF p.16](/docs/lecture/Day02.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md)

## Gate 0 & acceptance tests {#unit-07}

Ra Go, Not Yet hoặc No-Go kèm bằng chứng và điều kiện kiểm chứng tiếp.

Quyết định không dùng AI vẫn hợp lý nếu baseline đơn giản đáp ứng nhu cầu.

**Áp dụng:** Nhóm muốn đi tiếp mặc dù giả thuyết giá trị còn thiếu bằng chứng.

**Các nhận định SAI cần tránh:**

- Go là phần thưởng bắt buộc cho mọi nhóm làm đủ slide.
- No-Go có nghĩa mọi dữ liệu khảo sát đều vô ích.
- Acceptance test chỉ được viết sau khi sản phẩm đã hoàn thành.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day02.pdf#page=18), [Slide PDF p.24](/docs/lecture/Day02.pdf#page=24) · [Lab: README.md](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Expected error cost {#calculation-01}

Có 10 FP, mỗi FP mất 20.000đ; 5 FN, mỗi FN mất 100.000đ. Tổng tổn thất là bao nhiêu?

**Kết quả:** 700.000đ. 10×20.000 + 5×100.000 = 700.000đ.

[Cụm slide tham khảo p.14](/docs/lecture/Day02.pdf#page=14)

### Baseline reduction {#calculation-02}

Thời gian xử lý giảm từ 10 phút xuống 7 phút. Tỷ lệ giảm so baseline là bao nhiêu?

**Kết quả:** 30%. (10−7)/10 = 30%; mẫu số là baseline.

[Cụm slide tham khảo p.13](/docs/lecture/Day02.pdf#page=13)

### Cost-sensitive threshold {#calculation-03}

Xác suất đã hiệu chuẩn; FP mất 80 đơn vị, FN mất 20; correct prediction không tốn phí. Ngưỡng Bayes chọn positive là bao nhiêu?

**Kết quả:** 0,8. Chọn positive khi 80(1−p) ≤ 20p, tức p ≥ 0,8.

[Cụm slide tham khảo p.15](/docs/lecture/Day02.pdf#page=15)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Problem first & Double Diamond.
- Giải thích và áp dụng: Automate hay augment.
- Giải thích và áp dụng: Kiểm chứng hành vi.
- Giải thích và áp dụng: Success metric & baseline.
- Giải thích và áp dụng: Chi phí FP và FN.
- Giải thích và áp dụng: Feasibility & stakeholder.
- Giải thích và áp dụng: Gate 0 & acceptance tests.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day02.pdf](/docs/lecture/Day02.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY02-TheHiChewTeam-DiscoveryProblemFraming/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
