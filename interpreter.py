expression= input('Expression: ')

x, y, z = expression.split(" ")

if y=="+":
    solve= float(x) + float(z)
elif y=="-":
    solve = float(x) - float(z)
elif y=="*":
    solve = float(x) * float(z)
elif y=="/":
    solve = float(x) / float(z)

final = round(solve, 1)

print(final)