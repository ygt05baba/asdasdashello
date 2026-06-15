This projects contains every function that an LMS needs to have, and with it you are able to: -Login to your personal account safely as a user or librarian. -See your library with a smooth and nice interface. -See, loan and return the books that are available in the library, -Update the books/book features in the library as a librarian.
SETUP:
Clone the repository  
Download or clone the project from GitHub to your local machine.

Install dependencies  
Make sure Python is installed. Then install the required MySQL connector library  (mysql-connector-python or PyMySQL).

Set up the MySQL database

Create a new database (for ex.  library_db).

Run the provided SQL scripts (schema.sql and insert.sql) to create tables and insert sample data.

Configure database connection  
Update the connection settings in app.py with your MySQL username, password, and database name.

Run the application  
Start the program by running app.py. The application will connect to the database and allow you to perform CRUD operations (Create, Read, Update, Delete) on books, members, and borrow records.

How The CRUDs work:
Create: You can create new accounts by simply clicking register. To create books, you must be a librarian(admin account). Books are created only and only with including their features. None of them can be null.
Read: You'll see the available books at the "books" page both as user and librarian.
Update: You can update the books only as a librarian. There are no other update function included in the system.
Delete: You can delete books only as librarian. There are no other deletion function included in the system.

