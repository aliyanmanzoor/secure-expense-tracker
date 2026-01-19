def detect_anomalies(expenses):
    if len(expenses) < 4:
        return[]

    amounts = sorted([e['amount'] for e in expenses])
    n = len(amounts)

    q1 = amounts[int(n * 0.25)]
    q3 = amounts[int(n * 0.75)]
    iqr = q3 - q1
    upper_bound = q3 + 1.5 * iqr

    anomalies = [e for e in expenses if e['amount'] > upper_bound]
    return anomalies