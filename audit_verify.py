#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
資料完整性查核腳本 / Data-integrity verification for the CPC ESG air-pollution rebuttal.

只讀取「來源資料」重新推導報告中的每一個數字並以 assert 驗證：
  - 來源 1：列管事業污染源裁處資料_2024_39925_20260211.csv（透明足跡下載的政府裁處資料庫）
  - 來源 2：中油_2024空污裁罰_完整對比表.csv（逐筆對比表，含 PDF 案件對應）

執行：  python3 audit_verify.py
若所有 assert 通過，會印出對帳表並以 exit code 0 結束。
此腳本不修改任何檔案，可在資料更新後重複執行以重新驗證。
"""
import csv
import collections
import sys

GOV = "列管事業污染源裁處資料_2024_39925_20260211.csv"
DET = "中油_2024空污裁罰_完整對比表.csv"
VOID_DOC = "20-113-120057"   # 經主管機關「稽查單索引錯誤」程序廢止之裁處書

WAN = 10000  # 萬元


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check(label, got, want):
    ok = got == want
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}: got={got!r} want={want!r}")
    assert ok, f"MISMATCH on {label}: {got!r} != {want!r}"


def main():
    det = load(DET)
    gov = load(GOV)

    # ---- 1. 來源對應：逐筆對比表 == 政府資料庫中「台灣中油 / 固定空污」全集 ----
    gov_cpc_fixedair = {
        r["document_no"]
        for r in gov
        if "台灣中油" in r["fac_name"] and r["transgress_type"] == "固定空污"
    }
    det_docs = {r["document_no"] for r in det}
    print("一、來源對應 (provenance)")
    check("逐筆表筆數", len(det), 89)
    check("逐筆表 document_no 唯一", len(det_docs), 89)
    check("逐筆表 == 政府資料庫『台灣中油/固定空污』全集", det_docs == gov_cpc_fixedair, True)

    # ---- 2. 有效 / 廢止 ----
    void = [r for r in det if r["document_no"] == VOID_DOC]
    valid = [r for r in det if r["document_no"] != VOID_DOC]
    gov_void = next(r for r in gov if r["document_no"] == VOID_DOC)
    print("二、有效 / 廢止")
    check("廢止筆數", len(void), 1)
    check("有效筆數", len(valid), 88)
    check("廢止案於政府庫標註 appeal_or_rescind", "廢止" in gov_void["appeal_or_rescind"], True)
    check("廢止案於政府庫標註 不須繳納", gov_void["paymentstate"], "不須繳納")

    def money(rows):
        return sum(int(r["penalty_money"]) for r in rows)

    check("有效罰鍰總額 (元)", money(valid), 24085000)
    check("有效罰鍰總額 (萬)", money(valid) / WAN, 2408.5)
    check("含廢止罰鍰總額 (元)", money(det), 24235000)

    # ---- 3. is_major 旗標一致性 ----
    print("三、重大門檻 is_major 一致性")
    mism = [r["document_no"] for r in det
            if (int(r["penalty_money"]) >= 300000) != (r["is_major"] == "True")]
    check("is_major 與 >=30萬 完全一致 (不一致筆數)", len(mism), 0)
    major = [r for r in valid if int(r["penalty_money"]) >= 300000]
    check("有效紀錄中 >=30萬 筆數", len(major), 23)
    check("有效紀錄中 >=30萬 金額 (萬)", money(major) / WAN, 1462.5)
    check("該 23 筆分布之 PDF 案件數", len(set(r["possible_pdf_case"] for r in major)), 15)

    # ---- 4. PDF 18 案合併對應 ----
    print("四、PDF 18 案合併")
    in_case = [r for r in valid if r["possible_pdf_case"].isdigit()]
    not_in = [r for r in valid if not r["possible_pdf_case"].isdigit()]
    check("被納入 18 案之有效裁處書筆數", len(in_case), 78)
    check("18 案合計金額 (萬) == 中油宣稱 2243.5", money(in_case) / WAN, 2243.5)
    check("18 案合計金額 (元)", money(in_case), 22435000)
    check("未納入 18 案之有效裁處書筆數", len(not_in), 10)
    check("未納入金額 (萬)", money(not_in) / WAN, 165.0)
    check("未納入之最高單筆罰鍰 (元)", max(int(r["penalty_money"]) for r in not_in), 225000)
    check("少報金額 = 有效總額 - 18案 (萬)", (money(valid) - money(in_case)) / WAN, 165.0)

    by_case = collections.Counter(r["possible_pdf_case"] for r in in_case)
    amt_case = collections.Counter()
    for r in in_case:
        amt_case[r["possible_pdf_case"]] += int(r["penalty_money"])
    expect = {  # case: (筆數, 金額元) — 與摘要表 / PDF 附錄五 對帳
        "1": (9, 1700000), "2": (7, 1950000), "3": (9, 960000), "4": (1, 600000),
        "5": (12, 1875000), "6": (1, 2400000), "7": (1, 300000), "8": (1, 1125000),
        "9": (1, 450000), "10": (1, 675000), "11": (1, 900000), "12": (1, 750000),
        "13": (1, 900000), "14": (20, 3830000), "15": (6, 1125000), "16": (1, 1125000),
        "17": (2, 420000), "18": (3, 1350000),
    }
    for c, (n, a) in expect.items():
        check(f"案{c} 筆數", by_case[c], n)
        check(f"案{c} 金額(元)", amt_case[c], a)

    # ---- 5. 訴願 ----
    # 注意：document_no 在全國資料庫中並非全域唯一（各縣市裁處書字號會碰撞），
    # 故須同時以「台灣中油 + 固定空污」限縮，不可僅用 document_no 比對。
    print("五、訴願情形 (以政府資料庫 petition_results 為準)")
    gov_cpc = [r for r in gov
               if "台灣中油" in r["fac_name"] and r["transgress_type"] == "固定空污"]
    pet = [r for r in gov_cpc if r["ispetition"] == "1"]
    results = collections.Counter(r["petition_results"] for r in pet)
    check("提起訴願筆數", len(pet), 8)
    check("訴願駁回筆數", results["訴願駁回"], 7)
    check("訴願人撤回筆數", results["訴願人撤回"], 1)

    # ---- 6. 其他敘述數字 ----
    print("六、其他敘述")
    check("單筆 15 萬罰鍰之有效筆數", sum(1 for r in valid if int(r["penalty_money"]) == 150000), 34)
    apr = [r for r in valid if r["transgress_date"].startswith("2024-04")]
    check("2024年4月違規筆數 (以違規日計)", len(apr), 30)
    check("2024年4月罰鍰 (萬)", money(apr) / WAN, 603.0)
    check("違規頻率：365 / 88 (天)", round(365 / 88, 1), 4.1)
    check("件數倍率：88 / 18", round(88 / 18, 1), 4.9)
    check("壓縮率：(78-18)/78", round((78 - 18) / 78 * 100), 77)

    # 水污染 / 環評（中油全公司，非僅固定空污）
    water = [r for r in gov if "台灣中油" in r["fac_name"] and r["transgress_type"] == "水污染"]
    eia = [r for r in gov if "台灣中油" in r["fac_name"] and r["transgress_type"] == "環境影響評估"]
    check("水污染裁罰筆數", len(water), 5)
    check("水污染裁罰金額 (萬)", money(water) / WAN, 55.075)
    check("違反環評裁罰筆數", len(eia), 1)
    check("違反環評裁罰金額 (萬)", money(eia) / WAN, 30.0)

    # ---- 7. 全國製造業排名（同一政府資料庫，固定空污、裁處日 2024、排除廢止）----
    print("七、全國排名 (固定空污 / 裁處日2024 / 排除廢止，依母公司彙總)")

    def parent(name):
        name = name.split("（")[0].split("(")[0]
        for kw in ("股份有限公司", "有限公司", "公司"):
            if kw in name:
                return name.split(kw)[0] + kw
        return name

    air = [r for r in gov
           if r["transgress_type"] == "固定空污"
           and (r["penalty_date"] or "").startswith("2024")
           and not r["appeal_or_rescind"].strip()]
    cnt, amt = collections.Counter(), collections.Counter()
    for r in air:
        p = parent(r["fac_name"])
        cnt[p] += 1
        amt[p] += int(r["penalty_money"])
    rank_cnt = cnt.most_common()
    rank_amt = amt.most_common()
    check("件數第一名為 台灣中油", "台灣中油" in rank_cnt[0][0], True)
    check("台灣中油件數", rank_cnt[0][1], 88)
    check("金額第一名為 台灣中油", "台灣中油" in rank_amt[0][0], True)
    check("台灣中油罰鍰金額 (元)", rank_amt[0][1], 24085000)
    runner_n = rank_cnt[1][1]
    print(f"    註：全國件數第二名 = {rank_cnt[1][0]}（{runner_n} 件），"
          f"中油為其 {88/runner_n:.1f} 倍。")
    print("    註：『第二名僅 5 件、差距約 18 倍』之說法係以透明足跡『148 家受監測製造業』")
    print("        清單為範圍，該清單不在本專案資料內，無法由本腳本重現。")

    print("\n全部驗證通過 ✓  (有效 88 筆 / 2,408.5 萬；18 案 = 中油宣稱 2,243.5 萬)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as e:
        print(f"\n驗證失敗 ✗  {e}")
        sys.exit(1)
