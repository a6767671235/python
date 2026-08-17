emojis=[]
for i in range(3):
    s=[]
    for j in range(3):
        s.append("🤣")
    emojis.append(s)

for s in emojis:
    for i in s:
        print(i,end=" ")
    print()