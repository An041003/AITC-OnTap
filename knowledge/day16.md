# Day 16 · Cloud AI Infrastructure

Giai đoạn 2 · Track 2 · 20 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 16 tập trung vào Cloud account & least privilege, Network segmentation, Quota & capacity, Secrets Manager, Kubernetes desired state, GPU memory & scheduling, Terraform state & cleanup.
Liên kết lộ trình: [Day 15](#knowledge/15) ← Day 16 → [Day 17](#knowledge/17).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Client HTTPS → ingress/LB → private workload → model/data; identity + secrets + quota ở mỗi biên
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Cloud account & least privilege {#unit-01}

Cấp quyền tối thiểu đúng action, resource và workload identity.

Tách phạm vi tài khoản/project giúp kiểm soát rủi ro và ngân sách.

**Áp dụng:** Một ứng dụng chỉ cần đọc một bucket nhưng được cấp quyền quản trị toàn tài khoản.

**Các nhận định SAI cần tránh:**

- Mọi workload nên dùng chung root credential.
- Có VPN nghĩa là mọi service không cần authorization.
- Cho quyền wildcard là điều kiện bắt buộc để scale.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day16.pdf#page=4), [Slide PDF p.5](/docs/lecture/Day16.pdf#page=5) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/GUIDE.md)

## Network segmentation {#unit-02}

Đặt ingress cần thiết ở lớp ngoài, backend/private subnet và rule tối thiểu.

Luồng mạng và ranh giới truy cập cần phản ánh vai trò của từng thành phần.

**Áp dụng:** Model API cần phục vụ HTTPS nhưng database không nên public.

**Các nhận định SAI cần tránh:**

- Mở mọi cổng trên Internet giúp giảm đáng kể attack surface.
- Security group thay thế được mọi policy ứng dụng.
- Database chỉ cần password yếu nếu chạy trên cloud.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day16.pdf#page=6) · [Lab: README.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/README.md)

## Quota & capacity {#unit-03}

Kiểm quota theo loại tài nguyên, region và khả năng cung ứng.

Budget, quota và capacity là các giới hạn khác nhau.

**Áp dụng:** Instance GPU mong muốn không tạo được dù tài khoản còn tiền.

**Các nhận định SAI cần tránh:**

- Có credit đồng nghĩa mọi GPU ở mọi region luôn sẵn có.
- Tăng replica ứng dụng tự động tăng service quota.
- Một vCPU quota cho phép tạo vô hạn instance nhiều vCPU.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day16.pdf#page=7) · [Lab: README.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/README.md)

## Secrets Manager {#unit-04}

Lưu secret ngoài source và cấp quyền đọc cho đúng service identity.

Key không nên đi vào image, log hoặc repository.

**Áp dụng:** Chatbot cần gọi provider bằng API key thật trong môi trường cloud.

**Các nhận định SAI cần tránh:**

- Base64 key là đã mã hóa an toàn để commit.
- Đưa key vào frontend để browser gọi provider trực tiếp.
- Dùng cùng credential admin cho tất cả người và service.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day16.pdf#page=5), [Slide PDF p.8](/docs/lecture/Day16.pdf#page=8) · [Lab: aws/README.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/aws/README.md)

## Kubernetes desired state {#unit-05}

Controller liên tục reconcile trạng thái thực tế về desired state.

Pod là đơn vị chạy; Deployment/Service đảm nhiệm các trách nhiệm khác nhau.

**Áp dụng:** Pod hỏng và service cần khôi phục số replica khai báo.

**Các nhận định SAI cần tránh:**

- Kubernetes chỉ là một script chạy một lần khi deploy.
- Service bắt buộc hard-code từng IP Pod.
- Pod ở trạng thái Running luôn đã sẵn sàng nhận request model.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.12](/docs/lecture/Day16.pdf#page=12), [Slide PDF p.16](/docs/lecture/Day16.pdf#page=16) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/GUIDE.md)

## GPU memory & scheduling {#unit-06}

Tính dung lượng bộ nhớ và yêu cầu tài nguyên trước khi chọn GPU/node.

Compute throughput cao không bù được thiếu bộ nhớ chứa workload.

**Áp dụng:** Workload có nhiều FLOPS nhưng không đủ VRAM cho weights và KV cache.

**Các nhận định SAI cần tránh:**

- Tăng số request luôn giải quyết được out-of-memory.
- Chỉ nhìn số lõi CPU để chọn accelerator phục vụ LLM.
- GPU memory request tự tạo thêm VRAM vật lý khi đầy.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day16.pdf#page=9), [Slide PDF p.15](/docs/lecture/Day16.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/README.md)

## Terraform state & cleanup {#unit-07}

Dùng đúng state, account/project, region và lệnh destroy tương ứng.

Cleanup sai context có thể bỏ sót tài nguyên hoặc tác động nhầm môi trường.

**Áp dụng:** Lab đã deploy bằng Terraform và chuẩn bị thu hồi tài nguyên.

**Các nhận định SAI cần tránh:**

- Xóa thư mục state trước rồi chạy destroy sẽ an toàn hơn.
- Đóng terminal tự động xóa mọi tài nguyên cloud đã tạo.
- Destroy luôn xóa tất cả secret tự tạo ngoài stack mà không cần kiểm.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.17](/docs/lecture/Day16.pdf#page=17), [Slide PDF p.20](/docs/lecture/Day16.pdf#page=20) · [Lab: GUIDE.md](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/GUIDE.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### vCPU quota {#calculation-01}

Quota 32 vCPU còn trống; mỗi instance cần 16 vCPU. Tối đa thêm bao nhiêu instance trong quota này?

**Kết quả:** 2 instance. floor(32/16)=2; chưa xét khả năng cung ứng thực tế.

[Cụm slide tham khảo p.7](/docs/lecture/Day16.pdf#page=7)

### Weights storage {#calculation-02}

Model 8 tỷ tham số, FP16 đúng 2 byte/tham số. Chỉ weights thô chiếm bao nhiêu GB thập phân?

**Kết quả:** 16 GB. 8×10^9×2/10^9=16 GB; chưa gồm KV và overhead.

[Cụm slide tham khảo p.10](/docs/lecture/Day16.pdf#page=10)

### Cloud hourly cost {#calculation-03}

Hai instance giá 0,5 USD/giờ chạy 3 giờ; chưa phí khác. Tổng compute cost là bao nhiêu?

**Kết quả:** 3 USD. 2×0,5×3=3 USD.

[Cụm slide tham khảo p.11](/docs/lecture/Day16.pdf#page=11)

### Sustained capacity {#calculation-04}

Load 90 req/s; một replica đã đo đạt 30 req/s. Nếu chỉ dùng tối đa 75% capacity, cần ít nhất mấy replica?

**Kết quả:** 4 replica. ceil(90/(30×0,75))=4; công suất dự kiến 90 req/s ở 75%.

[Cụm slide tham khảo p.19](/docs/lecture/Day16.pdf#page=19)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/GUIDE.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Cloud account & least privilege.
- Giải thích và áp dụng: Network segmentation.
- Giải thích và áp dụng: Quota & capacity.
- Giải thích và áp dụng: Secrets Manager.
- Giải thích và áp dụng: Kubernetes desired state.
- Giải thích và áp dụng: GPU memory & scheduling.
- Giải thích và áp dụng: Terraform state & cleanup.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day16.pdf](/docs/lecture/Day16.pdf#page=1)
- [README lab](/docs/lab/K5-L3A-DAY16-NguyenBinhAn-2A202603606-Track2-Assignment/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
