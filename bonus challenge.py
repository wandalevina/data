import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1️⃣ Import file Excel
file_path = "nilai_mahasiswa.xlsx"
data = pd.read_excel(file_path)

# 2️⃣ Hitung rata-rata berbobot
data['Rata-rata'] = (data['Nilai Tugas'] * 0.30) + \
                    (data['Nilai UTS'] * 0.30) + \
                    (data['Nilai UAS'] * 0.40)

# ✅ 2 digit desimal & pembulatan ke atas
data['Rata-rata'] = np.ceil(data['Rata-rata'] * 100) / 100

# 3️⃣ Kolom Status
data['Status'] = data['Rata-rata'].apply(
    lambda x: "Lulus" if x >= 75 else "Tidak Lulus"
)

# 4️⃣ Urutkan dari nilai tertinggi
data = data.sort_values(by='Rata-rata', ascending=False)

# 5️⃣ Tampilkan Top 5 mahasiswa
top5 = data[['NIM', 'Nama Mahasiswa', 'Rata-rata', 'Status']].head()
print("\nTop 5 Mahasiswa dengan Nilai Tertinggi:")
print(top5)

# ✅ 6️⃣ Visualisasi Grafik Top 5 (bar chart)
plt.figure()
plt.bar(top5['Nama Mahasiswa'], top5['Rata-rata'])
plt.xlabel("Nama Mahasiswa")
plt.ylabel("Rata-rata Nilai")
plt.title("Top 5 Nilai Mahasiswa")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 7️⃣ Simpan hasil ke file Excel
output_file = "rekap_nilai.xlsx"
data.to_excel(output_file, index=False)

print(f"\nFile rekap telah disimpan sebagai: {output_file}")
