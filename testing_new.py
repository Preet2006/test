import sqlite3

def get_user_details():
    user_id = input("Enter User ID: ")
    conn = sqlite3.connect('users.db')
    try:
        cursor = conn.cursor()
        query = "SELECT * FROM users WHERE id = ?"
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()
        if result:
            print(result)
        else:
            print("No user found.")
    finally:
        conn.close()

if __name__ == "__main__":
    get_user_details()