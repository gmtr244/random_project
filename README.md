# Open Multi-Project Playground (EN-TR)

Bu repo **açık kaynak** ve herkese açık kalacak şekilde lisanslandı.
This repository is **open-source** and designed to stay open for everyone.

- License / Lisans: **Apache-2.0** (`LICENSE` dosyasına bakın).

## Mevcut Basit Projeler (Eski set - şimdilik duruyor)
- `projects/harcama-takipci/expense_tracker.py`
- `projects/sifre-uretici/password_generator.py`
- `projects/not-hesaplayici/grade_calculator.py`

## Yeni ve Daha Güçlü Projeler (Her dil için)

### 1) Python Game — Macera Oyunu
- Path: `projects/python-macera-oyunu/adventure_game.py`
- Özellik: EN/TR dil desteği, dallanan hikaye, path tabanlı oyun.

```bash
python3 projects/python-macera-oyunu/adventure_game.py --lang tr --path left,right
python3 projects/python-macera-oyunu/adventure_game.py --lang en --path right
```

### 2) JavaScript (Node.js) — Görev Planlayıcı
- Path: `projects/js-gorev-planlayici/task_planner.mjs`
- Özellik: Görev ekleme/tamamlama/özet, JSON persist.

```bash
node projects/js-gorev-planlayici/task_planner.mjs add "deploy" high
node projects/js-gorev-planlayici/task_planner.mjs done 1
node projects/js-gorev-planlayici/task_planner.mjs summary
```

### 3) Go — API Gözlemci (Concurrent Uptime Checker)
- Path: `projects/go-api-gozlemci/main.go`
- Özellik: Birden fazla URL'yi paralel kontrol eder, JSON rapor üretir.

```bash
go run projects/go-api-gozlemci/main.go https://example.com https://httpbin.org/status/503
```

### 4) Rust — Zindan Savaş Simülasyonu
- Path: `projects/rust-zindan-simulasyonu`
- Özellik: Character statlarına göre boss savaşı sonucu, unit test içerir.

```bash
cargo run --manifest-path projects/rust-zindan-simulasyonu/Cargo.toml -- 35 10
cargo test --manifest-path projects/rust-zindan-simulasyonu/Cargo.toml
```

### 5) Java — Kütüphane CLI
- Path: `projects/java-kutuphane-cli/LibraryApp.java`
- Özellik: Kitap listeleme ve ödünç alma simülasyonu.

```bash
javac projects/java-kutuphane-cli/LibraryApp.java
java -cp projects/java-kutuphane-cli LibraryApp list
java -cp projects/java-kutuphane-cli LibraryApp borrow "Clean Code"
```

## Testler / Validation
```bash
pytest -q
cargo test --manifest-path projects/rust-zindan-simulasyonu/Cargo.toml
```
