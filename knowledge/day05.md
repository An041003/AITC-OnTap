# Day 05 · Quản trị sản phẩm AI

Giai đoạn 1 · 27 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 05 tập trung vào AI product & uncertainty, PoC, prototype, MVP, pilot, Trust calibration, Recovery & disambiguation, Agency theo rủi ro, Feedback & application eval, Rubric đo được.
Liên kết lộ trình: [Day 04](#knowledge/4) ← Day 05 → [Day 06](#knowledge/6).

> Nguồn slide và lab có thể khác trọng tâm. Slide là Quản trị sản phẩm AI; lab T1 áp dụng UX và mức tự chủ trong prototype mô phỏng.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Nhu cầu user → prototype → quan sát lỗi → recovery / review → feedback → application eval
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## AI product & uncertainty {#unit-01}

Thiết kế trải nghiệm cho cả lúc đúng, sai và không chắc chắn.

Tính xác suất của model cần recovery path và giới hạn trách nhiệm.

**Áp dụng:** Tính năng AI thỉnh thoảng trả kết quả sai dù code không crash.

**Các nhận định SAI cần tránh:**

- Không cần thiết kế lỗi nếu đã dùng model đắt tiền.
- Sai output luôn là lỗi hạ tầng, không liên quan sản phẩm.
- Che mọi giới hạn giúp người dùng hiệu chỉnh niềm tin tốt hơn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day05.pdf#page=2), [Slide PDF p.3](/docs/lecture/Day05.pdf#page=3) · [Lab: README.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md)

## PoC, prototype, MVP, pilot {#unit-02}

Phân biệt kiểm chứng khả thi, thử tương tác và thử vận hành với user thật.

Các artifact trả lời câu hỏi khác nhau; độ bóng giao diện không thay evidence.

**Áp dụng:** Nhóm có mockup đẹp và muốn gọi đó là bằng chứng sẵn sàng pilot.

**Các nhận định SAI cần tránh:**

- Prototype có hình ảnh đẹp chứng minh đã có product-market fit.
- PoC đồng nghĩa triển khai production cho mọi khách hàng.
- MVP chỉ là tập hợp màn hình rời rạc chưa dùng được.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day05.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day05.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md)

## Trust calibration {#unit-03}

Giúp user hiểu năng lực, giới hạn, căn cứ và quyền kiểm soát.

Niềm tin phù hợp phụ thuộc expectation, explainability và control.

**Áp dụng:** Giao diện hiển thị độ tin cậy cao cho mọi câu trả lời.

**Các nhận định SAI cần tránh:**

- Luôn tăng trust bằng cách ẩn mọi cảnh báo về sai số.
- Một con số confidence không được hiệu chuẩn đủ thay toàn bộ giải thích.
- Gọi mọi output là chính xác tuyệt đối để user đỡ phân vân.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day05.pdf#page=9), [Slide PDF p.12](/docs/lecture/Day05.pdf#page=12) · [Lab: docs/LAB5_T1_CHANG5_PROTOTYPE.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/docs/LAB5_T1_CHANG5_PROTOTYPE.md)

## Recovery & disambiguation {#unit-04}

Hỏi lại để phân giải và cho phép sửa trước hành động khó đảo ngược.

Error có thể sửa không nhất thiết trở thành task failure.

**Áp dụng:** Agent định gửi lời mời họp nhưng có hai người cùng tên.

**Các nhận định SAI cần tránh:**

- Chọn ngẫu nhiên một người rồi thông báo đã xác nhận.
- Buộc người dùng bắt đầu lại toàn bộ vì một trường bị thiếu.
- Ẩn lỗi và tiếp tục thực hiện side effect.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day05.pdf#page=13), [Slide PDF p.15](/docs/lecture/Day05.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md)

## Agency theo rủi ro {#unit-05}

Chọn AUTO, REVIEW hoặc FORBIDDEN theo policy và ngữ cảnh hành động.

Quyền thực thi phải phản ánh chi phí sai, khả năng hoàn tác và dữ liệu đủ hay chưa.

**Áp dụng:** Một tool có tác động nhạy cảm nhưng UI chỉ có nút cho phép toàn bộ.

**Các nhận định SAI cần tránh:**

- Người dùng bấm duyệt thì mọi thao tác bị cấm đều thành hợp lệ.
- Tự chủ cao nhất luôn tương đương trải nghiệm tốt nhất.
- Mọi phản hồi do người thật nhập đều phải gắn nhãn AI tự động.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.17](/docs/lecture/Day05.pdf#page=17), [Slide PDF p.18](/docs/lecture/Day05.pdf#page=18) · [Lab: docs/p1-chang-1-2.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/docs/p1-chang-1-2.md)

## Feedback & application eval {#unit-06}

Thu nhận feedback có ngữ cảnh rồi chuyển thành case và rubric ứng dụng.

Application eval đo tác vụ sản phẩm, khác năng lực nền chung của model.

**Áp dụng:** Đội chỉ có benchmark của model mà thiếu case người dùng phản ánh.

**Các nhận định SAI cần tránh:**

- Model đứng đầu leaderboard nghĩa là đáp ứng mọi workflow của công ty.
- Thumbs-down không cần đi cùng input và output vẫn đủ chẩn đoán.
- Chỉ thu thập case tốt để benchmark phản ánh thành công.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.20](/docs/lecture/Day05.pdf#page=20), [Slide PDF p.22](/docs/lecture/Day05.pdf#page=22) · [Lab: README.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md)

## Rubric đo được {#unit-07}

Thu hẹp tiêu chí thành hành vi quan sát được với rubric Pass/Fail rõ ràng.

Rubric phải giúp người chấm độc lập đưa ra kết luận nhất quán.

**Áp dụng:** Hai người chấm bất đồng vì tiêu chí ghi trả lời hữu ích.

**Các nhận định SAI cần tránh:**

- Một mô tả càng trừu tượng thì càng dễ chấm thống nhất.
- Lấy cảm giác của người viết prompt làm gold duy nhất.
- Đổi rubric sau mỗi output mà không ghi version.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.25](/docs/lecture/Day05.pdf#page=25), [Slide PDF p.26](/docs/lecture/Day05.pdf#page=26) · [Lab: docs/p1-chang-1-2.md](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/docs/p1-chang-1-2.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Task success {#calculation-01}

Trong 120 lượt, 90 hoàn thành đúng rubric. Tỷ lệ task success là bao nhiêu?

**Kết quả:** 75%. 90/120 = 0,75; mẫu số gồm cả lượt thất bại.

[Cụm slide tham khảo p.22](/docs/lecture/Day05.pdf#page=22)

### Recovery count {#calculation-02}

Có 40 lỗi ban đầu, 30 được user sửa và vẫn hoàn thành tác vụ. Bao nhiêu lỗi còn dẫn đến failure?

**Kết quả:** 10 lỗi. 40−30 = 10; phân biệt error được recovery với task failure.

[Cụm slide tham khảo p.13](/docs/lecture/Day05.pdf#page=13)

### Review workload {#calculation-03}

Mỗi ngày 200 action, 15% cần REVIEW; mỗi review mất 2 phút. Tổng thời gian review là bao nhiêu?

**Kết quả:** 60 phút. 200×0,15×2 = 60 phút.

[Cụm slide tham khảo p.17](/docs/lecture/Day05.pdf#page=17)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-Day05-T1-SaoCungDuoc`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: AI product & uncertainty.
- Giải thích và áp dụng: PoC, prototype, MVP, pilot.
- Giải thích và áp dụng: Trust calibration.
- Giải thích và áp dụng: Recovery & disambiguation.
- Giải thích và áp dụng: Agency theo rủi ro.
- Giải thích và áp dụng: Feedback & application eval.
- Giải thích và áp dụng: Rubric đo được.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day05.pdf](/docs/lecture/Day05.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-Day05-T1-SaoCungDuoc/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
