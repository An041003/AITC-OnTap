# Day 17 · GPU Platform

Giai đoạn 2 · Track 2 · 24 trang PDF · 36 câu hỏi.

## Tổng quan {#overview}

Ngày 17 tập trung vào GPU pipeline bottleneck, GIL, process và IO, Weights & KV cache, MIG và time-slicing, Readiness & cold start, Queue, placement, replicas, Thiết kế scale có số đo.
Liên kết lộ trình: [Day 16](#knowledge/16) ← Day 17 → [Day 18](#knowledge/18).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Đọc/CPU preprocess → transfer → GPU compute → output; admission → scheduling → autoscaling
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## GPU pipeline bottleneck {#unit-01}

Đo riêng đọc dữ liệu, CPU preprocessing, transfer và GPU compute.

Tối ưu chỉ phần kernel có thể không cải thiện bottleneck end-to-end.

**Áp dụng:** Model chạy kernel nhanh nhưng pipeline ảnh tổng thể vẫn chậm.

**Các nhận định SAI cần tránh:**

- GPU utilization cao chứng minh không có bottleneck CPU.
- Chỉ báo thời gian kernel để gọi là latency toàn pipeline.
- Mọi công việc Python đều nhanh hơn khi thêm thread.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day17.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day17.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/README.md)

## GIL, process và IO {#unit-02}

Chọn process cho CPU Python khi phù hợp; thread/async cho IO và thư viện nhả GIL.

Cơ chế thực thi và overhead quyết định lợi ích của parallelism.

**Áp dụng:** Một tác vụ Python thuần CPU và một tác vụ chờ IO cần chọn cách song song.

**Các nhận định SAI cần tránh:**

- Thread luôn dùng mọi lõi cho Python CPU-bound.
- Process không có chi phí khởi tạo hay truyền dữ liệu.
- Async tự làm phép nhân ma trận CPU nhanh hơn dù không nhường IO.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day17.pdf#page=7), [Slide PDF p.10](/docs/lecture/Day17.pdf#page=10) · [Lab: CHECKPOINTS.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/CHECKPOINTS.md)

## Weights & KV cache {#unit-03}

Dự trù weights, runtime overhead và KV theo số token của các session.

KV là tài nguyên tăng theo token và phiên, khác weights dùng chung.

**Áp dụng:** Cùng model vừa đủ weights nhưng tăng context và concurrency thì OOM.

**Các nhận định SAI cần tránh:**

- Chỉ cần model file nhỏ hơn VRAM thì mọi concurrency đều chạy được.
- KV cache không phụ thuộc chiều dài context.
- Mỗi request luôn tải một bản weights độc lập đầy đủ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.6](/docs/lecture/Day17.pdf#page=6) · [Lab: docs/yolox-challenge.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/docs/yolox-challenge.md)

## MIG và time-slicing {#unit-04}

Time-slicing chia thời gian; MIG chia tài nguyên phần cứng theo profile.

Nhiều vé chia sẻ không tạo thêm bộ nhớ và không tương đương cô lập cứng.

**Áp dụng:** Hai workload cùng chia GPU và một workload ăn hết VRAM.

**Các nhận định SAI cần tránh:**

- Time-slicing nhân đôi VRAM khả dụng cho mỗi workload.
- MIG là tên của một hàng đợi CPU trong Python.
- Chỉ cần request một GPU là mọi loại chia sẻ có cùng isolation.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.13](/docs/lecture/Day17.pdf#page=13), [Slide PDF p.15](/docs/lecture/Day17.pdf#page=15) · [Lab: docs/s3-design.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/docs/s3-design.md)

## Readiness & cold start {#unit-05}

Chỉ route traffic khi readiness phản ánh phục vụ được; tính cold start khi scale.

Process tồn tại sớm hơn thời điểm model sẵn sàng.

**Áp dụng:** Pod đã Running nhưng download và load model chưa xong.

**Các nhận định SAI cần tránh:**

- Running đồng nghĩa request đầu tiên có cùng latency với steady state.
- Liveness restart càng thường xuyên thì cold start càng thấp.
- Autoscaler có thể bỏ qua thời gian tạo node GPU.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day17.pdf#page=11), [Slide PDF p.12](/docs/lecture/Day17.pdf#page=12) · [Lab: CHECKPOINTS.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/CHECKPOINTS.md)

## Queue, placement, replicas {#unit-06}

Tách admission, placement và autoscaling theo nhu cầu và tài nguyên thật.

Kueue quyết định được chạy; scheduler chọn nơi; autoscaler điều chỉnh sức chứa.

**Áp dụng:** Batch embedding và online serving tranh cùng card lúc cao điểm.

**Các nhận định SAI cần tránh:**

- Tăng replicas vô hạn dù không có GPU trống vẫn tăng capacity.
- Hàng đợi ngắn chứng minh SLO luôn đạt.
- Một quota danh nghĩa bảo đảm đúng số VRAM còn rảnh.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.18](/docs/lecture/Day17.pdf#page=18), [Slide PDF p.20](/docs/lecture/Day17.pdf#page=20) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/README.md)

## Thiết kế scale có số đo {#unit-07}

Dùng throughput thực đo, headroom, cold start và SLO để tính cấu hình.

Các giả định thiết kế phải phân biệt với số đo từ thiết bị.

**Áp dụng:** Nhóm đề xuất số replica nhưng chưa có throughput hoặc target load.

**Các nhận định SAI cần tránh:**

- Lấy thông số TFLOPS vendor làm request/s của ứng dụng.
- Số đo minh họa của kit được báo thành số đo máy cá nhân.
- Checkpoint tự loại bỏ mọi chi phí phục hồi trong hệ phân tán.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.21](/docs/lecture/Day17.pdf#page=21), [Slide PDF p.23](/docs/lecture/Day17.pdf#page=23) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Pipeline breakdown {#calculation-01}

Đọc ảnh 20 ms, CPU 30 ms, transfer 10 ms, GPU 40 ms tuần tự. GPU chiếm bao nhiêu tổng thời gian?

**Kết quả:** 40%. Tổng=100 ms; GPU=40/100=40%.

[Cụm slide tham khảo p.7](/docs/lecture/Day17.pdf#page=7)

### Replica headroom {#calculation-02}

Load 120 req/s, mỗi replica đạt 50 req/s và dùng tối đa 80% capacity. Cần ít nhất bao nhiêu replica?

**Kết quả:** 3 replica. ceil(120/(50×0,8))=3.

[Cụm slide tham khảo p.20](/docs/lecture/Day17.pdf#page=20)

### KV per token {#calculation-03}

L=32, h_kv=8, d_head=128, 2 byte/phần tử. KV mỗi token là bao nhiêu KiB?

**Kết quả:** 128 KiB. 2(K,V)×32×8×128×2=131.072 byte=128 KiB.

[Cụm slide tham khảo p.6](/docs/lecture/Day17.pdf#page=6)

### Amdahl speedup {#calculation-04}

40% pipeline được tăng tốc gấp đôi, phần còn lại không đổi. Speedup end-to-end tối đa là bao nhiêu?

**Kết quả:** 1,25 lần. 1/(0,6+0,4/2)=1,25; không phải gấp đôi toàn bộ.

[Cụm slide tham khảo p.7](/docs/lecture/Day17.pdf#page=7)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/README.md)

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: GPU pipeline bottleneck.
- Giải thích và áp dụng: GIL, process và IO.
- Giải thích và áp dụng: Weights & KV cache.
- Giải thích và áp dụng: MIG và time-slicing.
- Giải thích và áp dụng: Readiness & cold start.
- Giải thích và áp dụng: Queue, placement, replicas.
- Giải thích và áp dụng: Thiết kế scale có số đo.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day17.pdf](/docs/lecture/Day17.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY17-NguyenBinhAn-2A202603606-GPU-Platform/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
