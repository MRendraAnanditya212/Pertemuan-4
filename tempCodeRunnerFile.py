class PersegiPanjang:
    def _init_(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar
    
    def _str_(self):
        return f"persegi panjang, panjang: {self.panjang} cm, dan Lebar {self.lebar} cm"

try:
    panjang_input = float(input("Masukkan Panjang (cm):"))
    lebar_input = float(input("Masukkan Lebar (cm):"))

    PP = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", PP.keliling(), "cm")
    print("Luas:", PP.luas(), "cm²")

except ValueError:
    print("Input harus berupa angka.")