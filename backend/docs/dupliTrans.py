def dupli_transaction(transactions):

    seen=[]

    for i in transactions:
        if i in seen:
            return i
        else:
            seen.append(i)

    return None
    

transactions = [101, 202, 303, 202, 404]
print(dupli_transaction(transactions))