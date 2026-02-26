from datetime import datetime, timedelta

def get_vaccine_schedule(dob):
    dob = datetime.strptime(dob, "%Y-%m-%d")

    return [
        {"vaccine": "BCG", "due_date": str(dob.date())},
        {"vaccine": "Hepatitis B", "due_date": str((dob + timedelta(days=1)).date())},
        {"vaccine": "Polio", "due_date": str((dob + timedelta(days=45)).date())},
        {"vaccine": "MMR", "due_date": str((dob + timedelta(days=270)).date())}
    ]