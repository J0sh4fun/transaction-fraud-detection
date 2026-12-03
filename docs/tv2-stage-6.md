# Chặng 6 · Bàn giao TV2 và kiểm tra mục 6.1

## Mục 6.1 · Kiểm tra phần báo cáo của TV1

**Kết quả: phần báo cáo đạt.** [Chương 1](../report/chapters/01-introduction.tex) mô tả đúng bài toán xếp hạng theo ngày và ngân sách 50 cảnh báo. [Chương 3](../report/chapters/03-data.tex) có sơ đồ chia 90/30/63 ngày và ví dụ tính đặc trưng lịch sử.

- Đối chiếu dữ liệu chuẩn hóa với hai kho dữ liệu nguồn có mã SHA-256 cố định. Handbook khớp 1.754.155 giao dịch và 14.681 ca gian lận; Sparkov khớp 405.254 giao dịch và 2.679 ca. Ngày, số giao dịch và số nhãn gian lận của từng tập khớp bảng Chương 3.
- Đối chiếu năm đặc trưng A và năm đặc trưng lịch sử B với mã thực tế. Ví dụ trong Chương 3 cho kết quả \(3, 4, 1800, 3, 0\) theo thứ tự số giao dịch trong 1 giờ, 24 giờ, số giây từ lần trước, tỷ lệ so với trung vị 7 ngày và cờ thiếu lịch sử.
- Chạy lại kiểm tra lịch sử tại ranh giới chia tập, giao dịch cùng thời điểm và giao dịch tương lai. Kiểm tra đầu vào Handbook cũng xác nhận nhãn và mã kịch bản không lọt vào mô hình.
- Slide tương ứng do TV1 bàn giao vẫn cần kiểm tra trước khi ghi nhận đạt toàn bộ mục 6.1.

Lệnh đối chiếu chạy ở gốc repo với hai tệp dữ liệu nguồn đặt trong thư mục cha:

```powershell
python -B scripts/check_stage2_features.py
python -B scripts/audit_handbook_stage4.py ../handbook-source.tar.gz
python -B scripts/audit_sparkov_stage4.py ../sparkov-source.zip
```

## Mục 6.2 · Phần báo cáo của TV2

[Chương 6](../report/chapters/06-discussion.tex) tổng hợp **sáu ca điển hình** từ [Handbook](handbook-stage-5.md#ba-ca-điển-hình) và [Sparkov](../data/sparkov_stage5_cases.csv). Đã đối chiếu mã, ngày và nhãn với giao dịch chuẩn hóa rồi tính lại thứ hạng A và A+B từ các bảng điểm HistGradientBoosting theo đúng quy tắc top 50 từng ngày.

Kết luận từ [bảng 14 dòng của TV4](../data/test_results_stage5.csv) khớp [bảng so sánh ở mục 5.2](../data/sparkov_stage5_comparison.csv). Với HistGradientBoosting, chuyển từ A sang A+B cho thêm 275 ca trên Handbook và giảm 3 ca trên Sparkov trong 63 ngày. Báo cáo nêu tỷ lệ giao dịch được rà soát ở mỗi nguồn, khác biệt cấu hình và giới hạn khi diễn giải kết quả trên dữ liệu mô phỏng.

Phần báo cáo và bảng ca đã sẵn sàng để TV1 đối chiếu. Slide minh họa vẫn là đầu ra còn lại của mục 6.2.
