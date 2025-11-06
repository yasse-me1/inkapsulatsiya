#1.Private o‘zgaruvchi yaratish va unga bevosita murojaat qilishga harakat qilish.
class Inson:
    def __init__(self , ism , yosh):
        self.__name = ism
        self.__age = yosh
    def malumot(self):
        return f'Ism: {self.__name} yosh: {self.__age}'
t1 = Inson("Jasmina", 16)
# print(t1.__age)
#2.Getter va Setter metodlarini yozib, obyekt atributlariga to‘g‘ri ishlov berish.
class Inson:
    def __init__(self, ism, yosh):
        self.__ism = ism     
        self.__yosh = yosh

    def get_ism(self):
        return self.__ism

    def get_yosh(self):
        return self.__yosh

    def set_ism(self, yangi_ism):
        self.__ism = yangi_ism   

    def set_yosh(self, yangi_yosh):
        self.__yosh = yangi_yosh

t1 = Inson("Jasmina", 16)
print(t1.get_ism())
print(t1.get_yosh())

t1.set_ism("Azizbek")
t1.set_yosh(20)
print(t1.get_ism())
print(t1.get_yosh())
#3.Protected atribut yaratib, uni voris klass ichida ishlatish.
class Inson:
    def __init__(self, ism, yosh):
        self._name = ism     
        self._age = yosh    

    def malumot(self):
        return f"Ism: {self._name}, Yosh: {self._age}"

class Talaba(Inson):
    def __init__(self, ism, yosh, maktab):
        super().__init__(ism, yosh)
        self.maktab = maktab
    def tanishtir(self):
        return f"Men {self._name}, {self._age} yoshdaman va {self.maktab}da o'qiyman."
t1 = Talaba("Jasmina", 16, "40-maktab")
print(t1.malumot())
print(t1.tanishtir())
#4.Foydalanuvchi parolini faqat getter orqali olish va setter orqali o‘zgartirish.
class Parol:
    def __init__(self, parol):
        self.__parol = parol  

    def get_parol(self):
        return f"Joriy parol: {self.__parol}"

    def set_parol(self, yangi_parol):
        self.__parol = yangi_parol
        print("Parol o'zgartirildi!")
f1 = Parol(1827)
print(f1.get_parol())
f1.set_parol(1327)
print(f1.get_parol())

#5.Maxfiy ma’lumotlarni (masalan, bank hisob raqami) saqlovchi klass yaratish va uning atributlariga to‘g‘ri ishlov berish.
class Maxfiy:
    def __init__(self , hisob_raqam):
        self.__hisob_raqam = hisob_raqam