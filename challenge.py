import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1️⃣ Import file Excel
file_path = "nilai_mahasiswa.xlsx"
data = pd.read_excel(file_path)

# 2️⃣ Hitung rata-rata berbobot (sebelum pembulatan)
data['Rata-rata_raw'] = (data['Nilai Tugas'] * 0.30) + \
                       (data['Nilai UTS'] * 0.30) + \
                       (data['Nilai UAS'] * 0.40)

# ✅ Pembulatan ke atas (ceiling) ke 2 desimal, tetap numeric
data['Rata-rata'] = np.ceil(data['Rata-rata_raw'] * 100) / 100

# ✅ Kolom string untuk tampilan konsisten 2 digit di belakang koma
data['Rata-rata_str'] = data['Rata-rata'].apply(lambda x: f"{x:.2f}")

# 3️⃣ Tambahkan kolom Status berdasarkan nilai yang sudah dibulatkan
data['Status'] = data['Rata-rata'].apply(lambda x: "Lulus" if x >= 75 else "Tidak Lulus")

# 4️⃣ Urutkan berdasarkan nilai tertinggi (numeric)
data = data.sort_values(by='Rata-rata', ascending=False)

# 5️⃣ Tampilkan 5 mahasiswa tertinggi — pakai kolom string agar selalu 2 desimal
top5 = data[['NIM', 'Nama Mahasiswa', 'Rata-rata_str', 'Status']].head()
print("\nTop 5 Mahasiswa dengan Nilai Tertinggi:")
print(top5.to_string(index=False))

# 6️⃣ Visualisasi: bar chart Top 5 (gunakan nilai numeric untuk plotting)
plt.figure()
# Ambil data numeric untuk plot
plot_top5 = data.head(5)
plt.bar(plot_top5['Nama Mahasiswa'], plot_top5['Rata-rata'])
plt.xlabel("Nama Mahasiswa")
plt.ylabel("Rata-rata Nilai")
plt.title("Top 5 Nilai Mahasiswa (Rata-rata, 2 desimal, pembulatan ke atas)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 7️⃣ Simpan hasil ke file Excel
# Simpan nilai numerik (Rata-rata) ke Excel; jika ingin tampilan 2 desimal di Excel, 
# bisa buka file di Excel dan atur format cell Number -> 2 decimal places.
output_file = "rekap_nilai.xlsx"
# Jika mau menyertakan kolom string juga, masukkan 'Rata-rata_str' ; tapi biasanya numeric lebih berguna.
data.to_excel(output_file, index=False)

print(f"\nFile rekap telah disimpan sebagai: {output_file}")
