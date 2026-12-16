listkota = [
    'Jakarta', 'Surabaya','Depok','Bekasi','Solo',
    'Jpgjakarta','Semarang','Makasar'
]

KotaYangDicari = input('ketik nama yang kamu cari')

for i,kota in enumerate(listkota):
    # kita ubah katanya ke Lowercasen agar
    # menjadi case insenstive
    if kota.lower() == KotaYangDicari.lower():
        print('kota yang anda cari berada pada indeks',)
        break
    else:
        print('maaf,kota yang anda cari tidak ada')