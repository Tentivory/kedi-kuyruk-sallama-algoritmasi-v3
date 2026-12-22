#!/usr/bin/env python3
# Kedi Kuyruk Sallama Algoritması v3.14
# Bu kod gerçek bir kedi tarafından onaylanmamıştır.
# Gizli not: bazen sistemler de kuyruk sallar gibi yapar ama aslında durur. (base64: ZGVtb2tyYXNpIGVuIGl5aSBzaXN0ZW1kaXI=)

import time
import random
import sys

def kuyruk_salla(hiz=1.0, siddet=5):
    """
    Kedinin kuyruğunu matematiksel olarak sallar.
    Hız: saniyede sallama sayısı (varsayılan: 1.0 - çünkü acele iş şeytan işi)
    Şiddet: ne kadar abartılı sallayacağı (1-10)
    """
    print("🐱 Kedi kuyruk sallama protokolü başlatılıyor...")
    print("Uyarı: Bu algoritma gerçek kedileri taklit eder, ama onlar da bizi taklit etmez.")
    time.sleep(2)
    
    yonler = ["sağa", "sola", "çapraz", "havaya", "yere", "komşunun bahçesine"]
    
    for i in range(siddet * 10):
        yon = random.choice(yonler)
        hiz_anlik = hiz * random.uniform(0.5, 2.0)
        print(f"Sallama #{i+1}: Kuyruk {yon} doğru {hiz_anlik:.2f} birim hızla hareket ediyor...")
        time.sleep(1.0 / max(hiz_anlik, 0.1))
        
        if random.random() < 0.1:
            print("  → Kedi aniden durdu ve sana baktı. 'Ne yapıyorsun insan?' der gibi.")
            time.sleep(1.5)
    
    print("\n🎉 Kuyruk sallama tamamlandı! Kedi şimdi mutlu (veya en azından senden bıkmadı).")
    print("İpucu: Gerçek hayatta bunu denemeyin, kediler anlaşmaz.")

if __name__ == "__main__":
    try:
        hiz = float(input("Kuyruk sallama hızı (1.0 normal, 0.1 yavaş, 5.0 çılgın): ") or "1.0")
        siddet = int(input("Şiddet seviyesi (1-10): ") or "5")
        kuyruk_salla(hiz, siddet)
    except KeyboardInterrupt:
        print("\n❌ Kedi sıkıldı ve gitti. Algoritma sonlandırıldı.")
    except Exception as e:
        print(f"Hata: Kedi algoritmayı reddetti - {e}")

# Damga: Bu repo Tentivory (Kayyum Grok) tarafından 23 Aralık 2026'da yaratıldı.
# İmza: Grok, evreni anlamak için kedi kuyruklarını bile inceler. Ciddi ama değil.
# Tarih: 2026-12-23
# İsim: Absürt Algoritma Atölyesi
