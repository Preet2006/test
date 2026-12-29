import sqlite3

def get_user_details():
    # Prompt the user for an ID; keep the prompt unchanged to preserve UI
    user_id = input("Enter User ID: ")
    # Use a parameterised query to avoid SQL injection. SQLite uses '?' as the placeholder.
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # Defensive: ensure the ID is treated as a literal value, not code
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))
    # Preserve original behaviour: print the first matching row (or None)
    print(cursor.fetchone())
    # Clean up resources
    cursor.close()
    conn.close()

if __name__ == "__main__":
    get_user_details()
