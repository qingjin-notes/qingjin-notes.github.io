# -*- coding: utf-8 -*-
"""青衿札记 每日自动发布：按北京时间把到期的草稿上架到首页/sitemap/RSS，提交并推必应。"""
import os, re, json, datetime, subprocess, urllib.request

BASE = "https://qingjin-notes.github.io/"
KEY = "a0fb17cc331ab310120a1711d6803fdf"
PLAN = [
    {"date": "2026-12-31", "file": "college-time-leaks.html", "cat": "升学规划", "cat_en": "planning", "mins": 6, "title": "大学四年，时间最容易耗在这几个地方", "excerpt": "上一篇发出来以后，有位家长在后台留了一句话：道理我都懂，可我家孩子看着也没闲着，怎么一到学期末就两手空空？", "desc": "上一篇发出来以后，有位家长在后台留了一句话：道理我都懂，可我家孩子看着也没闲着，怎么一到学期末就两手空空？", "tags": ["艺术生", "大学四年", "时间管理"], "search": "艺术生 大学四年 时间 荒废 忙碌 规划 大一大二 目标"},
    {"date": "2027-01-01", "file": "gpa-early.html", "cat": "升学规划", "cat_en": "planning", "mins": 6, "title": "绩点这事，别等大四才听懂", "excerpt": "跟家长聊天，说到成绩，最常听见的一句是：我家孩子专业课都在八十五分左右，应该还行吧？", "desc": "跟家长聊天，说到成绩，最常听见的一句是：我家孩子专业课都在八十五分左右，应该还行吧？", "tags": ["绩点", "保研", "成绩"], "search": "绩点 GPA 成绩 保研 推免 综测 大一大二 艺术生"},
    {"date": "2027-01-02", "file": "college-windows.html", "cat": "升学规划", "cat_en": "planning", "mins": 6, "title": "大学里这几件事，错过窗口就不好补了", "excerpt": "前几篇老说“提前”两个字，我自己写着都怕大家看烦。大学又不是行军打仗，至于天天催人吗？", "desc": "前几篇老说“提前”两个字，我自己写着都怕大家看烦。大学又不是行军打仗，至于天天催人吗？", "tags": ["时间窗口", "提前准备", "大学"], "search": "大学 时间窗口 转专业 四六级 交换 申请 提前 截止"},
    {"date": "2027-01-03", "file": "competitions-quality.html", "cat": "升学规划", "cat_en": "planning", "mins": 6, "title": "艺术生的竞赛，真不是报得越多越好", "excerpt": "前阵子一位妈妈给我看了孩子大二拿的四本证书，摊在桌上一排，红彤彤的，看着挺喜人。", "desc": "前阵子一位妈妈给我看了孩子大二拿的四本证书，摊在桌上一排，红彤彤的，看着挺喜人。", "tags": ["竞赛", "作品集", "保研"], "search": "艺术生 竞赛 比赛 证书 含金量 保研 作品集 甄别"},
    {"date": "2027-01-04", "file": "portfolio-curation.html", "cat": "升学规划", "cat_en": "planning", "mins": 6, "title": "作品集不是把四年的画攒一起那么简单", "excerpt": "前几天看一个学生电脑里的作业文件夹，命名特别有意思：“海报最终版.psd”“海报最终版2.psd”“最终版真不改了.psd”，最后一份的修改时间停在凌晨三点…", "desc": "前几天看一个学生电脑里的作业文件夹，命名特别有意思：“海报最终版.psd”“海报最终版2.psd”“最终版真不改了.psd”，最后一份的修改时间停在凌晨三点…", "tags": ["作品集", "源文件", "整理"], "search": "作品集 源文件 作业 整理 大一大二 课程项目 排版"},
    {"date": "2027-01-05", "file": "four-paths-timeline.html", "cat": "升学规划", "cat_en": "planning", "mins": 8, "title": "保研、考研、留学、找工作，哪条路该啥时候走", "excerpt": "大二大三的家长群，话题绕来绕去总会落到一件事上：接下来到底走哪条？", "desc": "大二大三的家长群，话题绕来绕去总会落到一件事上：接下来到底走哪条？", "tags": ["保研", "考研", "留学", "就业"], "search": "保研 考研 留学 找工作 时间线 大二大三 选择 规划"},
    {"date": "2027-01-06", "file": "art-careers-wide.html", "cat": "升学规划", "cat_en": "planning", "mins": 8, "title": "学艺术毕业只能做设计？出路比想的宽", "excerpt": "过年吃饭，总有长辈问学美术的孩子一句：以后当画家，还是做设计？", "desc": "过年吃饭，总有长辈问学美术的孩子一句：以后当画家，还是做设计？", "tags": ["就业", "艺术生", "职业方向"], "search": "艺术生 就业 出路 职业 设计 岗位 方向 就业规划"},
    {"date": "2027-01-07", "file": "planning-vs-courses.html", "cat": "升学规划", "cat_en": "planning", "mins": 7, "title": "花钱买规划，跟买几节课到底差在哪", "excerpt": "有家长去咨询规划服务，张嘴第一句问的是：你们这课一共多少节？一节课多长时间？", "desc": "有家长去咨询规划服务，张嘴第一句问的是：你们这课一共多少节？一节课多长时间？", "tags": ["规划", "买课", "陪跑"], "search": "规划 买课 陪跑 区别 路线图 知识点 家长 花钱"},
    {"date": "2027-01-08", "file": "planning-boundaries.html", "cat": "升学规划", "cat_en": "planning", "mins": 8, "title": "找规划陪跑，先把这几条边界问清楚，再决定掏不掏钱", "excerpt": "写到第十篇，该说点掏钱前的实在话了。", "desc": "写到第十篇，该说点掏钱前的实在话了。", "tags": ["规划陪跑", "边界", "家长"], "search": "规划陪跑 边界 服务 承诺 退费 家长 选择 掏钱"},
]

def bj_today():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d")

def li_html(it):
    y, m, d = it["date"].split("-")
    tags = "".join("<span>" + t + "</span>" for t in it["tags"])
    return (
        '        <li class="post-item" data-category="' + it["cat_en"] + '" data-search="' + it["search"] + '">\n'
        '          <div class="post-meta">\n'
        '            <span class="cat">' + it["cat"] + '</span><br>\n'
        '            <time datetime="' + it["date"] + '">' + y + "." + m + "." + d + '</time><br>\n'
        '            约 ' + str(it["mins"]) + ' 分钟\n'
        '          </div>\n'
        '          <div class="post-body">\n'
        '            <h2><a href="' + it["file"] + '">' + it["title"] + '</a></h2>\n'
        '            <p class="post-excerpt">' + it["excerpt"] + '</p>\n'
        '            <div class="post-tags">' + tags + '</div>\n'
        '            <a class="read-more" href="' + it["file"] + '">阅读全文 <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>\n'
        '          </div>\n'
        '        </li>\n\n'
    )

def url_xml(it):
    return ('  <url>\n    <loc>' + BASE + it["file"] + '</loc>\n'
            '    <lastmod>' + it["date"] + '</lastmod>\n'
            '    <changefreq>monthly</changefreq>\n'
            '    <priority>0.8</priority>\n  </url>\n')

def rss_item(it):
    import email.utils
    dt = datetime.datetime.strptime(it["date"], "%Y-%m-%d").replace(hour=9)
    pub = email.utils.format_datetime(dt.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=8))))
    return ('    <item>\n      <title>' + it["title"] + '</title>\n'
            '      <link>' + BASE + it["file"] + '</link>\n'
            '      <guid>' + BASE + it["file"] + '</guid>\n'
            '      <pubDate>' + pub + '</pubDate>\n'
            '      <description>' + it["desc"] + '</description>\n'
            '      <category>' + it["cat"] + '</category>\n    </item>\n')

def indexnow(urls):
    if not urls: return
    body = json.dumps({"host": "qingjin-notes.github.io", "key": KEY,
                       "keyLocation": BASE + KEY + ".txt", "urlList": urls}).encode("utf-8")
    for ep in ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow"):
        try:
            req = urllib.request.Request(ep, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
            with urllib.request.urlopen(req, timeout=20) as r:
                print("IndexNow", ep, r.status)
        except Exception as e:
            print("IndexNow warn", ep, e)

def main():
    today = bj_today()
    print("BJ today:", today)
    idx_p, sm_p, fd_p = "index.html", "sitemap.xml", "feed.xml"
    idx = open(idx_p, encoding="utf-8").read()
    sm = open(sm_p, encoding="utf-8").read()
    fd = open(fd_p, encoding="utf-8").read()
    new_urls = []
    changed = False
    for it in PLAN:
        if it["date"] > today:
            continue
        if ('href="' + it["file"] + '"') in idx:
            continue  # 已上架，幂等跳过
        if not os.path.exists(it["file"]):
            print("skip missing", it["file"]); continue
        idx = idx.replace('<ul class="post-list">\n', '<ul class="post-list">\n' + li_html(it), 1)
        sm = sm.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',
                        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + url_xml(it), 1)
        fd = fd.replace('    <item>', rss_item(it) + '    <item>', 1)
        import email.utils
        now = email.utils.format_datetime(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))))
        fd = re.sub(r'<lastBuildDate>.*?</lastBuildDate>', '<lastBuildDate>' + now + '</lastBuildDate>', fd, count=1)
        new_urls.append(BASE + it["file"])
        changed = True
        print("published:", it["date"], it["title"])
    if not changed:
        print("nothing to publish"); return
    open(idx_p, "w", encoding="utf-8", newline="").write(idx)
    open(sm_p, "w", encoding="utf-8", newline="").write(sm)
    open(fd_p, "w", encoding="utf-8", newline="").write(fd)
    new_urls += [BASE, BASE + "sitemap.xml"]
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(["git", "config", "user.email", "github-actions[bot]@users.noreply.github.com"], check=True)
    subprocess.run(["git", "add", idx_p, sm_p, fd_p], check=True)
    subprocess.run(["git", "commit", "-m", "auto publish " + today], check=True)
    subprocess.run(["git", "push"], check=True)
    indexnow(new_urls)

if __name__ == "__main__":
    main()
