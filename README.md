# Android Font Tweaks
Experimental research on rootless system font customization using Shizuku and aShell.
Tested on Pixel 6, Android 17 (CP3A.261005.002.A2). Other devices are untested.

## Results
Google-signed Google Sans Flex 5.0 was installed with cmd font update using its matching signature. The signed pair is not distributed here. Arbitrary unsigned fonts are not supported by this experiment.
The sans-serif family was read back with WDTH 85, OPSZ 14, ROND 70/65/60/55/50 and remapped weights. Traditional Chinese fallback used stock NotoSansCJKJP-Regular, TTC index 3, with priority 1; the older family remained in the dump. Latest reboot persistence and universal app coverage are unverified.

## Reproduction
Requires Shizuku shell access, aShell, and a compatible Android font manager. Back up existing configurations. Check cmd font help first. These minimal presets reconstruct the verified sans-serif and Chinese mappings; they are not the full original multi-family configuration and have not been independently replayed.
Copy XML files to /data/local/tmp. Install a compatible officially signed font with its matching signature using cmd font update FONT.ttf FONT.sig. Then run separately:
    cmd font update-family /data/local/tmp/latin.xml
    cmd font update-fallbacks /data/local/tmp/zh-Hant.xml
    cmd font dump sans-serif
The Chinese preset uses priority 1, which may conflict with existing updates. Do not blindly retry or clear. Duplicate weight/slant styles caused a family builder exception in an earlier experiment. cmd font clear resets all font updates, not just this preset; use only if prepared to restore prior updates.
Restart apps or reboot if needed; verify again afterward.

## Evidence
Observed sans-serif dump: system weights 100,200,300,400,500,600,700,800,900 mapped to 100,250,375,475,525,575,610,700,800. ROND 70,70,70,70,70,65,60,55,50. Both slants verified; italic SLNT -10.
Observed zh-Hant-TW,zh-Bopo-TW dump: same system weights mapped to 400,400,425,450,500,550,600,700,800, followed by the older identity-mapped family.
These are transcribed observations, not raw logs. No screenshots or private data are included.

## Limitations
No arbitrary third-party font installation, no universal compatibility claim, no clock customization. Font redistribution rights are not assumed.
