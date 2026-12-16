# Day 15 · Retrospective & Tổng kết giai đoạn 1

Giai đoạn 1 · 9 trang PDF · 30 câu hỏi.

## Tổng quan {#overview}

Ngày 15 tập trung vào Retrospective có evidence, Giữ tay nghề khi dùng AI, Chọn track có chủ đích, Constraints trong planner, Missing input & infeasibility, Benchmark & hand grading, Cost per feasible plan.
Liên kết lộ trình: [Day 14](#knowledge/14) ← Day 15 → [Day 16](#knowledge/16).

> Nguồn slide và lab có thể khác trọng tâm. Slide là retrospective và chọn track; lab là ứng dụng lập lịch gia đình với dữ liệu mô phỏng.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Artifact thực tế → retrospective → điểm mạnh/yếu → chọn track → thực hành có ràng buộc → đo lại
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Retrospective có evidence {#unit-01}

Dựa vào việc đã làm, điều đã học và bằng chứng thay đổi để chọn hành động tiếp.

Reflection cần thuộc trải nghiệm người học; không được bịa thành tích.

**Áp dụng:** Nhóm nói đã tiến bộ nhưng không chỉ ra artifact hay trải nghiệm thực tế.

**Các nhận định SAI cần tránh:**

- Liệt kê mọi thuật ngữ đã nghe là đủ thay phân tích trải nghiệm.
- Một báo cáo retro đẹp chứng minh mọi kỹ năng đều thành thạo.
- Để AI tự tạo lịch sử thất bại và thành công của cá nhân.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.1](/docs/lecture/Day15.pdf#page=1), [Slide PDF p.3](/docs/lecture/Day15.pdf#page=3) · [Lab: spec.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/spec.md)

## Giữ tay nghề khi dùng AI {#unit-02}

Tự kiểm, giải thích và thực hành lại các phần quyết định chất lượng.

Tốc độ sinh code không thay thế khả năng đánh giá và sửa kết quả.

**Áp dụng:** AI viết được code nhưng người dùng không giải thích được logic.

**Các nhận định SAI cần tránh:**

- Không cần hiểu code nếu công cụ báo chạy được.
- Mọi phần model sinh đều mặc nhiên là đúng và an toàn.
- Chỉ đo số dòng code để kết luận kỹ năng kỹ thuật.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day15.pdf#page=6) · [Lab: cost/cost-estimate.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/cost/cost-estimate.md)

## Chọn track có chủ đích {#unit-03}

Đối chiếu năng lực, sở thích công việc và evidence thực hành với yêu cầu track.

Các dự báo việc làm không phải cam kết kết quả nghề nghiệp cho cá nhân.

**Áp dụng:** Người học chọn track chỉ vì một chức danh đang phổ biến.

**Các nhận định SAI cần tránh:**

- Một xu hướng thị trường quyết định duy nhất mọi lựa chọn cá nhân.
- Không cần thử công việc hạ tầng trước khi chọn chuyên sâu hạ tầng.
- Có chứng chỉ tự bảo đảm năng lực vận hành production.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day15.pdf#page=8), [Slide PDF p.9](/docs/lecture/Day15.pdf#page=9) · [Lab: spec.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/spec.md)

## Constraints trong planner {#unit-04}

Để code liệt kê và kiểm lịch khả thi trước khi model chọn theo sở thích.

Ràng buộc cứng như giờ, chiều cao và ngân sách phải được kiểm định tường minh.

**Áp dụng:** Lịch vui chơi do model đề xuất vi phạm giờ show và thời gian đi bộ.

**Các nhận định SAI cần tránh:**

- Prompt luôn bảo đảm không xếp chồng giờ nếu nhắc đủ lần.
- Model được sửa lịch show để đáp ứng yêu cầu của user.
- Ưu tiên sở thích được phép bỏ qua ràng buộc an toàn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day15.pdf#page=2), [Slide PDF p.9](/docs/lecture/Day15.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/README.md)

## Missing input & infeasibility {#unit-05}

Hỏi dữ kiện bắt buộc; nếu vô nghiệm, chỉ đề xuất thay đổi đã kiểm khả thi.

Thiếu dữ liệu khác với không có phương án hợp lệ.

**Áp dụng:** User chưa nhập chiều cao trẻ nhưng hệ thống sắp chọn trò chơi.

**Các nhận định SAI cần tránh:**

- Tự đoán tuổi và chiều cao rồi báo đó là user cung cấp.
- Không có lịch thì trả một lịch vi phạm nhẹ cho đỡ trống.
- Bỏ ngân sách ra khỏi kiểm tra để luôn có kết quả.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day15.pdf#page=2), [Slide PDF p.9](/docs/lecture/Day15.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/README.md)

## Benchmark & hand grading {#unit-06}

Phân biệt chạy đủ case với đạt metric và kết quả chấm từng case.

Execution success không đồng nghĩa task success hay điểm chính thức.

**Áp dụng:** Có 26 case chạy không lỗi API nhưng chưa đánh giá chất lượng.

**Các nhận định SAI cần tránh:**

- Không exception nghĩa là mọi câu đều đúng.
- Hai lượt cùng một lỗi vẫn chứng minh đã sửa được lỗi đó.
- Đổi nhãn gold để khớp output giúp benchmark đáng tin hơn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day15.pdf#page=2), [Slide PDF p.9](/docs/lecture/Day15.pdf#page=9) · [Lab: spec.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/spec.md)

## Cost per feasible plan {#unit-07}

Tính toàn bộ chi phí liên quan trên số tác vụ thành công đã định nghĩa.

Không được bỏ chi phí của lượt thất bại khi báo unit economics.

**Áp dụng:** Một số lượt chạy không tạo được lịch khả thi nhưng vẫn phát sinh token.

**Các nhận định SAI cần tránh:**

- Chia chi phí cho mọi lượt chạy và gọi đó là cost per success.
- Mô phỏng cost được gọi là hóa đơn API đã thanh toán.
- Dữ liệu khu vui chơi mô phỏng được giới thiệu là giá và lịch thực tế.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day15.pdf#page=2), [Slide PDF p.9](/docs/lecture/Day15.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Planner time feasibility {#calculation-01}

Hoạt động A kết thúc 10:00, đi bộ 10 phút, cần đến show B trước 10:15 ít nhất 5 phút. Đến sớm nhất có hợp lệ không?

**Kết quả:** Có, đến 10:10 đúng hạn. Đến sớm nhất 10:10; deadline vào show=10:15−5 phút=10:10.

[Cụm slide tham khảo p.9](/docs/lecture/Day15.pdf#page=9)

### Budget group {#calculation-02}

Gia đình có 2 người lớn vé 100.000đ và 1 trẻ vé 60.000đ; ngân sách 300.000đ, chưa phí khác. Còn bao nhiêu?

**Kết quả:** 40.000đ. 300.000−2×100.000−60.000=40.000đ.

[Cụm slide tham khảo p.9](/docs/lecture/Day15.pdf#page=9)

### Execution vs success {#calculation-03}

26 case đều chạy xong; 25 đạt rubric. Task success rate xấp xỉ bao nhiêu?

**Kết quả:** 96,15%. 25/26≈96,15%; execution completion là 100% nhưng không phải task success.

[Cụm slide tham khảo p.2](/docs/lecture/Day15.pdf#page=2)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY15-SaoCungDuoc`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/spec.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Retrospective có evidence.
- Giải thích và áp dụng: Giữ tay nghề khi dùng AI.
- Giải thích và áp dụng: Chọn track có chủ đích.
- Giải thích và áp dụng: Constraints trong planner.
- Giải thích và áp dụng: Missing input & infeasibility.
- Giải thích và áp dụng: Benchmark & hand grading.
- Giải thích và áp dụng: Cost per feasible plan.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day15.pdf](/docs/lecture/Day15.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY15-SaoCungDuoc/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
