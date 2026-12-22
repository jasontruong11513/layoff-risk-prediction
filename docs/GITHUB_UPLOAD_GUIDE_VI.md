# Hướng dẫn sử dụng full cleaned data và upload GitHub

Mày đã có đủ **12 file trong `Project/data_clean`** trên OneDrive. **Không cần tạo sample, nén ZIP, giải nén hay copy data**.

## 1. Đặt GitHub repository ngay bên cạnh thư mục data_clean

```text
Project/
├── data_clean/                # 12 file hiện tại của mày, KHÔNG đổi gì
└── layoff-risk-prediction/    # Giải nén gói portfolio mới vào đây
```

Script sẽ tự tìm `../data_clean/`. **Data thật dùng để chạy là toàn bộ `tabular_labeled.csv`, không phải sample**. Task 4 notebook tìm cả 3 file: `tabular_labeled.csv`, `text_labeled.parquet`, `labels_quarterly.csv`.

## 2. Chạy thử trên Windows

Mở PowerShell bên trong thư mục `layoff-risk-prediction`:

```powershell
python -m pip install -r requirements.txt
python scripts/check_cleaned_data.py
python scripts/train_financial_baseline.py
```

Đây là một Random Forest baseline 36 features dùng full dataset. Nó **không phải model 58 features được tune của nhóm**, nên AUC có thể khác 0.791. Task 4 CNN/BiLSTM nằm trong `notebooks/02_text_cnn_bilstm_task4.ipynb`; nếu chạy lại sẽ tốn thời gian huấn luyện.

## 3. Đăng GitHub

- Chỉ upload thư mục `layoff-risk-prediction` (code, notebook, plots, docs); **không upload `data_clean/`** nếu chưa rõ quyền phân phối lại transcripts hoặc chưa có sự đồng ý của nhóm.
- Tạo repository private tên `layoff-risk-prediction` trước. Kiểm tra nội dung và xin phép team rồi mới public.
- Nếu đã tạo repository trống, mở Git Bash/terminal trong thư mục repo và chạy:

```bash
git init
git add .
git commit -m "Initial team research portfolio"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/layoff-risk-prediction.git
git push -u origin main
```

- Thay `YOUR_USERNAME` bằng GitHub username của mày; không chia sẻ mật khẩu/token trong chat.
- File `.gitignore` sẽ chặn data folder/Parquet/checkpoints nếu có thêm trong repo. Nếu `data_clean/` nằm bên cạnh repo thì Git vốn không nhìn thấy nó.

## 4. Minh bạch trên CV

Đây là group project. Mày phụ trách CNN và BiLSTM trên earnings-call transcripts. Notebook toàn nhóm là kết quả tập thể; hãy ghi rõ scope cá nhân trong README và CV.
