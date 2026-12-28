---
name: kapat
description: İşi kapatır: test, kayıt, temizlik kontrolü.
---

Sırayla yap:

1. `.claude/kontrol.json` içindeki `test` komutunu çalıştır; düşerse düzelt ve tekrar çalıştır.
2. Davranış değiştiyse `CLAUDE.md` ve `README` içindeki komut/kural satırlarını güncelle.
3. Yeni üretilen betik ve logların `temp/scripts/` ile `temp/logs/` altında olduğunu doğrula.
4. Kullanıcıya iki satır yaz: ne değişti, hangi komut geçti (çıktı kanıtıyla).
