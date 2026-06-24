# MoneyWise - Ứng Dụng Quản Lý Tài Chính Thông Minh Cho Học Sinh

MoneyWise là một ứng dụng máy tính được phát triển bằng ngôn ngữ lập trình Python, ra đời với mục tiêu hỗ trợ học sinh bậc THCS và THPT hình thành tư duy tài chính đúng đắn, rèn luyện kỹ năng quản lý tiền bạc và kiểm soát chi tiêu cá nhân một cách khoa học, hiệu quả.

Dự án tích hợp giao diện người dùng hiện đại, thuật toán phân tích hành vi và hệ thống cảnh báo thông minh theo thời gian thực nhằm hướng tới một lối sống tiêu dùng bền vững.

---

## Các Tính Năng Cốt Lõi

* **Ghi chép thu chi tối giản:** Giao diện trực quan giúp nhập số tiền, danh mục (Ăn uống, Học tập, Giải trí...) và mô tả chỉ trong vài giây.
* **Biểu đồ hình quạt (Pie Chart) trực quan:** Tự động tính toán tỷ lệ phần trăm và vẽ biểu đồ phân bổ cấu trúc chi tiêu theo thời gian thực.
* **Thuật toán phân tích nâng cao:** Hỗ trợ tính tổng chi tiêu, lọc dữ liệu theo dòng thời gian và tìm kiếm ngày có biến động chi tiêu cao nhất.
* **Dự báo chi tiêu thông minh:** Phân tích dữ liệu lịch sử để dự đoán tổng mức tiêu dùng vào cuối tháng, giúp học sinh chủ động điều chỉnh hành vi.
* **Hệ thống cảnh báo hạn mức (Notifier):** Tự động đưa ra cảnh báo ở các mức độ khi danh mục chi tiêu chạm ngưỡng 80% hoặc vượt quá 100% ngân sách đề ra.

---

## Cấu Trúc Thư Mục Dự Án

```text
MoneyWise_Project/
├── main.py              
├── assets/              
├── data/                
│   ├── spending.csv     
│   └── budget.json      
├── modules/             
│   ├── analyzer.py      
│   ├── logger.py        
│   └── notifier.py      
├── requirements.txt     
└── README.md