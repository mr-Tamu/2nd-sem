inventory = {'screws': 150, 'bolts': 8, 'washers': 0, 'nuts': 45} 
inv_re={key:('Reorder'if value<10 else 'In stock')for (key,value)in inventory.items()}
print(inv_re)