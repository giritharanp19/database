import sqlite3

# Step 1: Connect to SQLite database
conn = sqlite3.connect('library.db')
cursor = conn.cursor()

# Step 2: Create the 'books' table
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER,
    genre TEXT
)
''')

print("✅ Connected to database successfully!")

# Step 3: Functions for operations
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    year = int(input("Enter year of publication: "))
    genre = input("Enter genre: ")
    cursor.execute('INSERT INTO books (title, author, year, genre) VALUES (?, ?, ?, ?)',
                   (title, author, year, genre))
    conn.commit()
    print("📚 Book added successfully!\n")

def view_books():
    cursor.execute('SELECT * FROM books')
    books = cursor.fetchall()
    if not books:
        print("⚠️ No books found.")
    else:
        print("\n📖 Books in Library:")
        for book in books:
            print(book)
    print()

def search_book():
    title = input("Enter title to search: ")
    cursor.execute('SELECT * FROM books WHERE title LIKE ?', ('%' + title + '%',))
    results = cursor.fetchall()
    if not results:
        print("❌ No matching books found.")
    else:
        print("\n🔍 Search Results:")
        for row in results:
            print(row)
    print()

def update_book():
    book_id = int(input("Enter book ID to update: "))
    new_title = input("Enter new title: ")
    new_author = input("Enter new author: ")
    new_year = int(input("Enter new year: "))
    new_genre = input("Enter new genre: ")
    cursor.execute('''
        UPDATE books 
        SET title=?, author=?, year=?, genre=?
        WHERE book_id=?
    ''', (new_title, new_author, new_year, new_genre, book_id))
    conn.commit()
    print("✏️ Book updated successfully!\n")

def delete_book():
    book_id = int(input("Enter book ID to delete: "))
    cursor.execute('DELETE FROM books WHERE book_id=?', (book_id,))
    conn.commit()
    print("❌ Book deleted successfully!\n")

# Step 4: Menu-driven program
while True:
    print("====== 📚 LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        search_book()
    elif choice == '4':
        update_book()
    elif choice == '5':
        delete_book()
    elif choice == '6':
        print("🔒 Exiting... Goodbye!")
        break
    else:
        print("⚠️ Invalid choice! Please enter 1-6.\n")

# Step 5: Close connection
conn.close()
