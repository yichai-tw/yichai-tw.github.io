# Taiwan Icons (twicon) 圖示分類清單

本文件列出 [twicon.otf](twicon.otf) 內的全部 100 個圖示，依主題分類。字碼取自字型檔的字元表，程式名稱取自 twicon 專案的 `TaiwanIcons` 類別（見 [GitHub 專案](https://github.com/zonble/twicon)），中文說明已對照實際圖案。

## 字型資訊

| 項目 | 內容 |
| :--- | :--- |
| 字型名稱 | Taiwan icon 20（PostScript 名稱：`Taiwanicon-20`） |
| 版本 | 1.000 |
| 設計者與版權 | holoko，Copyright © 2019（<https://holoko.github.io>） |
| 格式 | OpenType（CFF），單一字重 Regular，單色 |
| 圖示數量 | 100 個，另有一個空白字元（`U+0020`） |
| 字碼範圍 | `U+A000`–`U+A063`，連續無缺號 |
| 授權 | 見 [twicon_license.md](twicon_license.md) |

**編號換算**：字碼 = `U+A000` + 編號 − 1（十六進位）。例如編號 14 的台北 101 是 `U+A00D`。

## 網頁使用方式

網站目前只在部分頁面的 CSS 預留 `.twicon` 與字型名稱 `TW Icon`，尚未以 `@font-face` 載入字型。使用前需先在 `assets/css/main.css` 加入：

```css
@font-face {
  font-family: "TW Icon";
  src: url("/assets/fonts/twicon.otf") format("opentype");
  font-display: block;
}

.twicon {
  font-family: "TW Icon" !important;
}
```

```html
<span class="twicon" aria-hidden="true">&#xA00D;</span> 台北 101
```

- 這段字碼在 Unicode 中屬於彝文音節，不是私人使用區。字型沒有載入時，畫面會出現彝文字或方框。
- 圖示請加上 `aria-hidden="true"`，並另外提供文字，避免螢幕報讀器唸出彝文。
- 各圖示寬度不同（字寬 429–1534，以 1000 為一個字身），並排時需自行設定固定寬度與置中。
- 第 89–100 號是企業或機構標誌，字型授權不包含商標使用權。

---

## 一、 旗幟與地理疆域（1–9）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `U+A000` | `td_flag` | Taiwan Democracy Flag | 台灣民主旗（台灣國旗常見民間提案之一） |
| 2 | `U+A001` | `roc_flag` | R.O.C Flag | 中華民國國旗（青天白日滿地紅） |
| 3 | `U+A002` | `taiwan_main_island` | Taiwan Main Island | 台灣本島輪廓 |
| 4 | `U+A003` | `penghu_islands` | Penghu Islands | 澎湖群島 |
| 5 | `U+A004` | `kinmen_main_island` | Kinmen Main Island | 金門本島 |
| 6 | `U+A005` | `green_island` | Green Island | 綠島 |
| 7 | `U+A006` | `lamay_island` | Lamay Island | 小琉球（琉球嶼） |
| 8 | `U+A007` | `gueishan_island` | Gueishan Island | 龜山島 |
| 9 | `U+A008` | `orchid_island` | Orchid Island | 蘭嶼 |

## 二、 雙北地區地標與建築（10–29、40–41）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 10 | `U+A009` | `grave_of_rokushisense` | Grave of Rokushisense | 六氏先生之墓（紀念日治時期於芝山岩遇害的六位教育者） |
| 11 | `U+A00A` | `cks_memorial_hall` | CKS Memorial Hall | 中正紀念堂主體建築 |
| 12 | `U+A00B` | `gate_of_cks_hall` | Gate of CKS Hall | 自由廣場牌樓（中正紀念堂正門） |
| 13 | `U+A00C` | `president_office` | Office of the president | 中華民國總統府 |
| 14 | `U+A00D` | `taipei101` | Taipei 101 | 台北 101 大樓 |
| 15 | `U+A00E` | `national_palace_museum` | National Palace Museum | 國立故宮博物院 |
| 16 | `U+A00F` | `martyrs_shrine` | Martyr's Shrine in Taipei | 國民革命忠烈祠 |
| 17 | `U+A010` | `longshan_temple` | Longshan Temple | 艋舺龍山寺 |
| 18 | `U+A011` | `sys_hall` | Sun Yat-sen Memorial Hall | 國立國父紀念館 |
| 19 | `U+A012` | `confucius_temple` | Confucius Temple | 台北孔廟 |
| 20 | `U+A013` | `xingtian_temple` | Xingtian Temple | 行天宮 |
| 21 | `U+A014` | `national_taiwan_museum` | National Taiwan Museum | 國立台灣博物館 |
| 22 | `U+A015` | `grand_hotel` | Grand Hotel | 台北圓山大飯店 |
| 23 | `U+A016` | `the_228_peace_memorial_park` | The 228 Peace Memorial Park | 二二八和平紀念公園（紀念碑） |
| 24 | `U+A017` | `fort_san_domingo` | Fort San Domingo | 淡水紅毛城 |
| 25 | `U+A018` | `raohe_Street_night_market` | Raohe Street Night Market | 饒河街觀光夜市牌樓 |
| 26 | `U+A019` | `red_house_theater` | Red House Theater | 西門紅樓 |
| 27 | `U+A01A` | `taipei_beimen` | Taipei Beimen | 台北府城北門（承恩門） |
| 28 | `U+A01B` | `taipei_xiaonanmen` | Taipei Xiaonanmen | 台北府城小南門（重熙門） |
| 29 | `U+A01C` | `taipei_station` | Taipei Station | 台北車站 |
| 40 | `U+A027` | `tamsui_lovers_bridge` | Tamsui Lover's Bridge | 淡水情人橋 |
| 41 | `U+A028` | `beitou_hotspring_museum` | Beitou Hot Spring Museum | 北投溫泉博物館 |

## 三、 中南部、東部與離島地標（30–39、42–55）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 30 | `U+A01D` | `fort_zeelandia` | Fort Zeelandia | 安平古堡（熱蘭遮城） |
| 31 | `U+A01E` | `eternal_golden_castle` | Eternal Golden Castle | 億載金城（二鯤鯓砲台） |
| 32 | `U+A01F` | `fort_provintia` | Fort Provintia | 赤崁樓（普羅民遮城） |
| 33 | `U+A020` | `yoichi_hatta_statue` | Statue of Yoichi Hatta | 八田與一銅像（位於烏山頭水庫） |
| 34 | `U+A021` | `the_85_sky_tower` | The 85 Sky Tower | 高雄 85 大樓 |
| 35 | `U+A022` | `formosa_boulevard_station` | Formosa Boulevard Station | 高雄捷運美麗島站（站內公共藝術「光之穹頂」） |
| 36 | `U+A023` | `dragon_and_tiger_pagoda` | Dragon and Tiger Pagoda | 高雄蓮池潭龍虎塔 |
| 37 | `U+A024` | `rosary_catholic_church` | Rosary Catholic Church | 高雄玫瑰聖母聖殿主教座堂 |
| 38 | `U+A025` | `longteng_bridge` | Longteng Bridge | 苗栗龍騰斷橋 |
| 39 | `U+A026` | `lanyang_museum` | Lanyang Museum | 宜蘭蘭陽博物館 |
| 42 | `U+A029` | `tunghai_university` | Tunghai University | 東海大學路思義教堂 |
| 43 | `U+A02A` | `taichung_park` | Taichung Park | 台中公園（湖心亭） |
| 44 | `U+A02B` | `queens_head` | Queen's Head | 野柳女王頭 |
| 45 | `U+A02C` | `national_taichung_theater` | National Taichung Theater | 台中國家歌劇院 |
| 46 | `U+A02D` | `bagua_mountain_buddha` | Buddha in Bagua Mountain | 彰化八卦山大佛 |
| 47 | `U+A02E` | `fo_guang_shan_temple` | Fo Guang Shan Temple | 高雄佛光山佛陀紀念館 |
| 48 | `U+A02F` | `vase_rock` | Vase Rock | 小琉球花瓶岩 |
| 49 | `U+A030` | `tropic_of_cancer` | Tropic of Cancer | 北回歸線標誌 |
| 50 | `U+A031` | `fuguijiao_lighthouse` | Fuguijiao Lighthouse | 富貴角燈塔（台灣本島最北端） |
| 51 | `U+A032` | `yuwengdao_lighthouse` | Yuwengdao Lighthouse | 澎湖漁翁島燈塔 |
| 52 | `U+A033` | `eluanbi_lighthouse` | Eluanbi Lighthouse | 鵝鑾鼻燈塔（台灣本島最南端） |
| 53 | `U+A034` | `kano_statue` | Statue of Kano | 嘉義 KANO 紀念雕像（吳明捷投球像） |
| 54 | `U+A035` | `ershawan_battery` | Ershawan Battery | 基隆二沙灣砲台（海門天險） |
| 55 | `U+A036` | `chinese_bridge` | Chinese Bridge | 中式傳統拱橋 |

## 四、 交通載具與觀光活動（56–64）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 56 | `U+A037` | `balloon` | Balloon | 熱氣球（代表台東鹿野熱氣球嘉年華等） |
| 57 | `U+A038` | `taiwan_railways` | Taiwan Railways | 台鐵列車 |
| 58 | `U+A039` | `taipei_mrt` | Taipei MRT | 台北捷運列車 |
| 59 | `U+A03A` | `alishan_forest_railway` | Alishan Forest Railway | 阿里山森林鐵路小火車 |
| 60 | `U+A03B` | `taiwan_high_speed_rail` | Taiwan High Speed Rail | 台灣高鐵列車 |
| 61 | `U+A03C` | `maokong_gondola` | Maokong Gondola | 貓空纜車 |
| 62 | `U+A03D` | `youbike` | YouBike | 微笑單車（YouBike 腳踏車） |
| 63 | `U+A03E` | `yamis_fishing_boat` | Yami's Fishing Boat | 達悟族（雅美族）拼板舟 |
| 64 | `U+A03F` | `dragon_boat` | Dragon Boat | 端午節龍舟 |

## 五、 台灣生活、文化、飲食與生態（65–81）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 65 | `U+A040` | `lantern1` | Lantern 1 | 傳統圓形燈籠 |
| 66 | `U+A041` | `lantern2` | Lantern 2 | 長形燈籠 |
| 67 | `U+A042` | `sky_lantern` | Sky Lantern | 平溪天燈 |
| 68 | `U+A043` | `taiwanese_bag` | Taiwanese Bag | 茄芷袋（「台客袋」） |
| 69 | `U+A044` | `postbox` | Postbox | 中華郵政一般郵筒 |
| 70 | `U+A045` | `inclined_postbox` | Inclined Postbox | 歪腰郵筒（台北市著名打卡地標） |
| 71 | `U+A046` | `jug` | Jug | 酒甕（酒壇） |
| 72 | `U+A047` | `tea_pot` | Tea pot | 台灣茶壺（代表茶藝文化） |
| 73 | `U+A048` | `tapioca_milk_tea` | Tapioca Milk Tea | 珍珠奶茶 |
| 74 | `U+A049` | `taiwan_beer` | Taiwan Beer | 台灣啤酒（罐裝） |
| 75 | `U+A04A` | `apple_cider` | Apple Cider | 蘋果西打（台灣經典飲料） |
| 76 | `U+A04B` | `spring_couplets` | Spring couplets | 春聯（菱形斗方，「福」字倒貼） |
| 77 | `U+A04C` | `fortune` | Fortune | 筊杯（一平一凸的聖筊，擲筊問卜用） |
| 78 | `U+A04D` | `electric_pot` | Electric pot | 大同電鍋 |
| 79 | `U+A04E` | `slipper` | Slipper | 藍白拖 |
| 80 | `U+A04F` | `flying_fish` | Flying fish | 飛魚（代表蘭嶼飛魚季） |
| 81 | `U+A050` | `asiatic_black_bear` | Asiatic black bear | 台灣黑熊（亞洲黑熊亞種） |

## 六、 交通號誌、環保與公共服務標誌（82–88）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 82 | `U+A051` | `trash` | Trash | 一般垃圾標誌（人將垃圾丟入垃圾桶） |
| 83 | `U+A052` | `recycling` | Recycling | 資源回收標誌（四合一回收標章） |
| 84 | `U+A053` | `turn_queue_box` | Turn Queue Box | 機車待轉區／停等區標誌（機車騎士正面） |
| 85 | `U+A054` | `bicycle_lane` | Bicycle lane | 自行車專用道標誌 |
| 86 | `U+A055` | `red_man` | Red Man | 行人號誌「小紅人」（停止） |
| 87 | `U+A056` | `green_man` | Green Man | 行人號誌「小綠人」（通行） |
| 88 | `U+A057` | `health_insurance` | Health Insurance | 全民健康保險（健保）標誌 |

## 七、 台灣品牌、平台與交通企業 Logo（89–100）

| 編號 | 字碼 | 程式名稱 | 英文名稱 | 中文名稱與代表意義 |
| :--- | :--- | :--- | :--- | :--- |
| 89 | `U+A058` | `logo_pixnet` | PIXNET | 痞客邦（部落格平台） |
| 90 | `U+A059` | `logo_17_live` | 17 Live | 17LIVE（直播平台） |
| 91 | `U+A05A` | `logo_wemo` | WeMo | WeMo Scooter（共享電動機車） |
| 92 | `U+A05B` | `logo_dcard` | Dcard | Dcard（台灣社群論壇） |
| 93 | `U+A05C` | `logo_easy_card` | Easy Card | 悠遊卡（EasyCard） |
| 94 | `U+A05D` | `logo_ipass` | iPASS | 一卡通（iPASS） |
| 95 | `U+A05E` | `logo_youbike` | YouBike | YouBike 微笑單車品牌標誌 |
| 96 | `U+A05F` | `logo_luxgen` | Luxgen | 納智捷汽車（台灣本土汽車品牌） |
| 97 | `U+A060` | `logo_post` | Post | 中華郵政標誌（圓框「郵」字） |
| 98 | `U+A061` | `logo_taiwan_railways` | Taiwan Railways | 台灣鐵路（台鐵）標誌 |
| 99 | `U+A062` | `logo_taipei_mrt` | Taipei MRT | 台北捷運（北捷）標誌 |
| 100 | `U+A063` | `logo_kaohsiung_mrt` | Kaohsiung MRT | 高雄捷運（高捷）標誌 |
