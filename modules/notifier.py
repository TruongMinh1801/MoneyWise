import os
import json
from modules.analyzer import Analyzer

class Notifier:
    def __init__(self, budget_file='data/budget.json', spending_file='data/spending.csv'):
        self.budget_file = budget_file
        self.analyzer = Analyzer(spending_file)
        if not os.path.exists('data'):
            os.makedirs('data')
        if not os.path.exists(self.budget_file):
            default_budget = {"Total": 500000, "Ăn uống": 200000, "Học tập": 200000, "Giải trí": 100000}
            with open(self.budget_file, 'w', encoding='utf-8') as f:
                json.dump(default_budget, f, ensure_ascii=False, indent=4)

    def load_budgets(self):
        if not os.path.exists(self.budget_file):
            return {}
        with open(self.budget_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def update_budget(self, category, amount):
        budgets = self.load_budgets()
        budgets[category] = float(amount)
        with open(self.budget_file, 'w', encoding='utf-8') as f:
            json.dump(budgets, f, ensure_ascii=False, indent=4)

    def check_budget_status(self):
        budgets = self.load_budgets()
        spending_by_cat = self.analyzer.get_spending_by_category()
        total_spending = self.analyzer.get_total_spending()
        
        alerts = []
        
        if "Total" in budgets:
            total_budget = budgets["Total"]
            if total_spending >= total_budget:
                alerts.append({"category": "Total", "status": "CRITICAL", "message": "Bạn đã cạn kiệt tổng ngân sách của tháng này!"})
            elif total_spending >= total_budget * 0.8:
                alerts.append({"category": "Total", "status": "WARNING", "message": "Cảnh báo: Tổng chi tiêu đã vượt quá 80% hạn mức!"})

        for cat, budget_amount in budgets.items():
            if cat == "Total":
                continue
            actual_spent = spending_by_cat.get(cat, 0.0)
            if actual_spent >= budget_amount:
                alerts.append({"category": cat, "status": "CRITICAL", "message": f"Danh mục '{cat}' đã vượt quá ngân sách cho phép!"})
            elif actual_spent >= budget_amount * 0.8:
                alerts.append({"category": cat, "status": "WARNING", "message": f"Danh mục '{cat}' đã tiêu hết hơn 80% hạn mức!"})
                
        return alerts