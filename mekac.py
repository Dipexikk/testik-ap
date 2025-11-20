import random

class person:

    def __init__(self, name: str, surname: str, age: int):
        self.name = str(name)
        self.surname = str(surname)
        self.age = int(age)

    def Vypis(self):
        return (
            f"Jméno: {self.name}\n"
            f"Příjmení: {self.surname}\n"
            f"Věk: {self.age}\n"
        )
    
class zamestnanec(person):
    def __init__(self, name: str, surname: str, age: int, plat: float, pozice: str, uvazek: str):
        super().__init__(name, surname, age)
        self.plat = str(plat)
        self.pozice = str(pozice)
        self.uvazek = str(uvazek)

    def Vypis(self):
        return (
            f"Jméno: {self.name}\n"
            f"Příjmení: {self.surname}\n"
            f"Věk: {self.age}\n"
            f"Plat: {self.plat}\n"
            f"Pozice: {self.pozice}\n"
            f"Úvazek: {self.uvazek}\n"
        )
    
    def nahodny_bonus(self):
       bonus = random.randint(0, 3000)
       return self.plat + bonus

class vedeni(person):
    def __init__(self, name: str, surname: str, age: int, plat: float, pozice: str):
        super().__init__(name, surname, age)
        self.plat = float(plat)
        self.pozice = str(pozice)

    def Vypis(self):
        return (
            f"Jméno: {self.name}\n"
            f"Příjmení: {self.surname}\n"
            f"Věk: {self.age}\n"
            f"Plat: {self.plat}Kč\n"
            f"Pozice: {self.pozice}\n"

        )

person_list = [
   vedeni("Gabriela","Susová",26,33000,"Manažerka"), vedeni("Daniel","Šedivec",18,30000,"Supervisor"), vedeni("Stanislav","Stoček",18,28000,"People Manažer"),
   zamestnanec("Daniel","Polan",18,25000,"Šéf Kuchař","Plný"), zamestnanec("Martin","Šedivec",19,12000,"Servis","Částečný"), zamestnanec("Jakub","Kořínský",18,9000,"Packer","Brigáda"), zamestnanec("Petr","Novák",22,18000,"Kuchař","Plný"), zamestnanec("Lukáš","Beneš",21,15000,"Servis","Plný"), zamestnanec("Tomáš","Král",20,11000,"Packer","Brigáda"), zamestnanec("Adam","Kopečný",19,13000,"Výpomoc","Částečný"), zamestnanec("Michal","Hlaváček",23,17500,"Barista","Plný"), zamestnanec("David","Jelínek",24,16000,"Kuchař","Plný"), zamestnanec("Filip","Dvořák",18,9000,"Packer","Brigáda"), zamestnanec("Roman","Kadlec",22,15500,"Servis","Plný"),
   zamestnanec("Šimon","Urban",20,12000,"Výpomoc","Částečný"), zamestnanec("Dominik","Kučera",21,14000,"Barista","Částečný"), zamestnanec("Kryštof","Pavelka",19,9500,"Packer","Brigáda"), zamestnanec("Ondřej","Hájek",23,17000,"Kuchař","Plný"),
   zamestnanec("Matěj","Rybář",18,10000,"Výpomoc","Brigáda"), zamestnanec("Patrik","Kolář",22,16000,"Servis","Plný"), zamestnanec("Erik","Říha",20,13500,"Barista","Částečný"), zamestnanec("Richard","Svozil",19,9800,"Packer","Brigáda"), zamestnanec("Alex","Konečný",21,14500,"Servis","Částečný"), zamestnanec("Marek","Bláha",22,15000,"Kuchař","Plný"),
]

for zam in person_list:
        print(zam.Vypis())
        print("-" * 50)
