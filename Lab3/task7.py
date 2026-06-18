user_database = {101: 'admin_user', 102: 'dev_guy', 103: 'guest_99'} 
swap_dq={value:key for (key,value)in user_database.items()}
print(swap_dq)