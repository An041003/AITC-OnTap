# Day 22 · Model Serving & Inference

Giai đoạn 2 · Track 2 · 21 trang PDF · 37 câu hỏi.

## Tổng quan {#overview}

Ngày 22 tập trung vào Goodput dưới SLO, Prefill, decode, TTFT, TPOT, Quantization & quality gate, KV cache sizing, Prefix caching, Concurrency & knee, Engine & architecture support.
Liên kết lộ trình: [Day 21](#knowledge/21) ← Day 22 → [Day 23](#knowledge/23).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Arrival → queue → prefill (TTFT) → decode (TPOT) → task success trong SLO → goodput
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Goodput dưới SLO {#unit-01}

Chọn lượng request thành công đáp ứng SLO thay vì chỉ tối đa raw throughput.

Throughput cao có thể kèm queue dài và user experience kém.

**Áp dụng:** Cấu hình có tokens/s cao nhưng nhiều request vượt ngưỡng TTFT.

**Các nhận định SAI cần tránh:**

- Tăng request/s luôn đồng nghĩa goodput tăng.
- Không cần tính timeout vì nó không tạo output token.
- Chỉ số tokens/s tự đủ xác nhận chất lượng câu trả lời.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.2](/docs/lecture/Day22.pdf#page=2), [Slide PDF p.3](/docs/lecture/Day22.pdf#page=3) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## Prefill, decode, TTFT, TPOT {#unit-02}

Phân tách prefill/queue khỏi decode; đo TTFT và TPOT riêng.

Hai pha có đặc tính compute/memory và biểu hiện latency khác nhau.

**Áp dụng:** Token đầu chậm nhưng nhịp token sau đều và nhanh.

**Các nhận định SAI cần tránh:**

- TTFT chính là thời gian giữa mọi cặp token output.
- Giảm weights luôn làm prefill và decode nhanh cùng tỷ lệ.
- Chỉ đo end-to-end là biết chính xác bottleneck nằm ở đâu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.4](/docs/lecture/Day22.pdf#page=4), [Slide PDF p.6](/docs/lecture/Day22.pdf#page=6) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## Quantization & quality gate {#unit-03}

Chỉ ship quant khi qua gate chất lượng và có lợi trên máy/workload thực tế.

Nén weights, activations hay KV tác động các tài nguyên khác nhau.

**Áp dụng:** Q4 nhỏ hơn Q8 nhưng một nhóm câu trả lời chất lượng giảm.

**Các nhận định SAI cần tránh:**

- Ít bit hơn luôn không thay đổi output distribution.
- Model file giảm một nửa bảo đảm latency giảm một nửa.
- Có KLD thấp trên một mẫu là đủ bỏ mọi đánh giá tác vụ.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day22.pdf#page=11), [Slide PDF p.13](/docs/lecture/Day22.pdf#page=13) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## KV cache sizing {#unit-04}

Tính KV theo layer, KV head, head dimension, bytes, token và số slot.

KV của mỗi session tăng theo token; weights thường được chia sẻ.

**Áp dụng:** Tăng context hoặc số slot làm server hết bộ nhớ dù weights không đổi.

**Các nhận định SAI cần tránh:**

- KV chỉ phụ thuộc số tham số model file.
- GQA có cùng số KV head với mọi kiến trúc MHA.
- Mỗi slot tăng không ảnh hưởng tổng KV đang dùng.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day22.pdf#page=7), [Slide PDF p.14](/docs/lecture/Day22.pdf#page=14) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## Prefix caching {#unit-05}

Đưa prefix ổn định lên đầu và phần biến động xuống sau khi phù hợp.

Cache reuse cần prefix token phù hợp; tương đương ngữ nghĩa chưa đủ exact hit.

**Áp dụng:** Mỗi prompt đặt timestamp thay đổi ở đầu trước đoạn system dài giống nhau.

**Các nhận định SAI cần tránh:**

- Đổi một token đầu vẫn luôn giữ cache hit toàn bộ prefix.
- Prompt caching và semantic caching là cùng một cơ chế.
- Sắp xếp lại prompt luôn không cần kiểm output và quyền dữ liệu.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.15](/docs/lecture/Day22.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## Concurrency & knee {#unit-06}

Quét tải, xác định knee và chọn cấu hình có headroom trước bão hòa.

Nhiều concurrency hơn có thể chỉ kéo dài queue khi tài nguyên đã chạm trần.

**Áp dụng:** Tăng slot lúc đầu tăng goodput, sau đó p95 vượt SLO.

**Các nhận định SAI cần tránh:**

- Knee của máy khác áp dụng chính xác cho máy mình.
- Tăng slot vô hạn luôn tăng số task đạt SLO.
- Request timeout nên bị bỏ khỏi workload khi chọn cấu hình.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day22.pdf#page=3), [Slide PDF p.16](/docs/lecture/Day22.pdf#page=16) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## Engine & architecture support {#unit-07}

Ghim engine/model/config và kiểm thực thi, context, quant, cache trên bản cụ thể.

Đọc được weights chưa chứng minh tối ưu hay đúng toàn bộ kiến trúc.

**Áp dụng:** Một model có định dạng tương thích nhưng engine chưa hỗ trợ cơ chế attention của nó.

**Các nhận định SAI cần tránh:**

- Mọi engine đều hỗ trợ mọi model có cùng số chiều embedding.
- Thông số TFLOPS đủ quyết định engine tối ưu cho decode.
- Chỉ cần test một prompt ngắn để chứng minh mọi context length.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day22.pdf#page=10), [Slide PDF p.19](/docs/lecture/Day22.pdf#page=19) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### KV total slots {#calculation-01}

KV 128 KiB/token, 8.192 token/slot và 4 slot đầy. Tổng KV là bao nhiêu GiB?

**Kết quả:** 4 GiB. 128 KiB×8.192×4=4 GiB; không tính thêm weights vào kết quả này.

[Cụm slide tham khảo p.14](/docs/lecture/Day22.pdf#page=14)

### TPOT {#calculation-02}

Token đầu lúc 0,5s, token thứ 101 lúc 2,5s; các token đều nhịp. TPOT trung bình là bao nhiêu?

**Kết quả:** 20 ms. (2,5−0,5)/(101−1)=0,02s=20 ms.

[Cụm slide tham khảo p.4](/docs/lecture/Day22.pdf#page=4)

### Goodput {#calculation-03}

Trong 10 giây, 100 request hoàn tất; 80 vừa đúng chất lượng vừa trong SLO. Goodput theo định nghĩa này bằng bao nhiêu?

**Kết quả:** 8 req/s. 80/10=8; raw completion throughput=100/10=10 req/s.

[Cụm slide tham khảo p.3](/docs/lecture/Day22.pdf#page=3)

### Memory slots {#calculation-04}

VRAM 24 GiB; weights 8 GiB, overhead 4 GiB; mỗi slot cần 2 GiB KV. Tối đa bao nhiêu slot theo budget thô?

**Kết quả:** 6 slot. floor((24−8−4)/2)=6; chưa chứng minh cấu hình đạt SLO.

[Cụm slide tham khảo p.14](/docs/lecture/Day22.pdf#page=14)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)

```sh
python tools/get_models.py --tier 16gb       # Qwen3-8B Q4_K_M + Q8_0, 13,7 GB, kiểm sha256, tải tiếp được nếu đứt
python -m pytest -q tests                    # 40 test, không cần model
python steps/1_kv.py                         # không cần model: thấy bảng KV là xong
python steps/1_kv.py --model models/Qwen3-8B-Q4_K_M.gguf --config data/configs/Qwen3-8B.json --cache-types f16 q8_0
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Goodput dưới SLO.
- Giải thích và áp dụng: Prefill, decode, TTFT, TPOT.
- Giải thích và áp dụng: Quantization & quality gate.
- Giải thích và áp dụng: KV cache sizing.
- Giải thích và áp dụng: Prefix caching.
- Giải thích và áp dụng: Concurrency & knee.
- Giải thích và áp dụng: Engine & architecture support.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day22.pdf](/docs/lecture/Day22.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY22-NguyenBinhAn-2A202603606-Model-Serving/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
