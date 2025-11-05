#Kasus 3 : Kehadiran Seminar
hari_pertama = {"Andi","Budi","Citra","Dewi","Eka"}
hari_kedua = {"Budi","Citra","Fajar","Gita","Andi"}

#No. 1 
print(hari_pertama.intersection(hari_kedua))

#No. 2 
print(hari_pertama.symmetric_difference(hari_kedua))

#No. 3
print(len(hari_pertama.union(hari_kedua)))
