#list
x = ["mukul", "kumar", "singh"]
print(x[0])
print(x[1])
print(x[2])
#tuple
x = ("mukul", "kumar", ["singh", "choudhary"])
print(x[0])
print(x[1])
print(x[2])
#range
x = range(6)
print(x[2])
#dict
x = {"name": "mukul", "age": 24}
print(x["name"])
print(x["age"])
print(x.get("name"))
#sets
x = {"1", "2", "3"}
print(x)
x.add("4")
print(x)
x.remove("2")
print(x)
x.pop()
print(x)
x.clear()
print(x)
#frozenset
x = frozenset({"1", "2", "3"})
print(x)
#bytes
x = b"hello world"
print(x)
#bytearray
x = bytearray(5)
print(x)