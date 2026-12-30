# 麻醉重點筆記

個人整理，僅供參考；非任何學會或醫院的官方文件。

- 網頁版：`index.html`（https://cxrfile39-cell.github.io/anes_board/handbook/ ）
- GitHub 直接閱讀：[HANDBOOK.md](HANDBOOK.md)

## 修改方式

1. 內容寫在 `content_a.py`、`content_b.py`，每一條格式為 `("文字", "來源代號 來源代號")`。
   多句條目逐句標示：來源以 `|` 分組，組數須等於句數（例：`"PMID1 PMID2 | PMID3"`）；整條只有一筆來源時不必重複寫。
2. 來源代號：純數字為 PubMed PMID（書目在 `refs.json`）；`W_` 開頭為網頁（`web_refs.json`）。
3. 執行 `python3 handbook/build.py`，會重新產生 `index.html` 與 `HANDBOOK.md`。任何一條沒有來源、來源代號不存在，或有未使用的來源，程式會停止並指出是哪一條。

醫學內容以英文書寫並沿用原文獻術語；章節依 12 個麻醉次專科，範圍參照 ABA Content Outline。

`refs.json` 的 `lv` 是撰寫時實際核對到的範圍：全文、摘要，或「書目（PubMed 無摘要）」——後者只引用文件的存在與題名，或另以並列的網路摘錄核對內容。劑量與停藥間隔只寫來源中實際讀到的數字。

更新紀錄：2026-12-30 第一批（近兩年指引更新＋12 個次專科核心，153 條、93 筆來源）。
2026-12-30 第 2 批（腎臟與電解質、特殊情境：ECT／MRI／NORA／器官捐贈者，60 條、33 筆來源）。
2026-12-30 第 3 批（產科急症、小兒：CHD／困難氣道／喉痙攣／PONV 與疼痛評估，52 條、30 筆來源）。
2026-12-30 第 4 批（內分泌、神經肌肉疾病與 OSA，29 條、19 筆來源）。

## 每週更新

每週一由排程檢查 `../data/weeks/` 最新一週新出現的 Guideline、Practice Guideline、Consensus，符合收錄範圍的寫入筆記。
`seen.json` 記錄已評估過的 PMID（無論是否收錄），避免重複處理。
