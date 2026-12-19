catbreeds={"abysian":"browncat","tabby":"striped cat","mainecoon":"large cat"}
print(catbreeds["abysian"])
catbreeds["scottish fold"]="cat with folded ears"
print(catbreeds)
catbreeds["mainecoon"]="hairy cat"
print(catbreeds)
del catbreeds["abysian"]
print(catbreeds)
print(catbreeds.get("scottish fold"))
catbreeds.update({"tabby":"cat with lines"})
print(catbreeds)
print(catbreeds.pop("scottish fold"))
print(catbreeds)
if "tabby" in catbreeds:
    print ("it's present")
else:
    print ("its not present")
for key,value in catbreeds.items():
    print (key,value)