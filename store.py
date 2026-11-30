
from report import *
import os

def store_data(sub, path="test.txt"): #한줄씩 추가하는 용
    with open(path, "a", encoding="utf-8") as f:
        f.write(",".join(sub) + "\n")

def store_datas(my_subs, path="test.txt"): #덮어쓰기 용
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