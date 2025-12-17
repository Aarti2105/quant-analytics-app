def check_alert(zscore, threshold=2):
    if abs(zscore) > threshold:
        return True
    return False
