for i in range(1, 31):
    for j in range(i, 31):
        for k in range(j,31):
            if i*i + j*j == k*k:
             print(i, j, k)