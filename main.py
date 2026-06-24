import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from modules.logger import Logger
from modules.analyzer import Analyzer
from modules.notifier import Notifier
from modules.medium import generate_advice_from_ai
from datetime import datetime

class MoneyWiseApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.logger = Logger()
        self.analyzer = Analyzer()
        self.notifier = Notifier()

        self.subcategories = {
            "Cá nhân": ["Quần áo", "Mối quan hệ", "Sức khỏe", "Khác"],
            "Ăn uống": ["Bữa chính", "Ăn vặt", "Đồ uống"],
            "Học tập": ["Sách vở", "Học phí", "Dụng cụ"],
            "Giải trí": ["Xem phim", "Trò chơi", "Du lịch"]
        }

        self.title("MoneyWise - Quản Lý Tài Chính Học Sinh")
        self.geometry("1200x750")
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Cột Sidebar (Menu Trái)
        self.sidebar = ctk.CTkFrame(self, width=300, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        self.logo_label = ctk.CTkLabel(self.sidebar, text="MONEYWISE", font=ctk.CTkFont(size=24, weight="bold"))
        self.logo_label.pack(pady=25)

        self.amount_entry = ctk.CTkEntry(self.sidebar, placeholder_text="Số tiền (VNĐ)")
        self.amount_entry.pack(pady=10, padx=20, fill="x")

        self.category_opt = ctk.CTkOptionMenu(self.sidebar, values=list(self.subcategories.keys()), command=self.update_subcategory_menu)
        self.category_opt.pack(pady=10, padx=20, fill="x")

        self.sub_label = ctk.CTkLabel(self.sidebar, text="Chi tiết danh mục:", font=ctk.CTkFont(size=12))
        self.sub_label.pack(pady=(5, 0), padx=20, anchor="w")

        self.subcategory_opt = ctk.CTkOptionMenu(self.sidebar, values=self.subcategories["Cá nhân"])
        self.subcategory_opt.pack(pady=5, padx=20, fill="x")

        self.desc_entry = ctk.CTkEntry(self.sidebar, placeholder_text="Mô tả chi tiêu")
        self.desc_entry.pack(pady=10, padx=20, fill="x")

        self.add_button = ctk.CTkButton(self.sidebar, text="Thêm Chi Tiêu", command=self.add_expense)
        self.add_button.pack(pady=15, padx=20, fill="x")

        self.budget_title = ctk.CTkLabel(self.sidebar, text="Thay đổi ngân sách tổng tháng:", font=ctk.CTkFont(size=12, weight="bold"))
        self.budget_title.pack(pady=(20, 0), padx=20, anchor="w")

        self.budget_entry = ctk.CTkEntry(self.sidebar, placeholder_text="Hạn mức mới (VNĐ)")
        self.budget_entry.pack(pady=5, padx=20, fill="x")

        self.update_budget_btn = ctk.CTkButton(self.sidebar, text="Cập Nhật Ngân Sách", fg_color="#2b2b2b", hover_color="#1a1a1a", command=self.change_budget)
        self.update_budget_btn.pack(pady=10, padx=20, fill="x")

        # Cột Dashboard (Bảng điều khiển phải)
        self.dashboard = ctk.CTkFrame(self)
        self.dashboard.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.top_info_frame = ctk.CTkFrame(self.dashboard, fg_color="transparent")
        self.top_info_frame.pack(fill="x", pady=15, padx=20)

        current_month_str = datetime.now().strftime("%m/%Y")
        self.month_label = ctk.CTkLabel(self.top_info_frame, text=f"Tháng hiện tại: {current_month_str} (Hệ thống tự động reset đầu tháng)", font=ctk.CTkFont(size=14, slant="italic"))
        self.month_label.pack(anchor="w")

        self.stats_label = ctk.CTkLabel(self.top_info_frame, text="TỔNG CHI TIÊU: 0 VNĐ", font=ctk.CTkFont(size=20, weight="bold"))
        self.stats_label.pack(pady=5, anchor="w")

        self.budget_label = ctk.CTkLabel(self.top_info_frame, text="HẠN MỨC NGÂN SÁCH: 0 VNĐ", font=ctk.CTkFont(size=16, weight="bold"), text_color="green")
        self.budget_label.pack(pady=5, anchor="w")

        self.progress_label = ctk.CTkLabel(self.top_info_frame, text="Tiến độ ngân sách: 0%", font=ctk.CTkFont(size=13, weight="bold"))
        self.progress_label.pack(pady=(5, 2), anchor="w")

        self.progress_bar = ctk.CTkProgressBar(self.top_info_frame, width=500, height=15)
        self.progress_bar.pack(pady=5, anchor="w")
        self.progress_bar.set(0)

        self.alert_label = ctk.CTkLabel(self.top_info_frame, text="Trạng thái hệ thống: An toàn", font=ctk.CTkFont(size=14, weight="bold"), text_color="green")
        self.alert_label.pack(pady=5, anchor="w")

        self.over_budget_label = ctk.CTkLabel(self.top_info_frame, text="", font=ctk.CTkFont(size=14, weight="bold"))
        self.over_budget_label.pack(pady=5, anchor="w")

        # Khung chứa lời khuyên từ file AI
        self.tip_frame = ctk.CTkFrame(self.dashboard, fg_color="#eef2f7", corner_radius=8)
        self.tip_frame.pack(fill="x", padx=20, pady=10)
        
        self.tip_title = ctk.CTkLabel(self.tip_frame, text="TƯ VẤN TÀI CHÍNH TỪ AI OFFLINE:", font=ctk.CTkFont(size=12, weight="bold"), text_color="#1a1a1a")
        self.tip_title.pack(anchor="w", padx=15, pady=(8, 2))
        
        self.tip_content = ctk.CTkLabel(self.tip_frame, text="Đang chờ dữ liệu chi tiêu để AI phân tích...", font=ctk.CTkFont(size=13), text_color="#333333", wraplength=750, justify="left")
        self.tip_content.pack(anchor="w", padx=15, pady=(2, 8))

        self.chart_frame = ctk.CTkFrame(self.dashboard, fg_color="transparent")
        self.chart_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.update_ui()

    def update_subcategory_menu(self, selected_category):
        new_values = self.subcategories.get(selected_category, ["Khác"])
        self.subcategory_opt.configure(values=new_values)
        self.subcategory_opt.set(new_values[0])

    def add_expense(self):
        amount = self.amount_entry.get()
        category = self.category_opt.get()
        subcategory = self.subcategory_opt.get()
        desc = self.desc_entry.get()

        if amount:
            self.logger.log_expense(category, subcategory, amount, desc)
            self.amount_entry.delete(0, 'end')
            self.desc_entry.delete(0, 'end')
            self.update_ui()

    def change_budget(self):
        new_limit = self.budget_entry.get()
        if new_limit:
            self.notifier.update_budget("Total", new_limit)
            self.budget_entry.delete(0, 'end')
            self.update_ui()

    def update_ui(self):
        current_month = datetime.now().month
        current_year = datetime.now().year
        
        all_data = self.analyzer._read_data()
        
        # Chỉ lấy dữ liệu của tháng/năm hiện tại để vẽ biểu đồ và tính tổng
        current_month_data = [
            item for item in all_data 
            if item['Date'].month == current_month and item['Date'].year == current_year
        ]
        
        total = sum(item['Amount'] for item in current_month_data)
        self.stats_label.configure(text=f"TỔNG CHI TIÊU: {total:,.0f} VNĐ")
        
        budgets = self.notifier.load_budgets()
        total_budget = float(budgets.get("Total", 500000))
        self.budget_label.configure(text=f"HẠN MỨC NGÂN SÁCH: {total_budget:,.0f} VNĐ")

        if total_budget > 0:
            percentage = total / total_budget
        else:
            percentage = 0.0

        self.progress_label.configure(text=f"Tiến độ ngân sách: {min(percentage * 100, 100):.1f}%")
        self.progress_bar.set(min(percentage, 1.0))

        # Hiển thị màu sắc và cảnh báo thâm hụt
        if percentage >= 1.0:
            over_amount = total - total_budget
            self.alert_label.configure(text="CẢNH BÁO: Bạn đã vượt quá giới hạn chi tiêu của tháng này!", text_color="red")
            self.over_budget_label.configure(text=f"⚠️ Vượt quá hạn mức: {over_amount:,.0f} VNĐ", text_color="red")
            self.budget_label.configure(text_color="red")
            self.progress_bar.configure(progress_color="red")
        elif percentage >= 0.8:
            self.alert_label.configure(text="CẢNH BÁO: Chi tiêu đã chạm mức nguy hiểm (vượt quá 80% hạn mức)!", text_color="orange")
            self.over_budget_label.configure(text="", text_color="orange")
            self.budget_label.configure(text_color="orange")
            self.progress_bar.configure(progress_color="orange")
        else:
            self.alert_label.configure(text="Trạng thái hệ thống: Ngân sách an toàn", text_color="green")
            self.over_budget_label.configure(text="")
            self.budget_label.configure(text_color="green")
            self.progress_bar.configure(progress_color="green")

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        by_category = {}
        for item in current_month_data:
            cat = item['Category']
            by_category[cat] = by_category.get(cat, 0.0) + item['Amount']

        if by_category:
            # Lấy danh mục tiêu nhiều tiền nhất để AI phân tích
            highest_category = max(by_category, key=by_category.get)
            highest_amount = by_category[highest_category]
            
            try:
                # Gửi thông tin sang module AI để sinh lời khuyên
                advice_text = generate_advice_from_ai(highest_category, highest_amount)
            except Exception as e:
                advice_text = f"Hệ thống ghi nhận bạn tiêu nhiều nhất vào '{highest_category}'. Đang gặp lỗi khi kết nối với AI Model: {e}"
            
            labels = list(by_category.keys())
            sizes = list(by_category.values())

            fig, ax = plt.subplots(figsize=(5, 3.5), dpi=100)
            ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
            ax.set_title("Biểu đồ chi tiêu tháng này")

            canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        else:
            advice_text = "Chào mừng bạn! Hãy bắt đầu ghi chép chi tiêu để AI đọc dữ liệu và đưa ra tư vấn."

        self.tip_content.configure(text=advice_text)

if __name__ == "__main__":
    app = MoneyWiseApp()
    app.mainloop()
