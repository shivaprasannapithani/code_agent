def traffic_spikes(visits):

    total=0

    for v in visits:
        total+=v

    avg=total//len(visits)

    spike_days=[]

    for v in visits:
        if v>avg:
            spike_days.append(v)

    return spike_days


visits = [100, 120, 90, 200, 110]
print(traffic_spikes(visits))