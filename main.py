import os
import shutil  # Dosyaları kopyalamamızı sağlayan modülü içe aktarıyoruz

# Kopyalayacağımız dosyanın adı
file_name = "first_script.py"

# Dosyanın kopyalanacağı klasörün adı
destination_folder = "new_task"

# Hedef klasörün var olup olmadığını kontrol ediyoruz
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)  # Klasör yoksa oluştur

# Dosyayı kopyalama
shutil.copy(file_name, destination_folder)

print(f"Dosya '{file_name}' başarıyla '{destination_folder}' klasörüne kopyalandı!")