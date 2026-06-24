import csv
import os
from datetime import datetime, timedelta

class Analyzer:
    def __init__(self, file_path='data/spending.csv'):
        self.file_path = file_path

    def _read_data(self):
        if not os.path.exists(self.file_path):
            return []
        
        data = []
        with open(self.file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    row['Amount'] = float(row['Amount'])
                    row['Date'] = datetime.strptime(row['Date'], "%Y-%m-%d %H:%M:%S")
                except (ValueError, TypeError):
                    continue
                data.append(row)
        return data

    def get_total_spending(self, days=None):
        data = self._read_data()
        if not days:
            return sum(item['Amount'] for item in data)
        
        cutoff_date = datetime.now() - timedelta(days=days)
        return sum(item['Amount'] for item in data if item['Date'] >= cutoff_date)

    def get_spending_by_category(self, days=None):
        data = self._read_data()
        if days:
            cutoff_date = datetime.now() - timedelta(days=days)
            data = [item for item in data if item['Date'] >= cutoff_date]

        summary = {}
        for item in data:
            cat = item['Category']
            summary[cat] = summary.get(cat, 0.0) + item['Amount']
        return summary

    def get_highest_spending_day(self):
        data = self._read_data()
        if not data:
            return None, 0

        daily_summary = {}
        for item in data:
            date_str = item['Date'].strftime("%Y-%m-%d")
            daily_summary[date_str] = daily_summary.get(date_str, 0.0) + item['Amount']
        
        if not daily_summary:
            return None, 0
            
        peak_date = max(daily_summary, key=daily_summary.get)
        return peak_date, daily_summary[peak_date]

    def predict_monthly_spending(self):
        data = self._read_data()
        if not data:
            return 0.0

        data.sort(key=lambda x: x['Date'])
        start_date = data[0]['Date']
        end_date = datetime.now()
        
        total_days = max((end_date - start_date).days + 1, 1)
        total_spent = sum(item['Amount'] for item in data)
        
        daily_average = total_spent / total_days
        return daily_average * 30

    def get_category_percentages(self):
        total = self.get_total_spending()
        if total == 0:
            return {}
        
        by_category = self.get_spending_by_category()
        percentages = {cat: (amt / total) * 100 for cat, amt in by_category.items()}
        return percentages
