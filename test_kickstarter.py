import time
import pytest
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier

# 1. BİRİM TESTİ FONKSİYONU (Günlük bütçe hesabı)
def gunluk_butce_hesapla(butce, gun):
    if butce <= 0 or gun <= 0:
        raise ValueError("Bütçe ve süre 0'dan büyük olmalıdır.")
    return round(butce / gun, 2)

# 2. ENTEGRASYON TESTİ İÇİN TAHMİN AKIŞI (Ön işleme + Model)
def kampanya_tahmin_et(model, tur_kodu, butce, gun):
    g_butce = gunluk_butce_hesapla(butce, gun)
    girdi = pd.DataFrame([[tur_kodu, butce, gun, g_butce]],
                         columns=["tur_kodu", "usd_goal_real", "sure_gun", "gunluk_butce"])
    olasilik = model.predict_proba(girdi)[0][1]
    return round(olasilik * 100, 2)

# --- PYTEST TEST SENARYOLARI ---

# Test 1: Birim Testi (Normal Hesaplama)
def test_birim_gunluk_butce():
    assert gunluk_butce_hesapla(3000, 30) == 100.0
    assert gunluk_butce_hesapla(1500, 15) == 100.0

# Test 2: Birim Testi (Sınır Değer & Hata Kontrolü - 0 ve Negatif Girdi)
def test_birim_sinir_degerler():
    with pytest.raises(ValueError):
        gunluk_butce_hesapla(0, 30)
    with pytest.raises(ValueError):
        gunluk_butce_hesapla(5000, -10)

# Test 3: Entegrasyon Testi (Veri Dönüşümü + ML Modeli Birlikte Çalışma)
def test_entegrasyon_model_tahmini():
    X_ornek = pd.DataFrame([
        [0, 5000, 30, 166.67],
        [1, 150000, 15, 10000.0],
        [0, 2000, 20, 100.0],
        [1, 80000, 30, 2666.67]
    ], columns=["tur_kodu", "usd_goal_real", "sure_gun", "gunluk_butce"])
    y_ornek = [1, 0, 1, 0]

    model = GradientBoostingClassifier(random_state=42)
    model.fit(X_ornek, y_ornek)

    sonuc = kampanya_tahmin_et(model, tur_kodu=0, butce=4000, gun=20)
    assert 0.0 <= sonuc <= 100.0

# Test 4: Kara Kutu Testi (Süre Alt ve Üst Sınır Değerleri: 1 Gün ve 90 Gün)
def test_kara_kutu_sure_sinirlari():
    assert gunluk_butce_hesapla(1000, 1) == 1000.0
    assert gunluk_butce_hesapla(9000, 90) == 100.0

# Test 5: Sistem / Performans Testi (Tahmin Yanıt Süresi < 1.0 Saniye)
def test_sistem_performans_hizi():
    X_ornek = pd.DataFrame([
        [0, 5000, 30, 166.67],
        [1, 150000, 15, 10000.0],
        [0, 2000, 20, 100.0],
        [1, 80000, 30, 2666.67]
    ], columns=["tur_kodu", "usd_goal_real", "sure_gun", "gunluk_butce"])
    y_ornek = [1, 0, 1, 0]

    model = GradientBoostingClassifier(random_state=42)
    model.fit(X_ornek, y_ornek)

    baslangic = time.time()
    sonuc = kampanya_tahmin_et(model, tur_kodu=1, butce=25000, gun=30)
    gecen_sure = time.time() - baslangic

    assert 0.0 <= sonuc <= 100.0
    assert gecen_sure < 1.0
