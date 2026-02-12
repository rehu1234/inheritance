#dictionary (key:value)-ordered,mutable (add,modify,delete),does not allow duplicates
technologies={
    "frontend":["html","css","javascript"],
    "backend":"python",
    "database":"mySQl"
}
print(technologies)
print(f"Type of technologies:{type(technologies)}")
technologies["cloud"]=["Aws","GCP","java"]
print(f"After add and modify:{technologies}")
for key,value in technologies.items():
    print(f"{key}:{value}")
    if key =="backend":
        print(f"{key}:{value}")
    break