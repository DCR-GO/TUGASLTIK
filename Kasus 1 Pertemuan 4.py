#Kasus 1 : Hobi Siswa

hobi_A = {"membaca", "berenang", "musik", "traveling"}
Hobi_B = {"musik", "gaming", "traveling", "fotografi"}

#No. 1
gabungan_a_b = hobi_A.union(Hobi_B)
print(gabungan_a_b)

#No. 2
print(hobi_a.intersection(hobi_b))

#No. 3
print(hobi_a.difference(hobi_b))

#No. 4
print("gaming" in hobi_A)