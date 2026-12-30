# Android Font Tweaks

[繁體中文](README.zh-TW.md)

Experimental **rootless Android system font customization**, recorded on a **Pixel 6 / Android 17 / CP3A.261005.002.A2** using Shizuku, aShell, and Android's native `cmd font` interface. Other versions and devices are **not validated**.

## What this repository contains

- `presets/latin.xml`: **the complete, unedited 27-family / 159-font XML exported from the phone** for Google Sans Flex (including Roboto aliases, condensed, body, title, label and display families). Not a reconstructed short sample.
- `presets/zh-Hant.xml`: **the complete, unedited one-family / 9-font XML exported from the phone**, using the stock Noto Sans CJK TTC index 3, `lang="zh-Hant,zh-Bopo"`, `priority="1"` and custom weight mapping.
- `scripts/check_presets.py`: Python standard-library-only **offline** XML parsing, root-element and duplicate `(weight, slant)` checks. It is **not** an Android runtime or font-signature validator.

On-device SHA-256: Latin `eb96f4bd31b69ff46fc2651feff5b60e07abee09b0a34e45e0203b3cb39d121a`; Chinese `e78ef7c6b2414fa9d8475ac0a3dcd09d2d97cb427ee4296c746938af0cdf53b9`. Re-export and compare byte-for-byte if a different revision is claimed.

## Actual observations vs. remaining unknowns

**Observed in the original Pixel experiment:** a Google-signed Google Sans Flex font and matching signature were accepted with `cmd font update`; `cmd font update-family` and `cmd font update-fallbacks` were used successfully, and `cmd font dump` showed modified English and Chinese mappings. For `sans-serif`, Android weights 100–900 mapped to `wght` 100, 250, 375, 475, 525, 575, 610, 700, 800; `wdth` 85 and `ROND` 70,70,70,70,70,65,60,55,50. Chinese `wght` mapping: 400,400,425,450,500,550,600,700,800.

**Not independently re-tested:** applying these exact re-exported XML bytes on a freshly reset device, full coverage of the 27 families in all apps, other Android devices, arbitrary third-party fonts, and exact output behavior of every locale variant. Device readback previously used `zh-Hant-TW,zh-Bopo-TW` while the source XML says `zh-Hant,zh-Bopo`; whether Android normalizes this is **UNKNOWN**. The readback observation is not a claim of byte-identical round-trip behavior. No raw device dump or screenshot is bundled.

**Post-reboot observation:** the Owner confirmed a reboot after customization. Subsequent readbacks matched all 18 sans-serif styles (including opsz 14 and italic slnt -10) and nine custom CJK entries. Older CJK entries remain. The phone hashes above supersede the upload hashes: the previous candidate had one extra terminal LF per XML. No fresh replay was performed; the remaining 26 named Latin families were not individually verified.

## Safer read-only checks (before any change)

1. Confirm your phone/build and Shizuku/aShell shell access. Run `cmd font help` **on your device**; command syntax can differ by build.
2. Run `cmd font dump sans-serif` and save its output *off the phone*. This preset changes **27** named families, so also save readbacks for the other affected names from `latin.xml` where supported by `cmd font help` (e.g. `cmd font dump roboto`, `cmd font dump google-sans`, `cmd font dump variable-title-large`). A full unfiltered dump may be too large on some builds; record omitted families as unverified. Keep the prior XML, signed fonts and signatures separately. A text dump is **not a restorable backup**.
3. From a computer with Python 3.9+ (optional), run `python scripts/check_presets.py`. This does not touch the device.
4. Confirm the expected Android font PostScript names, variation axes (`wght`, `wdth`, `opsz`, `slnt`, `ROND`), and TTC index 3 before attempting to reuse these files. This specific Pixel used the installed name `GoogleSansFlex-Regular` and stock `NotoSansCJKJP-Regular`; naming and indices are **not universal**.

## Manual application (experimental; do not run blindly)

The **Google-signed TTF plus its matching signature** must already have been installed using the device-supported `cmd font update` syntax. They are **not distributed here**. Do not assume an arbitrary third-party TTF can be installed by this method.

Copy the two XMLs to a shell-readable location, e.g. `/data/local/tmp/latin.xml` and `/data/local/tmp/zh-Hant.xml`. The transfer method depends on your device and shell permissions.

Before applying either update, review existing updates and priorities. On an already-modified device, repeating an update may fail or collide. If appropriate, run and inspect the result **one command at a time**:

```sh
cmd font update-family /data/local/tmp/latin.xml
cmd font dump sans-serif
cmd font update-fallbacks /data/local/tmp/zh-Hant.xml
cmd font dump sans-serif
```

Search the final dump with `grep -i NotoSansCJK` and inspect TTC index 3 and the nine custom weight entries; locale-tag grep returned no matches in the latest check. This filtered output does not establish locale selection. Confirm each command's output and the screen appearance; **stop if a command fails**. After any restart or reboot, check again. These instructions have not been freshly replayed against these exact exported files.

## Recovery and safety limits

- `cmd font clear` removes **all dynamic font updates**, not just this repository's preset. It may also remove unrelated user-installed font updates. **Never use it as an automatic rollback.**
- No per-preset uninstall or complete automatic restoration has been verified here. A partial application is possible. Preserve the earlier configuration and matching signed font files; a saved `cmd font dump` cannot be replayed as a restore.
- Consider a separately working, already-authorized USB-debugging/ADB recovery route **before** changing system UI fonts. Availability and suitability depend on the device; this repo does not test that route.
- No proprietary Google TTF, signature, certification file, APK, personal data or phone dump is included. Distribution rights for fonts are **not implied**. Owner-authored XML, scripts and documentation are licensed under [MIT](LICENSE). Third-party fonts, signatures and APKs are excluded and not distributed.

## Engineering scope

Goal: let another researcher **understand and independently test** a narrowly evidenced Android font configuration, with minimal new infrastructure and a clear way to distinguish verified observations from unknowns. Success requires a device-side replay and raw sanitized before/after evidence; XML parse success is not enough.

Candidate principles (not Owner-approved permanent rules): **reuse Android primitives, minimize dependencies, show device evidence, preserve recovery information**. Using this project's self-contained summary of the internal Tomato v0.3 engineering rubric (the original Home guide is private), keep an ordinary README plus raw XML and one no-dependency checker. **Do not add** installers, XML generators, CI services, multiple device presets, or safety-removing "simplifications" without demonstrated benefit.

T1: flat readable structure; T2: deterministic offline sanity checks; T3: distinguish replay evidence from XML parsing; **T4: simple explicit invariants only (no unnecessary formal framework)**; T5: keep partial effects and recovery visible; T6: keep exact source hashes and device build; T7: leave device modifications and publishing to people, with no auto-execution.

Review history: AGY independent static R1 reviewed initial commit `334647b` and returned **HOLD** for reproducible release. This revision addresses documentation and replaces reconstructed XML with phone exports; **R2 for SHA `bae8dcac` returned HOLD on byte fidelity, validator edge cases and documentation; R3 static PASS applies to `53ff57d`, not this subsequent provenance correction. The three-round review limit is exhausted. Owner approved publication, but the MIT license has been selected; fresh replay remains unverified. Device replay, release and Owner approval are distinct additional gates**.
