#Kasus 5 : Daftar Produk Toko
cabang_A = {"beras", "gula", "minyak", "kopi", "susu"}
cabang_B = {"beras", "gula", "teh", "kopi", "coklat"}

# No 1
semua_cabang = cabang_A.intersection(cabang_B)
print(semua_cabang)

# No 2
hanya_A = cabang_A.difference(cabang_B)
print(hanya_A)

# No 3
gabungan_A_B = cabang_A.union(cabang_B)
print(gabungan_A_B)