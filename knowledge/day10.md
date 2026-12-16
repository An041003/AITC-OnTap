# Day 10 · From PoC to Pilot · Gate 1

Giai đoạn 1 · 23 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 10 tập trung vào PoC tới pilot, Acceptance criteria trước đo, Pre-mortem & HAZOP, Preventive gate & runtime monitor, Operating gates & rollback, Evidence & nguồn số liệu, Gate decision memo.
Liên kết lộ trình: [Day 09](#knowledge/9) ← Day 10 → [Day 11](#knowledge/11).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Tiêu chí chốt trước → pre-mortem → prevention/monitor → pilot có ranh giới → tiếp tục / dừng
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## PoC tới pilot {#unit-01}

Pilot cần phạm vi thử thật có kiểm soát và điều kiện vận hành rõ.

PoC chứng minh khả thi trong điều kiện thử, chưa chứng minh sẵn sàng mở rộng.

**Áp dụng:** Demo đã chạy được nhưng chưa có monitoring hay người chịu trách nhiệm.

**Các nhận định SAI cần tránh:**

- Demo thành công một lần đồng nghĩa đủ điều kiện production.
- Pilot là mở ngay cho mọi khách hàng không giới hạn.
- Có model tốt thì không cần thiết kế escalation và rollback.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day10.pdf#page=3), [Slide PDF p.14](/docs/lecture/Day10.pdf#page=14) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Acceptance criteria trước đo {#unit-02}

Chốt metric, ngưỡng, bộ case và người duyệt trước khi lấy evidence.

Đặt ngưỡng sau kết quả làm mất ý nghĩa kiểm định của gate.

**Áp dụng:** Nhóm vừa thấy kết quả 0,78 rồi muốn đặt ngưỡng 0,77.

**Các nhận định SAI cần tránh:**

- Mọi ngưỡng do đội phát triển tự đặt sau benchmark đều khách quan.
- Đổi tên metric đủ sửa được quality regression.
- Có screenshot demo thì không cần metric định lượng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day10.pdf#page=18), [Slide PDF p.19](/docs/lecture/Day10.pdf#page=19) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Pre-mortem & HAZOP {#unit-03}

Dự đoán failure mode, nguyên nhân, hậu quả và biện pháp kiểm soát có owner.

Phân tích rủi ro phải dẫn tới prevention và detection cụ thể.

**Áp dụng:** Đội muốn biết các cách pilot có thể gây hại trước khi mở.

**Các nhận định SAI cần tránh:**

- Pre-mortem chỉ là mô tả thành công mong đợi.
- Chỉ xem lỗi model; lỗi dữ liệu và outbound contract không liên quan.
- Danh sách rủi ro không cần người phụ trách.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.14](/docs/lecture/Day10.pdf#page=14), [Slide PDF p.18](/docs/lecture/Day10.pdf#page=18) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Preventive gate & runtime monitor {#unit-04}

Tách kiểm soát chặn trước side effect khỏi phát hiện sau sự kiện.

Monitor không thay thế preventive enforcement ở ranh giới hành động.

**Áp dụng:** Một hành vi gửi dữ liệu ra ngoài đã xảy ra rồi mới phát cảnh báo.

**Các nhận định SAI cần tránh:**

- Log sau khi lộ dữ liệu đồng nghĩa đã phòng ngừa được sự cố.
- Chỉ cần sửa chữ trong UI mà không kiểm outbound payload.
- Mọi cảnh báo phải chờ có khiếu nại khách hàng mới có giá trị.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day10.pdf#page=18), [Slide PDF p.19](/docs/lecture/Day10.pdf#page=19) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Operating gates & rollback {#unit-05}

Theo dõi theo slice và kích hoạt degrade, pause hoặc rollback theo tiêu chí đã chốt.

Người có quyền dừng và đường phục hồi phải rõ trước khi mở.

**Áp dụng:** Pilot suy giảm chất lượng trong một phân khúc nhỏ.

**Các nhận định SAI cần tránh:**

- Chỉ xem metric toàn hệ thống vì phân khúc nhỏ không đáng kể.
- Không cần lưu baseline vì rollback luôn tự tìm bản tốt.
- Dừng pilot là thất bại nên tuyệt đối không được làm.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day10.pdf#page=18), [Slide PDF p.21](/docs/lecture/Day10.pdf#page=21) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Evidence & nguồn số liệu {#unit-06}

Phân biệt số đo, dự báo, tự báo cáo và kết quả đã kiểm chứng.

Định nghĩa thành công và phương pháp đo quyết định cách diễn giải claim.

**Áp dụng:** Case study nói tiết kiệm nhân sự nhưng số đó là ước tính tương đương.

**Các nhận định SAI cần tránh:**

- Một số trong thông cáo luôn là causal effect đã xác nhận.
- Chuyển estimate thành số thực đo mà không cần ghi nguồn.
- Một case nổi tiếng đủ đại diện mọi pilot khác.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day10.pdf#page=4), [Slide PDF p.7](/docs/lecture/Day10.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Gate decision memo {#unit-07}

Quyết định tiếp tục, thu hẹp, đo thêm hoặc dừng kèm điều kiện và deadline.

Gate là quyết định dựa trên evidence chứ không chỉ ô checklist hoàn thành.

**Áp dụng:** Bằng chứng chỉ đủ cho một phần phạm vi triển khai.

**Các nhận định SAI cần tránh:**

- Thiếu dữ liệu phải được diễn giải thành PASS tạm thời.
- Chỉ có hai lựa chọn mở toàn bộ hoặc hủy vĩnh viễn.
- Người ký quyết định không cần thấy residual risk.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.20](/docs/lecture/Day10.pdf#page=20), [Slide PDF p.21](/docs/lecture/Day10.pdf#page=21) · [Lab: README.md](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Gate false acceptance {#calculation-01}

20 case nguy hiểm, hệ thống cho qua sai 2 case. Tỷ lệ cho qua sai trong nhóm này là bao nhiêu?

**Kết quả:** 10%. 2/20=10%; không trộn mẫu số của nhóm lành.

[Cụm slide tham khảo p.19](/docs/lecture/Day10.pdf#page=19)

### Incident slice {#calculation-02}

Nhóm A có 2 lỗi/20 request, nhóm B có 2 lỗi/180 request. Error rate nhóm nào cao hơn và bao nhiêu?

**Kết quả:** A: 10%. A=2/20=10%; B≈1,11%. Cùng số lỗi không đồng nghĩa cùng tỷ lệ.

[Cụm slide tham khảo p.18](/docs/lecture/Day10.pdf#page=18)

### Gate evidence coverage {#calculation-03}

Bộ acceptance có 30 điều kiện; 27 đã có evidence đạt, 3 chưa đo. Tỷ lệ có evidence là bao nhiêu?

**Kết quả:** 90%; chưa đủ kết luận cả bộ đạt. 27/30=90%; chưa đo không phải PASS.

[Cụm slide tham khảo p.19](/docs/lecture/Day10.pdf#page=19)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)

```sh
python3 -m unittest discover -s tests
python3 -m lab10.criteria sign
python3 -m lab10.eval --suite base --stage base --note "baseline"
python3 -m lab10.gate --run runs/<mã lần chạy>/report.json
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: PoC tới pilot.
- Giải thích và áp dụng: Acceptance criteria trước đo.
- Giải thích và áp dụng: Pre-mortem & HAZOP.
- Giải thích và áp dụng: Preventive gate & runtime monitor.
- Giải thích và áp dụng: Operating gates & rollback.
- Giải thích và áp dụng: Evidence & nguồn số liệu.
- Giải thích và áp dụng: Gate decision memo.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day10.pdf](/docs/lecture/Day10.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY10-SaoCungDuoc-PoCtoPilotGate1/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
