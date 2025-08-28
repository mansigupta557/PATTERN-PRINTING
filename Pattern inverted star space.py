for i in range(5):      
    if i == 0:
        print("*", end=" ")
    else:
        print("_", end=" ")

    for j in range(i - 1):
        print("_", end=" ")

    for j in range(5 - i):
        print("*", end=" ")

    print()