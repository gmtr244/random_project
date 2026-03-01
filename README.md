# Open Multi-Project Playground (EN-TR)

Bu repo **açık kaynak** ve herkesin özgürce kullanabilmesi için Apache-2.0 ile lisanslıdır.
This repository is **open-source** under Apache-2.0 so it stays reusable and transparent.

- License / Lisans: **Apache-2.0** (`LICENSE`).
- Amaç / Goal: Her dilde çalışan, öğretici ama işlevsel mini ürünler.

## Mevcut Basit Projeler (korunuyor)
- `projects/harcama-takipci/expense_tracker.py`
- `projects/sifre-uretici/password_generator.py`
- `projects/not-hesaplayici/grade_calculator.py`

## Yeni Güçlü Projeler (Her dil için)

### 1) Python Game — Macera Oyunu
- Path: `projects/python-macera-oyunu/adventure_game.py`
- Özellik: EN/TR dil desteği, dallanan senaryo, kazanma koşulu.

```bash
python3 projects/python-macera-oyunu/adventure_game.py --lang tr --path left,right
python3 projects/python-macera-oyunu/adventure_game.py --lang en --path right
```

### 2) JavaScript (Node.js) — Görev Planlayıcı
- Path: `projects/js-gorev-planlayici/task_planner.mjs`
- Özellik: Çok kelimeli görev adı, öncelik (`low|medium|high`), JSON persist.

```bash
node projects/js-gorev-planlayici/task_planner.mjs add "deploy production" high
node projects/js-gorev-planlayici/task_planner.mjs done 1
node projects/js-gorev-planlayici/task_planner.mjs summary
```

### 3) Go — API Gözlemci (Concurrent Uptime Checker)
- Path: `projects/go-api-gozlemci/main.go`
- Özellik: Paralel URL kontrolü ve JSON sağlık raporu.

```bash
go run projects/go-api-gozlemci/main.go https://example.com https://httpbin.org/status/503
```

### 4) Rust — Zindan Savaş Simülasyonu
- Path: `projects/rust-zindan-simulasyonu`
- Özellik: Stat tabanlı boss savaşı sonucu + unit test.

```bash
cargo run --manifest-path projects/rust-zindan-simulasyonu/Cargo.toml -- 35 10
cargo test --manifest-path projects/rust-zindan-simulasyonu/Cargo.toml
```

### 5) Java — Kütüphane CLI
- Path: `projects/java-kutuphane-cli/LibraryApp.java`
- Özellik: Listeleme + boşluklu kitap adıyla ödünç alma (`Clean Code` gibi).

```bash
javac projects/java-kutuphane-cli/LibraryApp.java
java -cp projects/java-kutuphane-cli LibraryApp list
java -cp projects/java-kutuphane-cli LibraryApp borrow Clean Code
```

## Test / Validation
```bash
pytest -q
cargo test --manifest-path projects/rust-zindan-simulasyonu/Cargo.toml
```
