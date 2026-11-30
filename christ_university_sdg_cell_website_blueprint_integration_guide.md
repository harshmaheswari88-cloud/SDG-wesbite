# CHRIST (Deemed to be University) — SDG Cell Website Creation & CMS Integration Guide

This document provides the complete set of instructions, architectural specifications, ready-to-upload content, and HTML/CSS structural templates required to build and publish the **Sustainable Development Goals (SDG) Cell** webpage directly onto the official **CHRIST (Deemed to be University)** website portal (`christuniversity.in` or campus-specific subdomains such as `lavasa.christuniversity.in`, `brc.christuniversity.in`, `bkc.christuniversity.in`, etc.).

---

## 1. Understanding the CHRIST University "Centres & Cells" Web Architecture

All Centres and Cells on the CHRIST University website run on a centralized Content Management System (Cloud Business Pages CMS managed by the **Office of IT Services / Web Team**). To ensure your SDG Cell page looks and functions exactly like existing centers (such as CSA, CAPS, CCHS, or CCA), it must follow the university's standardized template structure:

* **Parent Directory Placement:** Listed under `Main Navigation -> Tools & Resources -> Centres & Cells` (or `Student Life -> Student Centres and Cells`).
* **Standard URL Routing Pattern:**
  * Central Campus: `https://christuniversity.in/center/C/SDGC`
  * Campus-Specific (e.g., Pune Lavasa / BGR / Kengeri / Yeshwanthpur / NCR): `https://[campus].christuniversity.in/center/C/Sustainable-Development-Cell`
* **Page Anatomy (5 Core Zones):**
  1. **Global University Header & Mega Menu** (Inherited automatically from the CMS).
  2. **Center Hero Banner** (Full-width banner image + Center Title overlay).
  3. **Two-Column Body Layout:**
     * **Left Sidebar Navigation (25% width):** Vertical menu tabs switching the main view or linking to sub-pages.
     * **Main Content Area (75% width):** Dynamic content area rendering text, policy links, tables, and the 17 SDG accordions/links.
  4. **Photo Gallery Carousel/Grid:** Standardized event photo cards at the bottom of the page.
  5. **Global University Footer** (Inherited automatically from the CMS).

---

## 2. Step-by-Step Instructions to Publish on the University Website

Instead of hosting an external standalone website, CHRIST University requires Centres to submit their structure and assets in a specific format to the **Office of IT Services / Web Administrator** (or update it directly via your Center's assigned CMS Faculty/Student Coordinator login).

### Phase 1: Administrative & CMS Setup
1. **Request Center Node Creation:**
   * Raise an IT Support Ticket / Email to the Campus Web Administrator requesting a new Center node under `/center/C/Sustainable-Development-Cell` (or request CMS editor credentials if the shell page already exists).
2. **Link to Parent "Centres & Cells" Directory:**
   * Provide a **Thumbnail Image** (`400x260 px`, JPG/WebP) and a **50-word Short Summary** to be displayed on the main `/centres` directory card.

### Phase 2: Prepare the Digital Asset Folder
Create a structured Google Drive folder to hand over to the Web Team (or upload via the CMS Media Manager):
```text
SDG_Cell_Website_Assets/
├── 01_Banners/
│   ├── hero_banner_desktop.jpg       (1920 x 450 px, < 300 KB)
│   └── center_card_thumbnail.jpg     (400 x 260 px, < 100 KB)
├── 02_SDG_Icons/
│   └── E_WEB_01.png to E_WEB_17.png  (Official UN SDG Square Icons, 300 x 300 px)
├── 03_Documents_PDFs/
│   ├── Sustainable_Investment_Policy.pdf
│   ├── Sustainable_Purchasing_Policy.pdf
│   ├── SDG_Annual_Report_2025_26.pdf
│   ├── Green_Soil_Water_Audit_Report.pdf
│   └── SDG_Goal_01_Report.pdf ... SDG_Goal_17_Report.pdf
├── 04_Team_Photos/
│   ├── faculty_coordinator_name.jpg  (400 x 400 px, formal portrait)
│   └── student_leads.jpg
└── 05_Photo_Gallery/
    ├── Event_01_Folder/              (3 to 5 high-res horizontal photos per event, 1200 x 800 px)
    └── Event_02_Folder/
```

---

## 3. Left Sidebar Navigation Menu Specification

Configure the following exact menu tree in the CMS Sidebar Builder so it matches the university's center navigation standard:

| Menu Order | Primary Tab Name | Sub-Menu / Dropdown Items | Content Type |
| :--- | :--- | :--- | :--- |
| **1** | **Overview** *(Default Active)* | *None* | Rich Text, Quick Links, 17 SDGs Grid, Vision, Mission, Objectives, Core Values |
| **2** | **Our Team / Committees** | • Advisory Board<br>• Faculty Coordinators<br>• Student Office Bearers | Profile Cards / Structured HTML Table |
| **3** | **Flagship Events** | *None* | Event Highlights (e.g., Sustainability Week, Greenovation Bootcamp) |
| **4** | **Initiatives** | • Campus Sustainability<br>• Community Outreach<br>• Research & Literacy Survey | Rich Text + Project Showcases |
| **5** | **Activities & Publications** | • Newsletter<br>• Posters<br>• Reports & Audits<br>• General Activities | PDF Document Links & Poster Grids |
| **6** | **Events** | • Upcoming Events<br>• Completed Events | Dynamic CMS Event Feed |
| **7** | **Contact Us** | *None* | Office Location, Official Email ID, Social Media Links |

---

## 4. Ready-to-Upload Content for Each Section

Copy and paste the sections below directly into the CMS editor or provide them to the Web Team.

### 4.1. Short Summary (For the Main `/centres` Directory Page)
> **Sustainable Development Cell (SDG)**  
> The Sustainable Development Goals (SDG) Cell at CHRIST (Deemed to be University) is a vibrant, student-driven and faculty-mentored platform dedicated to fostering awareness, action, and innovation aligned with the United Nations' 17 Sustainable Development Goals. By integrating sustainability into academics, research, and campus life, the Cell empowers students to become ethical leaders and change-makers driving meaningful impact for a just and sustainable future.

---

### 4.2. Tab 1: Overview (Main Landing Content)

#### A. Welcome & Introduction
Welcome to the **SDG Cell of CHRIST (Deemed to be University)**, where passion meets purpose in the pursuit of a sustainable world. We are a dynamic hub dedicated to driving awareness, action, and innovation aligned with the United Nations' Sustainable Development Goals (SDGs). Through research projects, sustainability literacy initiatives, seminars, and community outreach, the Cell cultivates a culture of responsibility and collaboration to address pressing regional, national, and global challenges.

Join us on a journey of positive impact as we collaboratively work towards a brighter, greener, and more equitable future for all.

#### B. Key Portals & Policy Repositories (Quick Links Block)
Configure these as hyperlinked buttons or bold callout links at the top of the Overview page:
* [Sustainability Literacy Survey](#) *(Link to Google Form / Survey Portal)*
* [Research Projects Aligned with SDGs](#) *(Link to Research Repository PDF/Page)*
* **Policies:**
  * [Sustainable Investment Policy (PDF)](#)
  * [Sustainable Purchasing Policy (PDF)](#)
* **Audits & Annual Reports:**
  * [Overall SDG Annual Report (PDF)](#)
  * [Report of Green, Soil & Water Audits (PDF)](#)

#### C. UNAI SDG Hub Chair Spotlight
**UNAI SDG Hub Chair (2025–2027 Cohort):**  
CHRIST (Deemed to be University) is privileged to be appointed as the **SDG Hub 5 Chair** by the **United Nations Academic Impact (UNAI)** for the 2025–2027 cohort, reaffirming our commitment to fostering gender equality through education, research, and community engagement. Sustainability and inclusivity are embedded in our curricula, encouraging students to engage in hands-on research and development in green technologies, social entrepreneurship, and policy reforms.

#### D. The 17 Sustainable Development Goals (Interactive Links / Accordion)
Each goal below should link to a dedicated PDF report or sub-page detailing the campus's specific initiatives under that goal:
1. **SDG Goal 1:** No Poverty
2. **SDG Goal 2:** Zero Hunger
3. **SDG Goal 3:** Good Health and Well-Being
4. **SDG Goal 4:** Quality Education
5. **SDG Goal 5:** Gender Equality
6. **SDG Goal 6:** Clean Water and Sanitation
7. **SDG Goal 7:** Affordable and Clean Energy
8. **SDG Goal 8:** Decent Work and Economic Growth
9. **SDG Goal 9:** Industry, Innovation and Infrastructure
10. **SDG Goal 10:** Reduced Inequalities
11. **SDG Goal 11:** Sustainable Cities and Communities
12. **SDG Goal 12:** Responsible Consumption and Production
13. **SDG Goal 13:** Climate Action
14. **SDG Goal 14:** Life Below Water
15. **SDG Goal 15:** Life on Land
16. **SDG Goal 16:** Peace, Justice and Strong Institutions
17. **SDG Goal 17:** Partnerships for the Goals

#### E. Vision & Mission
* **Vision:**  
  *"Empowering Tomorrow: A beacon of equity, social responsibility, and environmental harmony."*
* **Mission:**  
  CHRIST (Deemed to be University) is committed to addressing regional, national, and global problems by fostering a culture of sustainability in teaching, learning, research, partnerships, community engagement, and campus operations.

#### F. Core Objectives
1. **Ignite Awareness:** Foster sustainability literacy and promote knowledge of the SDGs through innovative campaigns, workshops, exhibitions, and student-led talks.
2. **Unite for Impact:** Build strong partnerships across academia, industries, and local communities to drive collaborative, SDG-focused projects across campuses.
3. **Sustainable Innovation:** Encourage interdisciplinary research, creative problem-solving, and entrepreneurial incubators that provide scalable solutions to global challenges.
4. **Promote Change:** Advocate for institutional policies and practices that accelerate SDG advancement both locally and globally.
5. **Direct Action:** Undertake immediate, measurable grassroots initiatives such as zero-waste drives, afforestation, clean-ups, and renewable energy adoption.
6. **Transparent Progress:** Track, document, and publish annual reports and audit metrics to ensure accountability and inspire wider participation.
7. **Empower Change-Makers:** Equip students and stakeholders with leadership training and mentorship to act as ethical sustainability champions.
8. **Fuel Research Insights:** Promote academic investigation into long-term ecological and social fixes while disseminating actionable findings.
9. **Skills for Impact:** Integrate practical sustainability competencies into student learning and co-curricular programming.
10. **Empower Tomorrow:** Ensure every member of the university community has the tools and platform to contribute to a sustainable future.

#### G. Core Values
1. **Sustainability:** Advancing the welfare of current and future generations through mindful resource stewardship.
2. **Cooperation:** Working collaboratively across all stakeholders to accomplish shared SDG objectives.
3. **Inclusivity:** Ensuring every member of the college community can actively participate in SDG projects, irrespective of background.
4. **Innovation:** Applying original ideas and progressive thinking to solve complex sustainability challenges.
5. **Responsibility:** Taking ownership of institutional and individual actions and their environmental impact.
6. **Transparency:** Maintaining open reporting, honest metrics, and regular stakeholder updates.
7. **Empowerment:** Providing students and faculty with the knowledge and tools needed to drive real change.
8. **Accountability:** Holding ourselves to measurable sustainability targets and audit standards.
9. **Impact:** Prioritizing observable, quantifiable results over symbolic gestures.
10. **Ethical Leadership:** Guiding decisions through the lens of social justice and ecological integrity.
11. **Constant Learning:** Adapting to evolving climate science, global policies, and sustainability best practices.
12. **Community Engagement:** Partnering with local and rural communities to co-create grassroots solutions.

---

### 4.3. Tab 2: Our Team / Committees Template
Populate this table in the `Our Team` / `Committees` tab:

| Name | Designation / Role in SDG Cell | Department / School | Official Email ID |
| :--- | :--- | :--- | :--- |
| **Dr. [Name]** | Director / Dean & Patron | Administration | `[email]@christuniversity.in` |
| **Dr. [Name]** | Faculty Coordinator — SDG Cell | School of [Name] | `[email]@christuniversity.in` |
| **Prof. [Name]** | Co-Coordinator — SDG Cell | School of [Name] | `[email]@christuniversity.in` |
| **[Student Name]** | Student President / Secretary | [Programme & Year] | `[email]@...(optional)` |
| **[Student Name]** | Head — Research & Documentation | [Programme & Year] | `[email]@...(optional)` |
| **[Student Name]** | Head — Events & Outreach | [Programme & Year] | `[email]@...(optional)` |

---

### 4.4. Tab 7: Contact Us Template
```text
Sustainable Development Goals (SDG) Cell
CHRIST (Deemed to be University)
[Campus Name & Block/Room Number, e.g., Central Block / Academic Block II]
[Full Campus Address]

Phone: +91 [Campus Tel Number] (Ext: [XXXX])
Official Email: sdgcell@[campus.]christuniversity.in
Instagram / LinkedIn: @sdgcell_christuniversity
```

---

### 4.5. Photo Gallery Naming Convention (Bottom of Page)
The CHRIST University CMS automatically generates the bottom Photo Gallery carousel from uploaded event albums. **Crucial Rule:** Every album title must follow the exact pipe-separated (`|`) convention used across the university website:
* **Format:** `[Event Name / Activity Title] | [DD Month YYYY] | [Campus Name]`
* **Examples:**
  * `Sustainability Week Inauguration - SDG Cell | 12 February 2026 | Pune Lavasa Campus`
  * `Greenovation Bootcamp & Ideathon | 09 September 2026 | Bangalore Central Campus`
  * `UN World Youth Skills Day Workshop | 15 July 2026 | Bannerghatta Road Campus`

---

## 5. Ready-to-Paste HTML/CSS Snippet for the CMS Editor

If your Web Administrator gives you access to the **CMS Source Code (`<>` HTML View)** inside the `Overview` tab, you can paste the self-contained HTML/CSS block below. It uses CHRIST University's official Navy Blue (`#002147`), Gold (`#cfa846`), and Sustainability Green (`#2e7d32`) styling, along with an interactive 17-SDG grid and clean policy cards.

```html
<!-- BEGIN CHRIST UNIVERSITY SDG CELL CUSTOM CMS BLOCK -->
<style>
  .cu-sdg-wrapper {
    font-family: 'Open Sans', 'Segoe UI', Roboto, sans-serif;
    color: #333333;
    line-height: 1.7;
  }
  .cu-sdg-intro {
    background: linear-gradient(135deg, #f4f9f5 0%, #e8f5e9 100%);
    border-left: 5px solid #2e7d32;
    padding: 20px 24px;
    border-radius: 4px;
    margin-bottom: 28px;
  }
  .cu-sdg-intro h3 {
    color: #002147;
    margin-top: 0;
    margin-bottom: 10px;
    font-size: 1.35rem;
    font-weight: 700;
  }
  /* Quick Links & Policies Grid */
  .cu-sdg-quicklinks {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 14px;
    margin-bottom: 32px;
  }
  .cu-sdg-card-link {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #ffffff;
    border: 1px solid #dce1e7;
    border-top: 3px solid #002147;
    padding: 14px 18px;
    border-radius: 4px;
    text-decoration: none !important;
    color: #002147 !important;
    font-weight: 600;
    font-size: 0.92rem;
    transition: all 0.2s ease;
    box-shadow: 0 2px 4px rgba(0,0,0,0.04);
  }
  .cu-sdg-card-link:hover {
    background: #002147;
    color: #ffffff !important;
    transform: translateY(-2px);
  }
  /* Vision & Mission Boxes */
  .cu-sdg-vm-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 20px;
    margin: 30px 0;
  }
  .cu-sdg-vm-box {
    background: #002147;
    color: #ffffff;
    padding: 24px;
    border-radius: 6px;
    border-bottom: 4px solid #cfa846;
  }
  .cu-sdg-vm-box h4 {
    color: #cfa846;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 0;
    margin-bottom: 10px;
    font-size: 1.1rem;
  }
  .cu-sdg-vm-box p {
    margin: 0;
    font-size: 0.95rem;
    color: #f0f4f8;
  }
  /* 17 SDG Badges Grid */
  .cu-sdg-section-title {
    color: #002147;
    font-size: 1.25rem;
    font-weight: 700;
    border-bottom: 2px solid #cfa846;
    padding-bottom: 8px;
    margin: 32px 0 18px 0;
  }
  .cu-sdg-goals-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(195px, 1fr));
    gap: 10px;
    margin-bottom: 32px;
  }
  .cu-sdg-badge {
    display: block;
    padding: 12px 14px;
    color: #ffffff !important;
    text-decoration: none !important;
    font-weight: 600;
    font-size: 0.85rem;
    border-radius: 4px;
    transition: opacity 0.2s ease, transform 0.2s ease;
  }
  .cu-sdg-badge:hover {
    opacity: 0.92;
    transform: scale(1.02);
  }
  /* Official UN SDG Hex Colors */
  .sdg-1  { background-color: #E5243B; }
  .sdg-2  { background-color: #DDA63A; }
  .sdg-3  { background-color: #4C9F38; }
  .sdg-4  { background-color: #C5192D; }
  .sdg-5  { background-color: #FF3A21; }
  .sdg-6  { background-color: #26BDE2; }
  .sdg-7  { background-color: #FCC30B; color: #1a1a1a !important; }
  .sdg-8  { background-color: #A21942; }
  .sdg-9  { background-color: #FD6925; }
  .sdg-10 { background-color: #DD1367; }
  .sdg-11 { background-color: #FD9D24; }
  .sdg-12 { background-color: #BF8B2E; }
  .sdg-13 { background-color: #3F7E44; }
  .sdg-14 { background-color: #0A97D9; }
  .sdg-15 { background-color: #56C02B; }
  .sdg-16 { background-color: #00689D; }
  .sdg-17 { background-color: #19486A; }

  /* Two-Column Objectives & Values */
  .cu-sdg-list-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 16px;
  }
  .cu-sdg-list-item {
    background: #f9fafb;
    border: 1px solid #e5e7eb;
    padding: 14px 16px;
    border-radius: 4px;
    font-size: 0.92rem;
  }
  .cu-sdg-list-item strong {
    color: #002147;
    display: block;
    margin-bottom: 4px;
  }
</style>

<div class="cu-sdg-wrapper">
  <!-- Welcome Box -->
  <div class="cu-sdg-intro">
    <h3>Welcome to the Sustainable Development Goals (SDG) Cell</h3>
    <p>
      Welcome to the SDG Cell of <strong>CHRIST (Deemed to be University)</strong>, where passion meets purpose in the pursuit of a sustainable world. We are a dynamic student- and faculty-driven hub dedicated to driving awareness, action, and innovation aligned with the United Nations' 17 Sustainable Development Goals (SDGs). By integrating sustainability into academics, research, and campus life, the Cell empowers students to become ethical leaders and change-makers.
    </p>
  </div>

  <!-- Quick Links & Policy Documents -->
  <h4 class="cu-sdg-section-title">Key Initiatives, Audits & Policies</h4>
  <div class="cu-sdg-quicklinks">
    <a href="#" class="cu-sdg-card-link"><span>Sustainability Literacy Survey</span> <span>&rarr;</span></a>
    <a href="#" class="cu-sdg-card-link"><span>SDG Aligned Research Projects</span> <span>&rarr;</span></a>
    <a href="#" class="cu-sdg-card-link"><span>Sustainable Investment Policy</span> <span>&rarr;</span></a>
    <a href="#" class="cu-sdg-card-link"><span>Sustainable Purchasing Policy</span> <span>&rarr;</span></a>
    <a href="#" class="cu-sdg-card-link"><span>Overall SDG Annual Report</span> <span>&rarr;</span></a>
    <a href="#" class="cu-sdg-card-link"><span>Green, Soil & Water Audit Report</span> <span>&rarr;</span></a>
  </div>

  <!-- Vision & Mission -->
  <div class="cu-sdg-vm-grid">
    <div class="cu-sdg-vm-box">
      <h4>Our Vision</h4>
      <p>"Empowering Tomorrow: A beacon of equity, social responsibility, and environmental harmony."</p>
    </div>
    <div class="cu-sdg-vm-box">
      <h4>Our Mission</h4>
      <p>CHRIST (Deemed to be University) is committed to addressing regional, national, and global problems by fostering a culture of sustainability in teaching, learning, research, partnerships, and community engagement.</p>
    </div>
  </div>

  <!-- 17 SDG Goals Matrix -->
  <h4 class="cu-sdg-section-title">Explore Our Impact Across the 17 UN SDGs</h4>
  <div class="cu-sdg-goals-grid">
    <a href="#" class="cu-sdg-badge sdg-1">Goal 1: No Poverty</a>
    <a href="#" class="cu-sdg-badge sdg-2">Goal 2: Zero Hunger</a>
    <a href="#" class="cu-sdg-badge sdg-3">Goal 3: Good Health & Well-Being</a>
    <a href="#" class="cu-sdg-badge sdg-4">Goal 4: Quality Education</a>
    <a href="#" class="cu-sdg-badge sdg-5">Goal 5: Gender Equality</a>
    <a href="#" class="cu-sdg-badge sdg-6">Goal 6: Clean Water & Sanitation</a>
    <a href="#" class="cu-sdg-badge sdg-7">Goal 7: Affordable & Clean Energy</a>
    <a href="#" class="cu-sdg-badge sdg-8">Goal 8: Decent Work & Growth</a>
    <a href="#" class="cu-sdg-badge sdg-9">Goal 9: Industry & Innovation</a>
    <a href="#" class="cu-sdg-badge sdg-10">Goal 10: Reduced Inequalities</a>
    <a href="#" class="cu-sdg-badge sdg-11">Goal 11: Sustainable Cities</a>
    <a href="#" class="cu-sdg-badge sdg-12">Goal 12: Responsible Consumption</a>
    <a href="#" class="cu-sdg-badge sdg-13">Goal 13: Climate Action</a>
    <a href="#" class="cu-sdg-badge sdg-14">Goal 14: Life Below Water</a>
    <a href="#" class="cu-sdg-badge sdg-15">Goal 15: Life on Land</a>
    <a href="#" class="cu-sdg-badge sdg-16">Goal 16: Peace & Justice</a>
    <a href="#" class="cu-sdg-badge sdg-17">Goal 17: Partnerships for Goals</a>
  </div>

  <!-- Objectives -->
  <h4 class="cu-sdg-section-title">Core Objectives</h4>
  <div class="cu-sdg-list-grid">
    <div class="cu-sdg-list-item">
      <strong>1. Ignite Awareness</strong>
      Foster sustainability literacy and promote knowledge of the SDGs through innovative campaigns, workshops, and exhibitions.
    </div>
    <div class="cu-sdg-list-item">
      <strong>2. Unite for Impact</strong>
      Build strong partnerships across academia, industries, and communities to drive collaborative, SDG-focused projects.
    </div>
    <div class="cu-sdg-list-item">
      <strong>3. Empower Change-Makers</strong>
      Equip students and stakeholders with mentorship, leadership training, and tools to lead impactful sustainability initiatives.
    </div>
    <div class="cu-sdg-list-item">
      <strong>4. Sustainable Innovation</strong>
      Support interdisciplinary research and idea incubators that merge technology, business, and social innovation.
    </div>
    <div class="cu-sdg-list-item">
      <strong>5. Direct Grassroots Action</strong>
      Execute measurable campus and community drives including zero-waste campaigns, clean-ups, and green audits.
    </div>
    <div class="cu-sdg-list-item">
      <strong>6. Transparent Progress</strong>
      Track, document, and publish annual SDG progress reports and audit benchmarks to maintain accountability.
    </div>
  </div>
</div>
<!-- END CHRIST UNIVERSITY SDG CELL CUSTOM CMS BLOCK -->
```

---

## 6. Pre-Submission Checklist for the Faculty / Student Coordinator

Before sending the package to the CHRIST University IT / Web Team, verify that you have:
- [ ] Written approval from the **Campus Director / Dean / IQAC Coordinator** to publish/update the SDG Cell page.
- [ ] All PDF reports uploaded to the university server or Google Drive with proper public view permissions.
- [ ] The Hero Banner resized to `1920 x 450 px` without text cut-offs on mobile view.
- [ ] At least **4 past event photo albums** named strictly in the `[Event Title] | [DD Month YYYY] | [Campus Name]` format.
- [ ] Official `@christuniversity.in` email ID created for the Cell (e.g., `sdgcell@christuniversity.in` or campus equivalent) listed in the `Contact Us` tab.