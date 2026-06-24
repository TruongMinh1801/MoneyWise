def generate_financial_advice(category, amount):
    """
    Hàm tư vấn tài chính dựa trên danh mục chi tiêu.
    Không cần load file .pt, chỉ cần logic điều kiện đơn giản.
    """
    
    # Định nghĩa các lời khuyên chuyên sâu cho từng danh mục
    advices = {
        "Ăn uống": (
            "👉 Bạn đang chi tiêu khá nhiều cho Ăn uống. "
            "Gợi ý: Hãy thử lập kế hoạch nấu ăn tại nhà (meal prep) vào cuối tuần. "
            "Việc chuẩn bị trước nguyên liệu giúp tiết kiệm đến 30% chi phí ăn ngoài!"
        ),
        "Học tập": (
            "👉 Đầu tư cho Học tập là rất tốt, nhưng hãy tối ưu hóa nó. "
            "Gợi ý: Hãy tìm mua sách cũ, dùng tài liệu điện tử hoặc tận dụng các khóa học miễn phí trên Coursera/EdX "
            "thay vì mua quá nhiều giáo trình đắt đỏ."
        ),
        "Giải trí": (
            "👉 Ngân sách Giải trí của bạn đang cao. "
            "Gợi ý: Hãy thử các hoạt động giải trí miễn phí như chạy bộ, học nhạc cụ qua YouTube, "
            "hoặc xem phim tại các thư viện công cộng thay vì ra rạp thường xuyên."
        ),
        "Cá nhân": (
            "👉 Bạn đang chi tiêu nhiều cho các khoản Cá nhân. "
            "Gợi ý: Hãy áp dụng quy tắc 50/30/20 (50% nhu cầu, 30% mong muốn, 20% tích lũy). "
            "Hãy xem xét kỹ liệu món đồ này là 'cần' hay chỉ là 'muốn' trước khi thanh toán."
        )
    }

    # Lời khuyên mặc định nếu danh mục không nằm trong danh sách trên
    default_advice = (
        f"Hệ thống ghi nhận khoản chi {amount:,.0f} VNĐ cho mục '{category}'. "
        "Hãy luôn duy trì thói quen ghi chép chi tiêu để quản lý tài chính cá nhân hiệu quả hơn mỗi ngày!"
    )

    # Trả về lời khuyên tương ứng
    return advices.get(category, default_advice)

# Giữ tên hàm cũ để khớp với main.py nếu bạn chưa kịp đổi tên
def generate_advice_from_ai(category, amount):
    return generate_financial_advice(category, amount)
