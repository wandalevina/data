import pandas as pd

# 1️⃣ Import file Excel
file_path = "nilai_mahasiswa.xlsx"
data = pd.read_excel(file_path)

# 2️⃣ Hitung rata-rata berbobot
data['Rata-rata'] = (data['Nilai Tugas'] * 0.30) + \
                    (data['Nilai UTS'] * 0.30) + \
                    (data['Nilai UAS'] * 0.40)

# 3️⃣ Tambahkan kolom Status
data['Status'] = data['Rata-rata'].apply(
    lambda x: "Lulus" if x >= 75 else "Tidak Lulus"
)

# 4️⃣ Urutkan berdasarkan nilai tertinggi
data = data.sort_values(by='Rata-rata', ascending=False)

# 5️⃣ Tampilkan 5 mahasiswa dengan nilai tertinggi
print("\nTop 5 Mahasiswa dengan Nilai Tertinggi:")
print(data[['NIM', 'Nama Mahasiswa', 'Rata-rata', 'Status']].head())

# 6️⃣ Simpan hasil ke file Excel baru
output_file = "rekap_nilai.xlsx"
data.to_excel(output_file, index=False)

print(f"\nFile rekap telah disimpan sebagai: {output_file}")
