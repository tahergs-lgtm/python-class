pasta_list =["tomato","garlic","olive oil"]

pasta_items = set(pasta_list)
print("pasta items:", len(pasta_items), sorted(pasta_items))


extra=input("Add one ingredint to the pasta:")
pasta_items.add(extra)
pasta_items.discard("garlic")
pasta_items.discard("olive oil")
print("updated pasta items:", len(pasta_items), sorted(pasta_items))
