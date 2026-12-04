# DAP Oilsky G88 - Magisk Rooting & Audio Guide

![Logo](logo.png)

[![Stars](https://img.shields.io/github/stars/pmcmal/oilsky-g88?style=social)](https://github.com/pmcmal/oilsky-g88)

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

> [!TIP]
> ☕ Jeśli pomogłem, postaw mi kawę, poświęciłem na to kilka wieczorów :) https://tipped.pl/pmcmalec
>
> ☕ If I helped, give me a tip, I spent several evenings on it :) https://tipped.pl/pmcmalec

> ⚠️ **Unlock Bootloader = WIPE ALL DATA.** ⚠️

> **Backup your important files** before proceeding. **Proceed at your own risk**! If you do something wrong or your device gets damaged, **I'm not responsible**. Although I bricked it three times while creating this repo and managed to rescue it using Flash Tool :)

---

<details>
<summary><h2>🇵🇱 Wersja polska (kliknij, aby rozwinąć)</h2></summary>

> ⚠️ **Odblokowanie bootloadera = WYCZYSZCZENIE WSZYSTKICH DANYCH.** ⚠️

> **Zrób kopię zapasową** ważnych plików przed rozpoczęciem. **Wykonujesz wszystko na własną odpowiedzialność**! Jeśli coś pójdzie nie tak lub urządzenie zostanie uszkodzone, **nie ponoszę odpowiedzialności**. Ja sam trzy razy zamurowałem (zbrickowałem) urządzenie tworząc ten poradnik i za każdym razem udało mi się je uratować za pomocą Flash Tool :)

### 📋 Spis treści

- Przygotowanie systemu i oprogramowania pod Windows
- Odblokowanie bootloadera (do wgrywania niestandardowych obrazów)
- Proces patchowania Magiskiem (dostęp root i moduły)
- Firmware i narzędzia (kilka wskazówek i plików)
- Patchowanie pliku audio_policy.xml
- Instalacja Viper4Android (korektor i efekty audio)
- 🔊 Dolby Atmos jako alternatywa dla Vipera
- 🧩 TWRP (recovery) dla G88
- Kolejność instalacji modułów i weryfikacja, wskazówki i odkrycia, co jeszcze można wycisnąć
- Bonus i plany na przyszłość (może pomożesz?)

---

### ⚙️ Poradnik rootowania Magiskiem (firmware stockowy)

Ten poradnik krok po kroku pokazuje, jak zrootować urządzenie za pomocą Magiska na czystym, stockowym oprogramowaniu.

> [!WARNING]
> **Odblokowanie bootloadera wyczyści wszystkie dane użytkownika.** Upewnij się, że zrobiłeś kopię zapasową ważnych plików przed kontynuowaniem.

---

#### 1. Przygotowanie systemu

1. Włącz urządzenie i przejdź przez wstępną konfigurację.
2. **Włącz opcje deweloperskie:** przejdź do **Ustawienia > Informacje o urządzeniu**.
   * Stuknij wpis **Model (Oilsky G88)** kilkukrotnie (7 razy), aż pojawi się komunikat: *"Jesteś teraz deweloperem!"*
3. **Skonfiguruj ustawienia deweloperskie:**
   * Przejdź do **Ustawienia > System > Opcje deweloperskie**.
   * Włącz **Debugowanie USB**.
   * Włącz **Odblokowanie OEM**.

---

#### 2. 🔓 Odblokowanie bootloadera

1. Podłącz telefon do komputera przez USB.
2. **Autoryzuj połączenie:** sprawdź ekran telefonu — pojawi się prośba o potwierdzenie. Wybierz **"Zezwól na debugowanie USB"** (zaznacz *"Zawsze zezwalaj z tego komputera"* dla wygody).
3. Otwórz PowerShell lub CMD i zrestartuj urządzenie do trybu bootloadera:

`adb reboot bootloader`

4. Gdy telefon będzie w trybie Bootloader/Fastboot, wykonaj polecenie odblokowania:

`fastboot oem unlock`

###### Uwaga: Postępuj zgodnie z komunikatami na ekranie telefonu, aby potwierdzić odblokowanie.

---

#### 3. 📱 Pierwsze uruchomienie i przygotowanie systemu

1. Po odblokowaniu zrestartuj system:

` fastboot reboot`

2. System wykona reset do ustawień fabrycznych.
3. Od teraz przy każdym włączeniu urządzenia pojawi się **"Orange state"** — informacja, że urządzenie jest odblokowane; nie da się tego uniknąć.
4. Ważne: musisz przejść przez proces konfiguracji i ponownie wejść do systemu operacyjnego, aby stan bootloadera został w pełni zarejestrowany przez system, zanim przystąpisz do rootowania.
5. Ponownie włącz **Debugowanie USB**.

###### Uwaga: pierwsze uruchomienie może chwilę potrwać

---

#### 📦 4. Proces patchowania Magiskiem

1. Przenieś stockowy plik boot.img z czystego firmware na pamięć wewnętrzną telefonu.
2. Zainstaluj aplikację Magisk. / może być na innym urządzeniu
3. W aplikacji stuknij Install > Select and Patch a File i wskaż swój boot.img.
4. Magisk wygeneruje plik o nazwie magisk_xxxx.img (zwykle zapisywany w folderze Download).
5. Zmień nazwę na magisk_patched — będzie łatwiej później.
6. Skopiuj plik magisk_patched.img z powrotem na komputer.

###### Uwaga: Alternatywnie możesz użyć gotowego, wcześniej spatchowanego pliku boot dostępnego pod linkiem Google Drive w tym repozytorium. [kompletny rom i narzędzie](https://drive.google.com/file/d/1xSxhixdCyRRYNq9t36CPd77ul7RXDiwC/view?usp=sharing "complete rom and tool") — w repo jest to plik patched_boot.zip

---

#### 🪄 5. Flashowanie spatchowanego obrazu boot

1. W folderze, w którym masz spatchowany plik boot, kliknij na pasku na górze i wpisz `cmd`, a następnie enter (otworzy się terminal wiersza poleceń).
2. Zrestartuj telefon ponownie do trybu bootloadera:

`adb reboot bootloader`

3. Wgraj spatchowany obraz do partycji boot:

`fastboot flash boot magisk_patched.img`

5. Zakończ proces restartem:

` fastboot reboot`

---

#### 💡 4. Dokończenie instalacji Magiska na urządzeniu

1. Włącz wifi i połącz się z siecią na urządzeniu oilsky.
2. Aplikacja Magisk powinna być wyszarzona na ekranie — stuknij ją.
3. Magisk pobierze i zainstaluje pełną, najnowszą wersję apk.
4. Otwórz aplikację Magisk, zobaczysz opcję install. Kliknij install.
5. Magisk zrestartuje urządzenie, instalacja zakończy się niepowodzeniem.
6. Spróbuj zainstalować Magiska ponownie po uruchomieniu systemu. Tym razem pojawi się menu wyboru metody. Wybierz "Direct install".
7. Pojawi się terminal z logami, wszystko powinno być ok i na końcu pojawi się prośba o restart.

---

### 📂 Czysty firmware stockowy

[link do firmware i flashtool](https://drive.google.com/file/d/1xSxhixdCyRRYNq9t36CPd77ul7RXDiwC/view?usp=sharing "firmware link and flashtool")

---

### ✏️ Dodatek: jak wyciągnąć boot.img za pomocą Pythona (MTK Client)

*Jeśli twoje urządzenie ma nowsze oprogramowanie, sugeruję zrzucenie boot.img bezpośrednio z urządzenia albo wgranie systemu z linku za pomocą flash toola.*

1. Wymagania

Zainstaluj Pythona: pip install mtkclient

Sklonuj narzędzie: git clone https://github.com/bkerler/mtkclient

Zainstaluj sterowniki (Usbdk lub LibUSB).

2. Użyj poleceń mtk client z flagą preloadera wyciągniętą z linku do firmware. Preloader dla tego urządzenia znajduje się w plikach mojego repo.

3. Wgrywanie plików .img przez mtk client powoduje **Red state**, więc pliki wgrywaj tylko przez fastboot!

---

### 🎧 Instalacja Viper4Android

Aby uzyskać najlepsze wrażenia dźwiękowe, wykonaj poniższe kroki.

#### 📥 Wymagania wstępne
*Dodaję pliki do repozytorium, jeśli wygasają w internecie (często moduł magiska lub inne pliki znikają). Mam pewność, że te działają.*

- [ACP (Audio Compatibility Patch)](https://mmrl.dev/repository/aptoftisk/acp "ACP (Audio Compatibility Patch)")
- [AML (Audio Modification Library)](https://mmrl.dev/repository/aptoftisk/aml "AML (Audio Modification Library)")
- [Magical OverlayFS](https://mmrl.dev/repository/zguectZGR/magisk_overlayfs "Magical OverlayFS")
- [Viper4Android RE Fork (najnowszy zip i apk)](https://github.com/AndroidAudioMods/ViPER4Android/releases "Viper4Android RE Fork (latest zip and apk)")

**Podziękowania i szacunek dla wszystkich, którzy napisali i wymyślili te rozwiązania. To ogrom pracy! :)**

#### 🚀 Kroki instalacji

1. Zainstaluj Magical OverlayFS w Magisku i zrestartuj. (Daje uprawnienia RW do /vendor).
2. Zainstaluj ACP w Magisku i zrestartuj.
3. Zainstaluj AML w Magisku i zrestartuj.
4. Zainstaluj Viper4Android RE w Magisku i zrestartuj.
5. Zainstaluj APK Viper4Android.

#### 🛠️ Konfiguracja dla przetwornika ESS9018 DAC

**Gotowy plik z modyfikacjami znajdziesz w repo pod nazwą audio_policy_configuration.xml (upewnij się, że twój jest taki sam, jeśli masz nowsze oprogramowanie).**

1. 📝 Viper4android Repair Processing: Nie

`adb shell "cat /vendor/etc/audio_effects.xml | grep -A 5 -B 5 v4a"` pokaże nam, że biblioteki viper4android ładują się poprawnie, ale problemem jest **"audio offload"**. To sytuacja, w której system pomija całą warstwę oprogramowania Androida i wysyła dźwięk bezpośrednio do cyfrowego procesora sygnałowego (DSP).

2. **Włącz tryb legacy** w viper4android, klikając na kółko (ustawienia) i włączając tryb legacy (pierwsza opcja).

3. W pliku `/vendor/etc/audio_policy_configuration.xml` musisz zmienić `<mixPort name="direct_pcm" role="source" flags="AUDIO_OUTPUT_FLAG_DIRECT">` na `<mixPort name="direct_pcm" role="source" flags="">` oraz usunąć we wszystkich `<routes>` typu `<route type="mix" sink="Earpiece" sources="primary output,deep_buffer"/>` słowo **direct_pcm**, aby zatrzymać tryb direct i pozwolić viper4android edytować dźwięk, zanim trafi do DAC ess9018.

5. Skopiuj plik audio_policy.. na komputer z Windows: w cmd: `adb pull /vendor/etc/audio_policy_configuration.xml F:\python\audio_policy.xml` (zmień na swoje miejsce docelowe)

6. Utwórz katalog overlay na urządzeniu: `adb shell su -c "mkdir -p /data/adb/modules/overlayfs/system/vendor/etc/"`

7. Wyślij zmodyfikowany plik na urządzenie: `adb push F:\python\audio_policy.xml /sdcard/audio_policy_configuration.xml`

8. 🛡️ Przenosimy pliki z uprawnieniami roota: `adb shell su -c "mv /sdcard/audio_policy_configuration.xml /data/adb/modules/overlayfs/system/vendor/etc/audio_policy_configuration.xml"` i nadajemy im uprawnienia

`adb shell su -c "chmod 644 /data/adb/modules/overlayfs/system/vendor/etc/audio_policy_configuration.xml"`

9. 🔄 `adb reboot` (zrestartuj i sprawdź, czy viper4android działa) powinno działać :)

---

> **💡 Tip**
>
> ☕ Jeśli pomogłem, postaw mi kawę, poświęciłem na to kilka wieczorów :) https://tipped.pl/pmcmalec

---

### 🔢 Moduł Magiska: unikalny numer seryjny USB

Wiele tańszych urządzeń z MediaTek (w tym G88) ma domyślnie ten sam, generyczny numer seryjny USB `0123456789ABCDEF`. Uniemożliwia to podłączenie dwóch takich urządzeń naraz do jednego komputera (kolizja w `adb devices`).

Moduł `g88_serial_persist.zip` (w tym repo) ustawia unikalny numer seryjny przy każdym starcie systemu (przez configfs USB gadget). Instalacja: Magisk → Moduły → Zainstaluj z pamięci → wybierz `g88_serial_persist.zip` → reboot.

### 📵 Moduł Magiska: wyłączenie modemu + pilnowanie Vipera

G88 nie ma karty SIM, a modem (MD1) co ok. 15 s wpada w wyjątek i jest resetowany (`ccci_mdinit` / `gsm0710muxd`), co wybudza CPU. Moduł `oilsky_modem_viper_keep.zip` (w tym repo) zatrzymuje te usługi po starcie systemu, a ponadto pilnuje procesu Viper4Android: gdy Android go zabije, MTK blokuje jego ponowny start przez broadcast i efekt znika (głośność nagle rośnie), więc moduł wznawia aplikację (start aktywności i powrót) i wyłącza ją z oszczędzania. Instalacja: Magisk → Moduły → Zainstaluj z pamięci → wybierz `oilsky_modem_viper_keep.zip` → reboot. Odwracalny: `touch /data/adb/modules/oilsky_modem_viper_keep/disable`.

Moduł `allapps_doze_whitelist.zip` (w tym repo) przy każdym starcie dodaje wszystkie zainstalowane aplikacje użytkownika do whitelisty Doze i pozwala im działać w tle.

### ⚙️ Moduł: ustawienia systemowe (`oilsky_tweaks.zip`)
Jeden moduł zamiast kilku. Instalacja: Magisk → Moduły → Zainstaluj z pamięci → `oilsky_tweaks.zip` → reboot. Po starcie systemu włącza trzy poprawki: **governor `performance` tylko podczas grania** (poza graniem `schedutil`), **`cpufreq_sched_disable=1`** (rzadsze chwilowe spadki zegara CPU przy przyciemnianiu ekranu, co na P30 zmniejszyło przycinanie) oraz **swappiness** grup pamięci (system 40, aplikacje 50). Każdą część można wyłączyć w `/data/adb/oilsky_tweaks.conf` (linia `nazwa=0`, po restarcie). Zastępuje osobny moduł swappiness fix; jeśli go masz, wyłącz go (plik `disable`).

### 🔊 Dolby Atmos jako alternatywa dla Vipera (`dolby/build_oilsky_dolby.py`)
Dolby Atmos (DAX 1.9.3, biblioteki 32-bit) **działa na G88**, bo HAL efektów jest 32-bitowy. Ze względów licencyjnych **bloby Dolby nie są w tym repo**: skrypt `dolby/build_oilsky_dolby.py` pobiera je z publicznego modułu [reiryuki/Dolby-Atmos-Material-Design-Magisk-Module](https://github.com/reiryuki/Dolby-Atmos-Material-Design-Magisk-Module) i składa `oilsky_dolby.zip` na Twoim komputerze (Python 3 i internet, bez dodatkowych pakietów).

**Wybierz jedno: Viper albo Dolby, nie oba naraz.** Oba moduły zapisują własny `audio_effects.xml`, więc działa tylko ten zamontowany jako ostatni, a dwa efekty jednocześnie to podwójne przetwarzanie i więcej CPU (w moim teście razem brzmiały średnio, więc nie polecam).

| | Viper4Android RE Fork | Dolby Atmos |
|---|---|---|
| Pliki | moduł i aplikacja z [RE Fork](https://github.com/AndroidAudioMods/ViPER4Android/releases) (sekcja „Instalacja Viper4Android”) | `oilsky_dolby.zip` budowany skryptem `dolby/build_oilsky_dolby.py` |
| Charakter | własny korektor i wiele ręcznych ustawień | gotowe profile (Music, Movie, Game, Voice), graficzny korektor 20 pasm |
| Instalacja | wgraj moduł, restart, zainstaluj aplikację | zbuduj zip, wgraj, restart (aplikacja instaluje się sama) |

**Jak zainstalować Dolby, krok po kroku:**
1. Pobierz z tego repo folder `dolby/` i w jego katalogu uruchom na komputerze: `python build_oilsky_dolby.py`. Powstanie `oilsky_dolby.zip`.
2. W Magisku **wyłącz moduł ViPER4Android-RE-Fork** (przełącznik albo pusty plik `disable` w `/data/adb/modules/ViPER4Android-RE-Fork/`).
3. Skopiuj `oilsky_dolby.zip` na urządzenie: Magisk → Moduły → Zainstaluj z pamięci → wybierz plik.
4. Zrestartuj. Po ok. minucie aplikacja Atmos (`com.atmos`) instaluje się sama.
5. Otwórz Atmos, wybierz profil **Music** i włącz efekt. Weryfikacja: `dumpsys media.audio_flinger | grep -i dlb` pokazuje bibliotekę, a podczas grania „1 Effect Chains”.
6. Powrót do Vipera: usuń moduł `oilsky_dolby` (to też odinstaluje Atmos), włącz z powrotem RE Fork i zrestartuj.

Którego używać, to kwestia gustu. U siebie zostawiłem Viper4Android RE.

### 🧩 TWRP (recovery) dla G88
Działający TWRP 3.7.1 (Android 12), do pobrania w [Release](https://github.com/pmcmal/oilsky-g88/releases/tag/twrp-g88) (`twrp_g88.zip`, dwa obrazy: bez roota i z Magiskiem 30.7). Sprawdzone na G88 (MT6762, Virtual A/B): GUI i dotyk (ekran 640×1136), ADB, **`/data` odszyfrowane (bez hasła)**, backup partycji na kartę SD, *Reboot → System*. MTP nie jest obsługiwany (tylko ADB), tak jak w wersji dla P30.

**Jak wgrać, krok po kroku:**
1. Pobierz `twrp_g88.zip` z Release i rozpakuj. Do wyboru: `boot_twrp_g88_magisk30.7.img` (TWRP + root) albo `boot_twrp_g88.img` (TWRP bez roota).
2. Zrób kopię obecnego bootu (ratunek, bo slot B jest pusty): `adb shell su -c "dd if=/dev/block/by-name/boot_a of=/sdcard/boot_a.img"`, potem `adb pull /sdcard/boot_a.img`.
3. Odepnij od komputera inne urządzenia MediaTek (w trybie fastboot G88 i P30 mają ten sam numer seryjny `0123456789ABCDEF`).
4. Przejdź do bootloadera: `adb reboot bootloader`.
5. Wgraj obraz: `fastboot flash boot_a boot_twrp_g88_magisk30.7.img` (albo nazwa wybranego pliku).
6. Uruchom system: `fastboot reboot`. Zwykły restart zawsze uruchamia Androida.
7. Wejście do TWRP: `adb reboot recovery` (ADB w TWRP pojawia się po ok. 40 s). Powrót do systemu: w TWRP *Reboot → System*.

**Gdy urządzenie nie wstaje:** wejdź w BROM i wgraj kopię z kroku 2 przez [mtkclient](https://github.com/bkerler/mtkclient): `mtk w boot_a boot_a.img` (kombinacja klawiszy do BROM nie była na G88 sprawdzana; w P30 to Prev + Next przy wpinaniu USB). `fastboot boot` jest w tym bootloaderze ignorowane.

Dobrze wiedzieć: obraz z Magiskiem to root i TWRP w jednym; moduły (np. `g88_serial_persist`) działają jak dotąd. Obraz ma poprawkę komunikatu „Failed to unmount /vendor” przy backupie (komunikat przy samym starcie TWRP zostaje, jest kosmetyczny). Pasuje tylko do stockowego firmware G88 z tej rodziny (`R04_62_HIFI_4_32_402inch_NV3051F`).

### 🧭 Kolejność instalacji modułów i weryfikacja

Root i odblokowanie bootloadera opisują sekcje wyżej. Po nich:

**Zrób kopię zapasową przed modułami.** Zrzut `boot_a` przez mtkclient w trybie BROM (`mtk r boot_a boot_a.bin`) i najlepiej wszystkich partycji (`mtk rl <katalog>`). Pamiętaj, że w razie braku slotu zapasowego ratunkiem jest właśnie BROM i ta kopia.

**Kolejność** (Magisk → Moduły → Zainstaluj z pamięci), jeden reboot na końcu:
1. `g88_serial_persist.zip` — unikalny serial USB (przydatne przy kilku urządzeniach MTK).
2. `aml.zip` / `acp.zip` / `overlayfs.zip` — jak w sekcjach o audio_policy i Viperze powyżej.
3. Viper4Android (patrz sekcja „Instalacja Viper4Android").
4. `allapps_doze_whitelist.zip` — mniej zacinania po zgaszeniu ekranu.
5. `oilsky_modem_viper_keep.zip` — koniec pętli resetów modemu i pilnowanie Vipera.
6. `oilsky_tweaks.zip` — governor tylko podczas grania, mniej spadków zegara CPU, swappiness.
7. Opcjonalnie: `oilsky_debloat_light.zip` — wyłącza krótką listę zbędnych pakietów Google (kalendarz, feedback, partnersetup, cellbroadcast itd.; lista w `packages.txt`) i lokalizację. Usunięcie modułu w Magisku przywraca pakiety; wyłączenie plikiem `disable` ich NIE przywraca.

Zestaw modułów na moim G88 (stan z 30.11.2026): ViPER4Android-RE-Fork, ACP, AML, overlayfs/magisk_overlayfs, audio-jitter-silencer, swappiness fix, allapps_doze_whitelist, oilsky_modem_viper_keep.

**Weryfikacja** (wszystko przez `adb shell su -c "..."`):
- Modem zatrzymany: `getprop init.svc.ccci_mdinit` → `stopped`, a w `dmesg` nie przybywa `MD exception`.
- Viper żyje: `pidof com.wstxda.viper4android`.
- Efekt podpięty podczas grania: `dumpsys media.audio_flinger | grep "Effect Chains"` (liczba większa od zera = efekt aktywny); **zawsze potwierdź na słuch, na słuchawkach**.
- Underruny (trzaski): `dumpsys media.audio_flinger`, sekcja `AudioOut_D`, linie `underruns=` i `raw underrun counters`.

**Gdy moduł przeszkadza:** `touch /data/adb/modules/<id>/disable` i reboot albo wyłącz go w aplikacji Magisk. Gdy urządzenie nie wstaje: [BROM i mtkclient](https://github.com/bkerler/mtkclient) (patrz sekcja o wyciąganiu `boot.img`) albo Flash Tool.

### 💡 Wskazówki i odkrycia

Sprawdzone na G88 (30.11.2026, firmware `R04_62_HIFI_4_32_4.02inch_NV3051F_H411_20251204`); G88 i ZAQE P30 to ta sama baza oprogramowania MT6765, więc wiele ustaleń jest wspólnych (patrz [zaqe-p30](https://github.com/pmcmal/zaqe-p30), tam jest ich więcej).
- **Modem w pętli.** Bez karty SIM modem MD1 co ok. 15 s wpada w wyjątek i jest resetowany (`RILMUXD`, `ccci_mdinit`), co wybudza CPU. Zatrzymanie usług (moduł `oilsky_modem_viper_keep`) kończy pętlę.
- **MTK blokuje start procesów przez broadcast** (`suppress to start process of staticReceiver`). Gdy Android zabije aplikację Viper4Android, zwykły broadcast jej nie wznowi; pomaga start aktywności i powrót przyciskiem Wstecz.
- **Bez Vipera głośność skacze** (znika jego preamp i limiter). Trzymaj głośność nisko na słuchawkach, dopóki nie masz pewności, że efekt działa.
- **`loadavg` ok. 13 przy bezczynnym systemie to nie jest obciążenie.** Na G88 mierzyłem 13,1 przy znacznej bezczynności CPU. Do oceny obciążenia używaj `top` i `/proc/pressure/*`.
- **Bufor miksera.** `AudioOut_D` (48 kHz) ma bufor HAL 256 ramek (ok. 5 ms), `AudioOut_15` (44,1 kHz) 2048 ramek.
- **Wątki audio.** `AudioOut_D` i `AudioOut_15` działają jako zwykłe wątki CFS (`SCHED_OTHER`, nice −19); tylko `FastMixer` ma `SCHED_FIFO` (prio 3). Warto zauważyć, że tak jest **mimo zainstalowanego modułu audio-jitter-silencer**. Składnia toybox to `chrt -f -p PID PRIO`.
- **ES9018** jest zasilany tylko podczas odtwarzania; zapis do `/proc/es9018*` powoduje panic jądra (potwierdzone na P30).
- **Pierwszy start po odblokowaniu** i każdy start pokazują `orange state` (ok. 5 s opóźnienia w `lk`). Usunięcie wymaga patchowania `lk` przez BROM i jest ryzykowne — nie zrobione.

### 🌐 Co jeszcze można wycisnąć (z przeglądu sieci, nieprzetestowane na G88)

To są opisy autorów modułów; **nie testowałem ich na tym urządzeniu**, więc traktuj to jako listę pomysłów.
- [Audio misc settings](https://github.com/Magisk-Modules-Alt-Repo/audio-misc-settings) — lepszy resampler AudioFlinger, ale wyłącza framework efektów, więc **psuje Viper4Android**.
- [Audio jitter silencer](https://github.com/yzyhk904/audio-jitter-silencer) — podnosi priorytet audioservera i dostraja bufory (u mnie zainstalowany).
- [Hi-Res Audio](https://awesome.ecosyste.ms/projects/github.com%2Fadivenxnataly%2Fhi-resaudio) (MediaTek) — odblokowanie do 32 bit/192 kHz w polityce audio; zysk wątpliwy, bo ścieżka już deklaruje PCM do 192 kHz.
- [USB Samplerate Unlocker](https://magisk-web.pages.dev/modules/usb-samplerate-unlocker/) i [Audio samplerate changer](https://magisk-web.pages.dev/modules/audio-samplerate-changer) — dla zewnętrznego DAC USB, nie dla wbudowanego ES9018.
- Moduły „performance" ([Uperf](https://ximitime.com/double-your-android-gaming-performance-with-the-uperf-module-5942/), [PerfMTK](https://awesome.ecosyste.ms/projects/github.com%2FJUANIMAN%2FPerfMTK), [LKT](https://www.github.com/korom42/legendary_kernel_tweaks)) — pod gry/CPU; nie ma dowodu na korzyść dla dźwięku, a PerfMTK celuje w Mali (ten układ ma PowerVR).
- Dokumentacja AOSP o [przyczynach opóźnień i underrunów](https://source.android.com/docs/core/audio/latency/contrib): planowanie CFS, wątki czasu rzeczywistego, długie obsługi przerwań i oszczędzanie energii; większe bufory pomagają kosztem opóźnienia.

### 🛠️ Co jeszcze można zrobić?

- 📱 Project Treble: portowanie nowszego, czystego Androida (GSI).
- 🏗️ TWRP Recovery: gotowy (patrz sekcja wyżej); dalej: pełny backup i przywracanie systemu przez TWRP.
- 📉 Redukcja szumów: modyfikacja plików /vendor w celu redukcji szumu przy niskiej głośności.
- ⚡ Optymalizacja: moduły Magiska poprawiające szybkość systemu.
- 🎶 Aplikacje HiFi: instalacja zaawansowanych aplikacji do odtwarzania (Poweramp, UAPP).
- 🧹 Debloating: usuwanie zbędnych usług.


<details>
<summary>🔬 Dla ciekawskich: jak usunąć 5-sekundowy ekran <code>orange state</code> (nie zrobione)</summary>

Opóźnienie robi bootloader `lk` (partycja `lk_a`): po wykryciu odblokowanego bootloadera wyświetla „Orange State / Your device will boot in 5 seconds" i czeka. Moduł Magiska tego nie zmieni, bo to dzieje się przed startem Androida. Co trzeba by zrobić:
1. Zrobić kopię `lk_a` (z roota: `dd if=/dev/block/by-name/lk_a of=/sdcard/lk_a.bin`), a najlepiej też `lk_b`.
2. Rozebrać obraz. Kod to 32-bitowy ARM ładowany pod `0x48000000`; plik ma 512-bajtowy nagłówek, więc adres w pamięci = offset w pliku + `0x47fffe00`. Teksty ostrzeżenia leżą ok. offsetu `0x84100`. Trzeba znaleźć funkcję, która je wyświetla, i wywołanie opóźnienia (ok. 5000 ms) zaraz po niej.
3. Zmienić tę stałą na krótszą wartość albo wyzerować wywołanie (NOP), nie ruszając rozmiaru pliku.
4. Sprawdzić, czy `lk` jest weryfikowany przez preloader (w logu `lk` widać `SBC=0`, co sugeruje, że nie; to hipoteza, nie sprawdzona) i czy nagłówek/suma wymagają poprawienia.
5. Wgrać przez BROM: [mtkclient](https://github.com/bkerler/mtkclient), `mtk w lk_a lk_patched.bin` (BROM: Prev + Next przy wpinaniu USB na P30; na G88 kombinacja nie była sprawdzana).
6. Jeśli urządzenie nie wstaje, wgrać oryginalny `lk_a` tą samą drogą.

Stan: analiza zatrzymana na kroku 2 (teksty znalezione, ale kod, który się do nich odwołuje, nie został zlokalizowany). Na urządzeniach nic nie zmieniano. Ryzyko: błędny `lk` oznacza urządzenie, które nie startuje, aż przywrócisz je przez BROM; nie ma slotu zapasowego.

</details>
</details>

---

<details open>
<summary><h2>🇬🇧 English version (click to collapse)</h2></summary>

## 📋 Table of Contents in this repo

- System Preparation and software for windows

- Bootloader Unlocking (for flashing custom images)

- Magisk Patching Process (for root access and modules)]

- Firmware & Tools (some tips and tools)

- Patching audio_policy.xml file

- Viper4Android Installation (for EQ and audio effects)

- TWRP (recovery) for the G88

-  Bonus & Future plans (maybe you can help?)

  

---

# ⚙️ Magisk Rooting Guide (Stock Firmware)

  

This guide provides a step-by-step walkthrough for rooting your device using Magisk on clean, stock software.

  

>  [!WARNING]

>  **Unlocking the bootloader will wipe all user data.** Ensure you have backed up your important files before proceeding.

  

---

  

## 1. System Preparation

1. Power on the device and complete the initial setup.

2. **Enable Developer Options:**  * Navigate to **Settings > Device Info**.

* Tap the **Model (Oilsky G88)** entry repeatedly (7 times) until a toast message appears: *"You are now a developer!"*

3. **Configure Developer Settings:**

* Go to **Settings > System > Developer Options**.

* Enable **USB Debugging**.

* Enable **OEM Unlocking**.

  

---

  

## 2. 🔓 Bootloader Unlocking

1. Connect your phone to your PC via USB.

2. **Authorize Connection:** Check your phone screen for a prompt. Select **"Allow USB Debugging"** (check *"Always allow from this computer"* for convenience).

3. Open PowerShell or CMD and reboot the device into the bootloader:

`adb reboot bootloader`

4. Once the phone is in Bootloader/Fastboot mode, execute the unlock command:

`fastboot oem unlock`

###### Note: Follow any on-screen prompts on your phone to confirm the unlock. Note: Follow any on-screen prompts on your phone to confirm the unlock.

---

  

## 3. 📱 Initial Boot & preparation of the system

1. After unlocking, reboot the system:

` fastboot reboot`

2. The system will perform a factory reset.

3. Now, every time you turn on the device, there will be an **"Orange state"** which is an alert that the device is unlocked, this cannot be avoided

4. Crucial: You must go through the setup process and enter the OS again to ensure the bootloader status is fully registered by the system before proceeding with the root.

5. Enable **USB Debugging** again.

###### Note: The first start may take some time

  

---

  

## 📦 4. Magisk Patching Process

1. Transfer the stock boot.img file from your clean firmware to the phone's internal storage.

2. Install the Magisk app. / may be on another device

3. In the app, tap Install > Select and Patch a File and select your boot.img.

4. Magisk will generate a file named magisk_xxxx.img (typically saved in the Download folder).

5. Change your name to magisk_patched, it'll be easier later

6. Copy this magisk_patched.img back to your computer.

###### Note: Alternatively, you can use the pre-patched boot file provided in the Google Drive link in this repository. Note: Alternatively, you can use the pre-patched boot file provided in the Google Drive link in this repository. [complete rom and tool](https://drive.google.com/file/d/1xSxhixdCyRRYNq9t36CPd77ul7RXDiwC/view?usp=sharing "complete rom and tool") and in this repo its patched_boot.zip

  

---

  

## 🪄 5. Flashing the Patched Boot Image

1. in the folder where you have boot patched boot at the top of the bar, click and type `cmd` enter (to open command line terminal)

2. Reboot the phone into bootloader mode once more:

`adb reboot bootloader`

3. Flash the patched image to the boot partition:

`fastboot flash boot magisk_patched.img`

5. Finalize the process by rebooting:

` fastboot reboot`

  

---

  

## 💡 4. Finishing installing magisk on your device

1. Turn on wifi and connect to the network on the oilsky device

2. The Magisk app should appear grayed out on your screen, click on it.

3. Magisk will download and install the full latest version apk

4. Open the Magisk app and you'll see install appear. Click install.

5. Magisk will reboot the device, installation will fail

6. Try installing Magisk again after it boots up. This time, you'll be presented with a menu to choose a method. Select "Direct install"

7. A terminal with logs will appear, everything should be ok and it will ask for a reboot at the end

  

---

  

# 📂 Clean firmware stock

[firmware link and flashtool](https://drive.google.com/file/d/1xSxhixdCyRRYNq9t36CPd77ul7RXDiwC/view?usp=sharing "firmware link and flashtool")

  

---

  

# ✏️ Extras: How to extract boot.img using Python (MTK Client)

*If your device has newer software, I suggest taking a boot.img dump from the device or flashing the system from the link using a flash tool. *

1. Requirements

Install Python: pip install mtkclient

Git clone the tool: git clone https://github.com/bkerler/mtkclient

Install drivers (Usbdk or LibUSB).

2. Use mtk client commands with the preloader flag extracted from the firmware link. Preloader for this device is in my repo files.

3. Uploading .img files via mtk client causes **Red state** so upload files only via fastboot!

  

---

  

# 🎧 Install Viper4Android

To get the best audio experience, follow these steps

### 📥 Prerequisites
*I add files to the repository if they expire from the internet (often the magisk module or other files disappear). I'm sure these work.*

- [ACP (Audio Compatibility Patch)](https://mmrl.dev/repository/aptoftisk/acp "ACP (Audio Compatibility Patch)")

- [AML (Audio Modification Library)](https://mmrl.dev/repository/aptoftisk/aml "AML (Audio Modification Library)")

- [Magical OverlayFS](https://mmrl.dev/repository/zguectZGR/magisk_overlayfs "Magical OverlayFS")

- [Viper4Android RE Fork (latest zip and apk)](https://github.com/AndroidAudioMods/ViPER4Android/releases "Viper4Android RE Fork (latest zip and apk)")


**Thanks and respect to everyone who wrote and came up with all these solutions. It's a ton of work! :)**

  

### 🚀 Installation Steps

1.Install Magical OverlayFS in Magisk & Reboot. (Allows RW permissions to /vendor).

2.Install ACP in Magisk & Reboot.

3.Install AML in Magisk & Reboot.

4.Install Viper4Android RE in Magisk & Reboot.

5.Install the Viper4Android APK.

  

## 🛠️ Configuration for ESS9018 DAC

**You can find the finished file with modifications in the repo under the name audio_policy_configuration.xml (make sure yours is the same if you have newer software).**

1. 📝 Viper4android Repair Processing: No

`adb shell "cat /vendor/etc/audio_effects.xml | grep -A 5 -B 5 v4a"` will show us that the viper4android libraries are loading correctly, but the problem is **"audio offload."** This is when the system bypasses the entire Android software stack and sends the audio directly to the digital signal processor (DSP).

2. **Enable legacy mode** in viper4android by clicking on the wheel (settings) and enabling legacy mode (first option)

3. In the `/vendor/etc/audio_policy_configuration.xml` file you need to change `<mixPort name="direct_pcm" role="source" flags="AUDIO_OUTPUT_FLAG_DIRECT">` to `<mixPort name="direct_pcm" role="source" flags="">` and delete in all `<routes>`  <route  type="mix"  sink="Earpiece"  sources="primary output,deep_buffer"/> word **direct_pcm** to stop direct and allow viper4android to edit sound before send it to ess9018 dac.

5. Copy audio_policy.. file to windows computer: in cmd: `adb pull /vendor/etc/audio_policy_configuration.xml F:\python\audio_policy.xml` (change your destination)

6. Create overlay catalog in device: `adb shell su -c "mkdir -p /data/adb/modules/overlayfs/system/vendor/etc/"`

7. Send modified file to device: `adb push F:\python\audio_policy.xml /sdcard/audio_policy_configuration.xml`

8. 🛡️ We move files using root: `adb shell su -c "mv /sdcard/audio_policy_configuration.xml /data/adb/modules/overlayfs/system/vendor/etc/audio_policy_configuration.xml"` and give them permissions

`adb shell su -c "chmod 644 /data/adb/modules/overlayfs/system/vendor/etc/audio_policy_configuration.xml"`

9. 🔄 `adb reboot` (Restart and check if viper4android works) it should :)

  

---


> **💡 Tip**
>
> ☕ If I helped, give me a tip, I spent several evenings on it :) https://tipped.pl/pmcmalec


---

  

# 🔢 Magisk Module: Unique USB Serial Number

Many cheaper MediaTek devices (G88 included) ship with the same generic USB serial number `0123456789ABCDEF` by default. This makes it impossible to connect two such devices to the same computer at once (collision in `adb devices`).

The `g88_serial_persist.zip` module (in this repo) sets a unique serial number on every boot (via the configfs USB gadget). Install: Magisk → Modules → Install from storage → select `g88_serial_persist.zip` → reboot.

# 📵 Magisk Module: modem off + Viper keepalive

The G88 has no SIM, and its modem (MD1) crashes and is reset every ~15 s (`ccci_mdinit` / `gsm0710muxd`), waking the CPU. The `oilsky_modem_viper_keep.zip` module (in this repo) stops these services after boot and also keeps the Viper4Android process alive: when Android kills it, MTK blocks its restart via broadcast and the effect disappears (the volume suddenly gets louder), so the module restarts the app (launches the activity and goes back) and exempts it from standby. Install: Magisk → Modules → Install from storage → select `oilsky_modem_viper_keep.zip` → reboot. Reversible: `touch /data/adb/modules/oilsky_modem_viper_keep/disable`.

The `allapps_doze_whitelist.zip` module (in this repo) adds every user-installed app to the Doze whitelist on every boot and lets it run in the background.

### ⚙️ Module: system tweaks (`oilsky_tweaks.zip`)
One module instead of several. Install: Magisk → Modules → Install from storage → `oilsky_tweaks.zip` → reboot. After boot it applies three tweaks: **governor `performance` only while audio plays** (`schedutil` otherwise), **`cpufreq_sched_disable=1`** (rarer brief CPU clock dips when the screen dims, which reduced stutter on the P30) and **swappiness** of the memory groups (system 40, apps 50). Each part can be switched off in `/data/adb/oilsky_tweaks.conf` (a `name=0` line, after a reboot). It replaces the separate swappiness fix module; if you have it, disable it (a `disable` file).

### 🔊 Dolby Atmos as an alternative to Viper (`dolby/build_oilsky_dolby.py`)
Dolby Atmos (DAX 1.9.3, 32-bit libraries) **works on the G88** because the effects HAL is 32-bit. For licensing reasons **the Dolby blobs are not in this repo**: the script `dolby/build_oilsky_dolby.py` downloads them from the public module [reiryuki/Dolby-Atmos-Material-Design-Magisk-Module](https://github.com/reiryuki/Dolby-Atmos-Material-Design-Magisk-Module) and assembles `oilsky_dolby.zip` on your computer (Python 3 and internet, no extra packages).

**Pick one: Viper or Dolby, not both at once.** Both modules ship their own `audio_effects.xml`, so only the one mounted last is used, and two effects at once means double processing and more CPU (together they sounded mediocre in my test, so I do not recommend it).

| | Viper4Android RE Fork | Dolby Atmos |
|---|---|---|
| Files | module and app from [RE Fork](https://github.com/AndroidAudioMods/ViPER4Android/releases) (section "Install Viper4Android") | `oilsky_dolby.zip` built by `dolby/build_oilsky_dolby.py` |
| Character | its own equalizer and many manual settings | ready profiles (Music, Movie, Game, Voice), a 20-band graphic equalizer |
| Install | flash the module, reboot, install the app | build the zip, flash, reboot (the app installs itself) |

**How to install Dolby, step by step:**
1. Download the `dolby/` folder from this repo and run in it on your computer: `python build_oilsky_dolby.py`. This creates `oilsky_dolby.zip`.
2. In Magisk **switch off the ViPER4Android-RE-Fork module** (the toggle, or an empty `disable` file in `/data/adb/modules/ViPER4Android-RE-Fork/`).
3. Copy `oilsky_dolby.zip` to the device: Magisk → Modules → Install from storage → pick the file.
4. Reboot. After about a minute the Atmos app (`com.atmos`) installs itself.
5. Open Atmos, pick the **Music** profile and enable the effect. Check: `dumpsys media.audio_flinger | grep -i dlb` shows the library, and during playback "1 Effect Chains".
6. Back to Viper: remove the `oilsky_dolby` module (this also uninstalls Atmos), switch RE Fork back on and reboot.

Which one to use is a matter of taste. On my own devices I left Viper4Android RE.

# 🧩 TWRP (recovery) for the G88
A working TWRP 3.7.1 (Android 12), downloadable from the [Release](https://github.com/pmcmal/oilsky-g88/releases/tag/twrp-g88) (`twrp_g88.zip`, two images: no root and with Magisk 30.7). Verified on the G88 (MT6762, Virtual A/B): GUI and touch (640x1136 screen), ADB, **`/data` decrypted (no password)**, partition backup to an SD card, *Reboot -> System*. MTP is not supported (ADB only), same as in the P30 build.

**How to flash, step by step:**
1. Download `twrp_g88.zip` from the Release and unzip it. Pick `boot_twrp_g88_magisk30.7.img` (TWRP + root) or `boot_twrp_g88.img` (TWRP without root).
2. Back up the current boot (your rescue, since slot B is empty): `adb shell su -c "dd if=/dev/block/by-name/boot_a of=/sdcard/boot_a.img"`, then `adb pull /sdcard/boot_a.img`.
3. Unplug other MediaTek devices from the computer (in fastboot the G88 and the P30 share the serial `0123456789ABCDEF`).
4. Go to the bootloader: `adb reboot bootloader`.
5. Flash the image: `fastboot flash boot_a boot_twrp_g88_magisk30.7.img` (or the file you picked).
6. Start the system: `fastboot reboot`. A plain reboot always boots Android.
7. Enter TWRP: `adb reboot recovery` (ADB in TWRP appears after ~40 s). Back to the system: *Reboot -> System* in TWRP.

**If the device does not boot:** enter BROM and write the backup from step 2 with [mtkclient](https://github.com/bkerler/mtkclient): `mtk w boot_a boot_a.img` (the BROM key combination was not checked on the G88; on the P30 it is Prev + Next while plugging USB). `fastboot boot` is ignored by this bootloader.

Good to know: the Magisk image is root and TWRP in one; modules (e.g. `g88_serial_persist`) work as before. The image has a fix for the "Failed to unmount /vendor" message at the end of a backup (the message at TWRP start remains, it is cosmetic). Fits the stock G88 firmware of this family only (`R04_62_HIFI_4_32_402inch_NV3051F`).

# 🧭 Module install order and verification

Unlocking and root are covered above. After that:

**Back up before adding modules.** Dump `boot_a` through mtkclient in BROM mode (`mtk r boot_a boot_a.bin`) and ideally every partition (`mtk rl <dir>`). Without a spare slot, BROM plus this backup is your rescue.

**Order** (Magisk → Modules → Install from storage), one reboot at the end:
1. `g88_serial_persist.zip` — unique USB serial (handy with several MTK devices).
2. `aml.zip` / `acp.zip` / `overlayfs.zip` — as in the audio_policy and Viper sections above.
3. Viper4Android (see "Install Viper4Android").
4. `allapps_doze_whitelist.zip` — less stutter after the screen turns off.
5. `oilsky_modem_viper_keep.zip` — ends the modem reset loop and keeps Viper alive.
6. `oilsky_tweaks.zip` — governor only while playing, fewer CPU clock dips, swappiness.
7. Optional: `oilsky_debloat_light.zip` — disables a short list of unneeded Google packages (calendar, feedback, partnersetup, cellbroadcast etc.; list in `packages.txt`) and location. Removing the module in Magisk restores the packages; disabling it with a `disable` file does NOT.

Modules on my G88 (as of 2026-11-30): ViPER4Android-RE-Fork, ACP, AML, overlayfs/magisk_overlayfs, audio-jitter-silencer, swappiness fix, allapps_doze_whitelist, oilsky_modem_viper_keep.

**Verification** (everything through `adb shell su -c "..."`):
- Modem stopped: `getprop init.svc.ccci_mdinit` → `stopped`, and `dmesg` no longer collects `MD exception` lines.
- Viper alive: `pidof com.wstxda.viper4android`.
- Effect attached while playing: `dumpsys media.audio_flinger | grep "Effect Chains"` (non-zero = effect active); **always confirm by ear, on headphones**.
- Underruns (crackles): `dumpsys media.audio_flinger`, the `AudioOut_D` section, the `underruns=` and `raw underrun counters` lines.

**When a module gets in the way:** `touch /data/adb/modules/<id>/disable` and reboot, or disable it in the Magisk app. When the device does not boot: [BROM and mtkclient](https://github.com/bkerler/mtkclient) (see the boot.img extraction section) or Flash Tool.

# 💡 Tips and findings

Checked on the G88 (2026-11-30, firmware `R04_62_HIFI_4_32_4.02inch_NV3051F_H411_20251204`); the G88 and the ZAQE P30 share the same MT6765 software base, so many findings carry over (see [zaqe-p30](https://github.com/pmcmal/zaqe-p30), which has more).
- **Modem in a loop.** With no SIM the MD1 modem crashes and is reset every ~15 s (`RILMUXD`, `ccci_mdinit`), waking the CPU. Stopping the services (module `oilsky_modem_viper_keep`) ends the loop.
- **MTK blocks process starts by broadcast** (`suppress to start process of staticReceiver`). When Android kills the Viper4Android app, a plain broadcast will not bring it back; starting an activity and pressing Back does.
- **Without Viper the volume jumps** (its preamp and limiter are gone). Keep the headphone volume low until you are sure the effect works.
- **`loadavg` around 13 on an idle system is not load.** On the G88 I measured 13.1 with plenty of idle CPU. Use `top` and `/proc/pressure/*` to judge load.
- **Mixer buffer.** `AudioOut_D` (48 kHz) has a 256-frame HAL buffer (about 5 ms), `AudioOut_15` (44.1 kHz) 2048 frames.
- **Audio threads.** `AudioOut_D` and `AudioOut_15` run as normal CFS threads (`SCHED_OTHER`, nice −19); only `FastMixer` is `SCHED_FIFO` (prio 3). Notably, this is so **even with the audio-jitter-silencer module installed**. The toybox syntax is `chrt -f -p PID PRIO`.
- **ES9018** is powered only during playback; writing to `/proc/es9018*` panics the kernel (confirmed on the P30).
- **The first boot after unlocking** and every boot show `orange state` (about 5 s delay in `lk`). Removing it requires patching `lk` via BROM and is risky — not done.

# 🌐 What else could be squeezed out (from a web survey, not tested on the G88)

These are the module authors' own descriptions; **I did not test them on this device**, so treat it as a list of ideas.
- [Audio misc settings](https://github.com/Magisk-Modules-Alt-Repo/audio-misc-settings) — better AudioFlinger resampler, but it disables the effects framework, so it **breaks Viper4Android**.
- [Audio jitter silencer](https://github.com/yzyhk904/audio-jitter-silencer) — raises audioserver's priority and tunes buffers (installed on mine).
- [Hi-Res Audio](https://awesome.ecosyste.ms/projects/github.com%2Fadivenxnataly%2Fhi-resaudio) (MediaTek) — unlocks up to 32-bit/192 kHz in the audio policy; the gain is doubtful since the path already declares PCM up to 192 kHz.
- [USB Samplerate Unlocker](https://magisk-web.pages.dev/modules/usb-samplerate-unlocker/) and [Audio samplerate changer](https://magisk-web.pages.dev/modules/audio-samplerate-changer) — for an external USB DAC, not the built-in ES9018.
- "Performance" modules ([Uperf](https://ximitime.com/double-your-android-gaming-performance-with-the-uperf-module-5942/), [PerfMTK](https://awesome.ecosyste.ms/projects/github.com%2FJUANIMAN%2FPerfMTK), [LKT](https://www.github.com/korom42/legendary_kernel_tweaks)) — aimed at games/CPU; no evidence of a benefit for audio, and PerfMTK targets Mali (this chip has a PowerVR).
- AOSP documentation on the [causes of latency and underruns](https://source.android.com/docs/core/audio/latency/contrib): CFS scheduling, real-time threads, long interrupt handlers and power management; bigger buffers help at the cost of latency.

# 🛠️ What else can be done?

- 📱 Project Treble: Porting newer pure Android (GSI).

- 🏗️ TWRP Recovery: done (see the section above); next: full system backup and restore through TWRP.

- 📉 Noise Reduction: Modifying /vendor files to reduce noise at low volumes.

- ⚡ Optimization: Magisk modules to improve system speed.

- 🎶 HiFi Apps: Installing advanced playback apps (Poweramp, UAPP).

- 🧹 Debloating: Removing unnecessary services.


<details>
<summary>🔬 For the curious: how to remove the 5-second <code>orange state</code> screen (not done)</summary>

The delay is made by the `lk` bootloader (partition `lk_a`): when it sees an unlocked bootloader it shows "Orange State / Your device will boot in 5 seconds" and waits. A Magisk module cannot change that, because it happens before Android starts. What would have to be done:
1. Back up `lk_a` (as root: `dd if=/dev/block/by-name/lk_a of=/sdcard/lk_a.bin`), preferably `lk_b` too.
2. Disassemble the image. The code is 32-bit ARM loaded at `0x48000000`; the file has a 512-byte header, so memory address = file offset + `0x47fffe00`. The warning texts sit around offset `0x84100`. Find the function that shows them and the delay call (about 5000 ms) right after it.
3. Change that constant to a shorter value or NOP the call, keeping the file size unchanged.
4. Check whether the preloader verifies `lk` (the `lk` log shows `SBC=0`, which suggests it does not; a hypothesis, not verified) and whether the header/checksum needs fixing.
5. Flash through BROM: [mtkclient](https://github.com/bkerler/mtkclient), `mtk w lk_a lk_patched.bin` (BROM: Prev + Next while plugging USB on the P30; the combination was not checked on the G88).
6. If the device does not boot, write the original `lk_a` back the same way.

Status: the analysis stopped at step 2 (the texts were found, but the code that references them was not located). Nothing was changed on the devices. Risk: a bad `lk` means a device that does not start until you restore it through BROM; there is no fallback slot.

</details>
</details>
