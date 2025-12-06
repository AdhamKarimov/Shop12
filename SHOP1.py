import re
import qrcode
from docx import Document
from docx.shared import Inches
import os

ismtekshirish = r"^[A-Za-zʼ'‘’\-]+(?: [A-Za-zʼ'‘’\-]+)*$"
telefonraqamtek = r"^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$"
emailtekshirish = r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+"


def ismtek():
    while True:
        ismi = input("ismi kiriting").strip()
        if re.match(ismtekshirish, ismi):
            return ismi
        else:
            print("ism xato qayta kiriting")


def telefontek():
    while True:
        telefonraqami = input("telefon raqami kiriting").strip()
        if re.match(telefonraqamtek, telefonraqami):
            return telefonraqami
        else:
            print("telefon raqam xato qayta kiriting")


def emailtek():
    while True:
        email = input("email kiriting").strip()
        if re.match(emailtekshirish, email):
            return email
        else:
            print("emai xato qayta kiriting")


class User:
    def __init__(self, ism, familya, phone, age, email, password):
        self.ism = ism
        self.familya = familya
        self.phone = phone
        self.age = age
        self.email = email
        self.balance = 0
        self.savat = []
        self.password = password
        self.is_admin = False
        self.sotibolingan = []

    def edit(self):
        field = input("1.ism \n2.familya \n3.phone \n4.age \n5.email \n6.balance \n7.password \n8.break")
        if field == "8":
            return
        new_field = input("new:")
        if field == "1":
            self.ism = new_field
        elif field == "2":
            self.familya = new_field
        elif field == "3":
            self.phone = new_field
        elif field == "4":
            self.age = int(new_field)
        elif field == "5":
            self.email = new_field
        elif field == "6":
            self.balance = float(new_field)
        elif field == "7":
            self.password = new_field
        else:
            print("ko'rsatilganlaridan birini tanlang")


u3 = User("vali", "aliyev", "+998995552222", 18, "vali@gmail.com", "0000")
u1 = User("Ali", "Valiyev", "+998992551206", 20, "ali@gmail.com", "1234")


class Produkt:
    def __init__(self, id, title, narxi, year, tur, miqdor, type):
        self.title = title
        self.narxi = narxi
        self.year = year
        self.id = id
        self.tur = tur
        self.miqdor = miqdor
        self.type = type


class Electronika(Produkt):
    def __init__(self, id, title, narxi, year, brand, elektr, tur, miqdor):
        super().__init__(id, title, narxi, year, tur, miqdor, "elektronika")
        self.brand = brand
        self.elektr = elektr


class Oziq_ovqat(Produkt):
    def __init__(self, id, title, narxi, year, muddati, tarkibi, tur, miqdor):
        super().__init__(id, title, narxi, year, tur, miqdor, "oziq ovqat")
        self.muddati = muddati
        self.tarkibi = tarkibi


class Kiyim(Produkt):
    def __init__(self, id, title, narxi, year, size, rangi, tur, miqdor):
        super().__init__(id, title, narxi, year, tur, miqdor, "kiyim kechak")
        self.size = size
        self.rangi = rangi


class Shop:
    def __init__(self, title, phone):
        self.title = title
        self.phone = phone
        self.product = []
        self.user = []
        self.balanse = 0
        self.last_id = 0

    def generate_id(self):
        self.last_id += 1
        return self.last_id

    def regstratsia(self):
        print("---regstratsiya---")
        ism = ismtek()
        familya = input("familya:")
        phone = telefontek()
        age = int(input("age:"))
        email = emailtek()
        password = input("password:")
        u2 = User(ism, familya, phone, age, email, password)
        self.user.append(u2)
        print(f"{ism} muvoffaqiyatli ro'yxatdan o'tdi")

    def add_electronika(self):
        print("---elecktronika---")
        title = input("title:")
        narxi = int(input("narxi:"))
        year = int(input("year:"))
        brand = input("brand:")
        elektr = input("modeli:")
        tur = input("birlik(kg,dona,l):")
        miqdor = int(input("miqdor:"))
        mavjud = None
        for item in self.product:
            if item.type == "elektronika" and item.title == title and item.brand == brand and item.elektr == elektr:
                mavjud = item
                break
        if mavjud:
            mavjud.miqdor += miqdor
            print(f"{mavjud.title}miqdori yangilandi. yangi miqdor:{mavjud.miqdor}")
        else:
            id = self.generate_id()
            p1 = Electronika(id, title, narxi, year, brand, elektr, tur, miqdor)
            self.product.append(p1)
            print(f"{id}.{title} qo'shildi")

    def add_oziqovqat(self):
        print("---oziq ovqat---")
        title = input("title:")
        narxi = float(input("narxi:"))
        year = int(input("year:"))
        muddati = int(input("muddati:"))
        tarkibi = input("tarkibi:")
        tur = input("birlik(kg,dona,l):")
        miqdor = int(input("miqdor:"))
        mavjud = None
        for item in self.product:
            if item.type == "oziq ovqat" and item.title == title and item.tarkibi == tarkibi:
                mavjud = item
                break
        if mavjud:
            mavjud.miqdor += miqdor
            print(f"{mavjud.title}miqdori yangilandi. yangi miqdor:{mavjud.miqdor}")
        else:
            id = self.generate_id()
            p1 = Oziq_ovqat(id, title, narxi, year, muddati, tarkibi, tur, miqdor)
            self.product.append(p1)
            print(f"{id}.{title} qo'shildi")

    def add_kiyim(self):
        print("---kiyim---")
        title = input("title:")
        narxi = float(input("narxi:"))
        year = int(input("year:"))
        size = int(input("o'lchami:"))
        rangi = input("rangi:")
        tur = input("birlik(kg,dona,l):")
        miqdor = int(input("miqdor:"))
        mavjud = None
        for item in self.product:
            if item.title == title and item.size == size and item.year == year and item.rangi == rangi:
                mavjud = item
        if mavjud:
            mavjud.miqdor += miqdor
            print(f"{mavjud.title}miqdori yangilandi. yangi miqdor:{mavjud.miqdor}")
        else:
            id = self.generate_id()
            p1 = Kiyim(id, title, narxi, year, size, rangi, tur, miqdor)
            self.product.append(p1)
            print(f"{id}.{title} qo'shildi")

    def add_product(self):
        while True:
            kod = input("1.add elecktronika \n2.add oziq ovqat \n3.add kiyim \n4.break")
            if kod == "1":
                self.add_electronika()
            elif kod == "2":
                self.add_oziqovqat()
            elif kod == "3":
                self.add_kiyim()
            elif kod == "4":
                break

    def view_elektronika(self):
        for item in self.product:
            if item.type == 'elektronika' and float(item.miqdor) > 0:
                print(
                    f"id.{item.id} title:{item.title} price:{item.narxi}so'm yer:{item.year} brand:{item.brand} model:{item.elektr} type:{item.type}  miqdor:{item.miqdor}{item.tur}")

    def view_oziqovqat(self):
        for item in self.product:
            if item.type == 'oziq ovqat' and float(item.miqdor) > 0:
                print(
                    f"id.{item.id} title:{item.title} price:{item.narxi}so'm yer:{item.year} muddati:{item.muddati} tarkibi:{item.tarkibi} type:{item.type}  miqdor:{item.miqdor}{item.tur}")

    def view_kiyim(self):
        for item in self.product:
            if item.type == 'kiyim kechak' and float(item.miqdor) > 0:
                print(
                    f"id.{item.id} title:{item.title} price:{item.narxi}so'm yer:{item.year} size:{item.size} rangi:{item.rangi} type:{item.type}  miqdor:{item.miqdor}{item.tur}")

    def view_product(self):
        while True:
            kod = input("1.view elecktronika \n2.view oziq ovqat \n3.view kiyim \n4.break")
            if kod == "1":
                self.view_elektronika()
            elif kod == "2":
                self.view_oziqovqat()
            elif kod == "3":
                self.view_kiyim()
            elif kod == "4":
                break

    def view_product_user(self, user: User):
        while True:
            kod = input("1.view elecktronika \n2.view oziq ovqat \n3.view kiyim \n4.break")
            if kod == "1":
                self.view_elektronika()
                qoshish = int(input("savatga qo'shmoqchi bno'lgan mashsulot id raqamini kiriting"))
                topildi = False
                for item in self.product:
                    if item.id == qoshish:
                        topildi = True
                        miqdor = int(input(f"qancha {item.title}olmoqchisiz ? mavjud{item.miqdor}:"))
                        if not (0 < miqdor <= item.miqdor):
                            print("notog'ri qiymat")
                            break
                        bor = False
                        for i in user.savat:
                            if i.id == qoshish:
                                i.miqdor += miqdor
                                bor = True
                                print(f"{item.title} savatga qo'shildi {miqdor}{item.tur}")
                                break
                        if not bor:
                            new_item = Produkt(item.id, item.title, item.narxi, item.year, item.tur, miqdor, item.type)
                            user.savat.append(new_item)
                            print(f"{item.title} savatga qo'shildi {miqdor}{item.tur}")
                            break
                if not topildi:
                    print("bunday id li mahsult topilmadi")
            elif kod == "2":
                self.view_oziqovqat()
                qoshish = int(input("savatga qo'shmoqchi bno'lgan mashsulot id raqamini kiriting"))
                topildi = False
                for item in self.product:
                    if item.id == qoshish:
                        topildi = True
                        miqdor = int(input(f"qancha {item.title}olmoqchisiz ? mavjud{item.miqdor}:"))
                        if not (0 < miqdor <= item.miqdor):
                            print("noto'g'ri miqdor")
                            break
                        bor = False
                        for i in user.savat:
                            if i.id == qoshish:
                                i.miqdor += miqdor
                                bor = True
                                print(f"{item.title} savatga qo'shildi {miqdor}{item.tur}")
                                break
                        if not bor:
                            new_item = Produkt(item.id, item.title, item.narxi, item.year, item.tur, miqdor, item.type)
                            user.savat.append(new_item)
                            print(f"{item.title} savatga qo'shildi {miqdor}{item.tur}")
                            break
                if not topildi:
                    print("bumday id li mahsulot topilmadi")
            elif kod == "3":
                self.view_kiyim()
                qoshish = int(input("savatga qo'shmoqchi bno'lgan mashsulot id raqamini kiriting"))
                topildi = False
                for item in self.product:
                    if item.id == qoshish:
                        topildi = True
                        miqdor = int(input(f"qancha {item.title}olmoqchisiz ? mavjud{item.miqdor}:"))
                        if not (0 < miqdor <= item.miqdor):
                            print("noto'g'ri qiymat")
                            break
                        bor = False
                        for i in user.savat:
                            if i.id == qoshish:
                                i.miqdor += miqdor
                                bor = True
                                print(f"{item.title} savatga qo'shildi {miqdor}{item.tur}")
                                break
                        if not bor:
                            new_item = Produkt(item.id, item.title, item.narxi, item.year, item.tur, miqdor, item.type)
                            user.savat.append(new_item)
                            print(f"{item.title} savatga qo'shildi {miqdor}{item.tur}")
                            break
                if not topildi:
                    print("bumday id li mahsulot topilmadi")
            elif kod == "4":
                break

    def view_savat(self, user: User):
        print("---savatingiz---")
        if len(user.savat) == 0:
            print("savatingiz bo'sh")
            return
        jami = 0
        for item in user.savat:
            umumiy_narx = item.narxi * item.miqdor
            print(f"id:{item.id} | title:{item.title} | miqdor=1 narxi:{item.narxi}so'm |{item.miqdor}{item.tur}")
            jami += umumiy_narx
        print(f"jami summa:{jami}so'm")

        print("1.byurtma berish \n2.savatni tahrirlash\n3.savatdan chiqish")
        tanlov = input("tanlovni kiriting:")
        if tanlov == "1":
            jami = sum(item.narxi * item.miqdor for item in user.savat)
            if user.balance < jami:
                print("byurtma berib bo'lmaydi balans yetarli emas")
                return
            chek_id = self.generate_id()
            for mahsulot in user.savat:
                for i in self.product:
                    if i.id == mahsulot.id:
                        i.miqdor -= mahsulot.miqdor
                        break
                new_item = Produkt(mahsulot.id, mahsulot.title, mahsulot.narxi, mahsulot.year, mahsulot.tur,mahsulot.miqdor,mahsulot.type)
                user.sotibolingan.append(new_item)
            user.savat.clear()
            self.balanse += jami
            user.balance -= jami
            print("buyurtma muvaffaqiyatli berildi\n buyurtma berganingiz uchun raxmat")
            qr_file = create_chek(user, self, chek_id)
            save_chek_word(user, self, qr_file, chek_id)
            word_file = f"chek_{chek_id}_{user.ism}.docx"
            os.startfile(word_file)
            return
        elif tanlov == "2":
            print("savatni tahrirlash")
            id = int(input("qaysi id li mahsulotni tahrirlamoqchisiz"))
            kod = input(f"1.mahsulot kamaytirish \n2.o'chirish \n3.savatni bo'shatish \n4.chiqish")
            if kod == "1":
                for i in user.savat:
                    if i.id == id:
                        ayir = int(input("nechta ayirmoqchisi"))
                        if ayir > i.miqdor:
                            print("xato miqdor")
                        else:
                            i.miqdor -= ayir
            elif kod == "2":
                for i in user.savat:
                    if i.id == id:
                        user.savat.remove(i)
                        print("mahsulot savatdan olib tashlanidi")
            elif kod == "3":
                for i in user.savat:
                    if i.id == id:
                        user.savat.clear()
            elif kod == "4":
                return
            else:
                print("ko'rsatilganlaridan birini tanlang")

        elif tanlov == "3":
            print("savatdan chiqdingiz")
            return
        else:
            print("1,2 yoki 3 ni tanlang")

    def buyurtmalarim(self, user: User):
        print("---sotib olingan mahsulotlar---")
        if len(user.sotibolingan) == 0:
            print("siz hali hech qanaqa mahsulot sotib olmagansiz")
            return
        jami = 0
        for item in user.sotibolingan:
            print(f"id:{item.id} | title:{item.title} | narxi:{item.narxi}so'm")
            jami += item.narxi
        print(f"jami summa:{jami}so'm")

    def user_info(self):
        print("---foydalanuvchilar---")
        count = 0
        for item in self.user:
            if item.is_admin:
                continue
            count += 1
            print(f"{count}.ismi:{item.ism} familya:{item.familya}")

        try:
            kod = int(input("buyurtmalarni ko'rish uchun foydalanuvchi tartib raqamini kiriting"))
            if 1 <= kod <= len(self.user):
                t_user = self.user[kod]
                print("---Foydalanuvchi ma'lumoti---")
                print(
                    f"ismi:{t_user.ism} \nfamilya:{t_user.familya} \nphone:{t_user.phone} \nemail:{t_user.email} \nyosh:{t_user.age}")
                print("---sotib olingan mahsulotlari---")
                if t_user.sotibolingan:
                    for item in t_user.sotibolingan:
                        print(f"{item.title}|{item.narxi}so'm|{item.miqdor}|{item.tur}")
                else:
                    print("hech qanday buyurtma yo'q")
            else:
                print("ko'rsatilganlaridan birini tanlang")
        except:
            print("faqat raqam kiriting")

    def login(self):
        ismi = input("username: ")
        password = input("password: ")
        count = 0
        for item in self.user:
            count += 1
            if item.ism == ismi and item.password == password:
                return item, True
            else:
                if count == len(self.user):
                    return 0, False

    def view_balance(self):
        print(f"Shop balance:{self.balanse}so'm")


shop = Shop("Shop1", 998441257896)

admin = User("admin", "admin", 12234, 23, "admin@gmail.com", '1234')
admin.is_admin = True
shop.user.append(admin)
shop.user.append(u1)
shop.user.append(u3)


def generate_chek_text(user, shop, chek_id):
    import datetime
    now = datetime.datetime.now()

    chek_text = f"Savdo cheki/Sotuv '{shop.title}'\n"
    chek_text += f"{shop.address if hasattr(shop, 'address') else ''}\n"
    chek_text += f"Chek raqami: {chek_id}  Marketpieys nomi: {shop.title} {now.strftime('%d.%m.%Y, %H:%M')}\n"
    chek_text += "-" * 50 + "\n"
    chek_text += f"{'Nomi':20}{'Soni':10}{'Narxi':15}\n"

    jami = 0
    for item in user.sotibolingan:
        item_total = item.narxi * item.miqdor
        chek_text += f"{item.title:20}{item.miqdor:<10}{item.narxi:<15.2f}\n"
        jami += item_total

    chek_text += "-" * 50 + "\n"
    chek_text += f"Jami to`lov: {jami:.2f} so'm\n"
    chek_text += f"QQS qiymati: 0.00  QQS foizi: 0%\n"
    chek_text += f"Naqd pul: 0.00  Bank kartalari: {jami:.2f}  Bank kartasi turi: Shaxsiy\n"
    chek_text += f"Fiskal belgi: \n"

    return chek_text


def generate_qr(chek_text, filename):
    qr = qrcode.QRCode(version=1, box_size=5, border=4)
    qr.add_data(chek_text)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')
    img.save(filename)
    print(f"QR kod saqlandi: {filename}")


def create_chek(user, shop, chek_id):
    text = generate_chek_text(user, shop, chek_id)

    print("\n--- SIZNING CHEKINGIZ ---")
    print(text)

    qr_file = f"chek_{user.ism}_{chek_id}.png"
    generate_qr(text, qr_file)

    return qr_file


def save_chek_word(user, shop, qr_file, chek_id):
    doc = Document()

    doc.add_heading(f"Savdo cheki / Sotuv '{shop.title}'", level=1)

    import datetime
    now = datetime.datetime.now()
    doc.add_paragraph(

        f"Chek raqami: {shop.last_id}  Marketpieys nomi: {shop.title} {now.strftime('%d.%m.%Y, %H:%M')}")
    doc.add_paragraph("-" * 50)

    table = doc.add_table(rows=1, cols=3)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Nomi'
    hdr_cells[1].text = 'Soni'
    hdr_cells[2].text = 'Narxi'

    jami = 0
    for item in user.sotibolingan:
        item_total = item.narxi * item.miqdor
        row_cells = table.add_row().cells
        row_cells[0].text = str(item.title)
        row_cells[1].text = str(item.miqdor)
        row_cells[2].text = f"{item.narxi:.2f}"
        jami += item_total

    doc.add_paragraph("-" * 50)
    doc.add_paragraph(f"Jami to'lov: {jami:.2f} so'm")
    doc.add_paragraph("QQS qiymati: 0.00  QQS foizi: 0%")
    doc.add_paragraph(f"Naqd pul: 0.00  Bank kartalari: {jami:.2f}  Bank kartasi turi: Shaxsiy")
    doc.add_paragraph("Fiskal belgi:")

    doc.add_picture(qr_file, width=Inches(2))

    word_file = f"chek_{chek_id}_{user.ism}.docx"
    doc.save(word_file)
    print(f"Chek Word faylga saqlandi: {word_file}")


def admin1(sh: shop, u: User):
    b = True
    if b:
        print("===========================")
        print("====XUSH KELIBSIZ Admin====")
        b = False
    while True:
        print("===========================")
        kod = input("1.add product\n2.view product\n3.user malumotlari \n4.balans \n5.bosh sahifa")
        print("===========================")
        if kod == "1":
            print("===============================")
            sh.add_product()
        elif kod == "2":
            print("===============================")
            sh.view_product()
        elif kod == "3":
            print("===============================")
            sh.user_info()
        elif kod == "4":
            print("===============================")
            sh.view_balance()
        elif kod == "5":
            print("===============================")
            boshsahifa(sh)


def user(sh: Shop, u: User):
    b = True
    if b:
        print("=====================")
        print("====XUSH KELIBSIZ====")
        b = False
    while True:
        print("=====================")
        kod = input(
            "1.edit \n2.view product \n3.savatnni ko'rish va buyurtma berish \n4.buyurtma tarixi \n5.bosh sahifa")
        print("=====================")
        if kod == "1":
            print("===============================")
            u.edit()
        elif kod == "2":
            print("===============================")
            sh.view_product_user(u)
        elif kod == "3":
            print("===============================")
            sh.view_savat(u)
        elif kod == "4":
            print("===============================")
            sh.buyurtmalarim(u)
        elif kod == "5":
            print("===============================")
            boshsahifa(sh)


def shop_manager(sh: Shop):
    while True:
        item = sh.login()
        if item[1]:
            if item[0].is_admin:
                admin1(sh, item[0])
            else:
                user(sh, item[0])
        else:
            print("login yoki parol  xato")


def boshsahifa(sh: Shop):
    b = True
    if b:
        print("=====================")
        print("====BOSH SAHIFA====")
        b = False
    while True:
        print("=====================")
        kod = input("1.kirish\n2.ro'yxatdan o'tish\n3.break")
        print("=====================")
        if kod == "1":
            print("===============================")
            shop_manager(sh)
        elif kod == "2":
            print("===============================")
            shop.regstratsia()
        elif kod == "3":
            break
        else:
            print("ko'rsatilganlaridan birini tanlang")


boshsahifa(shop)