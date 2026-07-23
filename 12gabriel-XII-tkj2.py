def program_1():
    while True:
        input_user = input("\nMasukkan bilangan (atau ketik 'q' untuk kembali): ")

        if input_user.lower() == "q":
            break

        try:
            x = int(input_user)

            if x % 2 == 0:
                print(f"{x} adalah bilangan genap.")
            else:
                print(f"{x} adalah bilangan ganjil.")

        except ValueError:
            print("Input tidak valid! Masukkan bilangan.")


def program_2():
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))

    luas = panjang * lebar

    print(f"Luas persegi panjang adalah: {luas}")


def main():
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Program Ganjil Genap")
        print("2. Menghitung Luas Persegi Panjang")
        print("n. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            program_1()

        elif pilihan == "2":
            program_2()

        elif pilihan.lower() == "n":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid!")


main()