import sqlite3

def get_user_details():
    user_id_input = input("Enter User ID: ")
    try:
        user_id = int(user_id_input)
    except ValueError:
        raise ValueError("User ID must be an integer")
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    print(cursor.fetchone())
    conn.close()

if __name__ == "__main__":
    get_user_details()