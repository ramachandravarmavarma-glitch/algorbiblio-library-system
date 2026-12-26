import os
import sys

# Ensure library_book_search_sort is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db import get_db_connection, init_db, log_activity

SAMPLE_BOOKS = [
    (101, "Introduction to Algorithms", "Thomas H. Cormen", "Algorithms & Theory", 2009, "978-0262033848", "Available"),
    (102, "The Algorithm Design Manual", "Steven S. Skiena", "Algorithms & Theory", 2020, "978-3030542559", "Available"),
    (103, "Algorithms Unlocked", "Thomas H. Cormen", "Algorithms & Theory", 2013, "978-0262518802", "Issued"),
    (104, "Design Patterns: Elements of Reusable Object-Oriented Software", "Erich Gamma", "Software Engineering", 1994, "978-0201633610", "Available"),
    (105, "Clean Code: A Handbook of Agile Software Craftsmanship", "Robert C. Martin", "Software Engineering", 2008, "978-0132350884", "Available"),
    (106, "Refactoring: Improving the Design of Existing Code", "Martin Fowler", "Software Engineering", 2018, "978-0134757599", "Issued"),
    (107, "Artificial Intelligence: A Modern Approach", "Stuart Russell", "AI & Machine Learning", 2020, "978-0134610993", "Available"),
    (108, "Deep Learning", "Ian Goodfellow", "AI & Machine Learning", 2016, "978-0262035613", "Available"),
    (109, "Pattern Recognition and Machine Learning", "Christopher M. Bishop", "AI & Machine Learning", 2006, "978-0387310732", "Available"),
    (110, "Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow", "Aurélien Géron", "AI & Machine Learning", 2022, "978-1098125974", "Issued"),
    (111, "Computer Networks: A Systems Approach", "Larry L. Peterson", "Computer Systems", 2021, "978-0128182000", "Available"),
    (112, "Operating System Concepts", "Abraham Silberschatz", "Computer Systems", 2018, "978-1119456339", "Available"),
    (113, "Computer Systems: A Programmer's Perspective", "Randal E. Bryant", "Computer Systems", 2015, "978-0134092669", "Available"),
    (114, "Database System Concepts", "Abraham Silberschatz", "Databases", 2019, "978-0078022159", "Available"),
    (115, "Designing Data-Intensive Applications", "Martin Kleppmann", "Databases", 2017, "978-1449373320", "Issued"),
    (116, "Structure and Interpretation of Computer Programs", "Harold Abelson", "Algorithms & Theory", 1996, "978-0262510875", "Available"),
    (117, "The Art of Computer Programming, Vol. 1", "Donald E. Knuth", "Algorithms & Theory", 1997, "978-0201896831", "Available"),
    (118, "The Pragmatic Programmer: Your Journey to Mastery", "David Thomas", "Software Engineering", 2019, "978-0135957059", "Available"),
    (119, "Cryptography and Network Security", "William Stallings", "Cybersecurity", 2020, "978-0134444284", "Available"),
    (120, "Hacking: The Art of Exploitation", "Jon Erickson", "Cybersecurity", 2008, "978-1593271442", "Issued"),
    (121, "Concrete Mathematics: A Foundation for Computer Science", "Ronald L. Graham", "Mathematics", 1994, "978-0201558029", "Available"),
    (122, "Discrete Mathematics and Its Applications", "Kenneth H. Rosen", "Mathematics", 2019, "978-1259676512", "Available"),
    (123, "Grokking Algorithms", "Aditya Y. Bhargava", "Algorithms & Theory", 2016, "978-1617292231", "Available"),
    (124, "Reinforcement Learning: An Introduction", "Richard S. Sutton", "AI & Machine Learning", 2018, "978-0262039246", "Available")
]

def seed_database(db_path=None, force=False):
    """Seed the database with high-quality demonstration records."""
    init_db(db_path)
    conn = get_db_connection(db_path)
    try:
        cur = conn.cursor()
        count = cur.execute("SELECT COUNT(*) FROM books").fetchone()[0]

        if count > 0 and not force:
            print(f"[Seed] Database already contains {count} books. Skipping seeding (use force=True to reseed).")
            return count

        if force:
            cur.execute("DELETE FROM books")
            cur.execute("DELETE FROM activity_logs")
            print("[Seed] Existing records cleared for fresh seed.")

        inserted_count = 0
        for b in SAMPLE_BOOKS:
            # Check if book_id already exists to prevent duplicates
            exists = cur.execute("SELECT 1 FROM books WHERE book_id = ?", (b[0],)).fetchone()
            if not exists:
                cur.execute(
                    """INSERT INTO books (book_id, title, author, category, year, isbn, status, created_at, updated_at)
                       VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))""",
                    b
                )
                inserted_count += 1

        conn.commit()
        log_activity('SEED_DATA', f"Seeded {inserted_count} demonstration books into database", db_path=db_path)
        print(f"[Seed] Successfully seeded {inserted_count} demonstration books.")
        return inserted_count
    finally:
        conn.close()

if __name__ == '__main__':
    seed_database(force=True)
