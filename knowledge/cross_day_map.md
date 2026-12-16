# Bản đồ kiến thức AITC

28 ngày đi qua ba luồng gắn với nhau: xác định đúng việc cần làm, cung cấp dữ liệu đáng tin và vận hành hành động AI có kiểm soát.

## Luồng sản phẩm {#product}

```text
Problem / actor / baseline (02)
  → Prompt / Tool / ReAct (01, 03, 04)
  → UX, agency, recovery (05)
  → Workflow / Agent / Multi-Agent (08, 09)
  → Evaluation / guardrails / approval (09, 11)
  → Pilot gate & economics (10, 13)
  → Deployment / AI SDLC / retrospective (12, 14, 15)
```

Tăng tự chủ chỉ khi phương án đơn giản chưa đạt cùng tiêu chí. Model đề xuất hành động; host chịu trách nhiệm validation, authorization và side effect. Demo thành công chưa thay bằng chứng pilot, production hay giá trị kinh doanh.

## Luồng dữ liệu {#data}

```text
Nguồn, quyền sử dụng, identity, version (06)
  → Extract → clean → quality gate → chunk → embed (06, 07)
  → CDC / batch / streaming / dedup (18)
  → Bronze → Silver → Gold / snapshot (19)
  → Contract / quality / governance / lineage (20)
  → Vector index / feature / user memory (21)
  → Retrieval → context → grounded response (07, 28)
```

Similarity không thay quyền truy cập hoặc hiệu lực của dữ liệu. Snapshot và manifest giúp tái tạo; cập nhật/xóa phải đi tới index và cache, không chỉ bảng nguồn. Dữ liệu đúng kiểu chưa chắc đúng nghiệp vụ.

## Luồng vận hành {#operations}

```text
Cloud identity, networking, secrets, quota (16)
  → GPU / scheduling / admission / autoscaling (17)
  → Model serving: TTFT, TPOT, KV, quant, goodput (22)
  → Gateway / MCP / A2A / durable runtime (23)
  → Sandbox / egress / PDP / PEP / secret broker (24)
  → SLO / budget / retry / breaker / load shedding (25)
  → Versioned bundle / eval gate / canary / rollback (26)
  → Attribution / caching / cascade / cost per outcome (27)
  → Capstone tích hợp và evidence end-to-end (28)
```

## Những khái niệm cần phân biệt {#distinctions}

| Cặp khái niệm | Khác biệt cần nhớ | Đọc lại |
|---|---|---|
| Function Calling / MCP / A2A | Khả năng model đề xuất call / kết nối tool / giao việc giữa agent | [Day23](#knowledge/23) |
| ReAct / workflow | Model thích nghi bước tiếp theo / code quyết control flow định trước | [Day03](#knowledge/3), [Day08](#knowledge/8) |
| Retrieval / memory | Bằng chứng cho câu hỏi / lịch sử, trạng thái và hồ sơ theo scope | [Day07](#knowledge/7), [Day21](#knowledge/21) |
| Schema / authorization / business rule | Hình dạng dữ liệu / quyền thực thi / hợp lệ nghiệp vụ | [Day20](#knowledge/20), [Day24](#knowledge/24) |
| Execution success / task success | Chạy xong / đạt rubric nghiệp vụ | [Day09](#knowledge/9), [Day15](#knowledge/15) |
| pass@k / pass^k | Ít nhất một lần thành công / mọi lần đều thành công | [Day08](#knowledge/8) |
| Throughput / goodput | Khối lượng phục vụ / khối lượng đúng và đạt SLO | [Day22](#knowledge/22) |
| SLI / SLO / SLA | Đo lường / mục tiêu / cam kết có điều khoản | [Day25](#knowledge/25) |
| Prefix cache / semantic cache | Tái dùng prefix token / tái dùng đáp án tương đương có scope và freshness | [Day22](#knowledge/22), [Day27](#knowledge/27) |
| PASS / INCONCLUSIVE | Có evidence đạt / chưa đủ evidence để kết luận | [Day26](#knowledge/26) |

## Cách ôn liên kết {#practice}

- Bắt đầu từ một failure mode: trả lời sai policy, lộ dữ liệu tenant, timeout hoặc cost tăng.
- Lần theo nguồn dữ liệu, quyền hành động, control flow và bằng chứng quan sát được.
- Đề xuất thay đổi nhỏ nhất có thể kiểm chứng; nói rõ metric, baseline và điều kiện dừng.
- Tách số đo thật, giả định bài tập và giá/thông số lịch sử trong slide.
- Với 180 câu tự luận và 5 câu tự luận/đề, cần ít nhất 36 đề để có thể gặp hết nhóm này. Hai mươi đề không bảo đảm phủ 1.000 câu.
