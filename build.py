"""Builds the Hope through Health Foundation website.

To update figures, edit SITE below and run: python3 build.py
Every page that shows a figure reads it from here.
"""
import pathlib

OUT = pathlib.Path("/home/claude/website")

# ---------------- Central settings: edit here ----------------
SITE = {
    "legal_name": "Hope through Health Foundation",
    "ein": "84-4115598",
    "address_lines": ["PO Box 1090", "Holly Springs, NC 27540"],
    "email": "Andrew@impactglobalhealthalliance.org",
    "president": "Andrew A. Herrera, CHW, MPH, MBA",
    "donate_url": "https://impactglobalhealthalliance.org/donate/",
    "igha_url": "https://impactglobalhealthalliance.org/",
    "domain": "https://hopethroughhealthfoundation.org",
    # Figures
    "endowment_value": 4_000_000,
    "endowment_value_label": "$4 million+",
    "figures_as_of": "November 30, 2026",
    "campaign_goal": 25_000_000,
    "match_threshold": 5_000_000,
    "match_remaining_label": "About $500,000",
    "gifts_needed_label": "About $500,000",
    "donor_count_label": "115+",
    "cumulative_distributions_label": "$395,237",
    "named_fund_count": 8,
    "named_fund_minimum_label": "$50,000",
    "illustrative_rate": 0.04,
    "founded_endowment": 2015,
    "igha_founded": 1983,
    # Annual distributions chart: shown only once verified = True
    "distributions_verified": False,
    "annual_distributions": [("2024", 61341), ("2025", 80953), ("2026", 112731)],
    # IRA qualified charitable distributions: show only once eligibility is confirmed
    "qcd_confirmed": False,
}
S = SITE

NAV = [
    ("about.html", "About"),
    ("our-impact.html", "Our Impact"),
    ("ways-to-give.html", "Ways to Give"),
    ("leave-a-legacy.html", "Leave a Legacy"),
    ("contact.html", "Contact"),
]
CONVERSATION = f"mailto:{S['email']}?subject=Conversation%20about%20the%20Hope%20through%20Health%20Endowment"


def money(n):
    return "${:,.0f}".format(n)


def page(filename, title, description, body):
    nav = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if href == filename else ""}>{label}</a>'
        for href, label in NAV
    )
    full_title = "Hope through Health Foundation | A permanent endowment for mothers' and children's health" if filename == "index.html" else f"{title} | Hope through Health Foundation"
    url = f"{S['domain']}/" + ("" if filename == "index.html" else filename)
    addr = "<br>".join(S["address_lines"])
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{description}">
  <meta name="claude:search" content="Website for the Hope through Health Foundation, a nonprofit endowment. Pages explain how the endowment works, its impact, ways to give, legacy giving, named funds and contact details. Blue and green nonprofit site with photos of community health work.">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{S['domain']}/images/health-worker-visit.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="index.html">Hope through Health Foundation<span>Supporting Impact Global Health Alliance</span></a>
      <nav class="nav" aria-label="Main">
{nav}
        <a class="btn" href="ways-to-give.html">Give</a>
      </nav>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <strong>{S['legal_name']}</strong>
          <p>Impact Global Health Alliance improves lives today. The Hope through Health Foundation sustains that work for generations.</p>
          <p>{addr}<br><a href="mailto:{S['email']}">{S['email']}</a></p>
        </div>
        <div>
          <strong>Explore</strong>
          <ul>
            <li><a href="about.html">About the Endowment</a></li>
            <li><a href="our-impact.html">Our Impact</a></li>
            <li><a href="named-funds.html">Named Funds</a></li>
            <li><a href="questions.html">Questions</a></li>
            <li><a href="about.html#documents">Financial Documents</a></li>
          </ul>
        </div>
        <div>
          <strong>Give</strong>
          <ul>
            <li><a href="ways-to-give.html">Ways to Give</a></li>
            <li><a href="leave-a-legacy.html">Leave a Legacy</a></li>
            <li><a href="contact.html">Speak with our President</a></li>
            <li><a href="{S['igha_url']}">Impact Global Health Alliance</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-legal">
        {S['legal_name']} is a 501(c)(3) nonprofit, EIN {S['ein']}. Gifts are tax-deductible to the extent allowed by law. &middot; <a href="privacy.html">Privacy Policy</a>
      </div>
    </div>
  </footer>
</body>
</html>
"""
    (OUT / filename).write_text(html)


def next_step(heading, text, primary, secondary=None):
    sec = f'\n          <a class="btn btn-outline" href="{secondary[0]}">{secondary[1]}</a>' if secondary else ""
    return f"""
    <section class="band-blue">
      <div class="wrap cta-close">
        <h2>{heading}</h2>
        <p>{text}</p>
        <div class="actions center">
          <a class="btn btn-light" href="{primary[0]}">{primary[1]}</a>{sec}
        </div>
      </div>
    </section>
"""


pct = round(S["endowment_value"] / S["campaign_goal"] * 100)
match_pct = round(S["match_threshold"] / S["campaign_goal"] * 100)
MATCH = f"""
    <section class="band-green" id="match">
      <div class="wrap">
        <div class="match">
          <div>
            <h2>Help us build a $25 million endowment.</h2>
            <p>Your gift can go twice as far. New gifts to the endowment are matched dollar for dollar until the endowment reaches $5 million, the first milestone toward our $25 million goal.</p>
          </div>
          <a class="btn btn-light" href="ways-to-give.html">Double your impact</a>
        </div>
        <div class="progress" role="img" aria-label="Endowment at {pct} percent of the $25 million goal; matching ends at $5 million">
          <div class="bar" style="width:{pct}%"></div>
          <div class="tick" style="left:{match_pct}%"></div>
        </div>
        <div class="progress-legend">
          <span><strong>{S['endowment_value_label']}</strong> raised so far</span>
          <span><strong>$5 million</strong> milestone: {S['match_remaining_label'].lower()} in matching funds remaining</span>
          <span><strong>$25 million</strong> goal</span>
        </div>
        <p class="asof">Figures as of {S['figures_as_of']}. <a href="questions.html#match">Which gifts are matched?</a></p>
      </div>
    </section>
"""

OUTCOMES = [
    ("80%", "fewer deaths of children under five", "Kisii County, Kenya, 2017 to 2024: 93 to 18 per 1,000 live births", "Long, Johns Hopkins Bloomberg School of Public Health, 2025"),
    ("74%", "fewer maternal deaths", "Kisii County, Kenya, 2017 to 2024: 1,140 to 291 per 100,000 live births", "Long, Johns Hopkins Bloomberg School of Public Health, 2025"),
    ("3.2", "under-five deaths per 1,000 live births, down from 109", "Montero, Bolivia, 1992 to 2019, comparable to the United States", "Chavez et al., Preventive Medicine and Community Health, 2020"),
]


def outcome_cards():
    return "\n".join(
        f"""          <div class="outcome"><strong>{n}</strong><span class="what">{w}</span><span class="where">{p}</span><span class="src">Source: {src}</span></div>"""
        for n, w, p, src in OUTCOMES
    )


# ---------------- Home ----------------
page("index.html", "Home",
     "The Hope through Health Foundation builds a permanent source of funding for the health of mothers and children through Impact Global Health Alliance.",
     f"""
    <section class="band-blue hero">
      <div class="wrap">
        <h1>Your generosity. Generations of healthier lives.</h1>
        <p class="lead">The Hope through Health Foundation builds a permanent source of funding to improve the health and well-being of mothers and children in underserved communities around the world.</p>
        <div class="actions">
          <a class="btn btn-light" href="ways-to-give.html">Give to the endowment</a>
          <a class="btn btn-outline" href="leave-a-legacy.html">Discover your legacy</a>
        </div>
      </div>
    </section>
{MATCH}
    <section class="band-tint">
      <div class="wrap">
        <div class="stats">
          <div class="stat"><strong>{S['endowment_value_label']}</strong><span>in endowment assets</span></div>
          <div class="stat"><strong>{S['donor_count_label']}</strong><span>donors</span></div>
          <div class="stat"><strong>{S['cumulative_distributions_label']}</strong><span>distributed to programs to date</span></div>
          <div class="stat"><strong>Since {S['igha_founded']}</strong><span>in global health</span></div>
        </div>
        <p class="note">Financial figures as of {S['figures_as_of']}.</p>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div class="split-media"><img src="images/health-worker-visit.jpg" alt="A community health worker shows a mother and her baby health information on a tablet" width="923" height="706"></div>
        <div>
          <h2>A proven approach to saving lives</h2>
          <p>Every day, about 712 women die from preventable causes related to pregnancy and childbirth, most in places a health worker rarely reaches.<sup><a href="#fn1">1</a></sup></p>
          <p>Since {S['igha_founded']}, Impact Global Health Alliance has partnered with local health organizations to change that. Community health workers visit every household, track every birth and death, and train women to teach their neighbors. Local leaders run the programs, and the data shows where care is needed next. When every household is counted and visited, fewer mothers and children die.</p>
        </div>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap">
        <h2>Results in partner communities</h2>
        <div class="outcomes">
{outcome_cards()}
        </div>
        <p class="note">Results from programs run by Impact Global Health Alliance and its local partners, funded by many supporters. <a href="our-impact.html">See more results and sources.</a></p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <h2>How an endowment works</h2>
        <ol class="steps">
          <li><strong>You make a gift.</strong><span>Any size, today, over several years or through your estate.</span></li>
          <li><strong>Your gift is invested for the long term.</strong><span>Our Board of Trustees oversees the fund and reviews its investment policy each year.</span></li>
          <li><strong>Each year, a portion supports the mission.</strong><span>Distributions fund life-saving work, and the balance remains invested to grow.</span></li>
        </ol>
        <p><a href="about.html#stewardship">How the endowment is managed</a></p>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap">
        <h2>Three ways to create a legacy</h2>
        <div class="cards">
          <a class="card link-card" href="ways-to-give.html"><h3>Make an endowment gift</h3><p>Every gift becomes part of a permanent fund, and new gifts are matched immediately.</p><span class="more">Explore ways to give</span></a>
          <a class="card link-card" href="named-funds.html"><h3>Establish a named fund</h3><p>Honor an individual, a family or a lifetime of service with a commitment of {S['named_fund_minimum_label']} or more.</p><span class="more">Establish a named fund</span></a>
          <a class="card link-card" href="leave-a-legacy.html"><h3>Include us in your estate plans</h3><p>A gift through your will, trust or retirement account can continue your generosity for generations.</p><span class="more">Leave a legacy</span></a>
        </div>
      </div>
    </section>
{next_step("What would you like your legacy to be?", "We welcome a confidential, no-obligation conversation about your philanthropic goals.", ("contact.html", "Speak with our President"), ("ways-to-give.html", "Give to the endowment"))}
    <section class="footnotes">
      <div class="wrap">
        <p id="fn1"><sup>1</sup> WHO, UNICEF, UNFPA, World Bank Group and UN DESA, <em>Trends in Maternal Mortality 2000 to 2023</em> (2025).</p>
      </div>
    </section>
""")

# ---------------- About ----------------
trustees = [
    ("Robert E. Fields III, JD", "Chair, Raleigh, NC"),
    ("Joyce Houser, PhD", "Vice Chair, Atlanta, GA"),
    ("Tom Cannon, MD", "Liaison to Impact Global Health Alliance, Winston-Salem, NC"),
    ("Andrew A. Herrera, CHW, MPH, MBA", "President, Chicago area"),
    ("Wes Jones, MD", "Fayetteville, NC"),
    ("Tina Jones, JD", "Raleigh, NC"),
    ("Henry B. Perry, MD, PhD, MPH", "Durham, NC"),
    ("Michelle Richter, RQAP-GCP", "Raleigh, NC"),
    ("Nathan Robison", "La Paz, Bolivia"),
]
trustee_html = "\n".join(f"          <li>{n}" + (f" <span>&middot; {r}</span>" if r else "") + "</li>" for n, r in trustees)

page("about.html", "About the Endowment",
     "History, governance and financial stewardship of the Hope through Health Endowment.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>About the Hope through Health Endowment</h1>
        <p>A permanent fund that keeps community health care going for mothers and children, in good economic times and in bad.</p>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div>
          <h2>Our story</h2>
          <p>Impact Global Health Alliance began in {S['igha_founded']} as Andean Rural Health Care, working with local partners in some of the world's most remote communities. Over four decades, programs in Bolivia, Guatemala, Haiti, Mexico, Sierra Leone, Liberia and Kenya demonstrated what community-led health care can do.</p>
          <p>That record also showed a weakness: depending on project grants made it hard to respond quickly to what communities needed. In {S['founded_endowment']}, supporters began the Hope through Health Endowment with gifts in honor and memory, so the work would never depend on the next grant. Today the endowment is held by the {S['legal_name']}, an independent nonprofit, funded thus far by more than 115 donors.</p>
        </div>
        <div class="split-media"><img src="images/mothers-newborns.jpg" alt="Two mothers holding their newborn babies" width="664" height="504"></div>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap">
        <h2>Two organizations, one mission</h2>
        <div class="two-up">
          <div class="card"><h3>Impact Global Health Alliance</h3><p class="tag">Improving lives today.</p><p>Funds and helps sustain community health programs run with local partners, and provides for immediate needs and operations.</p><p><a href="{S['igha_url']}">Visit Impact Global Health Alliance</a></p></div>
          <div class="card"><h3>Hope through Health Foundation</h3><p class="tag">Sustaining that work for generations.</p><p>Builds permanent financial resources through endowment gifts, named funds and estate gifts. Its income is used only to support Impact Global Health Alliance's mission.</p></div>
        </div>
        <p class="lead-line">Make a difference today. Build a legacy for tomorrow.</p>
      </div>
    </section>

    <section id="stewardship">
      <div class="wrap narrow">
        <h2>Financial stewardship</h2>
        <p>The {S['legal_name']} is an independent 501(c)(3) nonprofit (EIN {S['ein']}) governed by a Board of Trustees. The Trustees set the asset allocation and investment policy and review them annually, with reference to practices at similar charitable foundations.</p>
        <p>Each year, a portion of the endowment is distributed to support the mission. Limits on spending are designed to protect the fund's long-term value, so the endowment can keep supporting the work in future generations. As with any invested fund, its value rises and falls with the markets.</p>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap narrow">
        <h2>Board of Trustees</h2>
        <ul class="trustees">
{trustee_html}
        </ul>
      </div>
    </section>

    <section id="documents">
      <div class="wrap narrow">
        <h2>Financial documents</h2>
        <p>The Hope through Health Foundation's IRS Form 990 filings are public. Audited financial statements and policy summaries are available on request.</p>
        <ul class="doc-list">
          <li><a href="https://projects.propublica.org/nonprofits/organizations/844115598">Hope through Health Foundation Form 990 filings</a> <span>(via ProPublica Nonprofit Explorer)</span></li>
          <li><a href="contact.html">Request audited financial statements or policy summaries</a></li>
        </ul>
        <p class="note">These are Foundation documents.</p>
        <p class="note">Impact Global Health Alliance publishes its own reports on its website.</p>
      </div>
    </section>
{next_step("Questions about how the endowment works?", "We are glad to talk with you or your advisors.", ("contact.html", "Speak with our President"), ("questions.html", "Read common questions"))}
""")

# ---------------- Our Impact ----------------
chart = ""
if S["distributions_verified"]:
    mx = max(v for _, v in S["annual_distributions"])
    rows = "\n".join(
        f'          <div class="bar-row"><span class="yr">{y}</span><div class="bar-track"><div class="bar-fill" style="width:{v / mx * 100:.0f}%"></div></div><span class="val">{money(v)}</span></div>'
        for y, v in S["annual_distributions"]
    )
    chart = f"""
        <h3 style="margin-top:40px">Annual distributions</h3>
        <div class="bars">
{rows}
        </div>"""

page("our-impact.html", "Our Impact",
     "The Hope through Health Endowment's financial support and the results of Impact Global Health Alliance's community health programs.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Our Impact</h1>
        <p>What the endowment provides, and what the community health programs it supports have achieved.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <h2>The endowment's support</h2>
        <div class="stats">
          <div class="stat"><strong>{S['endowment_value_label']}</strong><span>current endowment value</span></div>
          <div class="stat"><strong>{S['cumulative_distributions_label']}</strong><span>distributed to date</span></div>
          <div class="stat"><strong>{S['donor_count_label']}</strong><span>donors</span></div>
          <div class="stat"><strong>{S['named_fund_count']}</strong><span>named funds</span></div>
        </div>
        <p class="note">As of {S['figures_as_of']}.</p>{chart}
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap">
        <h2>Program results</h2>
        <p class="narrow">Impact Global Health Alliance partners use CBIO+: a door-to-door census so every mother and child is known by name, regular home visits that record every pregnancy, birth and death, and Care Groups of volunteer mothers who carry health lessons to their neighbors. Because the programs count births and deaths themselves, the results are measured, not projected.</p>
        <div class="outcomes">
{outcome_cards()}
          <div class="outcome"><strong>70%</strong><span class="what">of women deliver in a health facility, vs. 30% elsewhere</span><span class="where">Partner communities, Huehuetenango, Guatemala</span><span class="src">Source: Stollak et al., Global Health: Science and Practice, 2016</span></div>
          <div class="outcome"><strong>23% to 82%</strong><span class="what">births attended by a skilled provider</span><span class="where">Nimba County, Liberia, 2008 to 2013</span><span class="src">Source: Nehnwaa Child Survival Project Final Evaluation, 2013</span></div>
          <div class="outcome"><strong>67% to 23%</strong><span class="what">young children underweight</span><span class="where">Nimba County, Liberia, 2008 to 2013</span><span class="src">Source: Nehnwaa Child Survival Project Final Evaluation, 2013</span></div>
        </div>
        <p class="note">These results come from programs run by Impact Global Health Alliance and its local partners with support from many funders. The endowment is one source of that support. The Guatemala program is documented in a ten-paper supplement of the <em>International Journal for Equity in Health</em> (2023). <a href="https://equityhealthj.biomedcentral.com/articles/supplements/volume-21-supplement-2">Read the supplement</a> or <a href="https://impactglobalhealthalliance.org/the-evidence/">see the full evidence from Impact Global Health Alliance</a>.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <h2>Four decades of results</h2>
        <div class="stats">
          <div class="stat"><strong>123,000</strong><span>mothers reached with direct services, 1987 to 2025</span></div>
          <div class="stat"><strong>936+</strong><span>communities in seven countries</span></div>
          <div class="stat"><strong>2,219+</strong><span>documented lives saved, a minimum count</span></div>
          <div class="stat"><strong>US$3 to 4</strong><span>per person per year in Guatemala's program</span></div>
        </div>
        <p class="note">Source: Impact Global Health Alliance project-by-project review of final evaluations, vital events records and coverage surveys, completed 2026. Lives saved were measured from project birth and death registers or modeled with the Lives Saved Tool. Projects without a calculation count as zero, so the total is a floor.</p>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap split flip">
        <div class="split-media"><img src="images/home-visit.jpg" alt="Community health workers meet outdoors with mothers and a newborn" width="837" height="629"></div>
        <div>
          <h2>Where the work happens today</h2>
          <p>Impact Global Health Alliance works through local partner organizations in Bolivia, Guatemala, Haiti and Kenya. Recent work includes bringing running water to a partner clinic in Kenya and solar power to two clinics in Guatemala.</p>
          <p><a href="{S['igha_url']}">Read more from Impact Global Health Alliance</a></p>
        </div>
      </div>
    </section>
{next_step("Help sustain this work for generations.", "New endowment gifts are matched immediately and keep working permanently.", ("ways-to-give.html", "Give to the endowment"), ("contact.html", "Discuss your philanthropic goals"))}
""")

# ---------------- Ways to Give ----------------
levels = [
    ("Health Visitation Sponsor", 50_000, "Home visits and family support for a community of 1,000 people for a year."),
    ("Community Health Worker Sponsor", 100_000, "About the salaries of five community health workers for a year."),
    ("Mission Sponsor", 250_000, "Comprehensive community health care for about four communities for a year."),
    ("Fund for Excellence", 500_000, "Unrestricted support for the most urgent program and operating needs."),
    ("Country Sponsor", 1_000_000, "Support for a country of your choice, with flexibility to shift as conditions improve."),
]
level_rows = "\n".join(
    f"""            <tr><td><strong>{n}</strong><br><span class="muted">{d}</span></td><td>{money(a)}</td><td>{money(a / 5)}</td><td>{money(a * S['illustrative_rate'])}</td></tr>"""
    for n, a, d in levels
)
qcd = ""
if S["qcd_confirmed"]:
    qcd = """
            <li><strong>IRA qualified charitable distribution</strong>If you are 70&frac12; or older, you can give directly from your IRA, and the gift can count toward your required minimum distribution.</li>"""

page("ways-to-give.html", "Ways to Give",
     "Give to the Hope through Health Endowment today, through a major gift or named fund, or through your estate. New gifts are matched 1:1.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Ways to Give</h1>
        <p>Every gift to the endowment keeps working for mothers and children, permanently.</p>
      </div>
    </section>
{MATCH}
    <section>
      <div class="wrap">
        <div class="three-col">
          <div>
            <h2>Give today</h2>
            <ul class="give-list">
              <li><strong>Online</strong>Give through Impact Global Health Alliance at <a href="{S['donate_url']}">impactglobalhealthalliance.org/donate</a> and note that your gift is for the Hope through Health Endowment. Impact Global Health Alliance receipts the gift and directs it to the endowment.</li>
              <li><strong>Check</strong>Payable to {S['legal_name']}, mailed to {', '.join(S['address_lines'])}. The Foundation receipts the gift.</li>
              <li><strong>Appreciated stock</strong>Can avoid capital gains tax. <a href="contact.html">Contact us</a> for transfer instructions.</li>
              <li><strong>Donor-advised fund</strong>Recommend a grant to the {S['legal_name']}, EIN {S['ein']}.</li>
              <li><strong>Wire transfer</strong><a href="contact.html">Contact us</a> for instructions.</li>{qcd}
            </ul>
          </div>
          <div>
            <h2>Make a major gift</h2>
            <ul class="give-list">
              <li><strong>Named endowment fund</strong>A commitment of {S['named_fund_minimum_label']} or more creates a permanent fund in a name you choose. <a href="named-funds.html">Learn more</a></li>
              <li><strong>Multiyear commitments</strong>Larger gifts can be paid over up to five years.</li>
              <li><strong>Real estate and other assets</strong>Accepted with approval of the Board of Trustees.</li>
              <li><strong>A personal conversation</strong>We are glad to talk through your goals, with your advisors if you wish. <a href="contact.html">Speak with our President</a></li>
            </ul>
          </div>
          <div>
            <h2>Give through your estate</h2>
            <ul class="give-list">
              <li><strong>Will or trust</strong>A specific amount, a percentage or the remainder of your estate.</li>
              <li><strong>Retirement account</strong>Name the Foundation as a beneficiary.</li>
              <li><strong>Life insurance</strong>Name the Foundation as a beneficiary.</li>
            </ul>
            <p><a class="btn" href="leave-a-legacy.html">Leave a legacy</a></p>
          </div>
        </div>
      </div>
    </section>

    <section class="band-tint" id="levels">
      <div class="wrap">
        <h2>Named fund giving levels</h2>
        <div class="table-wrap">
          <table class="levels">
            <thead><tr><th>Level</th><th>Endowed gift</th><th>Per year, if paid over five years</th><th>Illustrative annual distribution</th></tr></thead>
            <tbody>
{level_rows}
            </tbody>
          </table>
        </div>
        <p class="note">Levels are recognition levels with illustrative examples of what a fund can support. Annual distributions are illustrative, based on a {S['illustrative_rate'] * 100:.0f}% rate. Actual distributions depend on the Foundation's spending policy and investment results. The purpose and any restrictions of each named fund are set in a signed endowment agreement.</p>
      </div>
    </section>

    <section>
      <div class="wrap narrow">
        <h2>Tax information</h2>
        <p>The {S['legal_name']} is a 501(c)(3) nonprofit, EIN {S['ein']}. Gifts are tax-deductible to the extent allowed by law. Please consult your tax advisor about your situation.</p>
      </div>
    </section>
{next_step("Not sure which way is right for you?", "Major gifts often begin with a conversation. We are happy to include your advisors.", ("contact.html", "Discuss your philanthropic goals"))}
""")

# ---------------- Leave a Legacy ----------------
page("leave-a-legacy.html", "Leave a Legacy",
     "Include the Hope through Health Foundation in your will, trust, retirement account or life insurance and continue your generosity for generations.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Let your life's generosity continue for generations.</h1>
        <p>Including the Foundation in your estate plans extends your commitment to mothers and children beyond your lifetime. Legacy gifts of every size matter.</p>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div>
          <h2>Ways to leave a legacy</h2>
          <ul class="give-list">
            <li><strong>A specific amount</strong>Leave a set dollar amount in your will or trust.</li>
            <li><strong>A percentage of your estate</strong>Your gift keeps pace with your estate over time.</li>
            <li><strong>The remainder</strong>Leave all or part of what remains after other bequests.</li>
            <li><strong>Retirement account</strong>Name the Foundation as a beneficiary of an IRA or 401(k).</li>
            <li><strong>Life insurance</strong>Name the Foundation as a beneficiary of a policy.</li>
          </ul>
        </div>
        <div class="split-media"><img src="images/mother-and-child.jpg" alt="A mother in Guatemala carrying her young child on her back" width="687" height="815"></div>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap narrow">
        <h2>Information for you and your advisors</h2>
        <dl class="facts">
          <dt>Legal name</dt><dd>{S['legal_name']}</dd>
          <dt>Tax ID (EIN)</dt><dd>{S['ein']}</dd>
          <dt>Mailing address</dt><dd>{', '.join(S['address_lines'])}</dd>
          <dt>Contact</dt><dd>{S['president']}, President<br><a href="mailto:{S['email']}">{S['email']}</a></dd>
        </dl>
        <h3 style="margin-top:32px">Sample bequest language</h3>
        <blockquote class="bequest">"I give [dollar amount, percentage of my estate, or the remainder of my estate] to the {S['legal_name']}, EIN {S['ein']}, {', '.join(S['address_lines'])}, for its general charitable purposes."</blockquote>
        <p class="note">This language is provided for reference only and is not legal or tax advice. Please work with your attorney and financial advisor.</p>
      </div>
    </section>

    <section>
      <div class="wrap narrow">
        <h2>Already included us in your plans?</h2>
        <p>Thank you. Please let us know, so we can thank you and make sure your wishes are honored. Sharing your plans is confidential and does not bind you in any way.</p>
        <p><a class="btn" href="mailto:{S['email']}?subject=Legacy%20gift%20notification">Let us know</a></p>
      </div>
    </section>
{next_step("Let's talk about your legacy.", "A confidential, no-obligation conversation, with your advisors if you wish.", ("contact.html", "Speak with our President"))}
""")

# ---------------- Named Funds ----------------
funds = [
    ("The Frank Houser Memorial Fund", "Frank Houser, MD (1941–2008), was a pediatrician and public health leader who served as Georgia's Director of Public Health. He joined the Board in 1985 and served more than 20 years, 12 of them as Chair. His wife Joyce carries on his legacy as Vice Chair of the Foundation's Board of Trustees."),
    ("The Bonnie Jones Memorial Fund", "Bonnie Jones (1932–2020) first came to Bolivia in 1983, then moved to Lake Junaluska to work as a full-time volunteer. The wife of Dr. Jameson Jones, United Methodist minister and late Dean of Duke Divinity School, she was the first Chair of the Board, led work teams and study tours, and built the network of church support that sustains this work."),
    ("The Florrie Mercer Memorial Fund", "Florrie Mercer was a registered nurse and longtime youth leader, and the wife of the Rev. Charles Mercer, a longtime pastor and administrator in the North Carolina Conference of the United Methodist Church. She served our organization energetically in a variety of capacities."),
    ("The Henry B. and Lillie Perry, Jr. Endowment Fund", "Dr. H.B. Perry, a Greensboro obstetrician, and his wife Lillie were the parents of founder Dr. Henry B. Perry III. Their faith and their belief that medical care should reach everyone set their son on his path in global health."),
    ("The Lynne Randall Memorial Fund", "Lynne Randall (1950–2020) joined her first Bolivia mission trip in 1989 and went on to lead six work teams from Christ United Methodist Church in Plano, Texas. She served on the Board from 1992 to 2001, including three years as Chair."),
    ("The Rev. O.L. and Clara Brown Endowment Fund", "The Browns served Methodist congregations in the Western North Carolina Conference from 1924 to 1962. Their grandson, Dr. Henry Perry, established this fund in 1996 with his mother and his aunt to honor their lives of service."),
    ("The Gladys and David Shanklin Fund", None),
    ("The John Wyon Fund", "John Wyon (1918 to 2004) was one of the founders and the intellectual architect of the census-based, impact-oriented (CBIO) approach. A Harvard School of Public Health professor, he spent two summers helping launch the first program in Carabuco, Bolivia, where staff called him \"Tata Illampu,\" after the mountain that overlooks the Altiplano."),
]
fund_html = "\n".join(
    f"          <li><h3>{n}</h3>" + (f"<p>{t}</p>" if t else "") + "</li>" for n, t in funds
)

page("named-funds.html", "Named Funds",
     "Named funds in the Hope through Health Endowment honor the people whose commitment built this work.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Legacies that live on</h1>
        <p>Every named fund tells a story. Some honor a lifetime of service. Others celebrate the shared values of a family or remember a loved one whose compassion still inspires. Together, they create permanent support for mothers and children around the world.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <ul class="fund-list">
{fund_html}
        </ul>
      </div>
    </section>

    <section class="band-tint">
      <div class="wrap split">
        <div class="split-media"><img src="images/community-meeting.jpg" alt="A community gathering under a thatched shelter with mothers and children" width="925" height="697"></div>
        <div>
          <h2>Establish a named fund</h2>
          <p>A named endowment fund may be established with a commitment of {S['named_fund_minimum_label']} or more, payable over up to five years. A fund can honor a person, a family, a loved one, an organization or a lifetime of service. Family and friends are encouraged to add to a fund over time.</p>
          <ol class="steps compact">
            <li><strong>Discuss your vision.</strong></li>
            <li><strong>Establish the fund through a contribution and gift agreement.</strong></li>
            <li><strong>Receive a brief report each year</strong> on your fund and the mission it supports.</li>
          </ol>
          <p><a class="btn" href="{CONVERSATION}">Discuss establishing a named fund</a></p>
          <p><a href="ways-to-give.html#levels">See the giving levels</a></p>
        </div>
      </div>
    </section>
""")

# ---------------- Questions ----------------
qs = [
    ("what", "What is an endowment?", "A fund that is invested to preserve its value over time, with a portion of its value used each year to support a charitable mission."),
    ("why", "Why was the Foundation established?", "Depending on project grants made it difficult for Impact Global Health Alliance to respond quickly to community needs. The endowment provides a dependable, permanent source of support."),
    ("different", "How is the Foundation different from Impact Global Health Alliance?", f"The {S['legal_name']} is a separate 501(c)(3) nonprofit with its own Board of Trustees. It holds the endowment, and its income is used only to support the mission and programs of Impact Global Health Alliance."),
    ("both", "May I give to both Impact Global Health Alliance and the endowment?", "Yes. Many donors do both: a gift to Impact Global Health Alliance supports the work today, and an endowment gift sustains it for generations. You may also split a gift between the endowment and our annual Mom-a-Thon. Just tell us how to divide it."),
    ("managed", "How are the investments managed?", "The Board of Trustees oversees the investments. The asset allocation and investment policy are reviewed at least once a year."),
    ("spent", "How much is distributed each year?", "A portion of the fund's value is distributed each year, with limits designed to protect its long-term value. The limits are reviewed at least once a year."),
    ("match", "Which gifts are matched?", "New gifts to the endowment are matched dollar for dollar until the endowment reaches $5 million."),
    ("minimum", "What does it take to establish a named fund?", f"A commitment of {S['named_fund_minimum_label']} or more, which can be paid over up to five years."),
    ("family", "Can family members add to an existing named fund?", "Yes. Several named funds have been built by many family members and friends over time."),
    ("updates", "How will I learn about the impact of my gift?", "Named fund donors receive a brief report each year on the fund's growth and the work it supports. All donors receive updates on the endowment and the programs of Impact Global Health Alliance."),
    ("tax", "Is my gift tax-deductible?", f"Yes, to the extent allowed by law. The Foundation's EIN is {S['ein']}. Online gifts made through Impact Global Health Alliance are receipted by Impact Global Health Alliance."),
]
q_html = "\n".join(f"""        <details id="{i}"><summary>{q}</summary><p>{a}</p></details>""" for i, q, a in qs)

page("questions.html", "Questions",
     "Answers to common questions about the Hope through Health Endowment.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Questions</h1>
        <p>Common questions about the endowment and how to give.</p>
      </div>
    </section>

    <section>
      <div class="wrap narrow">
{q_html}
        <p style="margin-top:32px">Do you have additional questions? <a href="contact.html">We are glad to help.</a></p>
      </div>
    </section>
""")

# ---------------- Contact ----------------
page("contact.html", "Contact",
     "Speak with the Hope through Health Foundation about endowment gifts, named funds or legacy giving.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Let's talk</h1>
        <p>Whether you are considering your first endowment gift, establishing a named fund honoring your family or including the Foundation in your estate plans, we welcome the opportunity to speak with you.</p>
      </div>
    </section>

    <section>
      <div class="wrap contact-grid">
        <div>
          <h3>Speak with our President</h3>
          <p><strong>{S['president']}</strong><br>President, {S['legal_name']}<br>Executive Director, Impact Global Health Alliance<br><a href="mailto:{S['email']}">{S['email']}</a></p>
          <p>We are happy to work with you and your financial or legal advisors to discern an approach that best fits your charitable goals.</p>
          <p><a class="btn" href="{CONVERSATION}">Request a confidential conversation</a></p>
        </div>
        <div>
          <h3>Mail</h3>
          <p>{S['legal_name']}<br>{'<br>'.join(S['address_lines'])}</p>
          <h3 style="margin-top:28px">Give online</h3>
          <p><a href="{S['donate_url']}">impactglobalhealthalliance.org/donate</a><br><span class="muted">Note that your gift is for the Hope through Health Endowment.</span></p>
        </div>
      </div>
    </section>
""")

# ---------------- Privacy ----------------
page("privacy.html", "Privacy Policy",
     "Privacy policy for the Hope through Health Foundation website.",
     f"""
    <section class="band-blue page-head">
      <div class="wrap"><h1>Privacy Policy</h1></div>
    </section>
    <section>
      <div class="wrap narrow">
        <p>This website does not use cookies, analytics or tracking, and it does not collect personal information.</p>
        <p>If you email us, we use your message and contact details only to respond to you and to steward your gift. We do not sell or share donor information.</p>
        <p>Online gifts are processed by Impact Global Health Alliance on its own website, under its privacy policy.</p>
        <p>Questions about this policy can be sent to <a href="mailto:{S['email']}">{S['email']}</a>.</p>
      </div>
    </section>
""")

page("404.html", "Page not found", "Page not found.", """
    <section class="band-blue page-head">
      <div class="wrap">
        <h1>Page not found</h1>
        <p>The page you are looking for has moved. <a href="index.html">Go to the home page.</a></p>
      </div>
    </section>
""")

pages = ["", "about.html", "our-impact.html", "ways-to-give.html", "leave-a-legacy.html", "named-funds.html", "questions.html", "contact.html", "privacy.html"]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{S['domain']}/{p}</loc></url>\n" for p in pages)
    + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {S['domain']}/sitemap.xml\n")
(OUT / "CNAME").write_text("hopethroughhealthfoundation.org\n")
print("built")
