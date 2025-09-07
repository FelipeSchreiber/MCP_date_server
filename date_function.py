from datetime import datetime

class CurrentDateFunction:
    def get_current_date(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")