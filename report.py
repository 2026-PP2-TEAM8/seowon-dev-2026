
"""
[목표]
    1. 이번 달 총 지출을 자동으로 계산해준다.
    2. 총 지출 중 카테고리별 비중을 계산해준다.
"""

class Subscription:
    def __init__(self, name: str, price: int, day: int, category: str):
        self.name = name
        self.price = price
        self.day = day
        self.category = category

class Subscriptions:
    keymaping = {1: "여가", 2: "음악", 3: "쇼핑", 4: "생산성", 5: "기타"}

    def __init__(self):
        self.sub_list = []

    def add_register(self, name, price, day, category):
        self.sub_list.append(Subscription(name, price, day, self.keymaping[category]))

    def total_sum(self):
        total = 0
        for sub in self.sub_list:
            total += sub.price
        return total

def category_sum(subs_obj):
    category_price = {"여가": 0, "음악": 0, "쇼핑": 0, "생산성": 0, "기타": 0}
    for sub in subs_obj.sub_list:
        category_price[sub.category] += sub.price
    return category_price

def cat_percent(category_price):
    total = sum(category_price.values())
    category_percent = {"여가": 0, "음악": 0, "쇼핑": 0, "생산성": 0, "기타": 0}

    if total == 0:
        return category_percent

    for category in category_price:
        category_percent[category] = (category_price[category] / total) * 100
    return category_percent