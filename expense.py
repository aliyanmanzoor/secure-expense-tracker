from database import get_connection

class Expense:
    def __init__(self, user_id, date, category, amount, description):
        self.user_id = user_id
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description

    def save(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO expenses (user_id, date, category, amount, description) VALUES (?, ?, ?, ?, ?)",
                       (self.user_id, self.date, self.category, self.amount, self.description))
        conn.commit()
        conn.close()

    @staticmethod
    def get_by_user(user_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM expenses WHERE user_id = ?", (user_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows