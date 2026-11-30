import os
import shutil

siralama_kurallari ={
    "documents":[".doc",".pdf",".txt"],
    "images" : [".png",".jpg"]
}
for klasor in siralama_kurallari.keys():
    os.makedirs(klasor,exist_ok=True)
for dosya in os.listdir():
    if os.path.isfile(dosya):
        uzanti = os.path.splitext(dosya)[1]
        for klasor,uzantilar in siralama_kurallari.items():
            if uzanti in uzantilar:
                hedef = os.path.join(klasor,dosya)
                shutil.move(dosya,hedef)
                print("Başarıyla taşındı")