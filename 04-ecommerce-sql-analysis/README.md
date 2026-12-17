# E-commerce SQL Business Analysis

**Goal:** Demonstrate SQL analysis of order, customer, product, and revenue data.

**Stack:** PostgreSQL-compatible SQL.

## Run
Create a database and execute:
```bash
psql -d analytics -f schema.sql
psql -d analytics -f analysis_queries.sql
```

The sample records are fictional. Queries cover completed-order KPIs, monthly revenue, category performance, top products, customer spend, repeat customers, and product ranking with a window function.
