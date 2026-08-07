def inactive_user(last_login_days,threshold=30):

    inactive_user_list=[]

    for user in last_login_days:
        days=last_login_days[user]

        if days>threshold:
            inactive_user_list.append(user)

    return inactive_user_list

last_login_days = {
    "user1": 10,
    "user2": 45,
    "user3": 31,
    "user4": 5
}
print(inactive_user(last_login_days))
