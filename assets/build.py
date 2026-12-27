"""Builds the animated SVG cards used by README.md. Run: python assets/build.py"""
import base64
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
    experience()
    education()
    skills()
    print("built hero, experience, education, skills")
