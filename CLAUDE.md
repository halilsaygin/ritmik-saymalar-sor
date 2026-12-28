# ritmik-saymalar-sor

## Amaç
Pardus ETAP akıllı tahtaları için ritmik sayma eğitim oyunu.

## Komutlar
- Çalıştır: `python "main.py"`

## Yığın
Python · PyGTK4 (GTK 4.0)

## Düzen kuralları
- Projeye ait betikler `temp/scripts/`, loglar `temp/logs/` altında; `temp/` git dışındadır.
- Kökte yalnız giriş dosyaları durur (`main.py`, `debian/`).
- Yeni yardımcı betik kökte bırakılmaz, `temp/scripts/` altına yazılır.

## Bitmiş sayılma ölçütü
- Test/doğrulama geçmeden iş bitmiş sayılmaz; kullanıcıya dosya yolu + çıktı kanıtı verilir.

## Paketleme kuralları (Pardus ETAP .deb)
- Kurulan dosyanın adı daima paket adıdır: `usr/share/pixmaps/<paket>.png`, `usr/share/icons/hicolor/<boyut>/apps/<paket>.png`, `usr/share/applications/<paket>.desktop`. Kaynak dosyanın adı `app_icon.png` olsa bile hedef ad paket adına çevrilir.
- Ortak adlı dosya kurulmaz (`usr/share/pixmaps/app_icon.png`, `usr/share/applications/app.desktop`). İki paket aynı yola yazarsa dpkg "... dosyasının üzerine yazılmaya çalışılıyor" hatasıyla kurulumu düşürür (yaşandı: rastgele-dort-islem-olusturucu ile ritmik-saymalar-sor).
- Uygulamanın kendi dosyaları `usr/share/<paket>/` altında durur; `.venv`, `tests/`, `__pycache__`, `*.pyc` pakete girmez.
- `build_deb.sh` ve `debian/install` aynı adlandırmayı kullanır. Derleme sonrası `dpkg-deb -c <paket>.deb | grep -E 'pixmaps|applications|icons'` çıktısında yalnız paket adıyla eşleşen dosyalar görünmelidir.
