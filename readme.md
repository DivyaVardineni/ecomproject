E-Commerce Order Management System (Python + MySQL)


Project Overview

This is a console-based E-Commerce Order Management System built using Python and MySQL.
The application supports both Admin and User roles, allowing complete management of products, cart, and orders.



This project follows a **modular architecture**, where functionalities are divided into separate files for better organization:

* `main.py` → Entry point and user interaction
* `register.py` → User registration logic
* `login.py` → Authentication handling
* `admindashboard.py` → Admin functionalities
* `userdashboard.py` → User functionalities
* `db_connection.py` → Database connectivity

This structure ensures:

* Clean code organization
* Easy scalability
* Better readability and maintenance

---

##  Authentication Flow

* Users can **Register** or **Login**
* During login, the system verifies:

  * Email
  * Password
  * Role (User/Admin)

Based on role:

* User → Redirected to User Dashboard
* Admin → Redirected to Admin Dashboard

---

##  Order Processing Workflow

1. User browses and selects products
2. Adds products to cart
3. Cart items are stored in `cart` table
4. On placing order:

   * Items are inserted into `orders` table
   * Cart is cleared automatically
5. Users can track or cancel their orders

---

##  Product & Stock Management

* Admin can:

  * Add new products
  * Update price and stock
  * Delete products
* Low stock monitoring helps identify products with stock less than 5
* Ensures efficient inventory management

---

##  Sample Test Scenarios

###  User Registration

* New user successfully added to database

###  Login

* Correct credentials → Access granted

###  Add to Cart

* Product successfully added with quantity

###  Place Order

* Cart items converted into orders

###  Cancel Order

* Order status updated to "Cancelled"

---

##  Example SQL Queries

```sql id="f3lq92"
-- Fetch all products
SELECT * FROM products;

-- Search product
SELECT * FROM products WHERE name LIKE '%laptop%';

-- View cart
SELECT * FROM cart WHERE user_id = 1;

-- View user orders
SELECT * FROM orders WHERE user_id = 1;
```

---

##  Key Concepts Demonstrated

* Object-Oriented Programming (OOP)
* Database Connectivity using MySQL
* CRUD Operations
* Modular Programming
* Role-Based Access Control
* Data Handling and Query Execution

---

##  Learning Outcomes

* Developed a complete backend system using Python
* Gained hands-on experience with MySQL database design
* Implemented real-world features like cart and order management
* Improved problem-solving and logical thinking skills

---

##  Project Highlights

* Role-based system (Admin & User)
* Full cart management system
* End-to-end order lifecycle
* Interactive console interface
* Structured and scalable codebase

---

