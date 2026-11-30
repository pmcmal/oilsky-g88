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

> [!TIP]
> ☕ Jeśli pomogłem, postaw mi kawę, poświęciłem na to kilka wieczorów :) https://tipped.pl/pmcmalec

---

### 🔢 Moduł Magiska: unikalny numer seryjny USB

Wiele tańszych urządzeń z MediaTek (w tym G88) ma domyślnie ten sam, generyczny numer seryjny USB `0123456789ABCDEF`. Uniemożliwia to podłączenie dwóch takich urządzeń naraz do jednego komputera (kolizja w `adb devices`).

Moduł `g88_serial_persist.zip` (w tym repo) ustawia unikalny numer seryjny przy każdym starcie systemu (przez configfs USB gadget). Instalacja: Magisk → Moduły → Zainstaluj z pamięci → wybierz `g88_serial_persist.zip` → reboot.

### 📵 Moduł Magiska: wyłączenie modemu + pilnowanie Vipera

G88 nie ma karty SIM, a modem (MD1) co ok. 15 s wpada w wyjątek i jest resetowany (`ccci_mdinit` / `gsm0710muxd`), co wybudza CPU. Moduł `oilsky_modem_viper_keep.zip` (w tym repo) zatrzymuje te usługi po starcie systemu, a ponadto pilnuje procesu Viper4Android: gdy Android go zabije, MTK blokuje jego ponowny start przez broadcast i efekt znika (głośność nagle rośnie), więc moduł wznawia aplikację (start aktywności i powrót) i wyłącza ją z oszczędzania. Instalacja: Magisk → Moduły → Zainstaluj z pamięci → wybierz `oilsky_modem_viper_keep.zip` → reboot. Odwracalny: `touch /data/adb/modules/oilsky_modem_viper_keep/disable`.

Moduł `allapps_doze_whitelist.zip` (w tym repo) przy każdym starcie dodaje wszystkie zainstalowane aplikacje użytkownika do whitelisty Doze i pozwala im działać w tle.

### 🛠️ Co jeszcze można zrobić?

- 📱 Project Treble: portowanie nowszego, czystego Androida (GSI).
- 🏗️ TWRP Recovery: rozwijanie custom recovery dla łatwiejszych modyfikacji.
- 📉 Redukcja szumów: modyfikacja plików /vendor w celu redukcji szumu przy niskiej głośności.
- ⚡ Optymalizacja: moduły Magiska poprawiające szybkość systemu.
- 🎶 Aplikacje HiFi: instalacja zaawansowanych aplikacji do odtwarzania (Poweramp, UAPP).
- 🧹 Debloating: usuwanie zbędnych usług (do czasu pojawienia się TWRP).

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


> [!TIP]
> ☕ If I helped, give me a tip, I spent several evenings on it :) https://tipped.pl/pmcmalec


---

  

# 🔢 Magisk Module: Unique USB Serial Number

Many cheaper MediaTek devices (G88 included) ship with the same generic USB serial number `0123456789ABCDEF` by default. This makes it impossible to connect two such devices to the same computer at once (collision in `adb devices`).

The `g88_serial_persist.zip` module (in this repo) sets a unique serial number on every boot (via the configfs USB gadget). Install: Magisk → Modules → Install from storage → select `g88_serial_persist.zip` → reboot.

# 📵 Magisk Module: modem off + Viper keepalive

The G88 has no SIM, and its modem (MD1) crashes and is reset every ~15 s (`ccci_mdinit` / `gsm0710muxd`), waking the CPU. The `oilsky_modem_viper_keep.zip` module (in this repo) stops these services after boot and also keeps the Viper4Android process alive: when Android kills it, MTK blocks its restart via broadcast and the effect disappears (the volume suddenly gets louder), so the module restarts the app (launches the activity and goes back) and exempts it from standby. Install: Magisk → Modules → Install from storage → select `oilsky_modem_viper_keep.zip` → reboot. Reversible: `touch /data/adb/modules/oilsky_modem_viper_keep/disable`.

The `allapps_doze_whitelist.zip` module (in this repo) adds every user-installed app to the Doze whitelist on every boot and lets it run in the background.

# 🛠️ What else can be done?

- 📱 Project Treble: Porting newer pure Android (GSI).

- 🏗️ TWRP Recovery: Developing custom recovery for easier modifications.

- 📉 Noise Reduction: Modifying /vendor files to reduce noise at low volumes.

- ⚡ Optimization: Magisk modules to improve system speed.

- 🎶 HiFi Apps: Installing advanced playback apps (Poweramp, UAPP).

- 🧹 Debloating: Removing unnecessary services (until TWRP is available).

</details>
