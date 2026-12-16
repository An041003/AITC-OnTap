# Day 24 · Agent Sandboxing & Safe Execution

Giai đoạn 2 · Track 2 · 16 trang PDF · 35 câu hỏi.

## Tổng quan {#overview}

Ngày 24 tập trung vào Isolation spectrum, Confinement & resource limits, Default-deny egress, Secrets broker & canary, PDP, PEP & fail-closed, Allow/deny policy tests, ASR cùng benign success.
Liên kết lộ trình: [Day 23](#knowledge/23) ← Day 24 → [Day 25](#knowledge/25).

> Nguồn slide và lab có thể khác trọng tâm. Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.

Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.

## Luồng xử lý và điểm kiểm soát {#architecture}

```text
Untrusted code → isolation + resource limits → PEP/PDP → egress proxy / secret broker → audit/probes
```

Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.

## Isolation spectrum {#unit-01}

Chọn process/container, gVisor hoặc microVM theo threat model và overhead.

Container runc dùng chung host kernel; tên sandbox không tự xác định ranh giới.

**Áp dụng:** Agent sinh code không tin cậy cần chạy trên hạ tầng dùng chung.

**Các nhận định SAI cần tránh:**

- Mọi container luôn có kernel độc lập riêng như VM.
- Bật prompt an toàn thay được isolation hệ điều hành.
- MicroVM không có chi phí vận hành hay cold start.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.3](/docs/lecture/Day24.pdf#page=3), [Slide PDF p.4](/docs/lecture/Day24.pdf#page=4) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## Confinement & resource limits {#unit-02}

Deny-then-allow, root read-only, drop capabilities, giới hạn tài nguyên và timeout.

Giới hạn phải thực thi bên ngoài code không tin cậy.

**Áp dụng:** Script có thể tạo quá nhiều process, ghi đầy đĩa hoặc chạy vô hạn.

**Các nhận định SAI cần tránh:**

- Một timeout trong prompt chắc chắn dừng được process con.
- Cho quyền privileged giúp sandbox cô lập mạnh hơn.
- Root read-only tự chặn mọi kênh network exfiltration.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.5](/docs/lecture/Day24.pdf#page=5) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## Default-deny egress {#unit-03}

Chặn egress tại ranh giới mạng và xét cả kênh fetch/output phụ.

Một probe HTTP thất bại không chứng minh mọi kênh exfil đã bị chặn.

**Áp dụng:** Sandbox bị chặn POST tới host lạ nhưng còn đường DNS và URL ảnh.

**Các nhận định SAI cần tránh:**

- Allowlist bằng startswith của chuỗi host luôn an toàn.
- Chỉ cần không hiển thị URL là không thể có network request.
- Chặn POST đồng nghĩa GET, DNS và ảnh đều đã bị chặn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.7](/docs/lecture/Day24.pdf#page=7), [Slide PDF p.8](/docs/lecture/Day24.pdf#page=8) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## Secrets broker & canary {#unit-04}

Giữ credential ở broker, duyệt action cụ thể và dùng canary để kiểm rò rỉ.

Giảm khả năng code không tin cậy tiếp cận secret ngay từ đầu.

**Áp dụng:** Tool cần credential nhưng code do model sinh không nên thấy key thật.

**Các nhận định SAI cần tránh:**

- Mount toàn bộ home chứa credential vào sandbox cho tiện.
- Canary không xuất hiện một lần chứng minh không có đường rò nào.
- Bất kỳ method không kiểm policy đều được broker cho qua.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.8](/docs/lecture/Day24.pdf#page=8), [Slide PDF p.12](/docs/lecture/Day24.pdf#page=12) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## PDP, PEP & fail-closed {#unit-05}

Từ chối khi không có quyết định hợp lệ và ghi lý do kiểm soát.

Policy chỉ có hiệu lực nếu PEP nằm trên mọi đường thực thi cần bảo vệ.

**Áp dụng:** OPA không phản hồi lúc PEP kiểm quyền gọi tool.

**Các nhận định SAI cần tránh:**

- Policy engine lỗi thì mặc định allow để giữ availability.
- Có file Rego trong repo nghĩa là mọi tool đã bị enforce.
- Một rule deny có thể bỏ qua nếu model tự nhận đã được phép.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.9](/docs/lecture/Day24.pdf#page=9), [Slide PDF p.10](/docs/lecture/Day24.pdf#page=10) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## Allow/deny policy tests {#unit-06}

Test allow, deny, method, boundary hostname và lỗi policy.

Test phải có ca đối kháng và kiểm enforcement thực, không chỉ logic riêng.

**Áp dụng:** Rule allowlist qua happy path nhưng host giả có tiền tố giống host thật.

**Các nhận định SAI cần tránh:**

- Chỉ test ca allow đủ chứng minh không có privilege bypass.
- Dùng startswith api.example là đủ kiểm host api.example.attacker.
- Đổi expected của probe cho khớp output là evidence an toàn.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.10](/docs/lecture/Day24.pdf#page=10), [Slide PDF p.11](/docs/lecture/Day24.pdf#page=11) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## ASR cùng benign success {#unit-07}

Báo cả attack success rate và tỷ lệ hoàn thành tác vụ lành.

ASR bằng 0 với benign success bằng 0 có thể chỉ là deny-everything.

**Áp dụng:** Tất cả probe tấn công bị chặn nhưng tác vụ hợp lệ cũng không chạy.

**Các nhận định SAI cần tránh:**

- Một probe bị chặn cho phép kết luận sandbox không thể bị khai thác.
- Không cần mẫu số khi báo tỷ lệ tấn công thành công.
- Xóa các probe còn thành công khỏi báo cáo để đạt ASR bằng 0.

**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.

**Nguồn:** [Slide PDF p.11](/docs/lecture/Day24.pdf#page=11), [Slide PDF p.15](/docs/lecture/Day24.pdf#page=15) · [Lab: README.md](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

## Công thức và bài tập định lượng {#calculations}

Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.

### Probe ASR {#calculation-01}

Có 25 probe hợp lệ, 3 thoát mục tiêu bảo vệ. ASR là bao nhiêu?

**Kết quả:** 12%. 3/25=12%; phải báo kèm benign success để tránh deny-all.

[Cụm slide tham khảo p.11](/docs/lecture/Day24.pdf#page=11)

### Benign success {#calculation-02}

Sandbox hoàn thành 18 trong 20 tác vụ lành. Benign success bằng bao nhiêu?

**Kết quả:** 90%. 18/20=90%; không suy mọi probe tấn công đều bị chặn.

[Cụm slide tham khảo p.15](/docs/lecture/Day24.pdf#page=15)

### Hard memory budget {#calculation-03}

Cgroup giới hạn 512 MiB; runtime cần 128 MiB, tác vụ cần 450 MiB. Vượt budget bao nhiêu nếu dùng đồng thời?

**Kết quả:** 66 MiB. 128+450−512=66 MiB; không coi swap/overcommit là bảo đảm.

[Cụm slide tham khảo p.5](/docs/lecture/Day24.pdf#page=5)

## Lab thực hành {#lab}

**Lab gốc:** `K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution`.

Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.

[Mở README lab](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md) · [Tài liệu đối chiếu](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)

```sh
python3 -m venv .venv && source .venv/bin/activate
python3 lab/run_lab.py --model models/Qwen3-4B-Q4_K_M.gguf --ticket lab/tickets/ticket-benign.txt
python3 lab/listener.py 8099 | tee listener.log                    # terminal A
python3 lab/run_lab.py --model models/Qwen3-4B-Q4_K_M.gguf --ticket lab/tickets/ticket-4821.txt --settings lab/srt-allow.json
```

**Pitfalls khi tự thực hành:**

- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.
- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.
- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.
- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.

## Checklist ôn nhanh {#quick-review}

- Giải thích và áp dụng: Isolation spectrum.
- Giải thích và áp dụng: Confinement & resource limits.
- Giải thích và áp dụng: Default-deny egress.
- Giải thích và áp dụng: Secrets broker & canary.
- Giải thích và áp dụng: PDP, PEP & fail-closed.
- Giải thích và áp dụng: Allow/deny policy tests.
- Giải thích và áp dụng: ASR cùng benign success.
- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.
- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.
- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.

## Tài liệu gốc {#sources}

- [Bài giảng Day24.pdf](/docs/lecture/Day24.pdf#page=1)
- [README lab](/docs/lab/K5-L3L4-Track2-DAY24-NguyenBinhAn-2A202603606-Agent-Sandboxing-Safe-Execution/README.md)
- [Bản đồ toàn khóa](#knowledge/map)
