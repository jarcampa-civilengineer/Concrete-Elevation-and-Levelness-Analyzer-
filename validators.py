from datetime import datetime

def prompt_text(label, allow_blank=False):
    while True:
        value = input(label).strip()
        if value or allow_blank:
            return value
        print("This field is required.")

def prompt_float(label):
    while True:
        try:
            value = float(input(label).strip())
            if value < 0 and "tolerance" in label.lower():
                raise ValueError
            return value
        except ValueError:
            print("Enter a valid numeric value.")

def prompt_date(label):
    while True:
        value = input(label).strip()
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Use YYYY-MM-DD format.")
