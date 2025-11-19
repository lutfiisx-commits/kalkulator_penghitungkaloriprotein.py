# Database makanan per 100 gram
makanan = {
    "dada ayam": {"kalori": 165, "protein": 31},
    "paha ayam": {"kalori": 209, "protein": 26},
    "ayam goreng": {"kalori": 260, "protein": 28},
    "telur": {"kalori": 155, "protein": 13},
    "putih telur": {"kalori": 52, "protein": 11},
    "ikan tuna": {"kalori": 132, "protein": 29},
    "ikan lele": {"kalori": 180, "protein": 18},
    "ikan salmon": {"kalori": 208, "protein": 20},
    "daging sapi": {"kalori": 250, "protein": 26},
    "daging kambing": {"kalori": 294, "protein": 25},
    "tahu": {"kalori": 76, "protein": 8},
    "tempe": {"kalori": 192, "protein": 20},
    "nasi putih": {"kalori": 130, "protein": 2.7},
    "nasi merah": {"kalori": 110, "protein": 2.6},
    "mie instan": {"kalori": 450, "protein": 8},
    "roti tawar": {"kalori": 265, "protein": 9},
    "kentang": {"kalori": 87, "protein": 2},
    "pisang": {"kalori": 89, "protein": 1.1},
    "apel": {"kalori": 52, "protein": 0.3},
    "brokoli": {"kalori": 34, "protein": 2.8},
    "susu fullcream": {"kalori": 60, "protein": 3.2},
    "susu lowfat": {"kalori": 42, "protein": 3.4},
}

print("=== Kalkulator Kalori & Protein ===")
print("Daftar makanan tersedia:")
for m in makanan:
    print(" - " + m)

# Input nama makanan
nama = input("\nMasukkan nama makanan: ").lower().strip()

if nama not in makanan:
    print("\nMakanan tidak ditemukan. Periksa penulisan.")
else:
    # Input berat bisa gram atau kilogram
    berat_input = input("Masukkan berat (contoh: 200 gram atau 1 kg): ").lower().strip()

    # Konversi satuan
    if "kg" in berat_input:
        angka = float(berat_input.replace("kg", "").strip())
        berat_gram = angka * 1000
    else:
        angka = float(berat_input.replace("gram", "").replace("g", "").strip())
        berat_gram = angka

    # Perhitungan
    kalori_total = makanan[nama]["kalori"] * (berat_gram / 100)
    protein_total = makanan[nama]["protein"] * (berat_gram / 100)

    print("\n=== Hasil Perhitungan ===")
    print(f"Makanan: {nama.title()}")
    print(f"Berat: {berat_gram} gram")
    print(f"Total Kalori: {kalori_total:.1f} kcal")
    print(f"Total Protein: {protein_total:.1f} gram")
