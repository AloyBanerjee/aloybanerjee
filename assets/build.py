"""Builds the animated SVG cards used by README.md. Run: python assets/build.py"""
import base64
import textwrap
import xml.dom.minidom
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
W = 760
CYAN, VIOLET, WHITE, SOFT, MUTED = "#67E8F9", "#A78BFA", "#F8FAFC", "#CBD5E1", "#94A3B8"

STYLE = """
text{font-family:'Segoe UI',Helvetica,Arial,sans-serif}
.in{animation:rise .8s cubic-bezier(.2,.8,.2,1) both}
.pulse{animation:pulse 2.8s ease-in-out infinite}
.flow{stroke-dasharray:6 10;animation:flow 1.6s linear infinite}
.sheen{animation:sheen 6s ease-in-out infinite}
.role{opacity:0;animation:role 12s ease-in-out infinite}
@keyframes rise{from{opacity:0;transform:translateY(18px)}}
@keyframes pulse{50%{opacity:.25}}
@keyframes flow{to{stroke-dashoffset:-32}}
@keyframes sheen{0%,55%{transform:translateX(-300px)}100%{transform:translateX(1100px)}}
@keyframes role{0%{opacity:0;transform:translateY(12px)}4%,29%{opacity:1;transform:none}33%,100%{opacity:0;transform:translateY(-12px)}}
@media (prefers-reduced-motion:reduce){.in,.pulse,.flow,.sheen,.role{animation:none}.first{opacity:1}.sheen{display:none}}
"""


def text(x, y, value, size=17, fill=SOFT, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" {extra}>{escape(value)}</text>'


def delayed(seconds, body):
    return f'<g class="in" style="animation-delay:{seconds:.2f}s">{body}</g>'


def card(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFFFFF" fill-opacity=".05" stroke="#FFFFFF" stroke-opacity=".12"/>'


def logo(name, x, y, size=56):
    data = base64.b64encode((HERE / "logos" / f"{name}.png").read_bytes()).decode()
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="12" fill="#FFFFFF"/>'
            f'<image x="{x + 5}" y="{y + 5}" width="{size - 10}" height="{size - 10}" href="data:image/png;base64,{data}"/>')


def save(name, height, label, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" role="img" aria-label="{escape(label)}">'
           '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1026"/>'
           '<stop offset=".6" stop-color="#15204A"/><stop offset="1" stop-color="#2E1A5E"/></linearGradient>'
           f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>'
           '<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
           '<stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
           f'<clipPath id="frame"><rect width="{W}" height="{height}" rx="20"/></clipPath></defs>'
           f'<style>{STYLE}</style><g clip-path="url(#frame)"><rect width="{W}" height="{height}" fill="url(#bg)"/>'
           f'{body}<rect class="sheen" width="220" height="{height}" fill="url(#shine)"/></g></svg>')
    xml.dom.minidom.parseString(svg)  # self-check: fail loudly on broken markup
    (HERE / f"{name}.svg").write_text(svg, encoding="utf-8")


def hero():
    nodes = [(600, 70), (600, 210), (662, 50), (662, 140), (662, 240), (724, 100), (724, 188)]
    links = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 3), (3, 4), (2, 5), (3, 5), (3, 6), (4, 6), (5, 6)]
    body = "".join(f'<line class="flow" x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{CYAN}" stroke-opacity=".35" stroke-width="1.5"/>' for a, b in links)
    body += "".join(f'<circle class="pulse" style="animation-delay:{i * .4}s" cx="{x}" cy="{y}" r="{11 if i == 3 else 7}" fill="{CYAN}"/>' for i, (x, y) in enumerate(nodes))
    body += delayed(.1, text(44, 96, "Aloy Banerjee", 54, WHITE, 700))
    body += delayed(.3, '<rect x="46" y="116" width="120" height="4" rx="2" fill="url(#accent)"/>')
    for i, role in enumerate(["Sr Solutions Architect, AI · Cognizant", "Generative AI and Agentic Systems", "Industrial AI for Manufacturing and MedTech"]):
        first = " first" if i == 0 else ""
        body += text(46, 164, role, 23, CYAN, 600, f'class="role{first}" style="animation-delay:{i * 4}s"')
    body += delayed(.5, text(46, 208, "M.Tech, IIT Madras · Kolkata, India · 15+ years in software", 16, SOFT))
    save("hero", 280, "Aloy Banerjee, Sr Solutions Architect, AI, at Cognizant", body)


PINK, AMBER, GREEN = "#F9A8D4", "#FCD34D", "#6EE7B7"


def lines(x, y, value, width, size=15, fill=SOFT, step=22):
    return "".join(text(x, y + i * step, line, size, fill) for i, line in enumerate(textwrap.wrap(value, width)))


def tinted(x, y, w, h, colour):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{colour}" fill-opacity=".09" stroke="{colour}" stroke-opacity=".45"/>'
            f'<rect x="{x}" y="{y + 16}" width="5" height="{h - 32}" rx="2.5" fill="{colour}"/>')


def intro():
    body = delayed(.1, text(W / 2, 56, "I turn Generative AI and machine learning", 27, WHITE, 700, 'text-anchor="middle"'))
    body += delayed(.3, text(W / 2, 94, "into working systems that move business forward.", 27, "url(#words)", 700, 'text-anchor="middle"'))
    body = f'<defs><linearGradient id="words" gradientUnits="userSpaceOnUse" x1="60" y1="0" x2="700" y2="0"><stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient></defs>' + body
    for i, (big, small, colour) in enumerate([("15+ years", "building software", CYAN), ("IIT Madras", "M.Tech, Industrial AI", AMBER), ("Azure certified", "AI Engineer Associate", GREEN)]):
        x = 24 + i * 240
        body += delayed(.5 + i * .15, f'<rect x="{x}" y="120" width="232" height="76" rx="14" fill="{colour}" fill-opacity=".10" stroke="{colour}" stroke-opacity=".5"/>'
                        + text(x + 116, 153, big, 24, colour, 700, 'text-anchor="middle"') + text(x + 116, 178, small, 14, SOFT, 400, 'text-anchor="middle"'))
    stories = [
        (CYAN, "Microsoft roots, AI future", "From software developer to .NET application architect, and into AI. Today I am a Sr Solutions Architect in AI at Cognizant."),
        (VIOLET, "Where my passions meet", "Machine learning and deep learning with Python at the centre. I turn raw data into insight, then build solutions that automate work and support decisions."),
        (AMBER, "Predicting failure before it happens", "Predictive models and advanced analytics help organisations anticipate equipment failures, prevent downtime and use resources better."),
        (PINK, "Cloud that ties it together", "Scalable, high-performing systems on Azure and AWS, backed by business analysis, DevOps, Sitefinity and SDL Tridion."),
    ]
    y = 212
    for i, (colour, title, story) in enumerate(stories):
        height = 50 + len(textwrap.wrap(story, 90)) * 22
        body += delayed(.9 + i * .2, tinted(24, y, W - 48, height, colour) + text(48, y + 31, title, 18, colour, 700) + lines(48, y + 57, story, 90))
        y += height + 12
    save("intro", y + 12, "I turn Generative AI and machine learning into working systems that move business forward.", body)


def focus():
    areas = [  # colour, icon path (24x24), title, tagline, detail
        (CYAN, "M12 3l2 7 7 2-7 2-2 7-2-7-7-2 7-2z", "Generative AI", "From idea to production",
         "AI-driven applications for R&D and regulated product development, including DHF verification and complaint management automation."),
        (AMBER, "M3 12h4l3-8 4 16 3-8h4", "Industrial AI", "Keeping equipment running",
         "Predictive maintenance, anomaly detection, forecasting and digital twins that join IoT with machine learning models."),
        (PINK, "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 100 6 3 3 0 000-6z", "Computer vision", "Seeing what matters",
         "Image segmentation and anomaly detection for diagnostics."),
        (GREEN, "M9 11a4 4 0 100-8 4 4 0 000 8zM2 21c0-4 3-6 7-6s7 2 7 6M16 4a4 4 0 010 7M18 15c3 1 4 3 4 6", "Leadership", "From design to delivery",
         "Cross-functional and offshore teams across AI/ML, cloud and .NET."),
    ]
    body = ""
    for i, (colour, icon, title, tagline, detail) in enumerate(areas):
        x, y = 24 + (i % 2) * 362, 24 + (i // 2) * 210
        body += delayed(.2 + i * .2, tinted(x, y, 350, 196, colour)
                        + f'<circle class="pulse" style="animation-delay:{i * .5}s" cx="{x + 46}" cy="{y + 44}" r="25" fill="{colour}" fill-opacity=".22"/>'
                        + f'<path d="{icon}" transform="translate({x + 34} {y + 32})" fill="none" stroke="{colour}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
                        + text(x + 84, y + 40, title, 20, WHITE, 700) + text(x + 84, y + 62, tagline, 14, colour, 600)
                        + lines(x + 24, y + 104, detail, 42))
    save("focus", 444, "Focus areas: Generative AI, Industrial AI, computer vision and leadership", body)


def experience():
    jobs = [  # logo, company, [(title, dates, note)]
        ("cognizant", "Cognizant", [("Sr Solutions Architect", "Apr 2026 – Present · Hybrid", "Kolkata, India")]),
        ("tcs", "Tata Consultancy Services · 7 yrs 2 mos", [
            ("Industrial AI - Solution Architect", "Jul 2024 – Mar 2026 · 1 yr 9 mos", "Generative AI, LangChain and Industrial IoT"),
            ("Associate Consultant", "Jan 2022 – Sep 2024 · 2 yrs 9 mos", ""),
            ("Assistant Consultant", "Feb 2019 – Dec 2021 · 2 yrs 11 mos", "")]),
        ("cognizant", "Cognizant Technology Solutions", [("Associate", "Sep 2014 – Feb 2019 · 4 yrs 6 mos", "Kolkata, India")]),
        ("lti", "L&T Infotech", [("Software Developer", "Jun 2011 – Sep 2014 · 3 yrs 4 mos", ".NET Framework 4.0 and SQL Server · Tamil Nadu")]),
    ]
    y, body, dots = 24, "", []
    for i, (mark, company, roles) in enumerate(jobs):
        inner, row = text(196, y + 32, company, 16, VIOLET, 600), y + 62
        for title, dates, note in roles:
            inner += text(196, row, title, 20, WHITE, 700) + text(196, row + 23, dates, 15, MUTED)
            if note:
                inner += text(196, row + 45, note, 15, SOFT)
            row += 74 if note else 52
        height = row - y - 14
        body += delayed(.2 + i * .25, card(90, y, W - 114, height) + logo(mark, 112, y + 20) + inner)
        dots.append(y + 48)
        y += height + 16
    line = f'<line class="flow" x1="50" y1="{dots[0]}" x2="50" y2="{dots[-1]}" stroke="{CYAN}" stroke-width="3"/>'
    line += "".join(f'<circle class="pulse" style="animation-delay:{i * .6}s" cx="50" cy="{d}" r="14" fill="{CYAN}" fill-opacity=".25"/><circle cx="50" cy="{d}" r="7" fill="{VIOLET}"/>' for i, d in enumerate(dots))
    save("experience", y + 8, "Career timeline: Cognizant since April 2026, Tata Consultancy Services 2019 to 2026, Cognizant 2014 to 2019, L&T Infotech 2011 to 2014", line + body)


def education():
    schools = [
        ("iitm", "Indian Institute of Technology, Madras", "M.Tech, Industrial Artificial Intelligence", "Sep 2022 – Sep 2024"),
        ("wbut", "West Bengal University of Technology, Kolkata", "B.Tech, Electronics and Communication", "2007 – 2011 · First Class"),
    ]
    body = ""
    for i, (mark, name, degree, dates) in enumerate(schools):
        y = 24 + i * 118
        body += delayed(.2 + i * .25, card(24, y, W - 48, 102) + logo(mark, 46, y + 23)
                        + text(128, y + 36, name, 19, WHITE, 700) + text(128, y + 62, degree, 16, CYAN)
                        + text(128, y + 86, dates, 15, MUTED))
    save("education", 260, "Education: M.Tech from IIT Madras, B.Tech from West Bengal University of Technology", body)


def skills():
    groups = [
        ("Generative AI", ["Generative AI", "Agentic Frameworks", "LangChain", "RAG and Agents", "Conversational AI", "Prompt Engineering",
                           "Azure OpenAI", "Amazon Bedrock", "Vertex AI", "ChatGPT", "ChatGPT API", "GitHub Copilot"]),
        ("AI and ML", ["Artificial Intelligence", "Industrial AI", "Intelligent Systems", "Machine Learning", "Deep Learning", "NLP",
                       "Computer Vision", "Predictive Analytics", "Time Series Analysis", "Linear Algebra", "Industrial IoT"]),
        ("Cloud and DevOps", ["Microsoft Azure", "AWS", "Docker", "DevOps", "Azure DevOps Server", "Git"]),
        ("Backend and Data", ["Python", "FastAPI", "C#", ".NET", "ASP.NET Core", "ASP.NET MVC", ".NET Compact Framework", "WCF Services",
                              "REST APIs", "ORM", "SQL", "Microsoft SQL Server", "Databases", "Graph Databases"]),
        ("Web and CMS", ["HTML", "jQuery", "JSON", "Sitefinity", "SDL Tridion", "Visual Studio"]),
        ("Ways of working", ["Agile Methodologies", "Agile Application Development", "Agile Web Development", "JIRA"]),
    ]
    y, body, n = 30, "", 0
    for name, items in groups:
        body += text(28, y + 22, name, 16, VIOLET, 700)
        x = 200
        for item in items:
            width = int(len(item) * 8.4) + 30
            if x + width > W - 24:
                x, y = 200, y + 46
            body += delayed(.1 + n * .03, f'<rect x="{x}" y="{y}" width="{width}" height="34" rx="17" fill="#FFFFFF" fill-opacity=".07" stroke="{CYAN}" stroke-opacity=".45"/>'
                            + text(x + width / 2, y + 22, item, 15, WHITE, 400, 'text-anchor="middle"'))
            x += width + 10
            n += 1
        y += 58
    save("skills", y + 12, "Skills: " + ", ".join(i for _, items in groups for i in items), body)


if __name__ == "__main__":
    hero()
    intro()
    focus()
    experience()
    education()
    skills()
    print("built hero, intro, focus, experience, education, skills")
