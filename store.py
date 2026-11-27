
from report import *

def store_data(my_subs, path="test.txt"):
    with open(path, "w", encoding="utf-8") as f:
        for sub in my_subs.sub_list:
            data = [sub.name, str(sub.price), str(sub.day), sub.category]
            f.write(",".join(data) + "\n")

def reading_data(path="test.txt"):
    loaded_subs = Subscriptions()
    
    if not os.path.exists(path):
        return loaded_subs

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:       
                continue
                
            name, price_str, day_str, category = line.split(",")
            loaded_subs.sub_list.append(
                Subscription(name, int(price_str), int(day_str), category)
            )

    return loaded_subs