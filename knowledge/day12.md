# Day 12 · Deployment & AI SDLC

Giai đoạn 1 · 15 trang PDF · 34 câu hỏi.

## Tổng quan {#overview}

Ngày 12 tập trung vào Deploy khác localhost, Environment & secrets, Health & readiness, Container reproducibility, AI SDLC & contract, Benchmark & deterministic replay, Release artifact & kiểm chứng.
Liên kết lộ trình: [Day 11](#knowledge/11) ← Day 12 → [Day 13](#knowledge/13).

> Nguồn slide và lab có thể khác trọng tâm. Slide là Deployment — Đưa Agent Lên Cloud; lab AI SDLC là game Đảo Đèn Lồng. Phần thực hành phản ánh đúng repo game, không đổi thành lab cloud.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Yêu cầu + contract → code/review → tests + evidence → đóng gói → deploy → theo dõi / rollback
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Deploy khác localhost {#unit-01}

Đóng gói dependency, cấu hình runtime, endpoint và cách vận hành.

Khả năng chạy cục bộ chưa chứng minh môi trường production tái lập được.

**Áp dụng:** Ứng dụng chạy trên máy tác giả nhưng người khác không truy cập được.

**Các nhận định SAI cần tránh:**

- Chỉ gửi screenshot là đủ thay package chạy được.
- Hard-code đường dẫn máy cá nhân để deploy nhất quán.
- Đẩy source lên GitHub tự động đồng nghĩa đã deploy ứng dụng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.1](/docs/lecture/Day12.pdf#page=1), [Slide PDF p.3](/docs/lecture/Day12.pdf#page=3) · [Lab: README.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

## Environment & secrets {#unit-02}

Tách cấu hình khỏi code và cấp secret qua cơ chế runtime phù hợp.

Secret không được trở thành nội dung image, repository hoặc log.

**Áp dụng:** Đội muốn đặt API key thật vào source để container dễ chạy.

**Các nhận định SAI cần tránh:**

- Đổi tên biến API key làm key hết nhạy cảm.
- Commit key rồi xóa ở commit sau là đã thu hồi key.
- Mọi biến môi trường đều nên in ra khi startup.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day12.pdf#page=4), [Slide PDF p.5](/docs/lecture/Day12.pdf#page=5) · [Lab: README.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

## Health & readiness {#unit-03}

Phân biệt process sống với trạng thái sẵn sàng nhận traffic.

Readiness cần phản ánh khả năng phục vụ, không chỉ HTTP process tồn tại.

**Áp dụng:** Process đang chạy nhưng model chưa tải xong để nhận request.

**Các nhận định SAI cần tránh:**

- Bất kỳ response 200 nào cũng chứng minh output đúng nghiệp vụ.
- Dùng lỗi upstream làm liveness failure để restart vô hạn.
- Không cần health endpoint nếu ứng dụng có trang chủ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day12.pdf#page=8), [Slide PDF p.9](/docs/lecture/Day12.pdf#page=9) · [Lab: README.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

## Container reproducibility {#unit-04}

Ghim phiên bản và đóng gói các dependency cần thiết cùng hướng dẫn chạy.

Image tái lập giúp giảm sai khác môi trường nhưng vẫn cần kiểm cấu hình.

**Áp dụng:** Hai máy cài dependency khác phiên bản cho kết quả chạy khác nhau.

**Các nhận định SAI cần tránh:**

- Dùng latest cho tất cả package là cách tái lập chính xác nhất.
- Container tự sửa được mọi bug logic của app.
- Copy cả thư mục home vào image là yêu cầu bắt buộc.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day12.pdf#page=3), [Slide PDF p.4](/docs/lecture/Day12.pdf#page=4) · [Lab: README.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

## AI SDLC & contract {#unit-05}

Đối chiếu yêu cầu, contract, test và evidence của bản build thực tế.

AI hỗ trợ viết code không thay bước review, kiểm chứng và kiểm soát thay đổi.

**Áp dụng:** AI sinh gameplay code nhưng behavior không khớp game contract.

**Các nhận định SAI cần tránh:**

- Có code được sinh ra thì mọi acceptance test mặc nhiên pass.
- Sửa contract sau mỗi lỗi để mọi behavior đều hợp lệ.
- Một lời mô tả của AI là bằng chứng đã chơi và đo game.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day12.pdf#page=3), [Slide PDF p.11](/docs/lecture/Day12.pdf#page=11) · [Lab: README.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

## Benchmark & deterministic replay {#unit-06}

Lưu cấu hình đo và dùng seed/replay để đối chiếu kết quả.

Benchmark cần điều kiện đủ rõ để phân biệt thay đổi code với dao động chạy.

**Áp dụng:** FPS được báo nhưng không có seed, thời lượng hoặc thông tin môi trường.

**Các nhận định SAI cần tránh:**

- Một frame nhanh nhất đại diện được độ ổn định của game.
- Mock số benchmark vào báo cáo để thay lượt chạy thiếu.
- Đổi seed và máy mà không ghi chú vẫn là cùng thí nghiệm.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day12.pdf#page=3), [Slide PDF p.14](/docs/lecture/Day12.pdf#page=14) · [Lab: CHANGELOG.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/CHANGELOG.md)

## Release artifact & kiểm chứng {#unit-07}

Gắn source, build, test và bằng chứng với đúng revision đã phát hành.

Evidence cũ không chứng minh behavior của bản code mới.

**Áp dụng:** Bản build được sửa nhưng video và báo cáo vẫn từ phiên bản trước.

**Các nhận định SAI cần tránh:**

- File demo tồn tại nghĩa là đã xác nhận mọi chức năng hiện tại.
- Git push đồng nghĩa đã hoàn thành mọi kênh nộp bài.
- Không cần kiểm assets vì chúng luôn có trong cache máy tác giả.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day12.pdf#page=13), [Slide PDF p.14](/docs/lecture/Day12.pdf#page=14) · [Lab: README.md](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Latency from FPS {#calculation-01}

Game ổn định ở 50 frame/s. Thời gian trung bình mỗi frame xấp xỉ bao nhiêu?

**Kết quả:** 20 ms. 1.000/50 = 20 ms/frame; trung bình không thay p95.

[Cụm slide tham khảo p.12](/docs/lecture/Day12.pdf#page=12)

### Benchmark duration {#calculation-02}

Headless replay chạy 1.800 tick ở 60 tick/s. Nó mô phỏng bao nhiêu giây?

**Kết quả:** 30 giây. 1.800/60=30 giây; đây là simulated duration.

[Cụm slide tham khảo p.12](/docs/lecture/Day12.pdf#page=12)

### Image size reduction {#calculation-03}

Image giảm từ 800 MB xuống 500 MB. Tỷ lệ giảm kích thước là bao nhiêu?

**Kết quả:** 37,5%. (800−500)/800=37,5%.

[Cụm slide tham khảo p.3](/docs/lecture/Day12.pdf#page=3)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)

```sh
npm run verify
npm run verify:phase2
npm run verify:phase3
npm run verify:phase1
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Deploy khác localhost.
- Giải thích và áp dụng: Environment & secrets.
- Giải thích và áp dụng: Health & readiness.
- Giải thích và áp dụng: Container reproducibility.
- Giải thích và áp dụng: AI SDLC & contract.
- Giải thích và áp dụng: Benchmark & deterministic replay.
- Giải thích và áp dụng: Release artifact & kiểm chứng.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day12.pdf](/docs/lecture/Day12.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY12-NguyenBinhAn-2A202603606-AI-SDLC-Dao-Den-Long/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
