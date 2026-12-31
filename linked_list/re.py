import re

text = "id : 423"
# print(re.search(r"\d+",text).start())
# print(re.match(r"\d+","dw123:rjc"))
# for l in re.finditer(r"\d+","wf23s 324"):
    # print(l.group(0))
# for i in re.findall(r"\d+","fsk349 fv94 js943"):
#     print(i)

# print(re.sub(r"\s+","###","hello       world"))
print(re.split("[,:]\s*","a,b,  c:C"))

