def calculate_total_cost(product_cost: dict, cart: dict) -> int:

    result=[]
    for i in cart:
        total = 0
        for item, quantity in i.items():
            total+=quantity*product_cost.get(item, 0)
        result.append(total)

    print(result)

product_cost = {
    "apple": 3,
    "banana": 2,
    "orange": 4
}
cart=[{"apple": 2, "orange": 1},  # 2*3 + 1*4 = 10
{"banana": 5},  # 5*2 = 10
{"apple": 1, "banana": 1},  # 1*3 + 1*2 = 5
{"kiwi": 3}]

# cart = [{
#     "apple": 2,
#     "orange": 1
# },]
calculate_total_cost(product_cost, cart)

