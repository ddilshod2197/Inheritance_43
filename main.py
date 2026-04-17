# 43. O‘quv materiallari

class LearningMaterial:
    def __init__(self, name, price):
        self.name = name           # material nomi
        self.price = price         # narx ($)

    def get_price(self):
        """Material narxi"""
        return self.price

    def __str__(self):
        return f"{self.name:14} | {self.price:6.2f}$"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class BookMaterial(LearningMaterial):
    def __str__(self):
        return f"📚 {self.name:12} → {self.price:6.2f}$"


class VideoMaterial(LearningMaterial):
    def __str__(self):
        return f"🎥 {self.name:12} → {self.price:6.2f}$"


# Qo‘shimcha misollar uchun (foydali bo‘lishi mumkin)
class OnlineCourseMaterial(LearningMaterial):
    def __str__(self):
        return f"💻 {self.name:12} → {self.price:6.2f}$"


# --------------------------------------------------
# O‘quv materiallari narxlarini chiqarish
# --------------------------------------------------

def show_learning_materials(materials):
    print("\n" + "═" * 55)
    print("     O‘QUV MATERIALLARI — NARX RO‘YXATI     ".center(55))
    print("═" * 55)
    print("Material turi            Narxi ($)")
    print("─" * 55)

    total = 0

    for mat in materials:
        print(mat)
        total += mat.get_price()

    print("─" * 55)
    print(f"JAMI XARAJAT:                       {total:8.2f}$")
    print("═" * 55 + "\n")


# Test ma'lumotlari
materiallar = [
    BookMaterial("Python dasturlash kitobi", 28.00),
    VideoMaterial("UI/UX dizayn videodarslari", 19.90),
    BookMaterial("Sun'iy intellekt asoslari", 35.50),
    VideoMaterial("React + TypeScript kursi", 45.00),
    OnlineCourseMaterial("Fullstack dasturlash (onlayn)", 120.00),
]

show_learning_materials(materiallar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol materiallaringiz:\n")
misol_materiallar = [
    BookMaterial("Kitob", 20),
    VideoMaterial("Video", 15),
]

show_learning_materials(misol_materiallar)
