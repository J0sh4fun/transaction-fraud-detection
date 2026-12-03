# Phần báo cáo và kiểm chứng tái lập · Chặng 6, mục 6.3 (TV3)

Ngày kiểm tra: 03/12/2026. Phần TV3 đã hoàn thiện để TV4 kiểm tra chéo; chưa ghi nhận nghiệm thu của TV4.

## Phạm vi bàn giao

- [Chương 2](../report/chapters/02-background.tex): đối chứng số tiền, ba thuật toán, chiều điểm Isolation Forest, đánh giá theo ngân sách và giới hạn khi so sánh A/A+B có chọn tham số riêng.
- [Chương 4](../report/chapters/04-methodology.tex): tiền xử lý, phòng rò rỉ, 24 ứng viên validation, chọn 12 cấu hình, quy tắc hòa, refit 120 ngày, xếp hạng và chỉ số Top K theo ngày. Mô tả rõ nhãn huấn luyện và early stopping nội bộ của HistGradientBoosting.
- [Phụ lục](../report/chapters/appendices.tex): 12 cấu hình khóa, commit chạy mô hình `2297c52`, môi trường, checksum, lệnh tái lập từ điểm đã lưu, bước so sánh CSV và ví dụ Top K trên ngày đầu của từng nguồn.
- [Tài liệu tham khảo](../report/references.bib): nguồn thuật toán và tài liệu chính thức cho cách xử lý giá trị thiếu, early stopping của HistGradientBoosting.

## Nhật ký tái lập kết quả từ điểm đã lưu

Chạy từ gốc repository:

```powershell
python scripts/evaluate_test_stage5.py --output-dir report/build/check
```

Đã thực thi trực tiếp khối lệnh đánh giá và so sánh PowerShell được in trong phụ lục. Lệnh đánh giá kết thúc với mã 0, xác nhận 12 tệp điểm trên 63 ngày mỗi nguồn. Kiểm tra SHA-256 của hai nguồn dữ liệu và 12 tệp điểm thành công; tổng cộng 4.610.310 dự đoán, không thiếu, không trùng mã và không có điểm NaN/vô cực.

Sau khi chuẩn hóa CRLF thành LF, hai phép so sánh trả về:

```text
MATCH: test_results_stage5.csv
MATCH: test_weekly_stage5.csv
```

Bảng tổng hợp có 14 dòng; bảng theo tuần có 126 dòng. Đầu ra tái tạo nằm trong `report/build/check/` (được bỏ qua bởi Git).

| Cấu hình đứng đầu tại K = 50 | TP@50 | Ca/ngày | TP@100 − TP@50 |
|---|---:|---:|---:|
| Handbook · HistGradientBoosting A+B | 1.515 | 24,05 | 156 |
| Sparkov · HistGradientBoosting A | 566 | 8,98 | 82 |

Ngày Handbook `2018-07-30` có 9.648 giao dịch, 90 ca gian lận; mô hình đứng đầu tìm được 9/21/27/29 ca ở K = 10/25/50/100. Hai mã `1153655` và `1157950` cùng điểm `0.117824`, được xếp lần lượt hạng 49 và 50 theo thứ tự mã số tăng dần.

Ngày Sparkov `2019-05-02` có 1.752 giao dịch, 14 ca gian lận; mô hình đứng đầu tìm được 8/9/12/13 ca ở bốn ngân sách. Mã hạng 50 là `ceaae3d848c7e94c4f10f00dcf0df123`, điểm `0.04466`.

## Kiểm tra bản dựng

```powershell
.\report\build.ps1
```

Đã dựng thành công PDF tại `report/build/bao-cao.pdf` bằng Tectonic. Log không còn cảnh báo overfull/underfull box hoặc tham chiếu, trích dẫn chưa giải quyết. Đã render và xem các trang Chương 2, Chương 4, tài liệu tham khảo và Phụ lục A/B để kiểm tra bảng, công thức, checksum và dòng lệnh.

Phần TV3 không còn `draftnote`. Bản tổng vẫn có ghi chú biên tập của các phần khác; TV4 cần hoàn tất tích hợp trước khi dùng `-Final`. Không huấn luyện lại mô hình và không thay đổi dữ liệu hay điểm đã bàn giao trong lượt kiểm chứng này.
