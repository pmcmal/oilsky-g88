#!/usr/bin/env python3
"""
Builds the Magisk module "oilsky_dolby.zip" (Dolby Atmos for the Oilsky G88) on YOUR computer.

The Dolby blobs (libdlbatmos.so, libstdcda.so, Atmos.apk, dlb-default.xml) are (c) Dolby
Laboratories and are therefore NOT distributed in this repository. This script downloads
them from the public module https://github.com/reiryuki/Dolby-Atmos-Material-Design-Magisk-Module
(MIT license for the module scripts only, blobs belong to Dolby) and combines them with the
G88-specific files from this folder (audio_effects.xml, module.prop, service.sh).

Usage:   python build_oilsky_dolby.py            ->  writes oilsky_dolby.zip next to this script
Requires: Python 3.6+ and an internet connection. No third-party packages.
"""
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_ZIP = "https://github.com/reiryuki/Dolby-Atmos-Material-Design-Magisk-Module/archive/refs/heads/main.zip"
OUT = os.path.join(HERE, "oilsky_dolby.zip")

MODULE_PROP = """id=oilsky_dolby
name=Oilsky G88 Dolby Atmos
version=v1
versionCode=1
author=pmcmal
description=Registers the 32-bit Dolby Atmos (DAX 1.9.3) effect libdlbatmos.so in the G88 audio_effects.xml, installs the Atmos app and lifts the hidden-API restriction it needs. Use INSTEAD of the ViPER4Android-RE-Fork module (disable it): both rewrite audio_effects.xml, running them together is not recommended.
"""

SERVICE_SH = """#!/system/bin/sh
# Dolby Atmos support: install the app once and allow it to call AudioEffect.setParameter.
MODDIR=${0%/*}
(
  i=0
  while [ "$(getprop sys.boot_completed)" != "1" ] && [ $i -lt 180 ]; do
    sleep 1
    i=$((i + 1))
  done
  sleep 15
  # The Atmos app uses a hidden AudioEffect method; without this it crashes at start.
  settings put global hidden_api_policy 0
  settings put global hidden_api_blacklist_exemptions "*"
  if ! pm list packages | grep -q "package:com.atmos$"; then
    pm install -r -g "$MODDIR/Atmos.apk" >/dev/null 2>&1
  fi
) </dev/null >/dev/null 2>&1 &
"""

UNINSTALL_SH = """#!/system/bin/sh
settings delete global hidden_api_policy
settings delete global hidden_api_blacklist_exemptions
pm uninstall com.atmos >/dev/null 2>&1
"""

# files taken from the reiryuki repository -> path inside our module
TAKE = {
    "system/vendor/lib/soundfx/libdlbatmos.so": "system/vendor/lib/soundfx/libdlbatmos.so",
    "system/vendor/lib/libstdcda.so": "system/vendor/lib/libstdcda.so",
    "system/etc/dlb-default.xml": "system/etc/dlb-default.xml",
    "system/etc/sysconfig/config-com.atmos.xml": "system/etc/sysconfig/config-com.atmos.xml",
    "system/priv-app/Atmos/Atmos.apk": "Atmos.apk",
}


def main():
    effects = os.path.join(HERE, "audio_effects.xml")
    if not os.path.isfile(effects):
        sys.exit("audio_effects.xml is missing next to the script")
    print("Downloading", SRC_ZIP)
    with urllib.request.urlopen(SRC_ZIP, timeout=120) as r:
        data = r.read()
    src = zipfile.ZipFile(io.BytesIO(data))
    root = src.namelist()[0].split("/")[0] + "/"
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for rel_src, rel_dst in TAKE.items():
            blob = src.read(root + rel_src)
            if rel_src == "system/etc/dlb-default.xml":
                # same tweak as the original installer: Dolby Volume Leveler off by default
                blob = blob.replace(b"dvle=[1]", b"dvle=[0]")
            z.writestr(rel_dst, blob)
            if rel_src == "system/etc/dlb-default.xml":
                # the Atmos app also looks for the profile file in /vendor/etc
                z.writestr("system/vendor/etc/dlb-default.xml", blob)
            print("  +", rel_dst, len(blob))
        with open(effects, "rb") as f:
            z.writestr("system/vendor/etc/audio_effects.xml", f.read())
        z.writestr("module.prop", MODULE_PROP)
        z.writestr("service.sh", SERVICE_SH)
        z.writestr("uninstall.sh", UNINSTALL_SH)
    print("OK ->", OUT)


if __name__ == "__main__":
    main()
