#!/usr/bin/env python3
"""由 content_a.py、content_b.py、refs.json、web_refs.json 產生 index.html 與 HANDBOOK.md。
任何一條內容沒有來源，或來源代號不存在，就停止產生。用法：python3 handbook/build.py"""
import hashlib, html, json, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
ns = {}
for f in ("content_a.py", "content_b.py"):
    exec((D / f).read_text("utf-8"), ns)
CH = ns["CH"]
AB = re.compile(r"(?:\be\.g|\bi\.e|\bet al|\bvs|\bed|\bNo|\bmax|\bFig)\.$")
def sents(t):
    """切成句子（避開 e.g.、vs. 等縮寫）。"""
    out, p = [], 0
    for m in re.finditer(r"(?<=[.。])\s+(?=[A-Z0-9“\u4e00-\u9fff])|(?<=。)(?=\S)", t):
        if AB.search(t[:m.start()]): continue
        out.append(t[p:m.start()]); p = m.end()
    return out + [t[p:]]
def pairs(i):
    """[(句子, [來源])]：來源以 | 分句；多句只有一筆來源時，每句都掛該來源。"""
    s, r = sents(i[0]), [x.split() for x in i[1].split("|")]
    if len(r) == 1 and (len(s) == 1 or len(r[0]) == 1): r = r * len(s)
    if len(r) != len(s) or not all(r): sys.exit(f"句數與來源組數不符：{i[0][:60]}（{len(s)} 句、{len(r)} 組）")
    return list(zip(s, r))
R = json.loads((D / "refs.json").read_text("utf-8"))
for k, v in json.loads((D / "web_refs.json").read_text("utf-8")).items():
    R[k] = dict(v, lv="網頁")
UPDATED = "2026-12-30"
order, errs, n_items = [], [], 0
for c in CH:
    for title, items in c["secs"]:
        for i in items:
            n_items += 1
            refs = i["refs"] if isinstance(i, dict) else [r for _, rs in pairs(i) for r in rs]
            label = i["head"][0] if isinstance(i, dict) else i[0][:30]
            if not refs: errs.append(f"沒有來源：{c['name']}／{title}／{label}")
            for r in refs:
                if r not in R: errs.append(f"來源不存在：{r}（{label}）")
                elif r not in order: order.append(r)
            if isinstance(i, dict):
                for row in i["rows"]:
                    if len(row) != len(i["head"]): errs.append(f"表格欄數不符：{label} {row}")
unused = [k for k in R if k not in order]
if unused: errs.append("未使用的來源：" + " ".join(unused))
if errs: sys.exit("\n".join(errs))
num = {r: k + 1 for k, r in enumerate(order)}
e = html.escape
def url(r):
    if r.startswith("W_"): return R[r]["u"]
    return f"https://pubmed.ncbi.nlm.nih.gov/{r}/"

# ---------- HTML ----------
def hk(i):
    """勾選紀錄用的代號，取自條目內容：插入新條目不會讓舊勾選錯位；內容改寫後該條會回到未勾選。"""
    t = json.dumps([i["head"], i["rows"]], ensure_ascii=False) if isinstance(i, dict) else i[0]
    return hashlib.sha1(t.encode()).hexdigest()[:10]
def chips(refs):
    return '<span class="rf">' + "".join(f'<button type="button" class="c" data-r="{num[r]}" aria-label="來源 {num[r]}">{num[r]}</button>' for r in refs) + "</span>"
nav, body = [], []
for c in CH:
    subs = "".join(f'<a href="#{c["id"]}-s{k}">{e(x[0])}</a>' for k, x in enumerate(c["secs"], 1))
    nav.append(f'<details data-c="{c["id"]}"><summary><span>{e(c["name"])}</span><i data-p="{c["id"]}"></i></summary>{subs}</details>')
    sn = 0
    b = [f'<section class="ch" id="{c["id"]}"><header><h2>{e(c["name"])}</h2>' + (f'<div class="ex tx">{e(c["note"])}</div>' if c["note"] else "") + "</header>"]
    k = 0
    for title, items in c["secs"]:
        sn += 1
        b.append(f'<div class="sec" id="{c["id"]}-s{sn}"><h3>{e(title)}</h3><ul>')
        for i in items:
            k += 1; key = f'{c["id"]}-{k}'
            if isinstance(i, dict):
                h = "".join(f"<th scope=col>{e(x)}</th>" for x in i["head"])
                rows = "".join("<tr>" + "".join((f"<th scope=row>{e(x)}</th>" if j == 0 else f"<td>{e(x)}</td>") for j, x in enumerate(r)) + "</tr>" for r in i["rows"])
                inner = f'<div class="tw"><table lang="en"><thead><tr>{h}</tr></thead><tbody>{rows}</tbody></table></div><p class="cap">{e(i["cap"])}{chips(i["refs"])}</p>'
                cls = "it tb"
            else:
                inner = "<p>" + " ".join(e(t) + chips(rs) for t, rs in pairs(i)) + "</p>"; cls = "it"
            b.append(f'<li class="{cls}" id="{key}"><label class="ck"><input type="checkbox" data-k="{hk(i)}" aria-label="標記為已熟悉" title="讀熟了就打勾"></label><div class="tx">{inner}</div></li>')
        b.append("</ul></div>")
    b.append("</section>"); body.append("".join(b))
rl = []
for r in order:
    x = R[r]; links = f'<a href="{e(url(r))}" target="_blank" rel="noopener">{"PubMed" if not r.startswith("W_") else "開啟網頁"}</a>'
    if x.get("doi"): links += f' <a href="https://doi.org/{e(x["doi"])}" target="_blank" rel="noopener">DOI</a>'
    if x.get("pmc"): links += f' <a href="https://pmc.ncbi.nlm.nih.gov/articles/{x["pmc"]}/" target="_blank" rel="noopener">免費全文</a>'
    rl.append(f'<li id="r{num[r]}"><b>{e(x["t"])}</b><span>{e(x["s"])}</span><span class="lk">{links}<em>核對依據：{x["lv"]}</em></span></li>')
page = (D / "template.html").read_text("utf-8")
for a, v in {"{{NAV}}": "".join(nav), "{{BODY}}": "".join(body), "{{REFS}}": "".join(rl), "{{NI}}": str(n_items), "{{NR}}": str(len(order)), "{{UPD}}": UPDATED}.items():
    page = page.replace(a, v)
(D / "index.html").write_text(page, "utf-8")

# ---------- Markdown ----------
m = ["# 麻醉重點筆記", "", f"更新：{UPDATED}　內容 {n_items} 條、來源 {len(order)} 筆。此檔由 `build.py` 產生，請改 `content_a.py`／`content_b.py`。", "",
     "個人整理，僅供參考；非任何學會或醫院的官方文件，不能取代院內規範或原始文獻。", "", "## 目錄", ""]
m += [f"- [{c['name']}](#{c['id']})" for c in CH] + ["- [參考文獻](#refs)", ""]
def mr(refs): return " " + "".join(f"[[{num[r]}]](#r{num[r]})" for r in refs)
esc = lambda s: s.replace("|", "\\|").replace("<", "&lt;").replace("~", "\\~")
for c in CH:
    m += [f'<a id="{c["id"]}"></a>', "", f"## {c['name']}", ""] + ([f"*{c['note']}*", ""] if c["note"] else [])
    for title, items in c["secs"]:
        m += [f"### {title}", ""]
        for i in items:
            if isinstance(i, dict):
                m += ["", "| " + " | ".join(map(esc, i["head"])) + " |", "|" + "---|" * len(i["head"])]
                m += ["| " + " | ".join(map(esc, r)) + " |" for r in i["rows"]] + ["", (esc(i["cap"]) + mr(i["refs"])).strip(), ""]
            else: m.append("- " + " ".join(esc(t) + mr(rs) for t, rs in pairs(i)))
        m.append("")
m += ['<a id="refs"></a>', "", "## 參考文獻", ""]
for r in order:
    x = R[r]; m.append(f'{num[r]}. <a id="r{num[r]}"></a>[{x["t"].replace("[","(").replace("]",")")}](<{url(r)}>). {x["s"]}' + (f" [doi:{x['doi']}](https://doi.org/{x['doi']})" if x.get("doi") else "") + f"（核對依據：{x['lv']}）")
(D / "HANDBOOK.md").write_text("\n".join(m) + "\n", "utf-8")
print(f"完成：{len(CH)} 章、{n_items} 條、{len(order)} 筆來源")
