Kirill, Arina, Sergey = map(int, input().split())
if Kirill > Arina and Kirill > Sergey:
    print(Kirill)
elif Arina > Kirill and Arina > Sergey:
    print(Arina)
else:
    print(Sergey)
