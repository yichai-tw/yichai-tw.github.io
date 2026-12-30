"""由網站資料產生供搜尋引擎與 AI 引用的靜態內容。

門市、品牌與公告原本只由 JavaScript 載入，不執行 JavaScript 的爬蟲讀不到。
本腳本將同一份資料寫入 HTML 的 <!-- SEO:名稱:start/end --> 區塊，並產生 llms.txt。

資料來源：
  mapping/PetStores_BranchInfo.json、mapping/brand_logos.json、news/news.json

用法：
  python scripts/build_seo.py          更新檔案
  python scripts/build_seo.py --check  只檢查是否為最新，過期時回傳 1

標記區塊內的內容會被覆寫，請勿手動編輯。
"""
import json
import re
import sys
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yichai-tw.github.io/"
NAME = "宜加寵物生活館"
EMAIL = "yichai.service@gmail.com"
LINE_URL = "https://lin.ee/79ysbfnm"
OG_IMAGE = SITE + "assets/images/og/og-image.jpg"
ORG_ID = SITE + "#organization"

DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
DAY_LABELS = dict(zip(DAYS, "一二三四五六日"))
POSTAL_CODES = {
    "新莊區": "242", "五股區": "248", "泰山區": "243", "蘆洲區": "247",
    "三重區": "241", "汐止區": "221", "淡水區": "251", "三峽區": "237",
}
NEWS_TYPES = {"operation": "營運公告", "event": "活動公告", "system": "系統通知"}
PAGES = [
    ("index.html", "首頁"), ("stores.html", "門市據點"), ("news.html", "最新消息"),
    ("health-report.html", "毛孩健康小幫手"), ("contact.html", "聯絡我們"),
    ("privacy.html", "隱私權政策"), ("terms.html", "使用條款"),
]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


# ---------- 資料整理 ----------

def hour_groups(store):
    """將連續且時間相同的日子合併為 [(起日, 迄日, 時間)]。"""
    groups = []
    for day in DAYS:
        hours = store["business_hours"][day]
        if groups and groups[-1][2] == hours:
            groups[-1][1] = day
        else:
            groups.append([day, day, hours])
    return groups


def hours_lines(store):
    lines = []
    for start, end, hours in hour_groups(store):
        if start == "monday" and end == "sunday":
            label = "每日"
        elif start == end:
            label = f"週{DAY_LABELS[start]}"
        else:
            label = f"週{DAY_LABELS[start]}至週{DAY_LABELS[end]}"
        lines.append(f"{label}公休" if hours.upper() == "OFF" else f"{label} {hours.replace('-', '–')}")
    return lines


def district(store):
    return store["location"]["district"]["chinese"]


def address(store):
    return store["location"]["full_address"]


def phone(store):
    return store["contact"]["supplies_phone"]


def intl_phone(number):
    return re.sub(r"^\(0(\d)\)", r"+886-\1-", number)


def tel(number):
    return re.sub(r"\D", "", number)


def store_names(stores):
    return "、".join(f"{s['store_name']}店" for s in stores)


def brand_label(brand):
    zh, en = brand["brand_ch"], brand.get("brand_en") or ""
    return zh if not en or en in zh else f"{zh} {en}"


class Data:
    def __init__(self):
        every = load("mapping/PetStores_BranchInfo.json")["stores"]
        self.closed = [s for s in every if s.get("permanent_closure")]
        active = [s for s in every if not s.get("permanent_closure")]
        counts = Counter(district(s) for s in active)
        # 門市多的行政區在前，同數量維持資料順序
        self.districts = sorted(counts, key=lambda d: -counts[d])
        self.stores = sorted(active, key=lambda s: self.districts.index(district(s)))
        self.brands = [b for b in load("mapping/brand_logos.json") if b.get("id") and b.get("brand_ch")]
        self.news = sorted(load("news/news.json"), key=lambda n: (bool(n["pinned"]), n["date"]), reverse=True)

    def in_district(self, name):
        return [s for s in self.stores if district(s) == name]


def facts(d):
    """首頁摘要、FAQ 與 llms.txt 共用的敘述。"""
    count = len(d.stores)
    areas = "、".join(d.districts)
    summary = (
        f"{NAME}（簡稱宜加寵物）成立於 1999 年，是新北市的寵物用品連鎖店，"
        f"目前在{areas}設有 {count} 間實體門市，"
        "販售寵物飼料、零食、玩具、生活用品與保健用品，不販售活體寵物。"
    )

    by_area = "；".join(f"{a}有{store_names(d.in_district(a))}" for a in d.districts)
    usual, usual_count = Counter(
        s["business_hours"][day].replace("-", "–")
        for s in d.stores for day in DAYS if s["business_hours"][day].upper() != "OFF"
    ).most_common(1)[0]
    monday_off = [s for s in d.stores if s["business_hours"]["monday"].upper() == "OFF"]
    hours = f"各門市營業時間不同，最常見的是 {usual}。"
    if monday_off:
        hours += f"{store_names(monday_off)}週一公休。"
    hours += "各店完整時間列於門市據點頁，春節等特殊營業時間會公布在最新消息。"

    faq = [
        (f"{NAME}在哪裡？", f"目前有 {count} 間門市，都在新北市：{by_area}。"),
        ("宜加寵物的營業時間是幾點？", hours),
        ("宜加寵物有販售活體寵物嗎？", "沒有。宜加寵物販售寵物食品與用品，不販售活體寵物。"),
    ]
    grooming = [s for s in d.stores if s["services"]["grooming"]]
    if grooming:
        info = "、".join(
            f"{s['store_name']}店（{address(s)}，美容專線 {s['contact']['grooming_phone'] or phone(s)}）"
            for s in grooming
        )
        faq.append(("哪一間門市有寵物美容？", f"目前提供寵物美容的是{info}。"))
    faq += [
        ("宜加寵物有哪些飼料與用品品牌？",
         f"合作品牌包括{'、'.join(brand_label(b) for b in d.brands[:12])}等。想找特定商品，可先致電門市確認現貨。"),
        ("如何聯絡宜加寵物？",
         f"可以直接撥打各門市電話、加入 LINE 官方帳號（{LINE_URL}）、"
         f"寄信至 {EMAIL}，或填寫聯絡我們頁的線上諮詢表單。"),
    ]
    return summary, faq


# ---------- HTML 區塊 ----------

def json_ld(data):
    # 避免資料中的 </script> 提前結束標籤
    body = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{body}\n</script>'


def breadcrumb(page, label):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首頁", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": label, "item": SITE + page},
        ],
    }


def web_page(page, name, kind="WebPage", **extra):
    url = SITE + page
    return {
        "@type": kind, "@id": url + "#webpage", "url": url, "name": name,
        "inLanguage": "zh-Hant-TW", "isPartOf": {"@id": SITE + "#website"},
        "publisher": {"@id": ORG_ID}, **extra,
    }


def organization(d, summary):
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": NAME,
        "alternateName": ["宜加寵物", "宜加寵物用品", "宜佳寵物", "宜佳寵物用品"],
        "url": SITE,
        "logo": SITE + "assets/images/yichai-petshop-logo.png",
        "image": OG_IMAGE,
        "description": summary,
        "foundingDate": "1999",
        "email": EMAIL,
        "contactPoint": {
            "@type": "ContactPoint", "contactType": "customer service", "email": EMAIL,
            "url": SITE + "contact.html", "areaServed": "TW", "availableLanguage": "zh-Hant",
        },
        "areaServed": [{"@type": "AdministrativeArea", "name": f"新北市{a}"} for a in d.districts],
        "knowsAbout": ["寵物用品", "貓飼料", "狗飼料", "貓罐頭", "狗罐頭", "寵物零食", "寵物玩具",
                       "寵物保健品", "貓砂", "寵物美容"] + [brand_label(b) for b in d.brands],
        "sameAs": [LINE_URL],
    }


def pet_store(store):
    location = store["location"]
    entity = {
        "@type": "PetStore",
        "@id": f"{SITE}stores.html#store-{store['store_name']}",
        "name": f"{NAME} {store['store_name']}店",
        "url": f"{SITE}stores.html#store-{store['store_name']}",
        "image": OG_IMAGE,
        "telephone": intl_phone(phone(store)),
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": location["address"],
            "addressLocality": district(store),
            "addressRegion": location["city"]["chinese"],
            "addressCountry": "TW",
        },
        "geo": {"@type": "GeoCoordinates", **location["coordinates"]},
        "openingHoursSpecification": [],
        "parentOrganization": {"@id": ORG_ID},
    }
    if district(store) in POSTAL_CODES:
        entity["address"]["postalCode"] = POSTAL_CODES[district(store)]
    map_url = store.get("google_business_short_url") or store.get("google_business_url")
    if map_url:
        entity["hasMap"] = map_url
    # 臨時停業期間不宣告營業時間，以免被引用為照常營業
    if not (store.get("temporary_closure") or {}).get("active"):
        for start, end, hours in hour_groups(store):
            if hours.upper() == "OFF":
                continue
            opens, closes = hours.split("-")
            days = DAYS[DAYS.index(start):DAYS.index(end) + 1]
            entity["openingHoursSpecification"].append({
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [day.capitalize() for day in days],
                "opens": opens, "closes": closes,
            })
    if not entity["openingHoursSpecification"]:
        del entity["openingHoursSpecification"]
    return entity


def store_table(d):
    rows = []
    for s in d.stores:
        closure = s.get("temporary_closure") or {}
        hours = "<br>".join(hours_lines(s))
        if closure.get("active"):
            hours = escape(closure.get("note") or "暫停營業")
        number = f'<a href="tel:{tel(phone(s))}">{phone(s)}</a>'
        if s["services"]["grooming"] and s["contact"]["grooming_phone"]:
            groom = s["contact"]["grooming_phone"]
            number += f'<br>美容 <a href="tel:{tel(groom)}">{groom}</a>'
        rows.append(
            f'<tr id="store-{escape(s["store_name"])}">'
            f'<th scope="row">{escape(s["store_name"])}店</th>'
            f'<td data-label="行政區">{district(s)}</td>'
            f'<td data-label="地址">{escape(address(s))}</td>'
            f'<td data-label="電話"><div>{number}</div></td>'
            f'<td data-label="營業時間"><div>{hours}</div></td></tr>'
        )
    closed = "".join(
        f'\n<p class="store-directory-note">{s["store_name"]}店已結束營業，最後營業日為 '
        f'<time datetime="{s["permanent_closure"]["last_business_day"]}">'
        f'{s["permanent_closure"]["last_business_day"].replace("-", "/")}</time>。</p>'
        for s in d.closed
    )
    counts = "、".join(f"{a} {len(d.in_district(a))} 間" for a in d.districts)
    return (
        f"<p>{NAME}目前有 {len(d.stores)} 間門市，都在新北市：{counts}。</p>\n"
        '<table class="store-directory-table">\n'
        '<thead><tr><th scope="col">門市</th><th scope="col">行政區</th><th scope="col">地址</th>'
        '<th scope="col">電話</th><th scope="col">營業時間</th></tr></thead>\n'
        "<tbody>\n" + "\n".join(rows) + "\n</tbody>\n</table>" + closed
    )


def faq_answer(text):
    """畫面上的答案：將 LINE、Email 與站內頁面名稱轉為連結。"""
    html = escape(text)
    for word, link, label in [
        (f"LINE 官方帳號（{LINE_URL}）", LINE_URL, "LINE 官方帳號"),
        (EMAIL, f"mailto:{EMAIL}", EMAIL),
        ("門市據點頁", "stores.html", "門市據點頁"),
        ("聯絡我們頁", "contact.html", "聯絡我們頁"),
    ]:
        html = html.replace(word, f'<a href="{link}">{label}</a>')
    return html


def news_cards(d):
    # 與 load-news.js 的卡片外觀一致；JavaScript 載入後會整批取代
    return "\n".join(
        f'<article class="news-card bg-white rounded-xl shadow-sm border border-gray-100 p-6 md:p-8 mb-8" id="news-{escape(n["id"])}">\n'
        f'<p class="text-gray-500 text-sm mb-4">{NEWS_TYPES.get(n["type"], "一般公告")}　'
        f'<time datetime="{n["date"]}">{n["date"]}</time></p>\n'
        f'<h2 class="text-xl md:text-2xl font-bold text-gray-800 mb-4">{escape(n["title"])}</h2>\n'
        f'<p class="text-gray-600 leading-relaxed">{escape(n["excerpt"])}</p>\n</article>'
        for n in d.news
    )


def build_blocks(d):
    summary, faq = facts(d)
    nav = "<noscript><nav aria-label=\"網站導覽\"><ul>" + "".join(
        f'<li><a href="{"./" if page == "index.html" else page}">{label}</a></li>' for page, label in PAGES
    ) + "</ul></nav></noscript>"

    org = organization(d, summary)
    website = {
        "@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": NAME,
        "alternateName": "宜加寵物", "inLanguage": "zh-Hant-TW", "publisher": {"@id": ORG_ID},
    }

    # 完整組織資料只放首頁，其他頁以相同 @id 引用
    brief = {key: org[key] for key in ("@type", "@id", "name", "url", "logo", "email", "sameAs")}

    def graph(*nodes, publisher=brief):
        return json_ld({"@context": "https://schema.org", "@graph": [publisher, website, *nodes]})

    blocks = {
        "index.html": {
            "jsonld": graph(
                web_page("", f"{NAME}官方網站", about={"@id": ORG_ID}, primaryImageOfPage=OG_IMAGE),
                {
                    "@type": "FAQPage", "@id": SITE + "#faq",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in faq
                    ],
                },
                publisher=org,
            ),
            "summary": f'<p class="text-gray-600 text-lg leading-relaxed mb-6">{summary}</p>',
            "brands": '<ul class="brand-name-list">' + "".join(
                f"<li>{escape(brand_label(b))}</li>" for b in d.brands) + "</ul>",
            "faq": "\n".join(
                f'<details class="faq-item">\n<summary><h3>{escape(q)}</h3></summary>\n<p>{faq_answer(a)}</p>\n</details>'
                for q, a in faq),
        },
        "stores.html": {
            "jsonld": graph(
                web_page("stores.html", "宜加寵物門市據點", "CollectionPage",
                         mainEntity={"@id": SITE + "stores.html#list"}),
                {
                    "@type": "ItemList", "@id": SITE + "stores.html#list",
                    "name": "宜加寵物生活館門市一覽", "numberOfItems": len(d.stores),
                    "itemListElement": [
                        {"@type": "ListItem", "position": i, "item": pet_store(s)}
                        for i, s in enumerate(d.stores, 1)
                    ],
                },
                breadcrumb("stores.html", "門市據點"),
            ),
            "stores": store_table(d),
        },
        "news.html": {
            "jsonld": graph(
                web_page("news.html", "宜加寵物最新消息", "CollectionPage", mainEntity={
                    "@type": "ItemList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": i, "name": n["title"],
                         "url": f"{SITE}news.html#news-{n['id']}"}
                        for i, n in enumerate(d.news, 1)
                    ],
                }),
                breadcrumb("news.html", "最新消息"),
            ),
            "news": news_cards(d),
        },
        "contact.html": {"jsonld": graph(
            web_page("contact.html", "聯絡宜加寵物生活館", "ContactPage", mainEntity={"@id": ORG_ID}),
            breadcrumb("contact.html", "聯絡我們"))},
        "health-report.html": {"jsonld": graph(
            web_page("health-report.html", "一鍵毛孩健康小幫手",
                     mainEntity={"@id": SITE + "health-report.html#app"}),
            {
                "@type": "WebApplication", "@id": SITE + "health-report.html#app",
                "name": "一鍵毛孩健康小幫手", "url": SITE + "health-report.html",
                "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
                "browserRequirements": "需啟用 JavaScript", "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TWD"},
                "description": "免費的寵物健康報告工具，支援貓、狗、兔與倉鼠，"
                               "提供年齡換算、健康度參考、飲食建議與健康提醒，不取代獸醫診斷。",
                "provider": {"@id": ORG_ID},
            },
            breadcrumb("health-report.html", "毛孩健康小幫手"))},
        "privacy.html": {"jsonld": graph(
            web_page("privacy.html", "隱私權政策"), breadcrumb("privacy.html", "隱私權政策"))},
        "terms.html": {"jsonld": graph(
            web_page("terms.html", "使用條款"), breadcrumb("terms.html", "使用條款"))},
    }
    for page in blocks.values():
        page["nav"] = nav
    return blocks


def build_llms(d):
    summary, faq = facts(d)
    lines = [f"# {NAME}", "", f"> {summary}", "", "## 主要頁面", ""]
    lines += [f"- [{label}]({SITE}{'' if page == 'index.html' else page})" for page, label in PAGES]
    lines += ["", "## 門市", ""]
    for s in d.stores:
        closure = s.get("temporary_closure") or {}
        hours = (closure.get("note") or "暫停營業") if closure.get("active") else "，".join(hours_lines(s))
        extra = "；提供寵物美容" if s["services"]["grooming"] else ""
        lines.append(f"- {s['store_name']}店：{address(s)}；電話 {phone(s)}；{hours}{extra}")
    for s in d.closed:
        lines.append(f"- {s['store_name']}店：已結束營業，最後營業日 {s['permanent_closure']['last_business_day']}")
    lines += ["", "## 常見問題", ""]
    for q, a in faq:
        lines += [f"### {q}", "", a, ""]
    lines += ["## 合作品牌", "", "、".join(brand_label(b) for b in d.brands), "", "## 最新消息", ""]
    lines += [f"- {n['date']} [{n['title']}]({SITE}news.html#news-{n['id']})：{n['excerpt']}" for n in d.news]
    return "\n".join(lines) + "\n"


# ---------- 寫入與檢查 ----------

def fill(html, name, content, page):
    pattern = re.compile(rf"(<!-- SEO:{name}:start -->\n).*?([ \t]*<!-- SEO:{name}:end -->)", re.S)
    html, hits = pattern.subn(lambda m: f"{m[1]}{content}\n{m[2]}", html)
    if hits != 1:
        raise SystemExit(f"{page}：SEO:{name} 標記應有 1 組，實際 {hits} 組")
    return html


def main():
    check = "--check" in sys.argv[1:]
    d = Data()
    outputs = {"llms.txt": build_llms(d)}
    for page, blocks in build_blocks(d).items():
        html = (ROOT / page).read_text(encoding="utf-8")
        for name, content in blocks.items():
            html = fill(html, name, content, page)
        outputs[page] = html

    stale = []
    for name, text in outputs.items():
        path = ROOT / name
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(name)
            if not check:
                path.write_text(text, encoding="utf-8", newline="\n")

    # 標題與描述中的門市數為手寫，門市異動時需一併修改
    wrong = [
        f"{page}：「{m[0]}」應為 {len(d.stores)} 間"
        for page, text in outputs.items() if page.endswith(".html")
        for m in re.finditer(r"(\d+)(?:\s|<[^>]+>)*間(?:實體|營業)?門市", text) if int(m[1]) != len(d.stores)
    ]
    print(("需更新：" if check else "已更新：") + ("、".join(stale) or "無"))
    for message in wrong:
        print("門市數不符 ", message)
    if wrong or (check and stale):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
