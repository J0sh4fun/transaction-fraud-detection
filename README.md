# Transaction Fraud Detection

Dự án xếp hạng giao dịch theo rủi ro gian lận với ngân sách **50 lượt rà soát mỗi ngày** trên hai bộ dữ liệu mô phỏng Fraud Detection Handbook và Sparkov. Mục tiêu là phát hiện nhiều ca gian lận nhất trong danh sách được rà soát.

## Chạy notebook demo

Từ thư mục gốc của repo, dùng Python 3.11 trở lên và PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install jupyterlab ipykernel
.\.venv\Scripts\jupyter-lab.exe notebooks\demo_top50_offline.ipynb
```

Nếu dùng VS Code, mở [notebook demo](notebooks/demo_top50_offline.ipynb), chọn kernel `.venv\Scripts\python.exe` và bấm **Run All**. Sau khi cài thư viện, demo chạy ngoại tuyến bằng dữ liệu chuẩn hóa và điểm test đã lưu trong repo.

| Tham số | Cách dùng |
|---|---|
| `DATASET` | Chọn `"Handbook"` hoặc `"Sparkov"`. |
| `TEST_DATE` | Nhập ngày test dạng `"YYYY-MM-DD"` hoặc giữ `None` để dùng ngày đầu tiên. |
| `METHOD` | Chọn `"model"`, `"baseline"` hoặc `"both"` để so sánh trên cùng ngày. |
| `TOP_K` | Giữ `50` để chạy theo ngân sách chính của dự án. |

Với `METHOD = "both"`, ngày test đầu tiên của Handbook cho **27 ca với mô hình và 26 ca với đối chứng**. Sparkov cho **12 ca với mô hình và 9 ca với đối chứng**. Mỗi phương pháp hiển thị danh sách 50 giao dịch cùng nhãn đối chiếu.

## Thiết kế thực nghiệm

- Mỗi bộ dữ liệu gồm 183 ngày liên tiếp, chia theo thời gian thành **90 ngày train, 30 ngày validation và 63 ngày test**. Cấu hình được chọn trên validation rồi huấn luyện lại trên 120 ngày đầu.
- So sánh **Isolation Forest**, **Logistic Regression** và **HistGradientBoosting** với đối chứng xếp giảm dần theo số tiền. Bộ **A** dùng số tiền biến đổi log và đặc trưng thời gian. Bộ **A+B** bổ sung lịch sử của cùng khách hàng hoặc thẻ, tính từ các giao dịch xảy ra trước giao dịch đang chấm.
- Top K được chọn riêng từng ngày tại K = 10, 25, 50 và 100. Khi bằng điểm, mã giao dịch tăng dần quyết định thứ hạng. Chỉ số chính là số ca phát hiện trung bình mỗi ngày, Precision@50 và Recall@50.

## Kết quả test ở Top 50

| Bộ dữ liệu | Cấu hình đứng đầu | Ca phát hiện trong 63 ngày | Ca/ngày | Precision@50 | Recall@50 | Ca thêm khi tăng lên Top 100 |
|---|---|---:|---:|---:|---:|---:|
| Handbook | HistGradientBoosting A+B | 1.515 | 24,05 | 48,10% | 28,12% | 156 |
| Sparkov | HistGradientBoosting A | 566 | 8,98 | 17,97% | 73,41% | 82 |

Ở cùng ngân sách Top 50, hai cấu hình đứng đầu phát hiện nhiều hơn đối chứng lần lượt **258 ca** và **129 ca**. Thêm lịch sử vào HistGradientBoosting cho thêm 275 ca trên Handbook và giảm 3 ca trên Sparkov trong 63 ngày. Kết quả phản ánh hai bộ dữ liệu mô phỏng. [Bảng kết quả 14 dòng](data/test_results_stage5.csv) · [Phân tích chặng 5](docs/evaluation-stage-5.md)

## Tái lập và tài liệu

Để tạo lại bảng kết quả và biểu đồ tuần từ các tệp điểm đã lưu, chạy từ thư mục gốc.

```powershell
.\.venv\Scripts\python.exe -m pip install "matplotlib>=3.7"
.\.venv\Scripts\python.exe scripts\evaluate_test_stage5.py --output-dir report\build\check
```

Đối chiếu hai CSV sinh ra với [bảng kết quả test](data/test_results_stage5.csv) và [số liệu theo tuần](data/test_weekly_stage5.csv).

- **Chuẩn bị dữ liệu gốc** · [Handbook](docs/handbook-stage-2.md) và [Sparkov](docs/sparkov-stage-2.md).
- **Huấn luyện và chấm test** · [Cấu hình khóa và lệnh chạy](docs/ml-stage-4.md), [nhật ký test](docs/ml-stage-5.md) và [thư viện huấn luyện](requirements.txt).
- **Báo cáo** · [Mã nguồn LaTeX và hướng dẫn biên dịch](report/README.md).
