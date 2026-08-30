# Simple E-Commerce Store

A full-featured e-commerce web application built with Django. Supports product browsing, session-based cart management, user authentication, order checkout, and order history — all wrapped in a dark-themed Bootstrap 5 UI.

Built as part of the **CodeAlpha Software Engineering Internship**.

## Features

- **Product Catalog** — Browse all products with detail pages
- **Session-Based Cart** — Add items, adjust quantities, view subtotals (no login required to browse)
- **User Authentication** — Register, login, and logout with Django's built-in auth system
- **Checkout** — Place orders (login required), with automatic cart clearing
- **Order History** — View past orders sorted by date
- **Admin Panel** — Django admin for managing products and orders
- **Dark Theme** — Responsive dark UI with Bootstrap 5 and hover animations

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Django 6.0 |
| Database | SQLite (default) |
| Frontend | Django Templates, Bootstrap 5 |
| Auth | Django built-in (`UserCreationForm`, `AuthenticationForm`) |
| Server | ASGI (asgiref) |

## Project Structure

```
├── core/               # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/              # Main application
│   ├── models.py       # Product and Order models
│   ├── views.py        # All views (products, auth, cart, checkout)
│   ├── urls.py         # URL routing
│   ├── admin.py        # Admin registration
│   └── templates/
│       ├── base.html               # Dark-themed layout
│       └── store/
│           ├── product_list.html    # Product grid
│           ├── product_detail.html  # Single product view
│           ├── cart.html            # Cart with quantities
│           ├── checkout_success.html
│           ├── order_history.html
│           ├── login.html
│           └── register.html
├── manage.py
└── requirements.txt
```

## Setup

```bash
# Clone the repository
git clone https://github.com/jasonjose007/CodeAlpha_Simple_E-commerce_Store.git
cd CodeAlpha_Simple_E-commerce_Store

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create a superuser (for admin panel)
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to browse the store and `http://127.0.0.1:8000/admin/` to manage products.

## API Routes

| Endpoint | Description |
|----------|-------------|
| `/` | Product listing |
| `/product/<id>/` | Product detail |
| `/register/` | User registration |
| `/login/` | User login |
| `/logout/` | User logout |
| `/add-to-cart/<id>/` | Add product to cart |
| `/cart/` | View cart |
| `/checkout/` | Place order |
| `/orders/` | Order history |
