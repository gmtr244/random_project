# Random ama İşlevsel Projeler

Bu depo içinde birbirinden bağımsız, küçük ama çalışan 3 farklı proje bulunuyor.

## 1) Harcama Takipçi
- **Klasör:** `projects/harcama-takipci`
- **Dosya:** `expense_tracker.py`
- **Ne yapar?** Harcama ekler, JSON dosyasına kaydeder ve kategori bazlı özet çıkarır.

Çalıştırma:
```bash
python3 projects/harcama-takipci/expense_tracker.py ekle 120 market "haftalık alışveriş"
python3 projects/harcama-takipci/expense_tracker.py ozet
```

## 2) Şifre Üretici
- **Klasör:** `projects/sifre-uretici`
- **Dosya:** `password_generator.py`
- **Ne yapar?** Rastgele şifre üretir ve şifre gücü tahmini yapar.

Çalıştırma:
```bash
python3 projects/sifre-uretici/password_generator.py 14
python3 projects/sifre-uretici/password_generator.py 10 --sembolsuz
```

## 3) Not Hesaplayıcı
- **Klasör:** `projects/not-hesaplayici`
- **Dosya:** `grade_calculator.py`
- **Ne yapar?** Vize/final/quiz puanlarından ağırlıklı ortalama ve harf notu hesaplar.

Çalıştırma:
```bash
python3 projects/not-hesaplayici/grade_calculator.py 70 80 --quiz 90
```

## Hızlı test
Aşağıdaki komutlar temel fonksiyonelliği test eder:
```bash
python3 projects/harcama-takipci/expense_tracker.py ekle 50 ulasim "otobüs kart"
python3 projects/harcama-takipci/expense_tracker.py ozet
python3 projects/sifre-uretici/password_generator.py 12
python3 projects/not-hesaplayici/grade_calculator.py 65 75 --quiz 80
```
