import json
import os
import re
import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, GObject, GLib


class NewGameWindow(Gtk.Window):
    __gsignals__ = {
        "game-started": (GObject.SignalFlags.RUN_FIRST, None, (int, int, int, int, int, int)),
    }

    COUNTING_OPTIONS = [
        "2'şer",
        "3'er",
        "4'er",
        "5'er",
        "6'şar",
        "7'şer",
        "8'er",
        "9'ar",
        "10'ar",
    ]

    @staticmethod
    def ayar_dosyasi_yolu():
        return os.path.join(GLib.get_user_config_dir(), "ritmik-saymalar-sor", "ayarlar.json")

    def __init__(self, parent=None):
        super().__init__(
            title="Yeni Oyun Ayarları",
            transient_for=parent,
            modal=True,
            default_width=940,
            default_height=450,
            resizable=False,
        )
        self.add_css_class("dialog-window")

        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        main_box.set_margin_top(20)
        main_box.set_margin_bottom(20)
        main_box.set_margin_start(24)
        main_box.set_margin_end(24)
        self.set_child(main_box)

        # Header title
        header_label = Gtk.Label(label="Yeni Oyun")
        header_label.add_css_class("dialog-header")
        header_label.set_halign(Gtk.Align.CENTER)
        main_box.append(header_label)

        # Yatay genis yerlesim: uc dikey sutun
        icerik = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=18)
        icerik.set_vexpand(True)
        main_box.append(icerik)

        sol_sutun = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        sol_sutun.set_hexpand(True)
        icerik.append(sol_sutun)

        orta_sutun = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        orta_sutun.set_hexpand(True)
        icerik.append(orta_sutun)

        sag_sutun = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        sag_sutun.set_hexpand(True)
        icerik.append(sag_sutun)

        # Counting step row
        counting_frame = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        counting_frame.add_css_class("settings-frame")

        counting_label = Gtk.Label(label="Sayma Düzeni:")
        counting_label.add_css_class("field-label")
        counting_label.set_halign(Gtk.Align.START)
        counting_label.set_hexpand(True)

        self.string_list = Gtk.StringList.new(self.COUNTING_OPTIONS)
        self.counting_dropdown = Gtk.DropDown(model=self.string_list)
        self.counting_dropdown.set_selected(0)
        self.counting_dropdown.set_valign(Gtk.Align.CENTER)

        counting_frame.append(counting_label)
        counting_frame.append(self.counting_dropdown)
        sol_sutun.append(counting_frame)

        # Start number settings group
        start_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        start_box.add_css_class("settings-frame")

        start_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        start_label_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        start_label_box.set_hexpand(True)
        start_label_box.set_valign(Gtk.Align.CENTER)

        start_label = Gtk.Label(label="Başlangıç Sayısı:")
        start_label.add_css_class("field-label")
        start_label.set_halign(Gtk.Align.START)

        start_hint = Gtk.Label(label="(0'dan başlayarak sayma: 2'şer seçilirse 2, 4, 6 ...)")
        start_hint.add_css_class("hint-label")
        start_hint.set_halign(Gtk.Align.START)
        start_hint.set_wrap(True)

        start_label_box.append(start_label)
        start_label_box.append(start_hint)

        start_adj = Gtk.Adjustment(value=2, lower=0, upper=200, step_increment=1, page_increment=2)
        self.spin_start = Gtk.SpinButton(adjustment=start_adj, climb_rate=1, digits=0)
        self.spin_start.set_valign(Gtk.Align.CENTER)

        start_row.append(start_label_box)
        start_row.append(self.spin_start)
        start_box.append(start_row)

        self.chk_random = Gtk.CheckButton(label="Rastgele başlangıç")
        self.chk_random.add_css_class("mode-radio")
        self.chk_random.set_active(False)
        self.chk_random.connect("toggled", self.on_random_start_toggled)
        start_box.append(self.chk_random)

        sol_sutun.append(start_box)

        self.counting_dropdown.connect("notify::selected", self.on_counting_changed)

        # Game Mode selection group
        mode_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        mode_box.add_css_class("settings-frame")

        mode_title = Gtk.Label(label="Oyun Modu")
        mode_title.add_css_class("settings-group-title")
        mode_title.set_halign(Gtk.Align.START)
        mode_box.append(mode_title)

        self.radio_time_only = Gtk.CheckButton(label="Sadece Süreli Mod")
        self.radio_time_only.add_css_class("mode-radio")

        self.radio_error_only = Gtk.CheckButton(label="Sadece Yanlış Sayılı Mod")
        self.radio_error_only.add_css_class("mode-radio")
        self.radio_error_only.set_group(self.radio_time_only)

        self.radio_both = Gtk.CheckButton(label="Hem Süreli Hem Yanlış Sayılı Mod")
        self.radio_both.add_css_class("mode-radio")
        self.radio_both.set_group(self.radio_time_only)
        # Default mode is the last one (Both Timed and Error Count)
        self.radio_both.set_active(True)

        self.radio_time_only.connect("toggled", self.on_mode_changed)
        self.radio_error_only.connect("toggled", self.on_mode_changed)
        self.radio_both.connect("toggled", self.on_mode_changed)

        mode_box.append(self.radio_time_only)
        mode_box.append(self.radio_error_only)
        mode_box.append(self.radio_both)
        orta_sutun.append(mode_box)

        # Game settings group
        settings_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        settings_box.add_css_class("settings-frame")

        group_title = Gtk.Label(label="Oyun Ayarları")
        group_title.add_css_class("settings-group-title")
        group_title.set_halign(Gtk.Align.START)
        settings_box.append(group_title)

        # Time limit row
        self.time_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        time_label_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        time_label_box.set_hexpand(True)
        time_label_box.set_valign(Gtk.Align.CENTER)

        time_label = Gtk.Label(label="Süre Sınırı (sn):")
        time_label.add_css_class("field-label")
        time_label.set_halign(Gtk.Align.START)

        time_hint = Gtk.Label(label="(her soru için saniye)")
        time_hint.add_css_class("hint-label")
        time_hint.set_halign(Gtk.Align.START)

        time_label_box.append(time_label)
        time_label_box.append(time_hint)

        time_adj = Gtk.Adjustment(value=5, lower=1, upper=60, step_increment=1, page_increment=5)
        self.spin_time = Gtk.SpinButton(adjustment=time_adj, climb_rate=1, digits=0)
        self.spin_time.set_valign(Gtk.Align.CENTER)

        self.time_row.append(time_label_box)
        self.time_row.append(self.spin_time)
        settings_box.append(self.time_row)

        # Error limit row
        self.error_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        error_label_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        error_label_box.set_hexpand(True)
        error_label_box.set_valign(Gtk.Align.CENTER)

        error_label = Gtk.Label(label="Hata Sınırı:")
        error_label.add_css_class("field-label")
        error_label.set_halign(Gtk.Align.START)

        error_hint = Gtk.Label(label="(maksimum yanlış hakkı)")
        error_hint.add_css_class("hint-label")
        error_hint.set_halign(Gtk.Align.START)

        error_label_box.append(error_label)
        error_label_box.append(error_hint)

        error_adj = Gtk.Adjustment(value=3, lower=1, upper=20, step_increment=1, page_increment=2)
        self.spin_errors = Gtk.SpinButton(adjustment=error_adj, climb_rate=1, digits=0)
        self.spin_errors.set_valign(Gtk.Align.CENTER)

        self.error_row.append(error_label_box)
        self.error_row.append(self.spin_errors)
        settings_box.append(self.error_row)

        orta_sutun.append(settings_box)

        # Başarı Sınırı: toplam oyun süresi + son doğru sınırı
        basari_frame = Gtk.Frame(label="Başarı Sınırı")
        basari_frame.add_css_class("settings-frame")

        basari_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        basari_box.set_margin_top(10)
        basari_box.set_margin_bottom(10)
        basari_box.set_margin_start(10)
        basari_box.set_margin_end(10)

        self.chk_basari_siniri = Gtk.CheckButton(label="Sınırı aç")
        self.chk_basari_siniri.add_css_class("mode-radio")
        self.chk_basari_siniri.set_active(True)
        self.chk_basari_siniri.connect("toggled", self.on_basari_siniri_toggled)
        basari_box.append(self.chk_basari_siniri)

        # Toplam oyun süresi satırı
        total_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        total_label_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        total_label_box.set_hexpand(True)
        total_label_box.set_valign(Gtk.Align.CENTER)

        total_label = Gtk.Label(label="Süre (sn):")
        total_label.add_css_class("field-label")
        total_label.set_halign(Gtk.Align.START)

        total_hint = Gtk.Label(label="(toplam oyun süresi)")
        total_hint.add_css_class("hint-label")
        total_hint.set_halign(Gtk.Align.START)
        total_hint.set_wrap(True)

        total_label_box.append(total_label)
        total_label_box.append(total_hint)

        total_adj = Gtk.Adjustment(value=60, lower=1, upper=3600, step_increment=1, page_increment=10)
        self.spin_total_time = Gtk.SpinButton(adjustment=total_adj, climb_rate=1, digits=0)
        self.spin_total_time.set_valign(Gtk.Align.CENTER)

        total_row.append(total_label_box)
        total_row.append(self.spin_total_time)
        basari_box.append(total_row)

        # Son doğru sınırı satırı
        target_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        target_label_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        target_label_box.set_hexpand(True)
        target_label_box.set_valign(Gtk.Align.CENTER)

        target_label = Gtk.Label(label="Son doğru sınırı:")
        target_label.add_css_class("field-label")
        target_label.set_halign(Gtk.Align.START)

        target_hint = Gtk.Label(label="(bu sayıya ulaşınca oyun biter)")
        target_hint.add_css_class("hint-label")
        target_hint.set_halign(Gtk.Align.START)
        target_hint.set_wrap(True)

        target_label_box.append(target_label)
        target_label_box.append(target_hint)

        target_adj = Gtk.Adjustment(value=100, lower=10, upper=1000, step_increment=10, page_increment=50)
        self.spin_target = Gtk.SpinButton(adjustment=target_adj, climb_rate=1, digits=0)
        self.spin_target.set_valign(Gtk.Align.CENTER)

        target_row.append(target_label_box)
        target_row.append(self.spin_target)
        basari_box.append(target_row)

        self.chk_varsayilan = Gtk.CheckButton(label="Bu ayarı varsayılan yap")
        self.chk_varsayilan.add_css_class("mode-radio")
        self.chk_varsayilan.set_tooltip_text("Sonraki açılışlarda bu Başarı Sınırı ayarları korunur")
        self.chk_varsayilan.connect("toggled", self.on_varsayilan_toggled)
        basari_box.append(self.chk_varsayilan)

        self.spin_total_time.connect("value-changed", self.on_varsayilan_degeri_degisti)
        self.spin_target.connect("value-changed", self.on_varsayilan_degeri_degisti)

        basari_frame.set_child(basari_box)
        sag_sutun.append(basari_frame)

        # Start button
        self.btn_start = Gtk.Button(label="Başlat")
        self.btn_start.add_css_class("start-btn")
        self.btn_start.set_halign(Gtk.Align.CENTER)
        self.btn_start.set_size_request(170, 48)
        self.btn_start.connect("clicked", self.on_start_clicked)
        main_box.append(self.btn_start)

        self.on_mode_changed(None)
        self.on_basari_siniri_toggled(self.chk_basari_siniri)
        self.varsayilan_ayarlari_yukle()
        self.connect("map", self.on_window_map)

    def on_window_map(self, _widget):
        from gi.repository import GLib

        GLib.idle_add(self.center_window)

    def center_window(self):
        from gi.repository import GLib
        import subprocess

        try:
            display = self.get_display()
            surface = self.get_surface()
            if display is None or surface is None:
                return GLib.SOURCE_REMOVE

            monitor = display.get_monitor_at_surface(surface)
            if monitor is None:
                monitors = display.get_monitors()
                if monitors.get_n_items() > 0:
                    monitor = monitors.get_item(0)
            if monitor is None:
                return GLib.SOURCE_REMOVE

            geo = monitor.get_geometry()
            width = self.get_width() or 460
            height = self.get_height() or 560
            x = geo.x + max(0, (geo.width - width) // 2)
            y = geo.y + max(0, (geo.height - height) // 2)

            if hasattr(surface, "get_xid"):
                xid = surface.get_xid()
                for cmd in (
                    ["xdotool", "windowmove", str(xid), str(x), str(y)],
                    ["wmctrl", "-i", "-r", hex(xid), "-e", f"0,{x},{y},-1,-1"],
                ):
                    try:
                        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        if res.returncode == 0:
                            break
                    except Exception:
                        continue
        except Exception:
            pass
        return GLib.SOURCE_REMOVE

    def on_mode_changed(self, _button):
        use_time = self.radio_time_only.get_active() or self.radio_both.get_active()
        use_errors = self.radio_error_only.get_active() or self.radio_both.get_active()

        self.time_row.set_sensitive(use_time)
        self.spin_time.set_sensitive(use_time)

        self.error_row.set_sensitive(use_errors)
        self.spin_errors.set_sensitive(use_errors)

    def on_basari_siniri_toggled(self, btn):
        aktif = btn.get_active()
        self.spin_total_time.set_sensitive(aktif)
        self.spin_target.set_sensitive(aktif)
        self.varsayilan_ayarlari_kaydet()

    def varsayilan_ayarlari_kaydet(self):
        if not self.chk_varsayilan.get_active():
            return
        yol = self.ayar_dosyasi_yolu()
        veri = {
            "basari_siniri": bool(self.chk_basari_siniri.get_active()),
            "sure": int(self.spin_total_time.get_value()),
            "son_dogru": int(self.spin_target.get_value()),
        }
        try:
            os.makedirs(os.path.dirname(yol), exist_ok=True)
            gecici = yol + ".tmp"
            with open(gecici, "w", encoding="utf-8") as f:
                json.dump(veri, f)
            os.replace(gecici, yol)
        except OSError:
            pass

    def varsayilan_ayarlari_sil(self):
        try:
            os.remove(self.ayar_dosyasi_yolu())
        except OSError:
            pass

    def varsayilan_ayarlari_yukle(self):
        try:
            with open(self.ayar_dosyasi_yolu(), "r", encoding="utf-8") as f:
                veri = json.load(f)
        except (OSError, ValueError):
            return
        if not isinstance(veri, dict):
            return
        try:
            sure = int(veri.get("sure", 60))
            hedef = int(veri.get("son_dogru", 100))
            basari_aktif = bool(veri.get("basari_siniri", True))
        except (TypeError, ValueError):
            return
        sure = max(1, min(3600, sure))
        hedef = max(10, min(1000, hedef))
        self.spin_total_time.set_value(sure)
        self.spin_target.set_value(hedef)
        self.chk_basari_siniri.set_active(basari_aktif)
        self.chk_varsayilan.set_active(True)

    def on_varsayilan_toggled(self, btn):
        if btn.get_active():
            self.varsayilan_ayarlari_kaydet()
        else:
            self.varsayilan_ayarlari_sil()

    def on_varsayilan_degeri_degisti(self, *_args):
        self.varsayilan_ayarlari_kaydet()

    def get_selected_step(self):
        selected_idx = self.counting_dropdown.get_selected()
        if selected_idx != Gtk.INVALID_LIST_POSITION and selected_idx < len(self.COUNTING_OPTIONS):
            step_text = self.COUNTING_OPTIONS[selected_idx]
        else:
            step_text = "2'şer"

        match = re.search(r"\d+", step_text)
        return int(match.group()) if match else 2

    def on_counting_changed(self, *_args):
        step = self.get_selected_step()
        self.spin_start.set_value(step)
        self.spin_start.get_adjustment().set_page_increment(step)

    def on_random_start_toggled(self, _button):
        self.spin_start.set_sensitive(not self.chk_random.get_active())

    def on_start_clicked(self, _button):
        step = self.get_selected_step()

        if self.radio_time_only.get_active():
            time_limit = int(self.spin_time.get_value())
            max_errors = 0
        elif self.radio_error_only.get_active():
            time_limit = 0
            max_errors = int(self.spin_errors.get_value())
        else:
            time_limit = int(self.spin_time.get_value())
            max_errors = int(self.spin_errors.get_value())

        start = -1 if self.chk_random.get_active() else int(self.spin_start.get_value())

        basari_aktif = self.chk_basari_siniri.get_active()
        total_time_limit = int(self.spin_total_time.get_value()) if basari_aktif else 0
        target_correct = int(self.spin_target.get_value()) if basari_aktif else 0

        self.varsayilan_ayarlari_kaydet()
        self.emit("game-started", step, time_limit, max_errors, start, total_time_limit, target_correct)
        self.close()
