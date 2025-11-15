



grocery={"apples":2, "carrots":5, "toothpaste":2, "bread":"2 packets","meat":"10kg"}
print(grocery)
#adds items to the dictionary
grocery["cereal"]="2 packets"
print(grocery)

#deleting items from the dictionary
grocery.pop("meat")
print(grocery)

#changing/updating the items
grocery["toothpaste"]=3
print(grocery)