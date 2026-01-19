from database import get_connection
from utils import hash_password

class AuthManager:
    @staticmethod
    def register(username, password):
        conn = get_connection()
        cursor = conn.cursor()
        p_hash, salt = hash_password(password)
        try:
            cursor.execute("INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)",
                           (username, p_hash, salt))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

    @staticmethod
    def login(username, password):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, password_hash, salt FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()

        if user:
            check_hash, _ = hash_password(password, user['salt'])
            if check_hash == user['password_hash']:
                return user['id']
        return None