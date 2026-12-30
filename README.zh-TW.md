# Android Font Tweaks｜繁體中文

[English](README.md)

這是 Pixel 6（Android 17，`CP3A.261005.002.A2`）透過 **Shizuku＋aShell＋原生 `cmd font`** 進行免 Root 字型設定的實驗紀錄。**不代表其他手機或 Android 版本能安全套用。**

## 目前提供的資料

- `presets/latin.xml`：直接從手機匯出的完整英文設定（27 個家族、159 筆字型），包含一般字、Roboto 別名、窄體、標題、顯示字、內文與標籤，不是重新拼湊的精簡範例。
- `presets/zh-Hant.xml`：直接從手機匯出的繁體中文 fallback（1 家族、9 筆字重），使用原廠 `NotoSansCJKJP-Regular`、TTC `index=3`、`lang="zh-Hant,zh-Bopo"`、`priority=1`。
- `scripts/check_presets.py`：用 Python 標準函式庫檢查 XML 格式、根節點及同一家族內重複的「字重＋斜體」設定；**不等於 Android 實機驗證**。

手機直接計算 SHA-256：英文 `eb96f4bd31b69ff46fc2651feff5b60e07abee09b0a34e45e0203b3cb39d121a`；中文 `e78ef7c6b2414fa9d8475ac0a3dcd09d2d97cb427ee4296c746938af0cdf53b9`。

## 已觀察到的成果與尚未確認的部分

**先前手機操作已觀察到：** Google 官方簽署的 Google Sans Flex 與相符簽章可由 `cmd font update` 接受；`update-family`、`update-fallbacks` 成功執行，系統讀回結果顯示中英文映射。英文 `sans-serif` 的 `wdth=85`，`ROND` 隨粗細由 70 降至 50；繁體中文系統字重 100～900 對應 `wght` 400、400、425、450、500、550、600、700、800。

**仍為 UNKNOWN：** 這兩份最新匯出 XML 是否在重設後裝置完整重新執行成功、每個 App 的實際字體覆蓋範圍、其他 Android 版本、未簽署第三方字型。輸入 `zh-Hant,zh-Bopo` 與讀回 `zh-Hant-TW,zh-Bopo-TW` 的差異，尚不能直接認定是 Android 正規化。Repo 目前沒有去識別化的原始手機 dump。

**重開機後實測：** Owner 確認調整後曾重開機，隨後讀回的 sans-serif 18 筆設定（含 opsz 14、斜體 slnt -10）與中文九筆自訂字重一致，舊中文設定仍存在。手機雜湊取代先前上傳檔雜湊：上一候選版本每份 XML 多了一個末尾 LF。未重新套用，也未逐一驗證其餘 26 個英文家族。

## 使用前先做唯讀檢查

1. 在手機確認版本、Shizuku/aShell 權限，執行 `cmd font help` 查看當機型支援的操作。
2. 執行 `cmd font dump sans-serif` 並將結果另外保存。**英文 XML 會變更 27 個家族**，應依 `latin.xml` 家族名稱，在設備允許時分別讀回（例如 `cmd font dump roboto`、`cmd font dump google-sans`、`cmd font dump variable-title-large`）。完整 dump 在部分裝置可能過大而失敗；未讀回家族明確列為未驗證。原有 XML、字型與簽章也要個別保存；**文字 dump 不是可直接還原的完整備份**。
3. 如有電腦 Python 3.9 以上版本，可執行 `python scripts/check_presets.py` 做靜態檢查（不操作手機）。
4. 確認手機中的字型名稱、`wght`／`wdth`／`opsz`／`slnt`／`ROND` 軸，以及 Noto Sans CJK 的 TTC 索引；不可假設其他設備也相同。

## 實驗性手動操作

需先以手機實際支援的 `cmd font update` 語法，安裝**官方相符的字型與簽章**。本 Repo 不提供 Google 字型或簽章，不能據此安裝任意第三方 TTF。

將兩份 XML 放至 Shell 可讀位置（下例用 `/data/local/tmp/`），**先確認已有更新及 priority，勿直接重複套用**；再依序執行、逐步確認：

```sh
cmd font update-family /data/local/tmp/latin.xml
cmd font dump sans-serif
cmd font update-fallbacks /data/local/tmp/zh-Hant.xml
cmd font dump sans-serif
```

第二次 dump 可用 `grep -i NotoSansCJK` 核對 TTC index 3 及中文九筆自訂字重；最新實測語系標籤搜尋為空，過濾結果不能證明實際語系選擇。任何一步失敗就停止，不能把前一步成功當成全部完成。必要時重新啟動 App／手機，**再執行讀回確認**。以上指令尚未對此批最新匯出檔作一次獨立完整重跑。

## 復原風險

`cmd font clear` 會清除**全部動態字型更新**，可能連其他字型調整一起清掉，不是本專案的專用還原按鈕。尚未驗證單一 preset 卸載或完整自動復原方法；更新一半成功、一半失敗是可能的。修改系統介面字型前，應考慮準備已授權、可運作的其他操作管道（例如 USB 偵錯／ADB），但這條管道也沒有在本實驗中驗證。

不公開 Google TTF、簽章、APK、憑證、個資或原始私人 dump。字型著作權與本 Repo 自製 XML／文件授權是兩件事；自製 XML、程式及文件採用 [MIT](LICENSE) 授權；第三方字型、簽章及 APK 不在授權範圍。

## 專案目標與 Tomato／減法原則

目前目標是提供**可查證、可安全質疑與重現的實驗**，不是打造另一套字型管理器。成功標準是實機重跑、去識別化的前後讀回紀錄、失敗及復原資訊，而非僅 XML 合法或行數減少。

以下四項屬**候選專案原則**，尚非 Owner 核准的永久規則：原生優先、最少依賴、實證優先、可恢復優先。

以下是本專案採用的 Tomato v0.3 工程原則摘要（內部原文件不公開）：T1 維持單純結構；T2 以無依賴檢查防止已知重複樣式錯誤；T3 區分靜態與實際裝置效果；**T4 只定義必要不變量，不引入形式化框架**；T5 保留可復原及部分成功狀態；T6 固定來源 SHA 與實測版本；T7 不自動變更手機或替 Owner 發布。

**減法重構：** 保留真實 27 個家族及安全資訊；不為行數而刪設定。暫不引入安裝器、產生器、CI、額外服務或多機型支援。若要刪減或更改設定，應先有同場景的實機差分證據。

AGY R1 對舊 Commit `334647b` 的唯讀審查結果為 **HOLD**。此版本改以手機匯出來源並補文檔；**R2 已對先前候選 SHA `bae8dcac` 提出 HOLD（位元組一致性、檢查器邊界案例與文件），R3 靜態 PASS 僅適用 `53ff57d`，不涵蓋此次來源修正；三輪審查額度已用完。Owner 已核准發布，MIT 授權已選定，但乾淨重跑仍未驗證；實機重現、Owner 核准及正式發布仍各自獨立**。
