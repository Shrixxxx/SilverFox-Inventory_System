# Silverfox Shop — Inventory Management System (Python + MySQL)

A console-based retail inventory management system built with Python and MySQL. It supports managing stock across three departments: **Clothes**, **Electronics**, and **Groceries**.

## Features
- **Auto-Setup:** Automatically creates the `silverfox` database and required tables (`cloth`, `electronics`, `groceries`) if they don't exist.
- **Authentication Gate:** Built-in login prompt before accessing inventory menus.
- **Full CRUD Operations:** View all items, search by name/type, insert new stock, update prices, and delete records across all three categories.
- **SQL Injection Protection:** Uses parameterized queries (`%s`) for all database operations.

## Prerequisites
- Python 3.x
- MySQL Server running on `localhost`
- `mysql-connector-python` library

## Setup & How to Run
1. Install the MySQL connector:
   ```bash
   pip install -r requirements.txt
