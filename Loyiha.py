class Hisoblagich:
    def __init__(self, nomi, tarif, miqdor):
        self.nomi = nomi
        self.tarif = tarif
        self.miqdor = miqdor
    def hisobla(self):
        return self.miqdor * self.tarif
class Elektr(Hisoblagich):
    def hisobla(self):
        return super().hisobla()
class Gaz(Hisoblagich):
    def hisobla(self):
        return super().hisobla()
class Suv(Hisoblagich):
    def hisobla(self):
        return super().hisobla()
# Ma'lumotlarni kiritish
elektr = Elektr("Elektr", 1000, float(input("Elektr (kWh): ")))
gaz = Gaz("Gaz", 650, float(input("Gaz (m3): ")))
suv = Suv("Suv", 2000, float(input("Suv (m3): ")))
hisoblagichlar = [elektr, gaz, suv]
jami = 0
with open("tarix.txt", "a", encoding="utf-8") as fayl:
    for h in hisoblagichlar:
        tolov = h.hisobla()
        jami += tolov
        natija = f"{h.nomi}: {tolov} so'm"
        print(natija)
        fayl.write(natija + "\n")
    print("Jami to'lov:", jami, "so'm")
    fayl.write(f"Jami: {jami} so'm\n")
    fayl.write("------------------\n")
print("Ma'lumotlar tarix.txt fayliga saqlandi!")
