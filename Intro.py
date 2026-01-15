from datetime import date

# Variabel data diri
nama = "Kaka Viangi"
asal = "Indonesia"
tgl_lahir = 13
bln_lahir = 10
thn_lahir = 2008

# Logika hitung umur sederhana
hari_ini = date.today()
umur = hari_ini.year - thn_lahir - ((hari_ini.month, hari_ini.day) < (bln_lahir, tgl_lahir))

# Menampilkan perkenalan lengkap
print(f"Hello, My name is {nama}.")
print(f"I am from {asal}.")
print(f"I was born on October 13, 2008.")
print(f"Currently, I am {umur} years old.")