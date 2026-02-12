#set{}-unordered,mutable(add,modify,delete),does not allow duplicates
frontend={"html","css","javascript"}
print(frontend)
print(f"type of frontend:{type(frontend)}")
for tech in frontend:
    print(tech)
    frontend.add("bootstrap")
    frontend.remove("javascript")
    frontend.add("bootstrap")
    print(f"After add and remove:{frontend}")
    