---
name: kontrol
description: Projenin test kontrolünü çalıştırır ve sonucu özetler.
---

Proje kökünde `.claude/kontrol.json` dosyasındaki `test` komutunu çalıştır.
Komut boşsa "test komutu tanımlı değil" de ve dur.

- Düşerse: ilk hata satırını ve dosya:satır bilgisini yaz, sonra düzelt.
- Geçerse: tek satır "test geçti" yaz. Uzun çıktı dökme.
