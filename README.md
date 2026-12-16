# Ôn tập AITC · 28 ngày

Web chạy cục bộ bằng **Python standard library + HTML/CSS/Vanilla JS**, không cần npm, pip, API key hay Internet khi sử dụng. Bao gồm 28 bài kiến thức, bản đồ toàn khóa và **đúng 1.000 câu hỏi** có đáp án, rubric và liên kết nguồn.

## Khởi chạy

Nhấp đúp `start.bat`, hoặc mở PowerShell trong thư mục này:

```powershell
python server.py
```

Mở **http://127.0.0.1:8765**. Giữ terminal chạy; nhấn Ctrl+C để dừng. Nếu cổng đã được dùng, mở tab tới địa chỉ trên để kiểm tra server đang chạy; hoặc chọn cổng khác:

```powershell
python server.py --port 8766
```

Giữ cấu trúc `AITC/Ôn tập`, `AITC/Bài giảng` và các repo lab bên cạnh. Web mở PDF/lab nguồn trực tiếp từ vị trí gốc, không nhân bản hoặc sửa các repo. `start.bat` mở trình duyệt sau khi server đã nạp dữ liệu và bind cổng.

## Phạm vi repository

Repository chứa mã web, 28 bài kiến thức, 1.000 câu hỏi, công cụ biên soạn/kiểm chuẩn và integration tests. PDF bài giảng, các repo lab gốc và bài làm cá nhân không được sao chép vào repository này.

Sau khi clone, giao diện, kiến thức và chức năng làm bài vẫn chạy bằng `python server.py`. Để mở liên kết PDF/lab và chạy kiểm định nguồn đầy đủ, cần có các nguồn gốc ở thư mục cha theo `knowledge/sources.json`. Nếu máy mới chưa có nguồn, liên kết tài liệu sẽ chưa mở được và kiểm định nguồn sẽ báo file thiếu; không tự tạo dữ liệu thay thế.

## Sử dụng

- **Kho kiến thức:** tìm toàn văn theo từ khóa, lọc giai đoạn, đọc theo ngày, mở PDF đúng trang hoặc file lab gốc. Bản đồ toàn khóa nối các chủ đề và bảng phân biệt khái niệm.
- **Ôn tập:** toàn khóa, một giai đoạn, các ngày tự chọn hoặc câu từng sai; 10/20/30/50 câu. Xem gợi ý, đối chiếu lời giải và mở panel kiến thức tại câu hỏi. Có thể chuyển sang Kho kiến thức rồi quay lại Ôn tập để tiếp tục.
- **Thi thử:** 50 câu, đủ 28 ngày, mỗi ngày 1–3 câu; 26 câu GD1 và 24 câu Track 2; đúng 15 dễ, 23 trung bình, 12 khó; đủ năm nhóm nội dung. Đếm ngược 60 phút, cảnh báo 10/5 phút, server tự nộp khi hết giờ.
- **Lịch sử:** điểm trắc nghiệm, bài viết chờ chấm, tổng điểm sau nhập điểm và độ phủ/yếu theo ngày. Nhấn **Cập nhật kết quả** sau khi nhập kết quả chấm.

Lưu nháp sau thay đổi, có bản dự phòng trong browser và retry khi chưa lưu được. Đóng tab/reload hoặc khởi động lại server vẫn khôi phục bài và deadline. Đồng hồ thi tiếp tục chạy khi đóng tab. Chỉ một bài đang làm tại một thời điểm; nộp bài hiện tại trước khi tạo bài khác.

Trong lúc thi, API không trả đáp án, lời giải, hint, rubric hay nguồn; API tra cứu, PDF, lab và chi tiết lịch sử bị khóa. Sau nộp, toàn bộ nguồn và lời giải được mở lại.

## Chấm điểm

| Hình thức | Số câu trong đề chuẩn | Điểm/câu | Tổng |
|---|---:|---:|---:|
| Chọn một đáp án | 25 | 1 | 25 |
| Chọn nhiều đáp án | 10 | 1,5 | 15 |
| Trả lời ngắn | 10 | 2,5 | 25 |
| Tự luận / tình huống | 5 | 7 | 35 |

Trắc nghiệm chấm tức thì **/40**. Câu nhiều đáp án mặc định: đúng đủ được trọn điểm; chọn một phần đáp án đúng, không chọn sai được nửa điểm; có lựa chọn sai được 0. Có thể chọn chấm tuyệt đối trước khi bắt đầu.

Phần viết **60 điểm chờ chấm**, không tự gán 0 hay coi là đã có tổng điểm /100. Bài ôn theo bộ lọc có số câu và điểm tối đa phụ thuộc hình thức câu được chọn; giao diện hiển thị mẫu số thực tế.

## Nhờ AI chấm phần viết

Mỗi lần nộp lưu:

```text
submissions/attempts/attempt_YYYYMMDD_HHMMSS_<id>.json
submissions/attempts/attempt_YYYYMMDD_HHMMSS_<id>_for_grading.md
```

Nút **Copy lệnh nhờ AI chấm** cung cấp đường dẫn bài làm. File Markdown chứa đề, bài làm, đáp án tham chiếu, rubric và nguồn. AI cần đọc và chấm theo rubric rồi lưu JSON sau cạnh file bài làm, thay ID và điểm thực tế:

```json
{
  "attempt_id": "attempt_YYYYMMDD_HHMMSS_<id>",
  "grades": [
    {
      "id": "D14-Q012",
      "score": 2.0,
      "feedback": "Nhận xét cụ thể: ý đúng, ý thiếu, bằng chứng và cách cải thiện."
    }
  ]
}
```

Đây chỉ là ví dụ schema, không phải điểm của một bài thực tế. `score` dùng **điểm tuyệt đối của câu**: tối đa 2,5 cho trả lời ngắn, 7 cho tự luận. Có thể chấm từng phần; tổng điểm vẫn chờ đến khi đủ mọi câu viết.

```powershell
python scripts/import_grades.py --attempt attempt_YYYYMMDD_HHMMSS_<id> --grades submissions/attempts/attempt_YYYYMMDD_HHMMSS_<id>_graded.json
```

Script kiểm mã câu, khoảng điểm, nhận xét; hợp nhất kết quả và cập nhật `progress.json`. Nếu AI ghi đúng file `_graded.json` trực tiếp, server cũng đọc lại ở lần cập nhật lịch sử tiếp theo. Không sửa file đề/bài làm để nhập điểm.

## Nội dung và nguồn

- 28 PDF, **557 trang ảnh**, cùng các lab tương ứng trên máy.
- **196 mục kiến thức** và **100 bài tập định lượng giả định**, được chuyển thành 1.000 nhiệm vụ nhận biết, áp dụng, phản biện, giải thích, kiểm chứng và thiết kế. Cùng một mục có thể được hỏi ở nhiều hình thức; 1.000 câu không đồng nghĩa 1.000 khái niệm độc lập.
- Đúng 450 `mcq_single`, 150 `mcq_multi`, 220 `short_answer`, 180 `essay_case`; đúng phân bổ từng ngày trong PLAN, năm loại nội dung và ba độ khó.
- Mỗi câu liên kết đến mục KB, trang PDF vật lý và file lab có thật. Câu thiết kế còn dẫn mục liên quan thứ hai.
- Bài toán định lượng ghi rõ **giả định**, không trình bày dữ kiện bài tập là kết quả benchmark của người học. Giá/thông số thị trường trong slide là thông tin lịch sử của tài liệu, không phải báo giá hiện tại.
- Ghi chú khác trọng tâm giữa slide và lab ở Day03, 04, 05, 09, 12, 15, 26. Đặc biệt không biến lab game Day12 thành lab cloud hoặc slide Multi-Agent Day09 thành slide Evaluation.

Nội dung tổng hợp là tài liệu ôn tập, không phải bản chép nguyên văn toàn bộ slide. Validator kiểm được cấu trúc, số lượng, đường dẫn, trang, anchor và trùng văn bản; việc đường dẫn hợp lệ không tự chứng minh từng câu đã được giảng viên duyệt hoặc mọi chi tiết trong 557 trang đều có câu hỏi riêng.

Với cơ cấu 5 tự luận/đề, cần ít nhất **36 đề** mới có thể gặp đủ 180 câu tự luận. Không cam kết 20 đề phủ hết 1.000 câu. Kiểm thử 20 đề liên tiếp với lịch sử giả lập đã trả lời đúng gặp **886 câu khác nhau**; con số thực tế phụ thuộc lịch sử và lựa chọn ngẫu nhiên.

## Kiểm tra và tái tạo

```powershell
python scripts/validate_bank.py
python -m unittest discover -s tests -v
```

Server và validator dùng thư viện chuẩn. Tái kiểm kê/render PDF cần `PyMuPDF` đã có trên máy:

```powershell
python scripts/extract_sources.py
python scripts/extract_sources.py --render
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/ocr_slides.ps1
python scripts/build_content.py
python scripts/validate_bank.py
```

OCR Windows là công cụ hỗ trợ đọc ảnh; bản trên máy chỉ có recognizer tiếng Anh nên có lỗi dấu tiếng Việt. PDF gốc và lab vẫn là nguồn đối chiếu. Các bản render/OCR nằm trong `.agents/slides/`, không cần để chạy web. Trước khi tái tạo ngân hàng sau thay đổi biên soạn, sao lưu `questions/` và `submissions/`; bài làm cũ giữ snapshot câu hỏi nhưng tiến độ theo ID có thể không tương đương nếu nội dung/ID đổi.

Tests dùng thư mục tạm riêng, không ghi bài thử vào `submissions/` của người học. Bài và screenshot kiểm thử browser nằm trong `.agents/`, không tính vào lịch sử học thật.

## Dữ liệu cần giữ

Sao lưu **`submissions/`** để giữ toàn bộ bài, bản nháp, điểm chấm và lịch sử. `progress.json` có thể tái dựng từ các bài đã nộp; các file attempt và graded là hồ sơ gốc cần giữ.

Ứng dụng chỉ bind `127.0.0.1`. Không đưa bài làm, credential, hướng dẫn Codex hoặc `.agents/` lên Git. Các ghi chú và kế hoạch nội bộ được loại trừ cục bộ qua `.git/info/exclude`; bài làm và cache được loại trừ bằng `.gitignore`.
