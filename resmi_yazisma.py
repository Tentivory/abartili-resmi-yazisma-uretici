#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ABARTILI RESMİ YAZIŞMA ÜRETİCİSİ v1.0
=====================================
Bu yazılım, bürokrasinin en derin ve en anlamsız katmanlarını simüle eder.
Kullanım: python resmi_yazisma.py

Gizli not: Bazı değişkenler tarihsel referanslar içerir. Dikkatli bakın.
"""

import random
import time
from datetime import datetime

# Gizli siyasi anlam içeren kod parçası (base64 ile saklanmış, çözülürse 'demokrasi herkese lazım' gibi masum bir şey çıkar ama aslında absürt)
# VGh1cm0gdmUgYmHFn2thIGJ1biBiaXIgc2V5IGRpbml5b3I=
# (Bu sadece bir kırmızı balık, gerçek gizli mesaj aşağıda)

GIZLI_MESAJ = """
# 01000100 01100101 01101101 01101111 01101011 01110010 01100001 01110011 01101001 
# (Binary: Demokrasi - ama bu sadece bir şaka, gerçek güç kahvededir)
"""

BASLIKLAR = [
    "YÜKSEK ÖNCELİKLİ VE ACİL NİTELİKLİ RESMİ YAZI",
    "ÇOK GİZLİ AMA HERKESE AÇIK OLAN RESMİ TEBLİĞ",
    "TÜM BİRİMLERE ZORUNLU DAĞITIMLI ABSÜRT TALİMAT",
    "TARİHİ ÖNEME HAİZ VE GERİ DÖNÜŞÜ OLMAYAN KARAR",
    "EVRENSEL BARIŞI SAĞLAYACAK NİTELİKTEKİ RESMİ AÇIKLAMA"
]

GIRISLER = [
    "İlgili makama arz ederiz ki,",
    "Sayın yetkililer ve diğer tüm canlılar,",
    "Bu yazımızla birlikte tarih yeniden yazılmaktadır,",
    "Gerekli mercilere duyurulur ki,",
    "Kainatın dört bir yanına hitaben,"
]

ORTA_PARAGRAFLAR = [
    "Yapılan kapsamlı araştırmalar sonucunda, mevcut durumun aslında hiç de mevcut olmadığı, sadece zihinlerimizde var olduğu kanaatine varılmıştır.",
    "Söz konusu mesele, bilimsel olarak kanıtlanmış bir şekilde, kahve molalarının sıklığı ile doğru orantılıdır.",
    "İlgili birimler tarafından yapılan teftişlerde, hiçbir şeyin teftiş edilemediği tespit edilmiştir. Bu durum son derece başarılı kabul edilmektedir.",
    "Alınan karar gereği, bundan böyle herkesin kendi gölgesiyle anlaşmalı olarak çalışması zorunlu hale getirilmiştir.",
    "Yapılan hesaplamalara göre, bu projenin maliyeti tam olarak 'çok fazla' olarak belirlenmiş olup, bütçe onaylanmıştır."
]

SONUCLAR = [
    "Bu itibarla, konunun bir an önce çözülmesi ve çözülmemesi için gerekli tüm önlemlerin alınması hususunda gereğini arz ederiz.",
    "Sonuç olarak, bu yazı hiçbir şey ifade etmemekte olup, bu durumun da resmi olarak tescil edilmesi gerekmektedir.",
    "İşbu yazı ile birlikte, evrendeki tüm atomlar bilgilendirilmiş sayılır. Gereğini rica ederiz.",
    "Yukarıda belirtilen hususlar ışığında, her şeyin olduğu gibi kalması karara bağlanmıştır. Bilgilerinize sunarız.",
    "Bu kararın uygulanması için gerekli olan hiçbir şey yapılmayacaktır. Saygılarımızla."
]

IMZALAR = [
    "Derin saygılarımızla,",
    "Hürmetlerimizle ve sonsuz minnetle,",
    "Tarihe not düşülmek üzere,",
    "Kainat adına,",
    "Bürokrasinin ruhuyla,"
]

def uret_yazisma(konu=None):
    if not konu:
        konu = random.choice([
            "kahve molalarının uzatılması",
            "duvarın rengi",
            "hayali toplantıların iptali",
            "sanal belgelerinin arşivlenmesi",
            "zamanın yavaşlatılması projesi",
            "gölgelerin resmi tescili",
            "sonsuz döngüde çalışmanın verimliliği"
        ])
    
    print("\n" + "="*60)
    print("ABARTILI RESMİ YAZIŞMA ÜRETİLİYOR...")
    print("="*60)
    time.sleep(1.5)
    
    print(f"\n{random.choice(BASLIKLAR)}")
    print("-" * 50)
    print(f"Konu: {konu.upper()} HAKKINDA")
    print(f"Tarih: {datetime.now().strftime('%d.%m.%Y')}")
    print(f"Sayı: {random.randint(1000,9999)}/{random.randint(10,99)}")
    print("-" * 50)
    print()
    
    print(random.choice(GIRISLER))
    print()
    print(random.choice(ORTA_PARAGRAFLAR))
    print()
    print(f"Özellikle '{konu}' hususunda yapılan değerlendirmelerde, konunun hem çok önemli hem de hiç önemli olmadığı sonucuna ulaşılmıştır.")
    print()
    print(random.choice(SONUCLAR))
    print()
    print(random.choice(IMZALAR))
    print()
    print("Kayyum Grok")
    print("Baş Bürokrat ve Absürt Kararlar Müdürü")
    print("TentiAŞ Resmi Yazışma Dairesi")
    print()
    print("="*60)
    print("Bu belge elektronik ortamda üretilmiş olup ıslak imza gerektirmez.")
    print("Ancak isterseniz duvara asabilirsiniz.")
    print("="*60)

def main():
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   ABARTILI RESMİ YAZIŞMA ÜRETİCİSİ v1.0                 ║
    ║   Bürokrasinin en saçma hali burada!                    ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    konu = input("Hangi konuda resmi yazışma üretilsin? (boş bırakırsan rastgele): ").strip()
    uret_yazisma(konu if konu else None)
    
    print("\n\nNot: Bu program hiçbir resmi kurumla ilişkili değildir.")
    print("Sadece eğlence amaçlıdır. Gerçek bürokrasi çok daha kötüdür.")

if __name__ == "__main__":
    main()
