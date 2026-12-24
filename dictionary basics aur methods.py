marks={
    "yukti":96,
    "shivam":98,
    "yash":0,
}
print(marks["yukti"])
print(marks["shivam"])
# print(marks.items()) jode dikhata h 
# print(marks.keys())  sirf name dikhata h
# print(marks.values()) ye sirf value dikhat 
marks.update({"yukti":99,"renuka":77})
print(marks)
print(marks.get("yukti"))
marks.pop("yash")
print(marks)