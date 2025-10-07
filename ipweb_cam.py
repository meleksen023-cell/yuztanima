import cv2

def main():
    # Kamera cihazını yakalayın
    cap = cv2.VideoCapture(0)  # 0, bilgisayarınızdaki ilk kamera demektir. Birden fazla kamera varsa 1, 2, vb. kullanabilirsiniz.

    # Kamera başlatılamazsa çıkış yap
    if not cap.isOpened():
        print("Kamera açılamadı!")
        return

    # Sonsuz döngü
    while True:
        # Kameradan bir kare alın
        ret, frame = cap.read()

        # Kare alınamazsa çıkış yap
        if not ret:
            print("Kare alınamadı!")
            break

        # Alınan kareyi ekrana göster
        cv2.imshow('Kamera', frame)

        # 'q' tuşuna basıldığında çıkış yap
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Kullanılan kaynakları serbest bırak
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
