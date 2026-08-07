def fill_missing(data):

    total=0
    count=0

    for i in data:
        if i is not None:
            total+=i
            count+=1

    mean=total/count

    for i in range(len(data)):
        if data[i] is None:
            data[i]=int(mean)

    return data 

data = [10, None, 20, None, 30]
print(fill_missing(data))