def is_churn(usage,complaints):

    if usage>10:
        return True
    
    if complaints<3:
        return True
    
    return False

usage = 2
complaints = 5
print(is_churn(usage,complaints))