people = {'John': 25, 'Emma': 15, 'Lucas': 8, 'Sophia': 42} 
def classify_age(age):
    if age<13:
        return 'Child'
    elif 13<= age <=19:
        return 'Teen'
    else:
        return 'Adult'
Classify={key: classify_age(value)for (key,value)in people.items()}
print(Classify)    