while True:
    sayı1 = float(input("lütfen bir sayı giriniz="))
    sayı2 = float(input("lütfen 2. sayıyı giriniz="))
    islem = input("yapmak istediğiniz işlemi giriniz (+,-,*,/): ")

    if islem == "+":
        print("Sonuç= ", (sayı1 + sayı2))
    elif islem == "-":
        print("Sonuç= ", (sayı1 - sayı2))
    elif islem == "*":
        print("Sonuç= ", (sayı1 * sayı2))
    elif islem == "/":
        print("Sonuç= ", (sayı1 / sayı2))
    else:
        print("Böyle bir işlem yoktur")

    devam = input("Tekrar yapmak ister misiniz? (e/h): ")
    if devam.lower() != "e":
        print("Program sonlandırıldı.")
        break
         
    
