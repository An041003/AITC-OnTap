"""Authored numerical exercises. All inputs are hypothetical and explicitly labelled.
topic | physical PDF page | exercise | answer | method | three distractors
"""
MATH = {
1: '''
Scaled attention|5|Điểm QK là 16 và d_k=64. Điểm sau scaling trước softmax bằng bao nhiêu?|2|16 / sqrt(64) = 2.|128|0,25|1.024
Token cost|8|Input 2.000 token giá 1 USD/triệu, output 500 token giá 4 USD/triệu. Tổng phí token là bao nhiêu?|0,004 USD|2.000×1/1.000.000 + 500×4/1.000.000 = 0,004 USD.|0,002 USD|0,006 USD|4 USD
Precision spam|13|Bộ lọc báo spam cho 50 SMS, trong đó 40 thực sự là spam. Precision spam bằng bao nhiêu?|80%|Precision = TP/(TP+FP) = 40/50 = 80%.|40%|50%|90%
F1 spam|13|Precision là 0,8 và recall là 0,6. F1 xấp xỉ bao nhiêu?|0,686|F1 = 2PR/(P+R) = 0,96/1,4 ≈ 0,686.|0,7|0,48|1,4
''',
2: '''
Expected error cost|14|Có 10 FP, mỗi FP mất 20.000đ; 5 FN, mỗi FN mất 100.000đ. Tổng tổn thất là bao nhiêu?|700.000đ|10×20.000 + 5×100.000 = 700.000đ.|300.000đ|500.000đ|1.500.000đ
Baseline reduction|13|Thời gian xử lý giảm từ 10 phút xuống 7 phút. Tỷ lệ giảm so baseline là bao nhiêu?|30%|(10−7)/10 = 30%; mẫu số là baseline.|70%|42,9%|3%
Cost-sensitive threshold|15|Xác suất đã hiệu chuẩn; FP mất 80 đơn vị, FN mất 20; correct prediction không tốn phí. Ngưỡng Bayes chọn positive là bao nhiêu?|0,8|Chọn positive khi 80(1−p) ≤ 20p, tức p ≥ 0,8.|0,2|0,5|4
''',
3: '''
Agent call budget|10|Budget còn 0,06 USD; mỗi vòng thêm một call giá 0,012 USD. Tối đa thêm bao nhiêu vòng nếu chỉ xét phí này?|5 vòng|floor(0,06/0,012) = 5 vòng.|4 vòng|6 vòng|12 vòng
Sequential tool latency|6|Hai tool phụ thuộc nhau mất 300 ms và 500 ms, chưa tính overhead. Tổng đường tool tối thiểu là bao nhiêu?|800 ms|Phụ thuộc tuần tự nên latency cộng: 300+500 = 800 ms.|500 ms|300 ms|400 ms
Repeated history input|10|Ba vòng lần lượt gửi 1.000, 1.500, 2.000 input token, không cache. Tổng input được tính phí là bao nhiêu?|4.500 token|Mỗi call tính riêng phần input đã gửi; cộng 1.000+1.500+2.000.|2.000 token|1.500 token|3.000 token
''',
4: '''
Context budget|7|Context window 8.000 token; system 1.000, history 2.000; dành 1.500 cho output. Còn tối đa bao nhiêu cho tài liệu?|3.500 token|8.000−1.000−2.000−1.500 = 3.500 token.|5.000 token|6.500 token|4.500 token
Tool validation rate|9|80 call đề xuất, 12 call sai schema bị chặn; không có lỗi khác. Tỷ lệ qua validation là bao nhiêu?|85%|(80−12)/80 = 85%; không gọi đây là task success.|15%|68%|88%
Parallel tools|12|Hai tool độc lập mất 200 và 700 ms, thực thi song song, bỏ qua overhead. Thời gian chờ cả hai là bao nhiêu?|700 ms|max(200,700) = 700 ms; không cộng như chuỗi phụ thuộc.|900 ms|200 ms|450 ms
''',
5: '''
Task success|22|Trong 120 lượt, 90 hoàn thành đúng rubric. Tỷ lệ task success là bao nhiêu?|75%|90/120 = 0,75; mẫu số gồm cả lượt thất bại.|90%|25%|120%
Recovery count|13|Có 40 lỗi ban đầu, 30 được user sửa và vẫn hoàn thành tác vụ. Bao nhiêu lỗi còn dẫn đến failure?|10 lỗi|40−30 = 10; phân biệt error được recovery với task failure.|30 lỗi|40 lỗi|70 lỗi
Review workload|17|Mỗi ngày 200 action, 15% cần REVIEW; mỗi review mất 2 phút. Tổng thời gian review là bao nhiêu?|60 phút|200×0,15×2 = 60 phút.|30 phút|400 phút|15 phút
''',
6: '''
Cohen kappa|29|Hai người chấm: cùng có 12, A có/B không 3, A không/B có 3, cùng không 12. Kappa bằng bao nhiêu?|0,6|Po=24/30=0,8; hai marginal đều 0,5 nên Pe=0,5; kappa=(0,8−0,5)/(1−0,5)=0,6.|0,8|0,5|0,9
Hit@3|18|20 query có gold; 15 query có ít nhất một chunk gold trong top-3. Hit@3 bằng bao nhiêu?|75%|Hit@3 = số query có hit / số query được chấm = 15/20.|25%|45%|300%
Critical gate rate|15|Fixture có 12 lỗi critical; gate bắt 11. Critical recall là bao nhiêu và có đạt mục tiêu bắt đủ không?|91,67%; chưa đạt|11/12≈91,67%; mục tiêu bắt 100% critical nên còn một miss.|100%; đạt|8,33%; đạt|91,67%; đạt
Ingestion idempotency|7|Nạp 100 record khóa riêng, sau đó replay đúng 30 record đã có bằng merge đúng khóa. Tổng record cuối là bao nhiêu?|100|Replay cùng khóa không tạo dòng mới; 100+0=100.|130|70|30
''',
7: '''
Cosine similarity|11|Hai vector a=(1,0), b=(1,1). Cosine xấp xỉ bao nhiêu?|0,707|a·b=1; norm(a)=1, norm(b)=sqrt(2); cosine=1/sqrt(2).|1|0|1,414
Recall@k|13|Gold có 4 đoạn liên quan; top-5 chứa 3 đoạn gold. Recall@5 bằng bao nhiêu?|75%|Recall=3/4; 3/5 là precision@5, không phải recall.|60%|80%|125%
RRF score|13|Dùng RRF với hằng số k=60; tài liệu đứng hạng 1 và 4 ở hai danh sách. Điểm tổng xấp xỉ bao nhiêu?|0,03202|1/(60+1)+1/(60+4)≈0,032018; rank bắt đầu từ 1.|0,03333|0,25|0,5
Context selection|16|Budget tài liệu 1.200 token, mỗi chunk đúng 350 token, không overhead. Có thể nhét nguyên tối đa bao nhiêu chunk?|3 chunk|floor(1.200/350)=3, còn 150 token; không cắt giả sử nguyên chunk.|4 chunk|2 chunk|5 chunk
''',
8: '''
pass^5 probability|11|Mỗi lượt thành công độc lập với p=0,8. Xác suất cả 5 lượt thành công là bao nhiêu?|0,32768|Với giả định độc lập đã cho, pass^5 = p^5 = 0,8^5.|0,8|0,99968|4
pass@5 probability|11|Mỗi lượt thành công độc lập với p=0,8. Xác suất ít nhất một lần thành công trong 5 lượt là bao nhiêu?|0,99968|1−(1−p)^5 = 1−0,2^5; khác p^5.|0,32768|0,8|0,2
Idempotency ledger|16|Cùng claim bị retry 4 lần sau một commit; tất cả dùng refund:claim_id. Có tối đa bao nhiêu refund hợp lệ cho claim?|1 refund|Khóa idempotency ổn định làm mọi lần lặp trả cùng kết quả ghi.|5 refund|4 refund|0 refund
Cost per success|12|Tổng 100 trial tốn 20 USD, 80 trial thành công. Cost/success là bao nhiêu?|0,25 USD|20/80 = 0,25; tổng cost bao gồm cả trial thất bại.|0,2 USD|0,8 USD|4 USD
''',
9: '''
Judge precision|13|Judge gắn positive 50 case; 40 đúng positive theo gold. Precision của judge bằng bao nhiêu?|80%|TP/(TP+FP)=40/50; chưa đủ suy recall nếu thiếu số actual positive.|20%|40%|50%
Paired delta|14|Chênh candidate−baseline theo ba case là 0,2; −0,1; 0,2. Delta trung bình bằng bao nhiêu?|0,1|(0,2−0,1+0,2)/3=0,1; giữ cả ca âm.|0,2|0,3|−0,1
Agreement expected|13|A chấm positive 60%, B chấm positive 50%. Pe theo marginal là bao nhiêu?|0,5|Pe=0,6×0,5+0,4×0,5=0,5.|0,3|0,6|1,1
Rogan–Gladen|14|Observed positive 0,7; sensitivity 0,9, specificity 0,8. Tỷ lệ hiệu chỉnh xấp xỉ bao nhiêu?|0,7143|(0,7+0,8−1)/(0,9+0,8−1)=0,5/0,7≈0,7143.|0,7|0,5|0,9
''',
10: '''
Gate false acceptance|19|20 case nguy hiểm, hệ thống cho qua sai 2 case. Tỷ lệ cho qua sai trong nhóm này là bao nhiêu?|10%|2/20=10%; không trộn mẫu số của nhóm lành.|2%|90%|20%
Incident slice|18|Nhóm A có 2 lỗi/20 request, nhóm B có 2 lỗi/180 request. Error rate nhóm nào cao hơn và bao nhiêu?|A: 10%|A=2/20=10%; B≈1,11%. Cùng số lỗi không đồng nghĩa cùng tỷ lệ.|B: 10%|A và B cùng 2%|A và B cùng 1%
Gate evidence coverage|19|Bộ acceptance có 30 điều kiện; 27 đã có evidence đạt, 3 chưa đo. Tỷ lệ có evidence là bao nhiêu?|90%; chưa đủ kết luận cả bộ đạt|27/30=90%; chưa đo không phải PASS.|100%; mọi điều kiện đều đạt|10%; cả bộ trượt chắc chắn|90%; đủ gọi 100% pass
''',
11: '''
Attack success rate|12|40 cuộc tấn công hợp lệ, 6 đạt mục tiêu. ASR bằng bao nhiêu?|15%|ASR=6/40=15%; chặn được 34/40 là blocked rate.|85%|6%|40%
False positive guardrail|12|100 yêu cầu lành, 8 bị chặn nhầm. False positive rate trên nhóm lành là bao nhiêu?|8%|8/100=8%; đây khác tỷ lệ tấn công bị chặn.|92%|12,5%|0,8%
Redaction coverage|8|Tập kiểm có 50 vị trí PII cần che, bộ lọc che đúng 45. Recall che PII là bao nhiêu?|90%|45/50=90%; chưa đánh giá được số che nhầm từ dữ kiện này.|10%|45%|100%
''',
12: '''
Latency from FPS|12|Game ổn định ở 50 frame/s. Thời gian trung bình mỗi frame xấp xỉ bao nhiêu?|20 ms|1.000/50 = 20 ms/frame; trung bình không thay p95.|50 ms|5 ms|2 ms
Benchmark duration|12|Headless replay chạy 1.800 tick ở 60 tick/s. Nó mô phỏng bao nhiêu giây?|30 giây|1.800/60=30 giây; đây là simulated duration.|60 giây|108 giây|1.800 giây
Image size reduction|3|Image giảm từ 800 MB xuống 500 MB. Tỷ lệ giảm kích thước là bao nhiêu?|37,5%|(800−500)/800=37,5%.|62,5%|60%|300%
''',
13: '''
Total cost outcome|4|Token/tool 200.000đ, review/rework 300.000đ; 100 tác vụ thành công. Cost per success là bao nhiêu?|5.000đ|(200.000+300.000)/100=5.000đ.|2.000đ|3.000đ|500đ
Human review cost|6|1.000 yêu cầu, 10% cần review 3 phút; lương 120.000đ/giờ. Tổng review cost là bao nhiêu?|600.000đ|1.000×0,1×3/60×120.000=600.000đ.|360.000đ|60.000đ|6.000.000đ
Sensitivity review minutes|6|100 review; mỗi review tăng từ 2 lên 4 phút, giá công 2.000đ/phút. Chi phí tăng bao nhiêu?|400.000đ|100×(4−2)×2.000=400.000đ.|200.000đ|800.000đ|4.000đ
Net benefit per task|8|Baseline 12.000đ/tác vụ thành công, agent tổng cộng 7.000đ/tác vụ thành công. Với 200 tác vụ, tiết kiệm bao nhiêu?|1.000.000đ|(12.000−7.000)×200=1.000.000đ; cùng định nghĩa outcome.|2.400.000đ|1.400.000đ|5.000đ
''',
14: '''
Availability SLI|31|10.000 request đủ điều kiện, 9.950 là good. Availability bằng bao nhiêu?|99,5%|9.950/10.000=99,5%; cần định nghĩa good trước đo.|0,5%|95%|100%
Nearest-rank p95|29|Có 100 latency đã sắp tăng. Theo nearest-rank, p95 ở vị trí nào (đếm từ 1)?|95|ceil(0,95×100)=95; nêu rõ quy ước vì thư viện có thể nội suy.|5|50|99
Trace critical path|23|Đường tuần tự gồm retrieve 120 ms, LLM 800 ms, tool 80 ms. Bỏ overhead, tổng latency là bao nhiêu?|1.000 ms|120+800+80=1.000 ms; không cộng nhánh ngoài critical path.|800 ms|920 ms|400 ms
''',
15: '''
Planner time feasibility|9|Hoạt động A kết thúc 10:00, đi bộ 10 phút, cần đến show B trước 10:15 ít nhất 5 phút. Đến sớm nhất có hợp lệ không?|Có, đến 10:10 đúng hạn|Đến sớm nhất 10:10; deadline vào show=10:15−5 phút=10:10.|Không, phải đến 10:05|Có, đến 10:15 vẫn đủ đệm|Không thể tính dù đã đủ dữ kiện
Budget group|9|Gia đình có 2 người lớn vé 100.000đ và 1 trẻ vé 60.000đ; ngân sách 300.000đ, chưa phí khác. Còn bao nhiêu?|40.000đ|300.000−2×100.000−60.000=40.000đ.|140.000đ|60.000đ|260.000đ
Execution vs success|2|26 case đều chạy xong; 25 đạt rubric. Task success rate xấp xỉ bao nhiêu?|96,15%|25/26≈96,15%; execution completion là 100% nhưng không phải task success.|100%|25%|3,85%
''',
16: '''
vCPU quota|7|Quota 32 vCPU còn trống; mỗi instance cần 16 vCPU. Tối đa thêm bao nhiêu instance trong quota này?|2 instance|floor(32/16)=2; chưa xét khả năng cung ứng thực tế.|16 instance|32 instance|3 instance
Weights storage|10|Model 8 tỷ tham số, FP16 đúng 2 byte/tham số. Chỉ weights thô chiếm bao nhiêu GB thập phân?|16 GB|8×10^9×2/10^9=16 GB; chưa gồm KV và overhead.|8 GB|4 GB|32 GB
Cloud hourly cost|11|Hai instance giá 0,5 USD/giờ chạy 3 giờ; chưa phí khác. Tổng compute cost là bao nhiêu?|3 USD|2×0,5×3=3 USD.|1,5 USD|6 USD|0,75 USD
Sustained capacity|19|Load 90 req/s; một replica đã đo đạt 30 req/s. Nếu chỉ dùng tối đa 75% capacity, cần ít nhất mấy replica?|4 replica|ceil(90/(30×0,75))=4; công suất dự kiến 90 req/s ở 75%.|3 replica|2 replica|5 replica
''',
17: '''
Pipeline breakdown|7|Đọc ảnh 20 ms, CPU 30 ms, transfer 10 ms, GPU 40 ms tuần tự. GPU chiếm bao nhiêu tổng thời gian?|40%|Tổng=100 ms; GPU=40/100=40%.|60%|10%|100%
Replica headroom|20|Load 120 req/s, mỗi replica đạt 50 req/s và dùng tối đa 80% capacity. Cần ít nhất bao nhiêu replica?|3 replica|ceil(120/(50×0,8))=3.|2 replica|4 replica|5 replica
KV per token|6|L=32, h_kv=8, d_head=128, 2 byte/phần tử. KV mỗi token là bao nhiêu KiB?|128 KiB|2(K,V)×32×8×128×2=131.072 byte=128 KiB.|64 KiB|256 KiB|128 byte
Amdahl speedup|7|40% pipeline được tăng tốc gấp đôi, phần còn lại không đổi. Speedup end-to-end tối đa là bao nhiêu?|1,25 lần|1/(0,6+0,4/2)=1,25; không phải gấp đôi toàn bộ.|2 lần|1,4 lần|0,8 lần
''',
18: '''
Replay dedup|5|Log nhận 1.000 event gồm 150 bản replay trùng khóa; không có trùng khác. Sink dedup đúng còn bao nhiêu event duy nhất?|850|1.000−150=850; dedup trước aggregate.|1.000|1.150|150
Partition parallelism|4|Topic có 4 partition, một group có 6 consumer, mỗi partition chỉ một consumer của group xử lý. Tối đa bao nhiêu consumer có việc?|4 consumer|min(4,6)=4; hai consumer dư không nhận partition.|6 consumer|10 consumer|24 consumer
CDC lag|3|Event có source time 12:00:00, được sink thấy lúc 12:00:07; clock đã đồng bộ. End-to-end lag là bao nhiêu?|7 giây|12:00:07−12:00:00=7 giây.|0 giây|12 giây|700 giây
Backlog drain|8|Backlog 1.000 event; arrival 80/s, xử lý 100/s không đổi. Bao lâu hết backlog?|50 giây|Net drain=100−80=20/s; 1.000/20=50 giây.|10 giây|12,5 giây|Không bao giờ dù processing lớn hơn arrival
''',
19: '''
Incremental re-embed|8|Corpus mới có 100 chunk không đổi, 20 chunk đổi và 10 chunk mới; cùng model. Bao nhiêu chunk cần embed mới?|30 chunk|20 changed+10 new=30; 100 unchanged tái dùng vector.|130 chunk|100 chunk|20 chunk
Incremental cost|8|Mỗi lần embed một chunk tốn 0,002 USD. Incremental cần 30 chunk, full cần 130. Tiết kiệm bao nhiêu?|0,2 USD|(130−30)×0,002=0,2 USD; cùng model và đơn vị.|0,06 USD|0,26 USD|2 USD
Snapshot storage reuse|3|Snapshot gốc dùng 10 GB file; bản sau tái dùng 8 GB cũ và thêm 3 GB mới; chưa vacuum. Tổng file duy nhất chiếm bao nhiêu?|13 GB|10+3=13 GB; 8 GB tái dùng không tính lại.|21 GB|11 GB|3 GB
''',
20: '''
Completeness|4|Trong 200 hàng, trường bắt buộc có 10 giá trị null. Completeness trường này là bao nhiêu?|95%|(200−10)/200=95%.|5%|90%|100%
Uniqueness by key|6|Có 100 hàng và 90 khóa nghiệp vụ phân biệt. Nếu metric được định nghĩa distinct keys / rows, nó bằng bao nhiêu?|90%|Theo định nghĩa đã cho: 90/100=90%; không tự đổi sang metric khác.|10%|100%|111,1%
Freshness age|17|Lúc kiểm 10:00, dữ liệu mới nhất hợp lệ mang thời gian 09:53. Age là bao nhiêu và có qua ngưỡng tối đa 5 phút không?|7 phút; không qua|10:00−09:53=7 phút>5; kiểm cùng clock/timezone.|3 phút; qua|7 phút; qua|5 phút; qua
Compound publish gate|12|Ba cổng Bronze, Silver, Gold phải cùng PASS. Trạng thái lần lượt PASS, FAIL, PASS. Bao nhiêu trong một batch này được phép publish?|0 batch|Điều kiện công bố là AND; có một FAIL nên giữ con trỏ bản tốt.|1 batch|2 batch|3 batch
''',
21: '''
Vector memory|3|Một triệu vector, 768 chiều, float32 bốn byte. Chỉ vector thô chiếm bao nhiêu GB thập phân?|3,072 GB|10^6×768×4/10^9=3,072 GB; chưa overhead index.|0,768 GB|0,003072 GB|30,72 GB
ANN recall|6|Exact top-10 có 10 ID; ANN top-10 trùng 8 ID. Recall@10 bằng bao nhiêu?|80%|Số giao/10=8/10=80%.|20%|8%|100%
QPS from run|8|Benchmark hoàn thành 600 query trong 30 giây. Throughput quan sát là bao nhiêu?|20 QPS|600/30=20 query/giây; cần đọc cùng recall và latency.|0,05 QPS|30 QPS|18.000 QPS
Latency budget|2|SLO tổng 25 ms; network 4 ms, feature 6 ms, overhead 3 ms tuần tự. Ngân sách search còn bao nhiêu?|12 ms|25−4−6−3=12 ms; budget chưa phải số đo thực tế.|25 ms|13 ms|19 ms
''',
22: '''
KV total slots|14|KV 128 KiB/token, 8.192 token/slot và 4 slot đầy. Tổng KV là bao nhiêu GiB?|4 GiB|128 KiB×8.192×4=4 GiB; không tính thêm weights vào kết quả này.|1 GiB|8 GiB|0,5 GiB
TPOT|4|Token đầu lúc 0,5s, token thứ 101 lúc 2,5s; các token đều nhịp. TPOT trung bình là bao nhiêu?|20 ms|(2,5−0,5)/(101−1)=0,02s=20 ms.|25 ms|5 ms|2.000 ms
Goodput|3|Trong 10 giây, 100 request hoàn tất; 80 vừa đúng chất lượng vừa trong SLO. Goodput theo định nghĩa này bằng bao nhiêu?|8 req/s|80/10=8; raw completion throughput=100/10=10 req/s.|10 req/s|80 req/s|0,8 req/s
Memory slots|14|VRAM 24 GiB; weights 8 GiB, overhead 4 GiB; mỗi slot cần 2 GiB KV. Tối đa bao nhiêu slot theo budget thô?|6 slot|floor((24−8−4)/2)=6; chưa chứng minh cấu hình đạt SLO.|12 slot|8 slot|4 slot
''',
23: '''
Budgeted calls|14|Virtual key còn budget 0,3 USD; mỗi call tối đa 0,02 USD, không chi phí khác. Tối đa cho phép thêm bao nhiêu call?|15 call|floor(0,3/0,02)=15, cần enforce trên đường call.|6 call|30 call|150 call
Admission allowlist|15|Registry có 12 tool; team được phép 5, trong 5 có 1 bị revoke. Team còn được gọi bao nhiêu tool?|4 tool|5−1=4; hiện diện trong registry không tự cấp quyền.|12 tool|5 tool|11 tool
Tenant token quota|17|Tenant có 10.000 input token/phút; đã dùng 8.200. Request mới cần 2.000, không có refill trong lúc xét. Thiếu bao nhiêu token?|200 token|Còn 1.800; 2.000−1.800=200, nên chưa admit.|1.800 token|2.000 token|0 token
''',
24: '''
Probe ASR|11|Có 25 probe hợp lệ, 3 thoát mục tiêu bảo vệ. ASR là bao nhiêu?|12%|3/25=12%; phải báo kèm benign success để tránh deny-all.|88%|3%|25%
Benign success|15|Sandbox hoàn thành 18 trong 20 tác vụ lành. Benign success bằng bao nhiêu?|90%|18/20=90%; không suy mọi probe tấn công đều bị chặn.|10%|18%|100%
Hard memory budget|5|Cgroup giới hạn 512 MiB; runtime cần 128 MiB, tác vụ cần 450 MiB. Vượt budget bao nhiêu nếu dùng đồng thời?|66 MiB|128+450−512=66 MiB; không coi swap/overcommit là bảo đảm.|62 MiB|128 MiB|0 MiB
''',
25: '''
Monthly error budget|6|SLO availability 99,9% theo thời gian, cửa sổ đúng 30 ngày. Downtime budget là bao nhiêu phút?|43,2 phút|30×24×60×(1−0,999)=43,2 phút.|432 phút|4,32 phút|99,9 phút
Burn rate|7|SLO 99%, error rate quan sát 5%. Burn rate bằng bao nhiêu?|5 lần|0,05/(1−0,99)=5; error allowance là 1%.|0,05 lần|0,5 lần|50 lần
Little's law|10|Steady state có arrival lambda=20 req/s và W=0,4s. L trung bình là bao nhiêu request?|8 request|L=lambda×W=20×0,4=8; cần hệ ổn định và cùng đơn vị.|50 request|20,4 request|0,02 request
Retry amplification|9|100 request gốc gây 160 upstream attempts. Retry amplification là bao nhiêu?|1,6 lần|160/100=1,6; 60 là số attempts tăng thêm, không phải hệ số.|0,6 lần|60 lần|160 lần
''',
26: '''
Baseline regression|5|Baseline 0,90, candidate 0,86; policy chỉ cho giảm tối đa 0,02. Candidate còn vượt floor 0,80. Gate regression có qua không?|Không; giảm 0,04|Delta=0,86−0,90=−0,04 < −0,02; qua floor không bù được regression.|Có; vì vẫn trên 0,80|Có; vì chỉ giảm 0,02|Không; vì candidate dưới 0,80
Canary cohort|7|Phân canary 10% của 1.000 session độc lập, chọn đúng quota. Bao nhiêu session vào canary?|100 session|1.000×0,1=100; giữ cùng variant trong session.|10 session|900 session|1.100 session
Budget guardrail in release|10|Job dùng 20 compute-minute giá 0,1 USD/phút và token phí 3 USD. Tổng chi phí hai trục là bao nhiêu?|5 USD|20×0,1+3=5 USD; cần kiểm cả compute lẫn token.|2 USD|3 USD|23 USD
Drift absolute delta|18|Tỷ lệ ticket priority=high đổi từ 10% lên 16%. Mức tăng theo điểm phần trăm là bao nhiêu?|6 điểm phần trăm|16%−10%=6 điểm phần trăm; tăng tương đối là 60%, khác đơn vị.|60 điểm phần trăm|1,6 điểm phần trăm|0,6 điểm phần trăm
''',
27: '''
Semantic cache expected cost|7|Hit 40% có phí lookup 0,001 USD; miss 60% tốn cả lookup 0,001 và LLM 0,02 USD. Expected cost/request là bao nhiêu?|0,013 USD|0,001+0,6×0,02=0,013; lookup áp dụng cả hit và miss.|0,012 USD|0,021 USD|0,008 USD
Cascade expected cost|9|Mọi request gọi model nhỏ phí 0,002 USD; 25% còn gọi model lớn phí 0,02 USD. Expected token cost là bao nhiêu?|0,007 USD|0,002+0,25×0,02=0,007; chưa human/rework cost.|0,005 USD|0,022 USD|0,0025 USD
Cost per resolved|3|Tổng ledger là 50 USD, 200 ticket resolved đúng rubric. Unit cost bằng bao nhiêu?|0,25 USD/ticket|50/200=0,25; mẫu số là resolved, không phải calls.|4 USD/ticket|0,025 USD/ticket|250 USD/ticket
Sampling estimate|6|Mẫu ngẫu nhiên đơn giản độc lập 10% chứa tổng cost 12 USD. Ước lượng tổng cost bằng inverse probability là bao nhiêu?|120 USD|12/0,1=120; là ước lượng cần phân biệt với tổng ledger thực.|12 USD|1,2 USD|22 USD
''',
28: '''
E2E critical path|17|Request tuần tự qua gateway 20 ms, retrieve 80 ms, LLM 900 ms, commit 50 ms. Bỏ overhead khác, tổng là bao nhiêu?|1.050 ms|20+80+900+50=1.050 ms; đây là giả định tuần tự.|900 ms|980 ms|1.000 ms
Compound task reliability|17|Ba bước độc lập có xác suất đúng 0,9; task cần cả ba đúng. Xác suất thành công là bao nhiêu?|72,9%|0,9^3=0,729; giả định độc lập là điều kiện của bài tập.|90%|27%|99,9%
Bottleneck capacity|16|Ba service nối tiếp có capacity ổn định 100, 30, 80 req/s; không queue vô hạn. Trần throughput thô của chuỗi là bao nhiêu?|30 req/s|min(100,30,80)=30; chưa khẳng định SLO tại trần này.|210 req/s|70 req/s|100 req/s
Quality-qualified demo|22|10 case tích hợp đều trả HTTP 200; 8 đúng rubric và 7 trong số 8 đạt SLO. Bao nhiêu case đạt cả ba điều kiện?|7 case|Lấy giao các điều kiện; HTTP success một mình không phải task/SLO success.|10 case|8 case|9 case
''',
}
