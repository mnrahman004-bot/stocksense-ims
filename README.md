# StockSense IMS (AI-powered Inventory Management System)

Production-oriented inventory management system built with:

- Frontend: HTML, CSS, Bootstrap, Vanilla JS, Chart.js
- Backend: Flask REST API using clean MVC modules
- Database: MySQL normalized schema
- AI/ML: Scikit-learn Linear Regression for demand prediction

## Project structure

```text
/project-root
  /frontend
    /pages
      login.html
      dashboard.html
      products.html
      transactions.html
      reports.html
    /assets
      /css
        style.css
      /js
        api.js
        charts.js
        search.js
        config.js

  /backend
    app.py
    /routes
      auth_routes.py
      product_routes.py
      transaction_routes.py
      report_routes.py
      prediction_routes.py
    /controllers
      auth_controller.py
      product_controller.py
      transaction_controller.py
      report_controller.py
      prediction_controller.py
    /models
      user_model.py
      product_model.py
      transaction_model.py
    /ml
      prediction.py
    /config
      db.py

  /database
    schema.sql

  requirements.txt
  Procfile
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create MySQL database and tables:
   ```bash
   mysql -u root -p < database/schema.sql
   ```
3. Export environment variables:
   ```bash
   export DB_HOST=localhost
   export DB_PORT=3306
   export DB_USER=root
   export DB_PASSWORD=your_password
   export DB_NAME=stocksense_ims
   export SECRET_KEY=replace-with-secure-secret
   ```
4. Run app:
   ```bash
   python -m backend.app
   ```

## REST endpoints

- `POST /api/login`
- `GET /api/products`
- `POST /api/products`
- `PUT /api/products/<id>`
- `DELETE /api/products/<id>`
- `GET /api/transactions`
- `POST /api/transactions`
- `GET /api/dashboard`
- `GET /api/predict/<product_id>`
- `GET /api/reports/export`

## Deployment

- Backend (Render): uses `Procfile` command `web: gunicorn app:app`
- Frontend (Vercel): deploy `frontend` as static site and set backend API URL in `config.js`.
