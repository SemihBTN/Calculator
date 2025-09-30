def hesapla(x,y,islem):
    if islem == "+":
        return x+y
    if islem == "-":
        return x-y
    if islem == "*":
        return x*y
    if islem == "/":
        return x/y
    else:
        return ("Böyle bir işlem yok,bir daha deneyiniz.")

while True:
     islem = input("İşlem seçiniz (+-*/) veya çıkmak için q'ya basınız.")
     if islem.lower() == "q":
          print("Program sonlandırıldı.")
          break   
     if islem not in ["+","-","*","/"]:
          print("Lütfen işlem seçiniz")
          continue
     try:
        x = int(input("Sayı giriniz : "))
        y = int(input("Sayı giriniz : "))
        print(hesapla(x,y,islem))
     except:
        print("Sayıları doğru girin!")