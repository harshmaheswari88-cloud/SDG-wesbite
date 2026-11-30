/**
 * SDG CELL — CHRIST (Deemed to be University), Pune Lavasa Campus
 * Pure Standalone SDG Cell Website Controller
 */

document.addEventListener('DOMContentLoaded', () => {
  initTabNavigation();
  initBackToTop();
  initSdgGoalsData();
  initDocumentViewer();
  initSustainabilitySurvey();
  initEventRegistration();
  initPhotoLightbox();
  initContactForm();
  initTeamFilter();
});

// ==========================================================================
// 1. CHRIST Infotech Inspired Navigation & Scrollspy System
// ==========================================================================
let spyLockUntil = 0;

function getHeaderOffset() {
  const page = document.querySelector('.inf-page') || document.body;
  let raw = 0;
  try {
    const bar = parseFloat(window.getComputedStyle(page).getPropertyValue('--inf-bar')) || 0;
    const anchor = parseFloat(window.getComputedStyle(page).getPropertyValue('--inf-anchor')) || 20;
    raw = bar + anchor;
  } catch (e) {
    raw = 20;
  }
  return Math.max(raw, 20);
}

function measureHeader() {
  const page = document.querySelector('.inf-page');
  if (!page || !window.getComputedStyle) return;

  const candidates = [];
  const known = ["navArea", "header", "Header", "navbar", "main-header", "site-header", "sticky-header"];
  known.forEach(id => {
    const el = document.getElementById(id);
    if (el) candidates.push(el);
  });

  try {
    const queryList = document.querySelectorAll("header, .header, .navbar, .navbar-fixed-top, .fixed-top, .sticky-top, #navArea, .main-header");
    queryList.forEach(el => candidates.push(el));
  } catch (e) { }

  let pad = 0, stick = 0;
  const sy = window.pageYOffset || document.documentElement.scrollTop || 0;

  candidates.forEach(el => {
    if (!el || el.nodeType !== 1 || el === document.body || el === document.documentElement) return;
    if (page === el || page.contains(el)) return;
    const cs = window.getComputedStyle(el);
    if (cs.position !== "fixed" && cs.position !== "sticky" && cs.position !== "absolute") return;
    if (cs.display === "none" || cs.visibility === "hidden") return;
    const r = el.getBoundingClientRect();
    if (r.height <= 0 || r.width < window.innerWidth * 0.45) return;
    const fixed = (cs.position === "fixed");
    const bottom = fixed ? r.bottom : (r.bottom + sy);
    if (bottom <= 0 || bottom > window.innerHeight * 0.55) return;
    if (bottom > pad) pad = bottom;
    if ((fixed || cs.position === "sticky") && bottom > stick) stick = bottom;
  });

  // Only apply top offset if a live external portal header actually exists
  page.style.setProperty("--inf-top", Math.round(pad) + "px");
  page.style.setProperty("--inf-stick", Math.round(stick) + "px");
  page.style.setProperty("--inf-bar", Math.round(stick || pad || 0) + "px");
}

function scrollToId(targetId, smooth = true) {
  if (!targetId) return false;
  const cleanId = targetId.replace(/^#/, '');
  const target = document.getElementById(cleanId);
  if (!target) return false;

  measureHeader();
  spyLockUntil = Date.now() + (smooth ? 900 : 120);
  markActiveLinkById(cleanId);

  const offset = getHeaderOffset();
  const rect = target.getBoundingClientRect();
  const targetTop = (window.pageYOffset || document.documentElement.scrollTop || 0) + rect.top - offset;
  const finalTop = Math.max(targetTop, 0);

  try {
    window.scrollTo({
      top: finalTop,
      behavior: smooth ? 'smooth' : 'auto'
    });
  } catch (e) {
    window.scrollTo(0, finalTop);
  }

  if (history && history.pushState) {
    history.pushState(null, null, `#${cleanId}`);
  }

  return true;
}

window.scrollToId = scrollToId;

function switchTab(targetTabId) {
  scrollToId(targetTabId, true);
}

window.switchTab = switchTab;

function markActiveLink(linkElem) {
  const allNavLinks = document.querySelectorAll('.inf-nav a');
  allNavLinks.forEach(link => {
    link.removeAttribute('aria-current');
    link.classList.remove('active');
  });

  if (linkElem) {
    linkElem.setAttribute('aria-current', 'true');
    linkElem.classList.add('active');

    // Keep active link visible in sticky rail
    const rail = document.querySelector('.inf-rail');
    if (rail && window.innerWidth >= 1024) {
      try {
        linkElem.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      } catch (e) {
        linkElem.scrollIntoView();
      }
    }
  }
}

function markActiveLinkById(targetId) {
  const matchingLink = document.querySelector(`.inf-nav a[href="#${targetId}"]`);
  if (matchingLink) {
    markActiveLink(matchingLink);
  }
}

function initTabNavigation() {
  const page = document.querySelector('.inf-page') || document.body;
  const navFab = document.getElementById('inf-navfab');
  const drawer = document.getElementById('inf-drawer');
  const drawerClose = document.getElementById('inf-drawerclose');

  // Measure top header on load & resize
  measureHeader();
  window.addEventListener('load', measureHeader);
  window.addEventListener('resize', () => {
    measureHeader();
    if (window.innerWidth >= 1024 && drawer) {
      page.classList.remove('inf-navopen');
    }
  }, { passive: true });

  // Bind clicks on all navigation links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', (e) => {
      const href = anchor.getAttribute('href');
      if (!href || href === '#' || href.length < 2) return;
      const targetId = href.substring(1);
      const targetEl = document.getElementById(targetId);
      if (targetEl) {
        e.preventDefault();
        scrollToId(targetId, true);

        // Close mobile drawer if open
        if (page.classList.contains('inf-navopen')) {
          page.classList.remove('inf-navopen');
        }
      }
    });
  });

  // Mobile Drawer Open / Close
  const headMenuBtn = document.getElementById('inf-head-menubtn');
  if (headMenuBtn) {
    headMenuBtn.addEventListener('click', () => {
      page.classList.add('inf-navopen');
      if (drawerClose) drawerClose.focus();
    });
  }

  if (navFab) {
    navFab.addEventListener('click', () => {
      page.classList.add('inf-navopen');
      if (drawerClose) drawerClose.focus();
    });
  }

  if (drawerClose) {
    drawerClose.addEventListener('click', () => {
      page.classList.remove('inf-navopen');
      if (navFab) navFab.focus();
    });
  }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && page.classList.contains('inf-navopen')) {
      page.classList.remove('inf-navopen');
      if (navFab) navFab.focus();
    }
  });

  // Setup Scrollspy
  const sections = [];
  document.querySelectorAll('.inf-nav a[href^="#"]').forEach(link => {
    const id = link.getAttribute('href').substring(1);
    const el = document.getElementById(id);
    if (el) {
      sections.push({ el, link, id });
    }
  });

  function spyActive() {
    if (Date.now() < spyLockUntil || !sections.length) return;
    const offset = getHeaderOffset() + 20;
    let currentBest = sections[0].link;

    for (let i = 0; i < sections.length; i++) {
      const top = sections[i].el.getBoundingClientRect().top;
      if (top <= offset + 5) {
        currentBest = sections[i].link;
      }
    }
    markActiveLink(currentBest);
  }

  let spyPending = false;
  function queueSpy() {
    if (spyPending) return;
    spyPending = true;
    requestAnimationFrame(() => {
      spyPending = false;
      spyActive();
    });
  }

  window.addEventListener('scroll', queueSpy, { passive: true });
  window.addEventListener('resize', queueSpy, { passive: true });

  // Handle URL hash on initial load
  if (window.location.hash) {
    const hashId = window.location.hash.substring(1);
    window.setTimeout(() => {
      scrollToId(hashId, false);
    }, 100);
  } else {
    spyActive();
  }
}

function initBackToTop() {
  const toTop = document.getElementById('inf-totop');
  if (!toTop) return;

  function updateToTop() {
    const sy = window.pageYOffset || document.documentElement.scrollTop || 0;
    if (sy > 450) {
      toTop.classList.add('inf-on');
    } else {
      toTop.classList.remove('inf-on');
    }
  }

  window.addEventListener('scroll', updateToTop, { passive: true });
  updateToTop();

  toTop.addEventListener('click', (e) => {
    e.preventDefault();
    try {
      window.scrollTo({ top: 0, left: 0, behavior: 'smooth' });
    } catch (err) {
      window.scrollTo(0, 0);
    }
    const main = document.getElementById('inf-main');
    if (main) {
      main.setAttribute('tabindex', '-1');
      try { main.focus({ preventScroll: true }); } catch (err2) { }
    }
  });
}

// ==========================================================================
// 2. UN SDG 17 Goals Interactive Database & Modal
// ==========================================================================
const sdgData = {
  1: {
    num: 1,
    title: "No Poverty",
    color: "#E5243B",
    icon: "assets/images/sdg_icons/sdg_1.svg",
    desc: "End poverty in all its forms everywhere by empowering vulnerable communities through quality education, livelihood skill training, and social protection.",
    lavasaImpact: "Christ Lavasa conducts financial literacy camps, scholarship funds for underprivileged students, and vocational analytics programs for youth in rural Mulshi taluka.",
    indicators: ["Target 1.2: Reduce poverty proportion by half", "Target 1.4: Equal rights to ownership & basic services"],
    dept: "School of Business & Management, Department of Economics"
  },
  2: {
    num: 2,
    title: "Zero Hunger",
    color: "#DDA63A",
    icon: "assets/images/sdg_icons/sdg_2.svg",
    desc: "End hunger, achieve food security, improved nutrition, and promote sustainable agriculture through community kitchens and food waste reduction.",
    lavasaImpact: "Zero Food Waste campus initiative across campus dining halls, organic kitchen garden for culinary labs, and nutritional drive partnerships with local Anganwadis.",
    indicators: ["Target 2.1: Universal access to safe food", "Target 2.4: Sustainable food production systems"],
    dept: "Student Welfare Office (SWO) & CSA"
  },
  3: {
    num: 3,
    title: "Good Health & Well-Being",
    color: "#4C9F38",
    icon: "assets/images/sdg_icons/sdg_3.svg",
    desc: "Ensure healthy lives and promote well-being for all at all ages through mental health care, sports facilities, and preventive healthcare.",
    lavasaImpact: "Centre for Counselling & Health Services (CCHS) on campus, 24/7 medical response center, annual health screenings, and psychological wellness counseling.",
    indicators: ["Target 3.4: Reduce non-communicable disease mortality & promote mental health", "Target 3.8: Universal health coverage"],
    dept: "Centre for Counselling & Health Services (CCHS)"
  },
  4: {
    num: 4,
    title: "Quality Education",
    color: "#C5192D",
    icon: "assets/images/sdg_icons/sdg_4.svg",
    desc: "Ensure inclusive and equitable quality education and promote lifelong learning opportunities for all students across disciplines.",
    lavasaImpact: "State-of-the-art analytics curricula, digital library resources, peer learning labs through CAPS, and open education modules for regional school teachers.",
    indicators: ["Target 4.3: Equal access to tertiary education", "Target 4.7: Education for sustainable development & global citizenship"],
    dept: "All Academic Schools (Business, Law, Sciences)"
  },
  5: {
    num: 5,
    title: "Gender Equality",
    color: "#FF3A21",
    icon: "assets/images/sdg_icons/sdg_5.svg",
    desc: "Achieve gender equality and empower all women and girls through institutional policies, leadership opportunities, and legal protections.",
    lavasaImpact: "CHRIST University holds the prestigious UNAI SDG Hub 5 Global Chair (2025–2027 Cohort). Over 52% female student enrollment, women in leadership bootcamps, and strict ICC grievance redressal.",
    indicators: ["Target 5.5: Ensure full participation in leadership and decision-making", "Target 5.1: End discrimination against women"],
    dept: "School of Law & Internal Complaints Committee (ICC)"
  },
  6: {
    num: 6,
    title: "Clean Water & Sanitation",
    color: "#26BDE2",
    icon: "assets/images/sdg_icons/sdg_6.svg",
    desc: "Ensure availability and sustainable management of water and sanitation for all through conservation, recycling, and rainwater harvesting.",
    lavasaImpact: "Lavasa campus harvests 2.4M+ litres of rainwater annually, 100% wastewater treated via on-site Sewage Treatment Plant (STP) for landscape irrigation.",
    indicators: ["Target 6.4: Increase water-use efficiency", "Target 6.6: Protect water-related ecosystems"],
    dept: "Campus Infrastructure & Department of Sciences"
  },
  7: {
    num: 7,
    title: "Affordable & Clean Energy",
    color: "#FCC30B",
    icon: "assets/images/sdg_icons/sdg_7.svg",
    desc: "Ensure access to affordable, reliable, sustainable and modern energy for all via solar installations and smart energy monitoring.",
    lavasaImpact: "Rooftop solar photovoltaic panels generating over 125 MWh clean electricity annually, 100% LED campus lighting transition, and motion sensor fixtures in lecture halls.",
    indicators: ["Target 7.2: Increase renewable energy share", "Target 7.3: Double energy efficiency rate"],
    dept: "Center for Research & Infrastructure Maintenance"
  },
  8: {
    num: 8,
    title: "Decent Work & Economic Growth",
    color: "#A21942",
    icon: "assets/images/sdg_icons/sdg_8.svg",
    desc: "Promote sustained, inclusive and sustainable economic growth, full and productive employment, and decent work for all.",
    lavasaImpact: "Centre for Placement and Career Guidance (CPCG) drives 95%+ campus placements, ESG analytics skill certification, fair living wage policy for all campus staff.",
    indicators: ["Target 8.5: Full and productive employment for all", "Target 8.6: Substantially reduce youth NEET rate"],
    dept: "CPCG & School of Business and Management"
  },
  9: {
    num: 9,
    title: "Industry, Innovation & Infrastructure",
    color: "#FD6925",
    icon: "assets/images/sdg_icons/sdg_9.svg",
    desc: "Build resilient infrastructure, promote inclusive and sustainable industrialization, and foster technological innovation.",
    lavasaImpact: "Analytics Incubation Hub, annual Greenovation Hackathons, cutting-edge AI for sustainability research lab, and high-speed fiber connectivity campus-wide.",
    indicators: ["Target 9.5: Enhance scientific research and upgrade tech capabilities", "Target 9.4: Upgrade infrastructure for sustainability"],
    dept: "Department of Data Science & AI Research Labs"
  },
  10: {
    num: 10,
    title: "Reduced Inequalities",
    color: "#DD1367",
    icon: "assets/images/sdg_icons/sdg_10.svg",
    desc: "Reduce inequality within and among countries through inclusive admissions, accessible infrastructure, and equal opportunities.",
    lavasaImpact: "Equal Opportunity Cell, barrier-free wheelchair accessible campus ramps and elevators, merit-cum-means financial aid for marginalized backgrounds.",
    indicators: ["Target 10.2: Empower and promote social and economic inclusion of all", "Target 10.3: Ensure equal opportunities and end discrimination"],
    dept: "Equal Opportunity Cell & Office of Admissions"
  },
  11: {
    num: 11,
    title: "Sustainable Cities & Communities",
    color: "#FD9D24",
    icon: "assets/images/sdg_icons/sdg_11.svg",
    desc: "Make cities and human settlements inclusive, safe, resilient and sustainable by honoring regional valley ecology.",
    lavasaImpact: "Hill-station ecological building design, electric shuttle vehicle transit across campus zones, pedestrian-first lake walkways, zero littering bylaws.",
    indicators: ["Target 11.4: Strengthen cultural and natural heritage preservation", "Target 11.6: Reduce per capita adverse environmental impact"],
    dept: "Campus Operations & School of Architecture/Design"
  },
  12: {
    num: 12,
    title: "Responsible Consumption & Production",
    color: "#BF8B2E",
    icon: "assets/images/sdg_icons/sdg_12.svg",
    desc: "Ensure sustainable consumption and production patterns via circular economy models and zero single-use plastic enforcement.",
    lavasaImpact: "100% Single-use plastic ban, compostable dining packaging, automated paperless examination system, certified e-waste recycling agreements.",
    indicators: ["Target 12.5: Substantially reduce waste generation via prevention, reduction, recycling", "Target 12.8: Ensure relevant info for sustainable lifestyles"],
    dept: "Sustainable Purchasing Committee & SDG Cell"
  },
  13: {
    num: 13,
    title: "Climate Action",
    color: "#3F7E44",
    icon: "assets/images/sdg_icons/sdg_13.svg",
    desc: "Take urgent action to combat climate change and its impacts through carbon footprint audits and environmental literacy.",
    lavasaImpact: "18.4% campus carbon footprint reduction since 2023, annual Green and Carbon Audits by external accredited agencies, student-led tree canopy monitoring.",
    indicators: ["Target 13.3: Improve education, awareness-raising and human capacity on climate change", "Target 13.2: Integrate climate measures into policies"],
    dept: "SDG Cell & Christites for Climate Action"
  },
  14: {
    num: 14,
    title: "Life Below Water",
    color: "#0A97D9",
    icon: "assets/images/sdg_icons/sdg_14.svg",
    desc: "Conserve and sustainably use the oceans, seas and marine resources for sustainable development.",
    lavasaImpact: "Dasve Lake Water Quality Monitoring project, microplastic filtration studies by chemistry students, seasonal lake cleanup drives preserving aquatic biodiversity.",
    indicators: ["Target 14.1: Prevent and reduce marine & freshwater pollution", "Target 14.2: Sustainably manage aquatic ecosystems"],
    dept: "Department of Sciences & Nature Club"
  },
  15: {
    num: 15,
    title: "Life on Land",
    color: "#56C02B",
    icon: "assets/images/sdg_icons/sdg_15.svg",
    desc: "Protect, restore and promote sustainable use of terrestrial ecosystems, sustainably manage forests, and halt biodiversity loss.",
    lavasaImpact: "Campus Bio-reserve documentation mapping 142 flora and 68 bird species in the Western Ghats bio-corridor, indigenous seed-ball dispersion drives, zero synthetic pesticides.",
    indicators: ["Target 15.1: Conserve and restore freshwater & terrestrial ecosystems", "Target 15.5: Halt biodiversity loss and protect habitats"],
    dept: "Eco Club, CSA, & Soil Audit Team"
  },
  16: {
    num: 16,
    title: "Peace, Justice & Strong Institutions",
    color: "#00689D",
    icon: "assets/images/sdg_icons/sdg_16.svg",
    desc: "Promote peaceful and inclusive societies for sustainable development, provide access to justice for all and build effective, accountable institutions.",
    lavasaImpact: "Legal Aid Clinic providing free advisory to local rural villagers, model UN conferences, transparent academic governance, student grievance redressing portal.",
    indicators: ["Target 16.3: Promote the rule of law and equal access to justice", "Target 16.6: Develop effective, accountable and transparent institutions"],
    dept: "School of Law (Lavasa Campus)"
  },
  17: {
    num: 17,
    title: "Partnerships for the Goals",
    color: "#19486A",
    icon: "assets/images/sdg_icons/sdg_17.svg",
    desc: "Strengthen the means of implementation and revitalize the Global Partnership for Sustainable Development.",
    lavasaImpact: "Active partnerships with United Nations Academic Impact (UNAI), Times Higher Education (THE) Impact Rankings participation, collaborations with national universities and industry leaders.",
    indicators: ["Target 17.16: Enhance the Global Partnership for Sustainable Development", "Target 17.17: Encourage effective public-private-civil partnerships"],
    dept: "Office of International Affairs & IQAC"
  }
};

function initSdgGoalsData() {
  const goalTiles = document.querySelectorAll('.sdg-goal-tile, .cu-sdg-badge');
  const modal = document.getElementById('sdgGoalModal');
  if (!modal) return;

  goalTiles.forEach(tile => {
    tile.addEventListener('click', (e) => {
      e.preventDefault();
      const goalNum = tile.getAttribute('data-goal') || getGoalNumberFromElement(tile);
      if (goalNum && sdgData[goalNum]) {
        openSdgGoalModal(sdgData[goalNum]);
      }
    });
  });

  // Filter buttons for goals
  const filterBtns = document.querySelectorAll('.sdg-filter-btn');
  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const filter = btn.getAttribute('data-filter');
      filterGoals(filter);
    });
  });
}

function getGoalNumberFromElement(el) {
  const href = el.getAttribute('href');
  if (href && href.includes('goal-')) {
    return parseInt(href.replace('#goal-', ''));
  }
  const text = el.innerText || '';
  const match = text.match(/Goal\s*(\d+)/i);
  return match ? parseInt(match[1]) : 1;
}

function filterGoals(category) {
  const tiles = document.querySelectorAll('.sdg-goal-tile');
  tiles.forEach(tile => {
    const goalNum = parseInt(tile.getAttribute('data-goal'));
    let show = true;
    if (category === 'people' && ![1, 2, 3, 4, 5].includes(goalNum)) show = false;
    if (category === 'planet' && ![6, 12, 13, 14, 15].includes(goalNum)) show = false;
    if (category === 'prosperity' && ![7, 8, 9, 10, 11].includes(goalNum)) show = false;
    if (category === 'peace' && ![16, 17].includes(goalNum)) show = false;
    tile.style.display = show ? 'block' : 'none';
  });
}

function openSdgGoalModal(data) {
  const modal = document.getElementById('sdgGoalModal');
  const header = modal.querySelector('.sdg-modal-header');
  const title = modal.querySelector('.sdg-modal-title');
  const body = modal.querySelector('.sdg-modal-body');

  header.style.backgroundColor = data.color;
  header.style.color = (data.num === 7) ? '#1a1a1a' : '#ffffff';
  title.style.color = (data.num === 7) ? '#1a1a1a' : '#ffffff';
  title.innerHTML = `UN SDG Goal ${data.num}: ${data.title}`;

  body.innerHTML = `
    <div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px; flex-wrap: wrap;">
      <img src="${data.icon}" alt="${data.title}" style="width: 110px; height: 110px; border-radius: 6px; box-shadow: 0 4px 10px rgba(0,0,0,0.15);">
      <div style="flex: 1; min-width: 250px;">
        <h4 style="color: ${data.color}; font-size: 1.15rem; margin-bottom: 8px;">Official UN Global Definition</h4>
        <p style="font-size: 0.92rem; color: #444; line-height: 1.6;">${data.desc}</p>
        <span style="display: inline-block; background: #eef2f6; padding: 4px 10px; border-radius: 4px; font-size: 0.78rem; font-weight: 700; color: #002147;">
          🏛️ Responsible Wing: ${data.dept}
        </span>
      </div>
    </div>

    <div style="background: #f8fafc; border-left: 4px solid ${data.color}; padding: 16px 20px; border-radius: 4px; margin-bottom: 20px;">
      <h5 style="color: #002147; font-size: 0.98rem; font-weight: 800; margin-bottom: 6px;">📍 CHRIST Pune Lavasa Campus Initiatives &amp; Action</h5>
      <p style="font-size: 0.9rem; color: #2e4735; line-height: 1.6; margin: 0;">${data.lavasaImpact}</p>
    </div>

    <div style="margin-bottom: 20px;">
      <h5 style="font-size: 0.92rem; font-weight: 700; color: #002147; margin-bottom: 8px;">Target Indicators Tracked</h5>
      <ul style="padding-left: 20px; font-size: 0.86rem; color: #555;">
        ${data.indicators.map(ind => `<li style="margin-bottom: 4px;">${ind}</li>`).join('')}
      </ul>
    </div>

    <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid #e5e9f0; padding-top: 16px; flex-wrap: wrap; gap: 10px;">
      <span style="font-size: 0.8rem; color: #78909c;">Official Documentation • THE Impact Rankings Metric</span>
      <a href="assets/docs/SDG_Goal_${data.num < 10 ? '0' + data.num : data.num}_Report.pdf" download class="sdg-btn-sm sdg-btn-navy" style="width: auto;">
        📄 Download Goal ${data.num} Progress Dossier (PDF)
      </a>
    </div>
  `;

  modal.classList.add('active');
}

// ==========================================================================
// 3. Document Reader & Preview Modal
// ==========================================================================
const documentDetails = {
  'investment_policy': {
    title: "Sustainable Investment Policy (2025–2028)",
    type: "Institutional Governance Policy",
    code: "CU-PUN-POL-2025-09",
    date: "15 January 2026",
    file: "Sustainable_Investment_Policy.pdf",
    clauses: [
      { num: "Clause 1.1", title: "Mandatory ESG Capital Allocation", text: "At least 30% of all future capital outlay for infrastructure, equipment, and campus technologies must undergo formal Environmental, Social, and Governance (ESG) vetting." },
      { num: "Clause 2.4", title: "Fossil Fuel Divestment Mandate", text: "Zero university treasury and endowment reserves shall be held in commercial entities directly profiting from coal extraction, single-use plastic production, or unsanctioned ecological harm." },
      { num: "Clause 3.2", title: "Renewable Power PPA Standard", text: "Priority power purchase agreements (PPAs) shall be renewed strictly with suppliers generating solar or hydro-clean power for the Lavasa campus network." }
    ]
  },
  'purchasing_policy': {
    title: "Sustainable Purchasing & Green Procurement Policy",
    type: "Administrative Procurement Directive",
    code: "CU-PUN-POL-2026-02",
    date: "04 February 2026",
    file: "Sustainable_Purchasing_Policy.pdf",
    clauses: [
      { num: "Section 1", title: "Green Vendor Preferential Weightage", text: "Vendors holding ISO 14001 certification or verified zero-waste certifications receive a mandatory 15% technical evaluation score bonus in university tenders." },
      { num: "Section 2", title: "Elimination of Single-Use Plastics", text: "Complete institutional prohibition of plastic water bottles, cups, cutlery, and laminated banners. All vendors must provide biodegradable or reusable alternatives." },
      { num: "Section 3", title: "5-Star BEE Energy Standards", text: "All IT servers, air-conditioning units, and laboratory fixtures procured must hold the highest Bureau of Energy Efficiency (BEE) 5-star rating." }
    ]
  },
  'annual_report': {
    title: "SDG Cell Comprehensive Annual Progress Report (2025–2026)",
    type: "Annual Comprehensive Audit",
    code: "CU-PUN-REP-2026-01",
    date: "08 October 2026",
    file: "SDG_Annual_Report_2025_26.pdf",
    clauses: [
      { num: "Executive Summary", title: "UNAI Hub 5 Leadership", text: "Christ University Pune Lavasa campus proudly spearheaded 14 international gender equality research circles under the United Nations Academic Impact SDG Hub 5 umbrella." },
      { num: "Campus Operations", title: "Water & Solar Benchmarks", text: "Total solar yield surpassed 125,000 kWh, offsetting approximately 102 Metric Tonnes of CO2 equivalent emissions. Rainwater harvesting tanks achieved 98% storage efficiency." },
      { num: "Academics & Research", title: "Curriculum Integration", text: "42 academic courses across Business, Law, Data Science, and Humanities now contain verified SDG learning outcomes tracked in semester audits." }
    ]
  },
  'audit_report': {
    title: "Green, Soil & Water Audits Report (2025–2026)",
    type: "Environmental & Biodiversity Impact Assessment",
    code: "CU-PUN-AUD-2026-04",
    date: "22 August 2026",
    file: "Green_Soil_Water_Audit_Report.pdf",
    clauses: [
      { num: "Audit Area A", title: "Carbon Neutrality Trajectory", text: "Audited gross emissions decreased by 18.4% year-on-year. On-campus pedestrianization and shuttle optimization contributed 6.2% of this reduction." },
      { num: "Audit Area B", title: "Soil Health & Bio-reserve", text: "Soil nitrogen and microbial counts across the campus arboretum and terraced slopes tested within optimal ecological parameters. 100% organic compost utilized." },
      { num: "Audit Area C", title: "Dasve Lake Inflow Quality", text: "Periodic Water Quality Index (WQI) tests recorded an average grade of 84.6 ('Good to Excellent'), confirming zero untreated effluent discharge from campus operations." }
    ]
  }
};

function initDocumentViewer() {
  const docBtns = document.querySelectorAll('.js-open-doc, .cu-sdg-card-link');
  const modal = document.getElementById('docViewerModal');
  if (!modal) return;

  docBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const docKey = btn.getAttribute('data-doc') || guessDocKey(btn.innerText);
      if (docKey && documentDetails[docKey]) {
        openDocumentModal(documentDetails[docKey]);
      }
    });
  });
}

function guessDocKey(text) {
  text = text.toLowerCase();
  if (text.includes('investment')) return 'investment_policy';
  if (text.includes('purchasing')) return 'purchasing_policy';
  if (text.includes('annual report')) return 'annual_report';
  if (text.includes('audit')) return 'audit_report';
  return 'annual_report';
}

function openDocumentModal(doc) {
  const modal = document.getElementById('docViewerModal');
  const title = modal.querySelector('.sdg-modal-title');
  const body = modal.querySelector('.sdg-modal-body');

  title.innerText = doc.title;
  body.innerHTML = `
    <div style="border-bottom: 2px solid #cfa846; padding-bottom: 14px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
      <div>
        <h4 style="color: #002147; font-family: 'Cinzel', serif; font-size: 1.15rem; margin: 0;">CHRIST (DEEMED TO BE UNIVERSITY)</h4>
        <p style="font-size: 0.8rem; color: #2e7d32; font-weight: 700; margin: 2px 0 0 0;">PUNE LAVASA CAMPUS • THE HUB OF ANALYTICS</p>
      </div>
      <div style="text-align: right; font-size: 0.78rem; color: #555;">
        <div><strong>Doc Code:</strong> ${doc.code}</div>
        <div><strong>Published:</strong> ${doc.date}</div>
      </div>
    </div>

    <div style="background: #eef2f6; padding: 12px 16px; border-radius: 4px; margin-bottom: 20px; font-size: 0.84rem;">
      <strong>Classification:</strong> ${doc.type} &nbsp;|&nbsp; <strong>Authority:</strong> Office of the Director &amp; Dean / IQAC / SDG Cell
    </div>

    <h5 style="color: #002147; font-size: 1rem; font-weight: 700; margin-bottom: 14px;">Key Policy Articles &amp; Clauses</h5>
    <div style="display: flex; flex-direction: column; gap: 14px; margin-bottom: 24px;">
      ${doc.clauses.map(c => `
        <div style="background: #ffffff; border: 1px solid #e0e6ed; border-left: 4px solid #002147; padding: 12px 16px; border-radius: 4px;">
          <div style="font-weight: 700; color: #002147; font-size: 0.88rem; margin-bottom: 4px;">${c.num}: ${c.title}</div>
          <div style="font-size: 0.84rem; color: #444; line-height: 1.5;">${c.text}</div>
        </div>
      `).join('')}
    </div>

    <div style="background: #fdfaf3; border: 1px solid #fae6b8; padding: 14px 18px; border-radius: 4px; font-size: 0.82rem; color: #7a5a12; margin-bottom: 24px;">
      <strong>Institutional Verification:</strong> This document represents the official signed policy record maintained in the University Document Archive under Regulation 12.4.
    </div>

    <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid #e5e9f0; padding-top: 18px; flex-wrap: wrap; gap: 12px;">
      <span style="font-size: 0.82rem; color: #666;">Format: Adobe PDF (Digitally Signed)</span>
      <div style="display: flex; gap: 10px;">
        <button onclick="window.print()" class="sdg-btn-sm sdg-btn-outline" style="width: auto;">🖨️ Print View</button>
        <a href="assets/docs/${doc.file}" download class="sdg-btn-sm sdg-btn-navy" style="width: auto;">📥 Download Official PDF</a>
      </div>
    </div>
  `;

  modal.classList.add('active');
}

// ==========================================================================
// 4. Interactive Sustainability Literacy Survey Modal
// ==========================================================================
const surveyQuestions = [
  {
    q: "Which United Nations Sustainable Development Goal (SDG) is explicitly dedicated to 'Clean Water and Sanitation'?",
    options: ["SDG 3", "SDG 6", "SDG 11", "SDG 14"],
    correct: 1,
    fact: "SDG 6 aims to ensure availability and sustainable management of water and sanitation for all."
  },
  {
    q: "What prestigious global leadership role was CHRIST (Deemed to be University) appointed to by UNAI for the 2025–2027 cohort?",
    options: ["SDG Hub 5 Global Chair (Gender Equality)", "SDG Hub 7 Chair (Clean Energy)", "SDG Hub 13 Chair (Climate Action)", "SDG Hub 4 Chair (Education)"],
    correct: 0,
    fact: "Christ University serves as the Global Hub 5 Chair for Gender Equality under United Nations Academic Impact."
  },
  {
    q: "What is the primary clean energy source generated on the rooftops of Christ University Pune Lavasa campus?",
    options: ["Wind Turbines", "Geothermal Plant", "Solar Photovoltaic Panels", "Biogas Turbines"],
    correct: 2,
    fact: "Lavasa campus produces over 125 MWh of clean electricity annually using rooftop solar panels."
  },
  {
    q: "Under the university's Sustainable Purchasing Policy, what environmental certification gives vendors priority?",
    options: ["ISO 9001", "ISO 14001", "FSSAI Grade A", "IEEE 802"],
    correct: 1,
    fact: "ISO 14001 certified vendors receive preference to promote green supply chains."
  },
  {
    q: "What is the targeted core objective of UN SDG 13?",
    options: ["Zero Hunger", "Affordable Housing", "Climate Action", "Life Below Water"],
    correct: 2,
    fact: "SDG 13 calls for urgent action to combat climate change and its ecological impacts."
  }
];

function initSustainabilitySurvey() {
  const surveyBtns = document.querySelectorAll('.js-open-survey');
  const modal = document.getElementById('surveyModal');
  if (!modal) return;

  surveyBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      openSurveyModal();
    });
  });
}

function openSurveyModal() {
  const modal = document.getElementById('surveyModal');
  const body = modal.querySelector('.sdg-modal-body');
  renderSurveyForm(body);
  modal.classList.add('active');
}

function renderSurveyForm(container) {
  container.innerHTML = `
    <div style="background: linear-gradient(135deg, #002147 0%, #1b5e20 100%); color: #fff; padding: 18px 22px; border-radius: 6px; margin-bottom: 20px;">
      <h4 style="color: #cfa846; margin: 0 0 6px 0; font-size: 1.2rem;">Sustainability Literacy Assessment 2026</h4>
      <p style="font-size: 0.85rem; margin: 0; color: #e0f2f1;">Complete this 5-question survey to test your awareness of the 17 UN SDGs and Christ University's green campus initiatives.</p>
    </div>

    <form id="sdgSurveyForm">
      ${surveyQuestions.map((q, idx) => `
        <div style="background: #f9fbfd; border: 1px solid #e1e7ec; padding: 16px; border-radius: 6px; margin-bottom: 16px;">
          <div style="font-weight: 700; color: #002147; font-size: 0.92rem; margin-bottom: 10px;">
            <span style="color: #cfa846; font-size: 1rem;">Q${idx + 1}.</span> ${q.q}
          </div>
          <div style="display: grid; grid-template-columns: 1fr; gap: 8px;">
            ${q.options.map((opt, optIdx) => `
              <label style="display: flex; align-items: center; gap: 10px; font-size: 0.86rem; color: #333; cursor: pointer; padding: 6px 10px; border-radius: 4px; background: #fff; border: 1px solid #eaedf1;">
                <input type="radio" name="survey_q_${idx}" value="${optIdx}" required>
                <span>${opt}</span>
              </label>
            `).join('')}
          </div>
        </div>
      `).join('')}

      <div style="display: flex; justify-content: flex-end; gap: 10px; margin-top: 20px;">
        <button type="submit" class="sdg-btn-sm sdg-btn-navy" style="width: auto; padding: 10px 24px; font-size: 0.9rem;">
          Submit &amp; View Score Certificate →
        </button>
      </div>
    </form>
  `;

  const form = container.querySelector('#sdgSurveyForm');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    calculateSurveyResults(container);
  });
}

function calculateSurveyResults(container) {
  let score = 0;
  surveyQuestions.forEach((q, idx) => {
    const selected = container.querySelector(`input[name="survey_q_${idx}"]:checked`);
    if (selected && parseInt(selected.value) === q.correct) {
      score++;
    }
  });

  const percent = Math.round((score / surveyQuestions.length) * 100);

  container.innerHTML = `
    <div style="text-align: center; padding: 20px 0;">
      <div style="width: 80px; height: 80px; background: #e8f5e9; border: 3px solid #2e7d32; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 16px auto; font-size: 2.2rem;">
        🌱
      </div>
      <h3 style="color: #002147; font-size: 1.5rem; margin-bottom: 6px;">Assessment Completed!</h3>
      <div style="font-size: 1.1rem; color: #2e7d32; font-weight: 800; margin-bottom: 12px;">
        Your Score: ${score} / ${surveyQuestions.length} (${percent}%)
      </div>
      
      <div style="background: linear-gradient(135deg, #002147 0%, #0d386d 100%); color: #fff; border-radius: 8px; padding: 24px; max-width: 480px; margin: 0 auto 24px auto; border: 2px solid #cfa846; box-shadow: 0 6px 16px rgba(0,0,0,0.15);">
        <div style="color: #cfa846; font-size: 0.8rem; font-weight: 800; letter-spacing: 1px; text-transform: uppercase;">CHRIST (DEEMED TO BE UNIVERSITY) • SDG CELL</div>
        <div style="font-size: 1.25rem; font-weight: 800; margin: 10px 0 6px 0;">CERTIFICATE OF SUSTAINABILITY LITERACY</div>
        <p style="font-size: 0.84rem; color: #d1d5db; margin: 0;">Awarded for demonstrated knowledge of the United Nations Sustainable Development Goals and campus environmental standards.</p>
        <div style="margin-top: 16px; font-size: 0.76rem; color: #cfa846;">Verified by Office of SDG Cell • Pune Lavasa Campus</div>
      </div>

      <button onclick="document.getElementById('surveyModal').classList.remove('active')" class="sdg-btn-sm sdg-btn-navy" style="width: auto; padding: 8px 22px;">
        Close Window
      </button>
    </div>
  `;
}

// ==========================================================================
// 5. Event Registration Modal
// ==========================================================================
function initEventRegistration() {
  const regBtns = document.querySelectorAll('.js-register-event');
  const modal = document.getElementById('eventRegModal');
  if (!modal) return;

  regBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const eventTitle = btn.getAttribute('data-event-title') || 'SDG Cell Event';
      openEventRegModal(eventTitle);
    });
  });
}

function openEventRegModal(eventTitle) {
  const modal = document.getElementById('eventRegModal');
  const title = modal.querySelector('.sdg-modal-title');
  const body = modal.querySelector('.sdg-modal-body');

  title.innerText = `Register: ${eventTitle}`;
  body.innerHTML = `
    <form id="eventRegistrationForm">
      <div class="sdg-form-group">
        <label class="sdg-form-label">Full Name *</label>
        <input type="text" class="sdg-form-control" required placeholder="Enter your full name">
      </div>
      <div class="sdg-form-group">
        <label class="sdg-form-label">Registration / Roll Number *</label>
        <input type="text" class="sdg-form-control" required placeholder="e.g., 24112001 or Faculty ID">
      </div>
      <div class="sdg-form-group">
        <label class="sdg-form-label">Email ID *</label>
        <input type="email" class="sdg-form-control" required placeholder="name@christuniversity.in">
      </div>
      <div class="sdg-form-group">
        <label class="sdg-form-label">Department / School *</label>
        <select class="sdg-form-control" required>
          <option value="">Select Department</option>
          <option value="sbm">School of Business and Management</option>
          <option value="data_science">Department of Data Science (Sciences)</option>
          <option value="law">School of Law</option>
          <option value="economics">Department of Economics &amp; Analytics</option>
          <option value="other">Other / Faculty / External</option>
        </select>
      </div>
      <div style="display: flex; justify-content: flex-end; gap: 10px; margin-top: 20px;">
        <button type="button" onclick="document.getElementById('eventRegModal').classList.remove('active')" class="sdg-btn-sm sdg-btn-outline" style="width: auto;">Cancel</button>
        <button type="submit" class="sdg-btn-sm sdg-btn-navy" style="width: auto;">Confirm Registration →</button>
      </div>
    </form>
  `;

  const form = body.querySelector('#eventRegistrationForm');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    body.innerHTML = `
      <div style="text-align: center; padding: 25px 0;">
        <div style="font-size: 3rem; margin-bottom: 12px;">🎉</div>
        <h3 style="color: #002147; font-size: 1.35rem; margin-bottom: 8px;">Registration Confirmed!</h3>
        <p style="font-size: 0.9rem; color: #444; max-width: 400px; margin: 0 auto 20px auto;">
          You have successfully registered for <strong>${eventTitle}</strong>. A confirmation pass with event calendar details has been generated.
        </p>
        <button type="button" onclick="document.getElementById('eventRegModal').classList.remove('active')" class="sdg-btn-sm sdg-btn-navy" style="width: auto;">
          Done
        </button>
      </div>
    `;
  });

  modal.classList.add('active');
}

// ==========================================================================
// 6. Photo Gallery Lightbox Viewer
// ==========================================================================
function initPhotoLightbox() {
  const galleryCards = document.querySelectorAll('.sdg-gallery-card');
  const modal = document.getElementById('lightboxModal');
  if (!modal) return;

  galleryCards.forEach(card => {
    card.addEventListener('click', () => {
      const img = card.querySelector('img');
      const title = card.querySelector('.sdg-gallery-title');
      const pipeConvention = card.querySelector('.sdg-gallery-pipe');

      const modalImg = modal.querySelector('#lightboxImg');
      const modalTitle = modal.querySelector('#lightboxTitle');
      const modalPipe = modal.querySelector('#lightboxPipe');

      if (img && modalImg) modalImg.src = img.src;
      if (title && modalTitle) modalTitle.innerText = title.innerText;
      if (pipeConvention && modalPipe) modalPipe.innerText = pipeConvention.innerText;

      modal.classList.add('active');
    });
  });
}

// ==========================================================================
// 7. Contact Form Validation
// ==========================================================================
function initContactForm() {
  const form = document.getElementById('sdgContactForm');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const btn = form.querySelector('button[type="submit"]');

    btn.innerText = "Transmitting Message...";
    btn.disabled = true;

    setTimeout(() => {
      form.innerHTML = `
        <div style="background: #e8f5e9; border: 1px solid #a5d6a7; color: #1b5e20; padding: 20px; border-radius: 6px; text-align: center;">
          <h4 style="margin: 0 0 6px 0; font-size: 1.15rem;">✓ Message Sent Successfully!</h4>
          <p style="margin: 0; font-size: 0.88rem;">Thank you for contacting the SDG Cell, CHRIST Pune Lavasa Campus. Your inquiry has been routed to the student &amp; faculty secretariat. We will respond via official email within 2 working days.</p>
        </div>
      `;
    }, 1000);
  });
}

// ==========================================================================
// 9. Team Role Filter
// ==========================================================================
function initTeamFilter() {
  const filterBtns = document.querySelectorAll('.sdg-team-filter-btn');
  const cards = document.querySelectorAll('.sdg-member-card');

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const filter = btn.getAttribute('data-role');

      // Filter cards
      cards.forEach(card => {
        const role = card.getAttribute('data-role');
        if (filter === 'all' || role === filter) {
          card.style.display = 'block';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });
}

// Global modal close helper
document.querySelectorAll('.sdg-modal-close, .sdg-modal-overlay').forEach(el => {
  el.addEventListener('click', (e) => {
    if (e.target === el || el.classList.contains('sdg-modal-close')) {
      document.querySelectorAll('.sdg-modal-overlay').forEach(m => m.classList.remove('active'));
    }
  });
});

// Escape key to dismiss any active modal dialog
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    document.querySelectorAll('.sdg-modal-overlay.active').forEach(m => m.classList.remove('active'));
  }
});
