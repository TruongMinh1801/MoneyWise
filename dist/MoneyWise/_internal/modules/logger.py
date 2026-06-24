import csv
import os
from datetime import datetime

class Logger:
    def __init__(self, file_path='data/spending.csv'):
        self.file_path = file_path
        if not os.path.exists('data'):
            os.makedirs('data')
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Category', 'Subcategory', 'Amount', 'Date', 'Description'])

    def log_expense(self, category, subcategory, amount, description):
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.file_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([category, subcategory, amount, date_str, description])

    def clear_all_data(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Category', 'Subcategory', 'Amount', 'Date', 'Description'])