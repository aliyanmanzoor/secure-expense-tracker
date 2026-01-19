from database import get_connection

def get_monthly_summary(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""SELECT strftime('%Y-%m', date) as month, SUM(amount) 
                      FROM expenses WHERE user_id = ? 
                      GROUP BY month ORDER BY month DESC""", (user_id,))
    data = cursor.fatchall()
    conn.close()
    return data

def get_category_summary(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses WHERE user_id = ? GROUP BY category", (user_id,))
    data = cursor.fetchall()
    conn.close()
    return data