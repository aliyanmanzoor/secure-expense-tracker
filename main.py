import auth
import expense
import analytics
import anomaly_detection
import database
from utils import validate_amount

def main():
    database.initialize_db()
    print("--- SECURE EXPENSE TRACKER ---")
    
    user_id = None
    while not user_id:
        choice = input("\n1. Login\n2. Register\n3. Exit\nSelect: ")
        if choice == '1':
            user_id = auth.AuthManager.login(input("Username: "), input("Password: "))
            if not user_id: print("Invalid credentials!")
        elif choice == '2':
            if auth.AuthManager.register(input("New Username: "), input("New Password: ")):
                print("Registration successful! Please login.")
            else: print("Username already exists.")
        elif choice == '3': return

    while True:
        print("\n--- DASHBOARD ---")
        print("1. Add Expense\n2. Monthly Summary\n3. Category Totals\n4. Detect Anomalies\n5. Logout")
        cmd = input("Select: ")

        if cmd == '1':
            date = input("Date (YYYY-MM-DD): ")
            cat = input("Category: ")
            amt = validate_amount(input("Amount: "))
            desc = input("Description: ")
            if amt:
                expense.Expense(user_id, date, cat, amt, desc).save()
                print("Expense added!")
            else: print("Invalid amount.")

        elif cmd == '2':
            for row in analytics.get_monthly_summary(user_id):
                print(f"{row[0]}: ${row[1]:.2f}")

        elif cmd == '3':
            for row in analytics.get_category_summary(user_id):
                print(f"{row[0]}: ${row[1]:.2f}")

        elif cmd == '4':
            all_exp = expense.Expense.get_by_user(user_id)
            anomalies = anomaly_detection.detect_anomalies(all_exp)
            if anomalies:
                print("⚠️ HIGH SPENDING DETECTED:")
                for a in anomalies:
                    print(f"[{a['date']}] {a['category']}: ${a['amount']}")
            else: print("No anomalies detected.")

        elif cmd == '5': break

if __name__ == "__main__":
    main()