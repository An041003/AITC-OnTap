# Day 13 · Launch Economics

Giai đoạn 1 · 21 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 13 tập trung vào Cost per successful task, Retry & resolution, Sensitivity analysis, Baseline & alternatives, Ba tầng thành công, Pilot có đối chứng, Failure response & owner.
Liên kết lộ trình: [Day 12](#knowledge/12) ← Day 13 → [Day 14](#knowledge/14).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Request/runs → token/tool + review/rework → cost per success → sensitivity → pilot decision
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Cost per successful task {#unit-01}

Chia tổng chi phí liên quan cho số tác vụ thành công theo định nghĩa đã chốt.

Chi phí token riêng bỏ sót tool, retry, review và rework.

**Áp dụng:** Hóa đơn LLM thấp nhưng nhiều yêu cầu cần người sửa hoặc chạy lại.

**Các nhận định SAI cần tránh:**

- Lấy tổng chi phí chia mọi lần thử để gọi là cost per resolved task.
- Chỉ tính các run thành công, bỏ chi phí run thất bại.
- Review của con người không tính là chi phí vì không có API invoice.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day13.pdf#page=4), [Slide PDF p.5](/docs/lecture/Day13.pdf#page=5) · [Lab: README.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

## Retry & resolution {#unit-02}

Đánh giá cả xác suất thành công và chi phí kỳ vọng của từng chính sách.

Retry có thể tăng resolution đồng thời làm cost và latency tăng.

**Áp dụng:** Tăng số lần retry làm nhiều yêu cầu thành công nhưng tổng call tăng.

**Các nhận định SAI cần tránh:**

- Mỗi retry luôn miễn phí vì request trước thất bại.
- Tăng retry vô hạn luôn tối ưu unit economics.
- Chỉ cần biết cost/call mà không cần số call mỗi request.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day13.pdf#page=5), [Slide PDF p.6](/docs/lecture/Day13.pdf#page=6) · [Lab: README.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

## Sensitivity analysis {#unit-03}

Quét các giả định quan trọng và tìm yếu tố làm quyết định kinh tế đổi.

Một ước lượng điểm không phản ánh mức nhạy với biến đầu vào.

**Áp dụng:** Thời gian review và tỷ lệ rework chưa ổn định giữa các depot.

**Các nhận định SAI cần tránh:**

- Thay mọi giả định cùng lúc rồi kết luận một biến gây toàn bộ tác động.
- Không cần ghi đơn vị tiền và thời gian trong bảng độ nhạy.
- Chỉ chọn kịch bản đẹp nhất để ra quyết định launch.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day13.pdf#page=6), [Slide PDF p.7](/docs/lecture/Day13.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

## Baseline & alternatives {#unit-04}

So với nhân viên tự làm và phương án mua/xây có cùng định nghĩa thành công.

Chi phí thấp chỉ có ý nghĩa với baseline và lợi ích tương ứng.

**Áp dụng:** Agent rẻ hơn model đắt nhưng vẫn tốn hơn quy trình hiện hành.

**Các nhận định SAI cần tránh:**

- Chỉ so với phương án tệ nhất để chứng minh agent đáng triển khai.
- Không tính phí nhà cung cấp tính theo resolution.
- Tự động hóa luôn tiết kiệm tiền dù chất lượng giảm.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day13.pdf#page=8), [Slide PDF p.9](/docs/lecture/Day13.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

## Ba tầng thành công {#unit-05}

Tách sử dụng, hiệu quả công việc và tác động kinh doanh.

Adoption không tự chứng minh năng suất hay causal business impact.

**Áp dụng:** Daily active user tăng nhưng thời gian xử lý và lợi ích doanh nghiệp chưa đo.

**Các nhận định SAI cần tránh:**

- Mở ứng dụng mỗi ngày đủ chứng minh ROI dương.
- Số token dùng tăng đồng nghĩa hiệu quả tăng.
- Một feedback tích cực thay được mọi metric kết quả.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day13.pdf#page=10), [Slide PDF p.12](/docs/lecture/Day13.pdf#page=12) · [Lab: docs/Lab13_Huong_dan_chi_tiet_buoi_chieu.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/docs/Lab13_Huong_dan_chi_tiet_buoi_chieu.md)

## Pilot có đối chứng {#unit-06}

Thiết kế nhóm so sánh, đơn vị phân bổ và tiêu chí trước khi chạy.

Seasonality và khác biệt nhóm có thể gây nhiễu kết luận trước/sau.

**Áp dụng:** Đội muốn tuyên bố agent tạo cải thiện chỉ từ số liệu sau triển khai.

**Các nhận định SAI cần tránh:**

- Chọn nhóm AI toàn ca dễ còn nhóm đối chứng toàn ca khó.
- Đổi KPI chính khi thấy một KPI khác có kết quả đẹp.
- Dừng ngay lần đầu p nhỏ mà bỏ kế hoạch kiểm định.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.16](/docs/lecture/Day13.pdf#page=16), [Slide PDF p.18](/docs/lecture/Day13.pdf#page=18) · [Lab: README.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

## Failure response & owner {#unit-07}

Phân loại lỗi, đặt biện pháp phòng/phát hiện/phục hồi và owner.

Bảng lỗi phải dẫn tới hành động cụ thể chứ không chỉ thống kê.

**Áp dụng:** Lỗi phối hợp giữa agent lặp lại nhưng không ai chịu trách nhiệm sửa.

**Các nhận định SAI cần tránh:**

- Mọi lỗi đều sửa bằng tăng model size.
- Có runbook thì không cần theo dõi tái phát.
- Không cần owner vì toàn nhóm đều đã đọc báo cáo.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day13.pdf#page=13), [Slide PDF p.15](/docs/lecture/Day13.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Total cost outcome {#calculation-01}

Token/tool 200.000đ, review/rework 300.000đ; 100 tác vụ thành công. Cost per success là bao nhiêu?

**Kết quả:** 5.000đ. (200.000+300.000)/100=5.000đ.

[Cụm slide tham khảo p.4](/docs/lecture/Day13.pdf#page=4)

### Human review cost {#calculation-02}

1.000 yêu cầu, 10% cần review 3 phút; lương 120.000đ/giờ. Tổng review cost là bao nhiêu?

**Kết quả:** 600.000đ. 1.000×0,1×3/60×120.000=600.000đ.

[Cụm slide tham khảo p.6](/docs/lecture/Day13.pdf#page=6)

### Sensitivity review minutes {#calculation-03}

100 review; mỗi review tăng từ 2 lên 4 phút, giá công 2.000đ/phút. Chi phí tăng bao nhiêu?

**Kết quả:** 400.000đ. 100×(4−2)×2.000=400.000đ.

[Cụm slide tham khảo p.6](/docs/lecture/Day13.pdf#page=6)

### Net benefit per task {#calculation-04}

Baseline 12.000đ/tác vụ thành công, agent tổng cộng 7.000đ/tác vụ thành công. Với 200 tác vụ, tiết kiệm bao nhiêu?

**Kết quả:** 1.000.000đ. (12.000−7.000)×200=1.000.000đ; cùng định nghĩa outcome.

[Cụm slide tham khảo p.8](/docs/lecture/Day13.pdf#page=8)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)

```sh
python3 -m venv .venv
python -m pip install -r requirements.txt
python -c "import pandas, numpy, scipy, statsmodels; print('san sang')"
python lab13.py                      # báo NotImplementedError cho tới khi viết xong các hàm
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Cost per successful task.
- Giải thích và áp dụng: Retry & resolution.
- Giải thích và áp dụng: Sensitivity analysis.
- Giải thích và áp dụng: Baseline & alternatives.
- Giải thích và áp dụng: Ba tầng thành công.
- Giải thích và áp dụng: Pilot có đối chứng.
- Giải thích và áp dụng: Failure response & owner.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day13.pdf](/docs/lecture/Day13.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY13-SaoCungDuoc-LaunchEconomics/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
