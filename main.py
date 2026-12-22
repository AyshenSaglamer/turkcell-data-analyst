print("Merhaba") 
print("Turkcell")

# Değişkenler
# Tanımlandığı noktadan itibaren bir değeri tutan, o değere ismiyle ulaşmamızı sağlayan yapıdır.
# Programın akışında değeri değişebilir.
name = "Halit"
print(name)
name = "Ahmet"
print(name)
age = 10
print(type(age))

# --- Değişkenler: Detaylı Anlatım ---
#
# 1) Değişken nasıl oluşturulur?
#    Python'da değişken tanımlamak için ayrı bir anahtar kelime (var, let, int ...) yoktur.
#    İlk atama yapıldığı anda değişken oluşur:
#        name = "Halit"
#    Soldaki (name) değişkenin adı, "=" atama operatörü, sağdaki ("Halit") ise değerdir.
#    "=" matematikteki eşitlik değildir; "sağdaki değeri soldaki isme bağla" demektir.
#
# 2) Değişken aslında bir etikettir (referans)
#    Python'da değişken, değerin kendisini içinde saklayan bir kutu değil,
#    bellekteki bir nesneye yapıştırılmış bir isim etiketidir.
#    name = "Halit" yazınca bellekte "Halit" nesnesi oluşur ve name ona işaret eder.
#    name = "Ahmet" yazınca "Halit" değişmez; etiket yeni nesneye ("Ahmet") taşınır.
#    Artık hiçbir ismin göstermediği "Halit" nesnesini Python bellekten kendisi temizler
#    (garbage collection).
#        a = [1, 2]
#        b = a          # kopya değil, aynı listeye ikinci bir etiket
#        b.append(3)
#        print(a)       # [1, 2, 3] -> a da değişmiş görünür
#
# 3) Yukarıdaki kodda ne oluyor?
#    7. satır : name -> "Halit"
#    8. satır : ekrana Halit yazılır
#    9. satır : name -> "Ahmet" (eski değer artık erişilemez)
#    10. satır: ekrana Ahmet yazılır
#    Kod yukarıdan aşağıya çalışır; print hangi satırdaysa o andaki değeri görür.
#    Değişken, tanımlandığı satırdan ÖNCE kullanılırsa NameError hatası alınır:
#        print(age)     # NameError: name 'age' is not defined
#        age = 25
#
# 4) Dinamik tip (dynamic typing)
#    Tip değişkene değil, değere aittir. Bu yüzden aynı değişkene farklı tipte
#    değerler atanabilir:
#        x = 10         # int
#        x = "on"       # str  -> hata vermez
#    Bir değerin tipini görmek için type() kullanılır:
#        print(type(x)) # <class 'str'>
#
# 5) Temel veri tipleri
#    str   : metin              -> name = "Halit"
#    int   : tam sayı           -> age = 25
#    float : ondalıklı sayı     -> price = 19.99
#    bool  : doğru / yanlış     -> is_active = True
#    None  : "değer yok"        -> result = None
#
# 6) İsimlendirme kuralları (zorunlu)
#    - Harf veya alt çizgi (_) ile başlar, rakamla başlayamaz:  1name  (hatalı)
#    - Sadece harf, rakam ve alt çizgi içerir; boşluk ve tire olmaz:  first-name  (hatalı)
#    - Büyük/küçük harfe duyarlıdır: name, Name ve NAME üç ayrı değişkendir.
#    - Python'un ayrılmış kelimeleri kullanılamaz: if, for, class, def, True, None ...
#
# 7) İsimlendirme alışkanlıkları (zorunlu değil, PEP 8 standardı)
#    - snake_case kullanılır:           first_name, total_price
#    - İsim, tuttuğu değeri anlatmalı:  x yerine customer_count
#    - Sabit kabul edilen değerler büyük harfle yazılır: MAX_SPEED = 120
#      (Python bunu engellemez, sadece "bunu değiştirme" anlamına gelen bir işarettir.)
#    - print, list, str gibi hazır isimleri değişken adı yapmayın; yaparsanız
#      o fonksiyonu ezmiş olursunuz:  print = 5  -> artık print("...") çalışmaz.
#
# 8) Çoklu atama
#        a, b = 1, 2        # a=1, b=2
#        x = y = 0          # ikisi de aynı değeri gösterir
#        a, b = b, a        # geçici değişken olmadan değer takası
#
# 9) Değişkeni metin içinde kullanma (f-string)
#        print(f"Merhaba {name}")   # Merhaba Ahmet


yas = 18
canEnter = True
# yaş >= 18 yaş < 18
#  Karar Blokları
if yas >= 18:
    canEnter = True
    print("if çalıştı")     # indentation (indent)
else:
    canEnter = False
    print("else çalıştı")     # indentation (indent)
print("if-Else bloğu bitti")
#

# 1 blok içeri => 4 boşluk içerden başla.

# Döngüler => 
# Bir kod bloğunu N adet tekrar çalıştırmak için kullanılır.
for i in range(5):
    print("Merhaba")
#
# index = 0
phone_numbers = [ "905551234567", "+905551234567", "5551234567", "05551234567", "0","abc" ]

# Döngüyle tüm telefon numaralarını kontrol et, hepsi şu formatta olmak zorunda : +90 XXX XXX XX XX
# Hepsini bu formata uygun hale getir.
# Telefon olmaya uygun bir veri değilse, o veriyi atla ve yeni listeye yazma.
# 
valid_phone_numbers = []
for i in range(len(phone_numbers)):
    number = phone_numbers[i]
    if number.startswith("90"):
        number = "+" + number
    elif not number.startswith("+90"):
        if number.startswith("0"):
            number = "+9" + number
        else:
            number = "+90" + number
    if len(number) == 13 and number[1:].isdigit():
        valid_phone_numbers.append(number)
print(valid_phone_numbers)
# 
# Fonksiyonlar - Methodlar

# definition fonksiyon_adı(parametre1, parametre2, ...)
def validate_phone_numbers(phone_numbers):
    print("Çalışıyor...")
    valid_phone_numbers = []
    for i in range(len(phone_numbers)):
        number = phone_numbers[i]
        if number.startswith("90"):
            number = "+" + number
        elif not number.startswith("+90"):
            if number.startswith("0"):
                number = "+9" + number
            else:
                number = "+90" + number
        if len(number) == 13 and number[1:].isdigit():
            valid_phone_numbers.append(number)
    return valid_phone_numbers
print("*******")
another_data = [ "905318549785", "+905318549785", "5318549785", "90231421321", "0","abc" ]
print(validate_phone_numbers(another_data))
print(validate_phone_numbers(["905551234567", "05551234567", "abc"]))

# Class ve OOP => Yapay zeka ile çalışma konusu.
# Modüler yapı ve kütüphaneler. => 19:05

#Entrypoint => programın ilk açılacağı dosya. Program.cs main.py Application.java

#Modül => başka dosya, o dosyanın içindeki yapılar
import db # db.py dosyasını burda kullanmak istiyorum. -> Projemdeki farklı bir modül.
# import math # pythonın içinde built-in modül
from math import cos as cosine, sin  # pythonın içinde built-in modül

import requests
# 3. tip => 3rd party modüller
db.connect_to_db()
#math.cos(0)
cosine(0)
sin(90)
# pythonda postgresql'e bağlanacak kodu => yazabiliriz.
# 1000+ satırlık kodu zaten yazmış, paket olarak yayınlamış.

# http isteği atmak

## Docker'da postgresql kuracağız, Modelleme ve SQL öğrenicez.