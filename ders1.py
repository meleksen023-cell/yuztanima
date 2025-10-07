import csv

# CSV dosyasının yolu (raw string kullanarak)
dosya_yolu = r"C:\Users\User\Desktop\yuzler.csv"

# CSV dosyasını oku ve verileri bir liste olarak sakla
with open(dosya_yolu, newline='') as dosya:
    okuyucu = csv.reader(dosya)
    for satir in okuyucu:
        print(satir)  # Satırdaki verileri ekrana yazdırabilirsiniz
