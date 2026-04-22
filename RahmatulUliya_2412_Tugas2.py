#definisikan fungsi f(x) = x^3 + 2x^2 + 3x -4
def f(x):
    return (x **3) + (2*x **2) + (3*x) - 4 
   # return x**3 + 2*x**2 + 3*x - 4 bisa ditulis gini juga
    
# diketahui
a = -11 # batas atas
b = 5 # batas bawah
E = 0.0001
N = 5

#hitung f(a) dn f(b)
fa = f(a)
fb = f(b)

#pengecekan apakah adakar atau tidak
if f(a)*f(b) > 0:
        print("Tidak ada akar penyelesaian")
else:
    kondisi = 1 #(akar belum ditemukan)
    iterasi = 1

    #header tabel
    print("\n")
    print("==============================METODE BISEKSI=================================")
    print("+-------+-----+-----+-------+-------+-------+-------+------------+----------+")
    print(f"|{'iterasi':^5}|{'a':^5}|{'b':^5}|{'f(a)':^7}|{'f(b)':^7}|{'xr':^7}|{'f(xr)':^7}|{'f(xr).f(a)':^12}|{'|b-a|':^10}|")
    print("+-------+-----+-----+-------+-------+-------+-------+------------+----------+")

    #looping iterasi
    while iterasi <= N:
        Xr= (a+b)/2
        fXr = f(Xr)

        print(f"|{iterasi:^7}|{a:^5}|{b:^5}|{fa:^7}|{fb:^7}|{Xr:^7}|{fXr:^7}|{fXr*fa:^12.3f}|{abs(b-a):^10}|")
        print("+-------+-----+-----+-------+-------+-------+-------+------------+----------+")

        #pengecekan kondisi berhenti
        if abs(b-a) < E or  iterasi >= N:
            kondisi = 1 #akar ditemukan
            akar = Xr
            break

    #update interval untuk iterasi berikutnya
        if fa * fXr < 0:
            b= Xr
            fb = fXr
            
        else: 
            a = Xr
            fa = fXr
            
        akar = Xr  
        iterasi +=1


print(f"Akar persamaan f(x) =  x^3 + 2x^2 + 3x -4 yang mendekati 0 adalah {akar}")
print("\n")
