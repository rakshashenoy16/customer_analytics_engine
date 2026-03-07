# Customer Order Analytics & Loyalty Classification Engine

## Project Overview

This project implements a Customer Order Analytics and Loyalty Classification Engine using Python. The system processes customer and order data from an e-commerce platform to generate insights about customer purchasing behavior and classify customers into loyalty segments.

The application loads customer and order datasets, validates and filters order data, aggregates order metrics per customer, classifies customers into loyalty tiers, and generates analytics reports.

This project was developed as part of a Software/Data Engineering internship assignment and demonstrates modular Python design, error handling, logging, and unit testing.



# Objectives

The main goals of the system are:

* Load and process customer and order datasets
* Validate and filter order records
* Aggregate customer purchase metrics
* Classify customers into loyalty segments
* Determine customer activity status
* Generate analytics reports
* Handle invalid data safely
* Implement unit tests for core logic



# Input Data Files

The system uses two input datasets.

## 1. customers.csv

Columns:

* `customer_id`
* `customer_name`
* `email`
* `status` (ACTIVE / INACTIVE)
* `signup_date`

## 2. orders.csv

Columns:

* `order_id`
* `customer_id`
* `order_date`
* `order_amount`
* `order_status` (DELIVERED / CANCELLED / RETURNED)



# Processing Rules

## Order Filtering

Only orders that satisfy the following conditions are processed:

* Orders must be from **May 2024**
* Orders with **invalid dates are ignored**
* Orders with **negative amounts are ignored**
* Only **DELIVERED orders contribute to revenue**

Cancelled or returned orders do not contribute to revenue.



# Aggregation Metrics (Per Customer)

The system calculates the following metrics for each customer:

* `total_orders`
* `total_spent`
* `average_order_value`

Customers with **no valid orders still appear in the final report**.

# Loyalty Classification Rules

Customers are classified into loyalty segments based on total spending:

| Total Spent | Loyalty Segment |
| ----------- | --------------- |
| >= 10000    | PLATINUM        |
| >= 5000     | GOLD            |
| >= 1000     | SILVER          |
| < 1000      | BRONZE          |



# Customer Activity Status

Customer activity status is determined as follows:

| Condition                        | Activity Status   |
| -------------------------------- | ----------------- |
| ACTIVE customer with orders      | ACTIVE_CUSTOMER   |
| ACTIVE customer with zero orders | INACTIVE_CUSTOMER |
| INACTIVE customer                | INACTIVE_CUSTOMER |



# Output Files

The system generates two output files.

## 1. customer_loyalty_report.csv

Columns:

* customer_id
* customer_name
* total_orders
* total_spent
* average_order_value
* loyalty_segment
* customer_activity_status

## 2. analytics_summary.json

Contains overall metrics:

* total_customers
* active_customers
* inactive_customers
* platinum_customers
* gold_customers
* silver_customers
* bronze_customers
* total_revenue



# Project Structure


customer_analytics_engine/
│
├── data/
│   ├── customers.csv
│   └── orders.csv
│
├── src/
│   ├── loader.py
│   ├── order_processor.py
│   ├── loyalty_engine.py
│   ├── reporter.py
│   └── main.py
│
├── tests/
│   ├── test_order_processor.py
│   └── test_loyalty_engine.py
│
├── logs/
│   └── analytics.log
│
├── .gitignore
├── README.md
└── requirements.txt




# Module Description

## loader.py

Responsible for loading input datasets.

Functions:

* Load customers dataset
* Load orders dataset
* Handle file loading errors



## order_processor.py

Handles order validation and aggregation.

Responsibilities:

* Filter orders from May 2024
* Ignore invalid dates
* Ignore negative order amounts
* Process only delivered orders
* Aggregate orders per customer



## loyalty_engine.py

Implements business logic for:

* Loyalty classification
* Customer activity status determination



## reporter.py

Responsible for generating output reports.

Generates:

* CSV loyalty report
* JSON analytics summary



## main.py

Main pipeline controller.

Responsibilities:

* Load datasets
* Process orders
* Generate customer metrics
* Classify loyalty segments
* Produce final reports


# Installation

Clone the repository:

git clone https://github.com/rakshashenoy16/customer_analytics_engine.git


Navigate to the project directory:
cd customer_analytics_engine


Install dependencies:
pip install -r requirements.txt




# Running the Application

Navigate to the source folder:
cd src


Run the application:
python main.py


After execution, the system generates:

* `customer_loyalty_report.csv`
* `analytics_summary.json`
* `logs/analytics.log`



# Unit Testing

The project includes unit tests using the unittest framework.

Tests cover:

* Order aggregation
* Invalid date handling
* Negative order amount filtering
* Loyalty classification logic
* Customer activity status

Run tests using:


python -m unittest discover tests


Expected output:
Ran X tests
OK




# Logging

The system logs important events such as:

* Invalid order records
* Unknown customer IDs
* Processing completion status

Logs are written to:
logs/analytics.log




# Error Handling

The system safely handles:

* Invalid order dates
* Negative order amounts
* Unknown customer IDs
* File loading errors

The application ensures that **bad data does not crash the system**.



# Technologies Used

* Python
* Pandas
* JSON
* unittest (testing framework)
* Git (version control)



# Git Workflow

The project follows a simple Git branching strategy:


Feature development is done in a separate branch and merged into `main` through pull requests.


# Key Features Demonstrated

* Modular Python architecture
* Data validation and processing
* Customer analytics pipeline
* Loyalty segmentation logic
* Logging and error handling
* Unit testing using unittest
* Git branching workflow

