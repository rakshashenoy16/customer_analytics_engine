import pandas as pd
import logging


def load_customers(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        logging.error(f"Error loading customers: {e}")
        raise


def load_orders(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        logging.error(f"Error loading orders: {e}")
        raise