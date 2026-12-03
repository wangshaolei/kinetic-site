"""生成 KINETIC Coach 子站的全部静态页面（https://kinetic.lencoder.com/coach/）。

    python3 tools/build_coach.py [kinetic-coach 的 content 目录]

默认读取 ../kinetic-coach/app/assets/content/privacy.{en,zh,zh_Hant}.md，
保证网页隐私政策与 App 内文案始终一致；不改动根目录下 rep-counter 的任何文件。
"""

import hashlib
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COACH_DIR = ROOT / "coach"
CONTENT_DIR = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else ROOT.parent / "kinetic-coach/app/assets/content"
)

OPERATOR = "shaolei wang"
EMAIL = "leishaolen@gmail.com"
YEAR = 2026
BASE = "https://kinetic.lencoder.com"
PLAY_ID = "com.lencoder.coach.ai"
PLAY_URL = f"https://play.google.com/store/apps/details?id={PLAY_ID}"

# 正式上架 Google Play 后改为 True，重跑脚本即显示官方下载徽章
PLAY_LIVE = False

LANGS = ("en", "zh", "hant")
PREFIX = {"en": "/coach", "zh": "/coach/zh", "hant": "/coach/zh-hant"}
HTML_LANG = {"en": "en", "zh": "zh-CN", "hant": "zh-Hant"}
HREFLANG = {"en": "en", "zh": "zh-Hans", "hant": "zh-Hant"}
PRIVACY_MD = {
    "en": "privacy.en.md",
    "zh": "privacy.zh.md",
    "hant": "privacy.zh_Hant.md",
}

FIGURES = [
    ("squat", {"en": "Squat", "zh": "深蹲", "hant": "深蹲"}),
    ("pushup", {"en": "Push-Up", "zh": "俯卧撑", "hant": "伏地挺身"}),
    ("lunge", {"en": "Lunge", "zh": "弓步蹲", "hant": "弓箭步"}),
    ("plank", {"en": "Plank", "zh": "平板支撑", "hant": "棒式"}),
    ("glute_bridge", {"en": "Glute Bridge", "zh": "臀桥", "hant": "臀橋"}),
    ("jumping_jack", {"en": "Jumping Jack", "zh": "开合跳", "hant": "開合跳"}),
]

UI = {
    "en": {
        "brand_tag": "COACH",
        "nav_features": "Features",
        "nav_play": "Play",
        "nav_privacy": "Privacy",
        "title_home": "KINETIC Coach — AI Home Workout Coach That Watches Your Form",
        "desc_home": "Put your phone on the floor and work out happily. 30-day plans, 109 exercises, on-device AI rep counting & form checks, motion games, and 100% local privacy.",
        "eyebrow": "ON-DEVICE AI · ZERO CLOUD UPLOAD",
        "h1": 'Put your phone down.<br>Work out <span class="hl">happily</span>.',
        "sub": "30-day structured plans, 109 home exercises, real-time AI counting & form feedback, and 3-minute motion games — all processed on your phone with zero ads and zero subscriptions.",
        "cta_soon": "Coming Soon on Google Play",
        "cta_privacy": "100% Local Privacy",
        "pill_1": "<strong>109</strong> Exercises",
        "pill_2": "<strong>0</strong> Cloud Uploads",
        "pill_3": "<strong>$5.88</strong> One-Time PRO",
        "hero_chip": "AI Mode · On-Device",
        "fb_left": '<span class="num">14+3</span> AI Count & Hold',
        "fb_right": '<span class="num">30</span> Day Plans',
        "s1_eyebrow": "CORE CAPABILITIES",
        "s1_title": "Everything you need to train at home",
        "s1_desc": "Built with calm light surfaces, liquid-glass controls, and instant on-device computer vision.",
        "c1_k": "01 · AI COUNT & HOLD",
        "c1_t": "Hands-free rep counting & posture timer",
        "c1_p": "14 AI-counted moves and 3 posture-verified holds. The timer only ticks when your form is in range — plus air gestures to pause or skip without touching the screen.",
        "c1_s": "reps · live form score",
        "c2_k": "02 · FORM CHECK",
        "c2_t": "Instant cues when form slips",
        "c2_p": "20 biomechanical rules catch knees caving in, hip sag, or shallow depth the moment a rep finishes, with clear voice prompts and fatigue-aware target tuning.",
        "c2_hint": "Keep knees tracking out",
        "c3_k": "03 · PLAY TAB",
        "c3_t": "Sweat in 3 minutes of motion games",
        "c3_p": "Dodge moving bars, tap rhythm targets on the Wall, score along with a ghost coach, challenge friends via offline .kpk skeleton files, or hold a smile during wall sits.",
        "c3_tags": ["Dodge Bar", "Beat Wall", "Score Along", "Skeleton PK", "Smile Challenge", "Room Gear"],
        "c4_k": "04 · 30-DAY PLANS & 109 EXERCISES",
        "c4_t": "Pick your coach, male or female",
        "c4_p": "9 adaptive 30-day plans across 3 difficulty tiers and 109 exercises. Switch the illustrated coach style globally anytime.",
        "male": "Male",
        "female": "Female",
        "c5_k": "05 · BODY & DAILY TRACKING",
        "c5_t": "Posture, progress photos & nutrition",
        "c5_p": "2-pose posture scan, skeleton-aligned weekly progress photos kept strictly in app storage, Health Connect steps & weight sync, offline nutrition label OCR, and weekly AI summaries.",
        "c5_tags": ["Posture Scan", "Progress Album", "Health Connect", "Label OCR", "Weekly Summary"],
        "c6_k": "06 · PRIVATE & HONEST PRICING",
        "c6_t": "Video never leaves your phone",
        "c6_p": "Camera frames are processed in memory and discarded immediately. No servers, no ads, no recurring subscriptions. Core workouts and 4 AI moves are free forever; unlock everything once.",
        "c6_price_sub": "one-time lifetime unlock · no subscription",
        "foot_privacy": "Privacy Policy",
        "foot_delete": "Delete Data",
        "foot_support": "Support",
        "foot_main": "KINETIC Counter",
        "back_home": "Back to KINETIC Coach",
        "title_privacy": "Privacy Policy — KINETIC Coach",
        "title_delete": "Delete Data & Account — KINETIC Coach",
        "del_h1": "Delete Your Data & Account",
        "del_meta": f"KINETIC Coach · Operator: {OPERATOR} · Contact: {EMAIL}",
        "del_box": "<strong>No cloud account or server:</strong> KINETIC Coach stores all workout logs, body metrics, and photos exclusively on your device. Nothing is uploaded to our servers.",
        "del_s1": "How to delete all data in the app",
        "del_steps": [
            'Open <strong>KINETIC Coach</strong> on your phone and go to the <strong>Me</strong> tab.',
            'Tap <strong>My Data</strong> (or scroll to the Data section) and choose <strong>Delete All Data</strong>.',
            'Confirm deletion. All local database records, progress photos, and PK files for the current account are permanently erased.',
            'If you signed in with Google (optional local profile switch), this action also revokes Google Sign-In authorization on the device.',
        ],
        "del_s2": "Uninstall to remove everything",
        "del_p2": "Because cloud auto-backup is disabled for this app, uninstalling KINETIC Coach from your Android or iOS device permanently removes all remaining local files.",
        "del_s3": "Need help?",
        "del_p3": f'If you have any questions about data deletion or privacy, email us at <a href="mailto:{EMAIL}" style="color:var(--brand);font-weight:700;">{EMAIL}</a>. We respond within 7 days.',
    },
    "zh": {
        "brand_tag": "教练版",
        "nav_features": "核心功能",
        "nav_play": "体感玩法",
        "nav_privacy": "隐私承诺",
        "title_home": "KINETIC Coach — 会看动作的居家 AI 健身教练",
        "desc_home": "手机放地上，开开心心练起来。30 天计划、109 个动作、端侧 AI 计数与动作纠错、体感小游戏，画面不出手机，无广告不订阅。",
        "eyebrow": "端侧 AI 识别 · 画面不出手机",
        "h1": '手机放地上<br>开开心心<span class="hl">练起来</span>',
        "sub": "9 套 30 天计划、109 个居家动作、摄像头实时 AI 计数与纠错、3 分钟体感玩法——全部在手机本地运行，不录像、不上传、不加广告、不搞订阅。",
        "cta_soon": "Google Play 即将上架",
        "cta_privacy": "查看隐私政策",
        "pill_1": "<strong>109</strong> 个动作",
        "pill_2": "<strong>0</strong> 画面上传",
        "pill_3": "<strong>$5.88</strong> 一次买断",
        "hero_chip": "AI 模式 · 本地运行",
        "fb_left": '<span class="num">14+3</span> AI 计数 / 计时',
        "fb_right": '<span class="num">30</span> 天进阶计划',
        "s1_eyebrow": "CORE CAPABILITIES",
        "s1_title": "居家开练，一套就够",
        "s1_desc": "清爽实色托盘配液态玻璃交互，把复杂的姿态识别藏在简单顺手的体验背后。",
        "c1_k": "01 · AI 计数与计时",
        "c1_t": "手机放地上，AI 帮你数",
        "c1_p": "14 个 AI 计数动作 + 3 个姿势到位才走表的 AI 计时动作；支持隔空手势暂停、跳过与结束，全程免碰手机。",
        "c1_s": "次 · 实时动作质量分",
        "c2_k": "02 · 动作纠错",
        "c2_t": "动作不对，当场告诉你",
        "c2_p": "20 条生物力学纠错规则，膝内扣、塌腰、幅度不够当场语音与关节标红提示；感知疲劳时自动温和调目标。",
        "c2_hint": "膝盖向外打开",
        "c3_k": "03 · 玩 TAB",
        "c3_t": "3 分钟，玩出一身汗",
        "c3_p": "不想正经训练？来局躲杆或击掌墙，跟影子教练逐次打分，导出 .kpk 骨架文件和好友离线 PK，还能笑着撑完靠墙静蹲。",
        "c3_tags": ["躲杆", "击掌墙", "跟练评分", "骨架 PK", "微笑挑战", "家具变器材"],
        "c4_k": "04 · 30 天计划与 109 动作库",
        "c4_t": "男女示范人物，随你切换",
        "c4_p": "9 套 30 天计划 × 3 个难度，根据每次训练反馈自适应调整强度；内置男女两套扁平示范人物，全站一键切换。",
        "male": "男版示范",
        "female": "女版示范",
        "c5_k": "05 · 身体与日常追踪",
        "c5_t": "体态、变身相册与饮食记录",
        "c5_p": "正侧面 2 步体态评估、骨架对齐的私密变身相册、Health Connect 步数与体重同步、营养成分表中文 OCR 与每周 AI 周报。",
        "c5_tags": ["体态评估", "变身相册", "Health Connect", "营养表 OCR", "AI 周报"],
        "c6_k": "06 · 100% 本地隐私与诚实定价",
        "c6_t": "画面不出手机，一次买断",
        "c6_p": "所有识别在手机内存中实时完成并即刻丢弃，不做服务端、不加广告、无自动续费。基础计划与 4 个 AI 计数永久免费，PRO 一次买断解锁全部。",
        "c6_price_sub": "一次买断，永久使用 · 绝无订阅",
        "foot_privacy": "隐私政策",
        "foot_delete": "删除数据说明",
        "foot_support": "联系支持",
        "foot_main": "KINETIC 运动计数",
        "back_home": "返回 KINETIC Coach 首页",
        "title_privacy": "隐私政策 — KINETIC Coach",
        "title_delete": "删除数据与账号说明 — KINETIC Coach",
        "del_h1": "删除数据与账号说明",
        "del_meta": f"KINETIC Coach · 运营方：{OPERATOR} · 联系邮箱：{EMAIL}",
        "del_box": "<strong>无云端服务器与云端账号：</strong>KINETIC Coach 的所有训练记录、体重、变身相册和个人设置全部只保存在你自己的手机本地，不上传任何服务器。",
        "del_s1": "在 App 内一键删除全部数据",
        "del_steps": [
            "打开手机上的 <strong>KINETIC Coach</strong>，切换到 <strong>我的</strong> 页面。",
            "进入 <strong>我的数据</strong>（或下滑到数据区），点击 <strong>删除全部数据</strong>。",
            "二次确认后，当前账号在手机上的数据库记录、变身相册照片及骨架 PK 文件会被立即永久删除。",
            "若你曾可选绑定 Google 登录（仅用于本机多账号隔离），该操作会同时撤销本应用对你 Google 账号的本地授权。",
        ],
        "del_s2": "直接卸载即可彻底清除",
        "del_p2": "本应用已主动关闭系统云端自动备份。直接从手机卸载 KINETIC Coach 也会同步清除全部应用私有目录文件。",
        "del_s3": "需要协助？",
        "del_p3": f'如对隐私或数据删除有任何疑问，请发邮件至 <a href="mailto:{EMAIL}" style="color:var(--brand);font-weight:700;">{EMAIL}</a>，我们会在 7 天内回复。',
    },
    "hant": {
        "brand_tag": "教練版",
        "nav_features": "核心功能",
        "nav_play": "體感玩法",
        "nav_privacy": "隱私承諾",
        "title_home": "KINETIC Coach — 會看動作的居家 AI 健身教練",
        "desc_home": "手機放地上，開開心心練起來。30 天計畫、109 個動作、端側 AI 計數與動作糾錯、體感小遊戲，畫面不出手機，無廣告不訂閱。",
        "eyebrow": "端側 AI 辨識 · 畫面不出手機",
        "h1": '手機放地上<br>開開心心<span class="hl">練起來</span>',
        "sub": "9 套 30 天計畫、109 個居家動作、相機即時 AI 計數與糾錯、3 分鐘體感玩法——全部在手機本機執行，不錄影、不上傳、不加廣告、不搞訂閱。",
        "cta_soon": "Google Play 即將上架",
        "cta_privacy": "查看隱私權政策",
        "pill_1": "<strong>109</strong> 個動作",
        "pill_2": "<strong>0</strong> 畫面不上傳",
        "pill_3": "<strong>$5.88</strong> 一次買斷",
        "hero_chip": "AI 模式 · 本機執行",
        "fb_left": '<span class="num">14+3</span> AI 計數 / 計時',
        "fb_right": '<span class="num">30</span> 天進階計畫',
        "s1_eyebrow": "CORE CAPABILITIES",
        "s1_title": "居家開練，一套就夠",
        "s1_desc": "清爽實色托盤配液態玻璃介面，把複雜的姿態辨識藏在簡單順手的體驗背後。",
        "c1_k": "01 · AI 計數與計時",
        "c1_t": "手機放地上，AI 幫你數",
        "c1_p": "14 個 AI 計數動作 + 3 個姿勢到位才走錶的 AI 計時動作；支援隔空手勢暫停、跳過與結束，全程免碰手機。",
        "c1_s": "次 · 即時動作評分",
        "c2_k": "02 · 動作糾錯",
        "c2_t": "動作不對，當場告訴你",
        "c2_p": "20 條生物力學糾錯規則，膝內扣、塌腰、幅度不足當場語音與關節標紅提醒；感知疲勞時自動溫和調整目標。",
        "c2_hint": "膝蓋向外打開",
        "c3_k": "03 · 玩 TAB",
        "c3_t": "3 分鐘，玩出一身汗",
        "c3_p": "不想制式訓練？來局躲桿或擊掌牆，跟影子教練逐次評分，匯出 .kpk 骨架檔和好友離線 PK，還能笑著撐完靠牆深蹲。",
        "c3_tags": ["躲桿", "擊掌牆", "跟練評分", "骨架 PK", "微笑挑戰", "家具變器材"],
        "c4_k": "04 · 30 天計畫與 109 動作庫",
        "c4_t": "男女示範人物，隨你切換",
        "c4_p": "9 套 30 天計畫 × 3 個難度，依每次訓練回饋自適應調整強度；內建男女兩套扁平示範人物，一鍵切換。",
        "male": "男版示範",
        "female": "女版示範",
        "c5_k": "05 · 身體與日常追蹤",
        "c5_t": "體態、變身相簿與飲食紀錄",
        "c5_p": "正側面 2 步體態評估、骨架對齊的私密變身相簿、Health Connect 步數與體重同步、營養標示 OCR 與每週 AI 週報。",
        "c5_tags": ["體態評估", "變身相簿", "Health Connect", "營養標示 OCR", "AI 週報"],
        "c6_k": "06 · 100% 本機隱私與誠實定價",
        "c6_t": "畫面不出手機，一次買斷",
        "c6_p": "所有辨識在手機記憶體即時完成並立即丟棄，不做伺服器、不加廣告、無自動續訂。基礎計畫與 4 個 AI 計數永久免費，PRO 一次買斷解鎖全部。",
        "c6_price_sub": "一次買斷，永久使用 · 絕無訂閱",
        "foot_privacy": "隱私權政策",
        "foot_delete": "刪除資料說明",
        "foot_support": "聯絡支援",
        "foot_main": "KINETIC 運動計數",
        "back_home": "返回 KINETIC Coach 首頁",
        "title_privacy": "隱私權政策 — KINETIC Coach",
        "title_delete": "刪除資料與帳號說明 — KINETIC Coach",
        "del_h1": "刪除資料與帳號說明",
        "del_meta": f"KINETIC Coach · 營運方：{OPERATOR} · 聯絡信箱：{EMAIL}",
        "del_box": "<strong>無雲端伺服器與雲端帳號：</strong>KINETIC Coach 的所有訓練紀錄、體重、變身相簿與個人設定全部只儲存在你的手機本機，不上傳任何伺服器。",
        "del_s1": "在 App 內一鍵刪除全部資料",
        "del_steps": [
            "打開手機上的 <strong>KINETIC Coach</strong>，切換到 <strong>我的</strong> 頁面。",
            "進入 <strong>我的資料</strong>（或滑動至資料區），點擊 <strong>刪除全部資料</strong>。",
            "再次確認後，目前帳號在手機上的資料庫紀錄、變身相簿照片及骨架 PK 檔案會立即永久刪除。",
            "若你曾選擇綁定 Google 登入（僅用於本機多帳號區隔），此操作也會同時撤銷本應用對你 Google 帳號的本機授權。",
        ],
        "del_s2": "直接解除安裝即可徹底清除",
        "del_p2": "本應用已主動關閉系統雲端自動備份。直接從手機解除安裝 KINETIC Coach 也會同步清除所有應用私有目錄檔案。",
        "del_s3": "需要協助？",
        "del_p3": f'如對隱私或資料刪除有任何疑問，請寄信至 <a href="mailto:{EMAIL}" style="color:var(--brand);font-weight:700;">{EMAIL}</a>，我們會在 7 天內回覆。',
    },
}


def css_href() -> str:
    digest = hashlib.sha256((COACH_DIR / "assets/coach.css").read_bytes()).hexdigest()[:10]
    return f"/coach/assets/coach.css?v={digest}"


def page_url(lang: str, slug: str) -> str:
    if not slug:
        return PREFIX[lang] + "/"
    return f"{PREFIX[lang]}/{slug}"


def head_html(lang: str, slug: str, title: str, desc: str) -> str:
    canonical = BASE + page_url(lang, slug)
    alts = "\n".join(
        f'  <link rel="alternate" hreflang="{HREFLANG[l]}" href="{BASE}{page_url(l, slug)}">'
        for l in LANGS
    )
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{BASE}{page_url("en", slug)}">'
    return f"""<!doctype html>
<html lang="{HTML_LANG[lang]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{canonical}">
{alts}
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{canonical}">
  <link rel="icon" type="image/svg+xml" href="/coach/assets/icon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Manrope:wght@500;700;800&family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+TC:wght@400;500;700;900&display=swap">
  <link rel="stylesheet" href="{css_href()}">
</head>
<body>
  <div class="backdrop" aria-hidden="true"></div>
"""


def nav_html(lang: str, slug: str) -> str:
    t = UI[lang]
    home = page_url(lang, "")
    lang_links = "".join(
        f'<a href="{page_url(l, slug)}" class="{"on" if l == lang else ""}">'
        f'{"EN" if l == "en" else ("简" if l == "zh" else "繁")}</a>'
        for l in LANGS
    )
    anchor_prefix = "" if slug == "" else home
    return f"""  <div class="nav-wrap">
    <header class="nav">
      <a class="brand" href="{home}">
        <img src="/coach/assets/icon.svg" alt="KINETIC Coach">
        <span>KINETIC</span>
        <span class="brand-tag">{t["brand_tag"]}</span>
      </a>
      <nav class="nav-links" aria-label="Main">
        <a href="{anchor_prefix}#features">{t["nav_features"]}</a>
        <a href="{anchor_prefix}#play">{t["nav_play"]}</a>
        <a href="{page_url(lang, "privacy.html")}">{t["nav_privacy"]}</a>
      </nav>
      <div class="lang-switch" aria-label="Language">{lang_links}</div>
    </header>
  </div>
"""


def footer_html(lang: str) -> str:
    t = UI[lang]
    main_href = "/" if lang == "en" else ("/zh/" if lang == "zh" else "/zh-hant/")
    return f"""  <footer>
    <div class="wrap foot-inner">
      <div>© {YEAR} {OPERATOR} · KINETIC Coach</div>
      <div class="foot-links">
        <a href="{page_url(lang, "privacy.html")}">{t["foot_privacy"]}</a>
        <a href="{page_url(lang, "delete-account.html")}">{t["foot_delete"]}</a>
        <a href="mailto:{EMAIL}">{t["foot_support"]}</a>
        <a href="{main_href}">{t["foot_main"]}</a>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def cta_html(lang: str) -> str:
    t = UI[lang]
    if PLAY_LIVE:
        badge = f"/assets/badges/google-play-{lang}.png"
        url = f"{PLAY_URL}&referrer=utm_source%3Dwebsite%26utm_medium%3Dhero%26utm_content%3D{lang}"
        primary = f'<a class="badge-link" href="{url}" target="_blank" rel="noopener"><img src="{badge}" alt="Google Play"></a>'
    else:
        primary = f'<span class="btn btn-brand" aria-disabled="true">{t["cta_soon"]}</span>'
    return f"""        <div class="hero-cta">
          {primary}
          <a class="btn btn-glass" href="{page_url(lang, "privacy.html")}">{t["cta_privacy"]}</a>
        </div>"""


def build_home(lang: str) -> str:
    t = UI[lang]
    c3_tags = "".join(f'<span class="tag">{html.escape(x)}</span>' for x in t["c3_tags"])
    c5_tags = "".join(f'<span class="tag">{html.escape(x)}</span>' for x in t["c5_tags"])
    fig_items = "\n".join(
        f'          <div class="fig-item"><img data-fig="{fid}" src="/coach/assets/figures/{fid}_f.svg" alt="{html.escape(names[lang])}"><span>{html.escape(names[lang])}</span></div>'
        for fid, names in FIGURES
    )
    return (
        head_html(lang, "", t["title_home"], t["desc_home"])
        + nav_html(lang, "")
        + f"""  <main class="wrap">
    <section class="hero">
      <div>
        <div class="eyebrow"><span class="dot"></span>{t["eyebrow"]}</div>
        <h1>{t["h1"]}</h1>
        <p class="hero-sub">{t["sub"]}</p>
{cta_html(lang)}
        <div class="hero-pills">
          <span class="pill">{t["pill_1"]}</span>
          <span class="pill">{t["pill_2"]}</span>
          <span class="pill">{t["pill_3"]}</span>
        </div>
      </div>
      <div class="hero-card">
        <div class="hero-card-top">
          <span class="hero-card-code">KINETIC COACH</span>
          <span class="hero-card-chip">{t["hero_chip"]}</span>
        </div>
        <div class="hero-stage">
          <div class="sun-disc" aria-hidden="true"></div>
          <img src="/coach/assets/hero-cheer.svg" alt="KINETIC Coach">
          <div class="float-badge fb-left">{t["fb_left"]}</div>
          <div class="float-badge fb-right">{t["fb_right"]}</div>
        </div>
      </div>
    </section>

    <section class="sec" id="features">
      <div class="sec-head">
        <div>
          <div class="sec-eyebrow">{t["s1_eyebrow"]}</div>
          <h2>{t["s1_title"]}</h2>
        </div>
        <p class="sec-desc">{t["s1_desc"]}</p>
      </div>
      <div class="bento">
        <article class="card card-brand span-7">
          <span class="card-kicker">{t["c1_k"]}</span>
          <h3>{t["c1_t"]}</h3>
          <p>{t["c1_p"]}</p>
          <div class="big-stat">
            <span class="num">12/15</span>
            <span class="sub">{t["c1_s"]}</span>
          </div>
        </article>

        <article class="card card-signal span-5">
          <span class="card-kicker">{t["c2_k"]}</span>
          <h3>{t["c2_t"]}</h3>
          <p>{t["c2_p"]}</p>
          <div class="hint-chip">● {t["c2_hint"]}</div>
        </article>

        <article class="card card-dark span-6" id="play">
          <span class="card-kicker">{t["c3_k"]}</span>
          <h3>{t["c3_t"]}</h3>
          <p>{t["c3_p"]}</p>
          <div class="tag-row">{c3_tags}</div>
        </article>

        <article class="card card-white span-6">
          <span class="card-kicker">{t["c5_k"]}</span>
          <h3>{t["c5_t"]}</h3>
          <p>{t["c5_p"]}</p>
          <div class="tag-row">{c5_tags}</div>
        </article>

        <article class="card card-white span-12">
          <div class="fig-head">
            <div>
              <span class="card-kicker">{t["c4_k"]}</span>
              <h3>{t["c4_t"]}</h3>
              <p style="margin-top:6px;">{t["c4_p"]}</p>
            </div>
            <div class="seg" role="tablist" aria-label="Coach figure">
              <button type="button" data-gender="m">{t["male"]}</button>
              <button type="button" data-gender="f" class="on">{t["female"]}</button>
            </div>
          </div>
          <div class="fig-grid">
{fig_items}
          </div>
        </article>

        <article class="card card-brand span-12">
          <span class="card-kicker">{t["c6_k"]}</span>
          <h3>{t["c6_t"]}</h3>
          <p style="max-width:740px;">{t["c6_p"]}</p>
          <div class="price-row">
            <span class="num">US$5.88</span>
            <span style="opacity:.86;font-weight:700;">{t["c6_price_sub"]}</span>
          </div>
        </article>
      </div>
    </section>
  </main>
  <script>
    document.querySelectorAll('.seg button').forEach(btn => {{
      btn.addEventListener('click', () => {{
        const g = btn.dataset.gender;
        document.querySelectorAll('.seg button').forEach(b => b.classList.toggle('on', b === btn));
        document.querySelectorAll('img[data-fig]').forEach(img => {{
          img.src = '/coach/assets/figures/' + img.dataset.fig + '_' + g + '.svg';
        }});
      }});
    }});
  </script>
"""
        + footer_html(lang)
    )


def md_to_html(md_text: str) -> tuple[str, str, str]:
    """将结构规整的隐私政策 Markdown 转为 (h1, meta_line, body_html)。"""
    lines = [l.rstrip() for l in md_text.splitlines()]
    h1 = ""
    meta = ""
    parts: list[str] = []
    in_list = False

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            parts.append("</ul>")
            in_list = False

    for line in lines:
        s = line.strip()
        if not s:
            close_list()
            continue
        if s.startswith("# ") and not h1:
            h1 = s[2:].strip()
            continue
        if not meta and not s.startswith("#") and not s.startswith("-") and (
            "更新日期" in s or "Updated" in s or "Last updated" in s
        ):
            meta = s
            continue
        if s.startswith("## "):
            close_list()
            parts.append(f"<h2>{html.escape(s[3:].strip())}</h2>")
        elif s.startswith("- "):
            if not in_list:
                parts.append("<ul>")
                in_list = True
            parts.append(f"<li>{html.escape(s[2:].strip())}</li>")
        else:
            close_list()
            parts.append(f"<p>{html.escape(s)}</p>")
    close_list()
    return h1, meta, "\n      ".join(parts)


def build_privacy(lang: str) -> str:
    t = UI[lang]
    md = (CONTENT_DIR / PRIVACY_MD[lang]).read_text(encoding="utf-8")
    h1, meta, body = md_to_html(md)
    meta_line = f"{meta} · {OPERATOR} · {EMAIL}" if meta else f"{OPERATOR} · {EMAIL}"
    return (
        head_html(lang, "privacy.html", t["title_privacy"], t["desc_home"])
        + nav_html(lang, "privacy.html")
        + f"""  <main class="doc-wrap">
    <article class="doc-card">
      <h1>{html.escape(h1)}</h1>
      <div class="doc-meta">{html.escape(meta_line)}</div>
      {body}
      <p style="margin-top:28px;"><a class="btn btn-glass" href="{page_url(lang, "")}">← {t["back_home"]}</a></p>
    </article>
  </main>
"""
        + footer_html(lang)
    )


def build_delete(lang: str) -> str:
    t = UI[lang]
    steps = "\n        ".join(f"<li>{s}</li>" for s in t["del_steps"])
    return (
        head_html(lang, "delete-account.html", t["title_delete"], t["desc_home"])
        + nav_html(lang, "delete-account.html")
        + f"""  <main class="doc-wrap">
    <article class="doc-card">
      <h1>{t["del_h1"]}</h1>
      <div class="doc-meta">{t["del_meta"]}</div>
      <div class="doc-box">{t["del_box"]}</div>
      <h2>{t["del_s1"]}</h2>
      <ol>
        {steps}
      </ol>
      <h2>{t["del_s2"]}</h2>
      <p>{t["del_p2"]}</p>
      <h2>{t["del_s3"]}</h2>
      <p>{t["del_p3"]}</p>
      <p style="margin-top:28px;"><a class="btn btn-glass" href="{page_url(lang, "")}">← {t["back_home"]}</a></p>
    </article>
  </main>
"""
        + footer_html(lang)
    )


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")


def main() -> None:
    for lang in LANGS:
        out_dir = COACH_DIR if lang == "en" else COACH_DIR / ("zh" if lang == "zh" else "zh-hant")
        write(out_dir / "index.html", build_home(lang))
        write(out_dir / "privacy.html", build_privacy(lang))
        write(out_dir / "delete-account.html", build_delete(lang))


if __name__ == "__main__":
    main()
