import random


def sayi_tahmin_oyunu():
  """1 ile 100 arasında rastgele tutulan sayıyı 7 hakta bulma oyunu."""
  hedef = random.randint(1, 100)
  hak = 7

  print("=== Sayı Tahmin Oyununa Hoş Geldiniz ===")
  print("1 ile 100 arasında bir sayı tuttum. Toplam 7 tahmin hakkınız var.\n")

  while hak > 0:
    try:
      tahmin = int(input(f"Kalan hak ({hak}) - Tahmininiz: "))
    except ValueError:
      print("Hata: Lütfen sadece tam sayı girin! (Hakkınız düşmedi)\n")
      continue

    if tahmin < 1 or tahmin > 100:
      print(
          "Uyarı: Lütfen 1 ile 100 arasında bir sayı girin! (Hakkınız"
          " düşmedi)\n"
      )
      continue

    if tahmin == hedef:
      print(f"\nTebrikler! {hedef} sayısını doğru bildiniz.")
      return
    elif tahmin < hedef:
      print("Daha BÜYÜK bir sayı girin.\n")
    else:
      print("Daha KÜÇÜK bir sayı girin.\n")

    hak -= 1

  print(f"\nHakkınız bitti! Tutulan sayı {hedef} idi.")


if __name__ == "__main__":
  sayi_tahmin_oyunu()
