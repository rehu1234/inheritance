#list example
#ordered,mutable(add,delete,modify),allow  duplicates values
frontend =["html","css","Javascript"]#creation 
print(f"first time:{frontend}")
#append-->direct value
#insert-->insert(<index>,<value>)
frontend.append("bootstrap")
frontend.insert(0,"Angular")
print(f"after append and insert:{frontend}")
#modify
frontend[1]="React"
print(f"After modify:{frontend}")
frontend.append("React")
print(f"after append:{frontend}")
#delete-->delete(<value>)
frontend.remove("Angular")
del frontend[0]
print(f"After delete:{frontend}")