from datetime import datetime, timedelta


def custom_date_util(days=0):
    return datetime.now() + timedelta(days)

