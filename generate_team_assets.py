import html
import os
import xml.etree.ElementTree as ET

team_members = [
    {
        'id': 'member_1',
        'name': 'Dr. Fr. Lijo Thomas',
        'role': 'Director & Dean | Patron',
        'committee': 'University Administration',
        'dept': 'University Leadership & Administration',
        'email': 'director.lavasa@christuniversity.in',
        'linkedin': '',
        'category': 'patron',
        'badge': 'Patron & Dean',
        'badge_class': 'sdg-badge-patron',
        'avatar_color': '#002147',
        'initials': 'LT'
    },
    {
        'id': 'member_2',
        'name': 'Dr. Anita',
        'role': 'Faculty Coordinator — SDG Cell',
        'committee': 'School of Science',
        'dept': 'School of Science',
        'email': 'anita@christuniversity.in',
        'linkedin': '',
        'category': 'faculty',
        'badge': 'Faculty Coordinator',
        'badge_class': 'sdg-badge-faculty',
        'avatar_color': '#1b5e20',
        'initials': 'DA'
    },
    {
        'id': 'member_3',
        'name': 'Prof. Shubhi Thakur',
        'role': 'Co-Coordinator — SDG Cell',
        'committee': 'Department of Data Science',
        'dept': 'Department of Data Science (Sciences)',
        'email': 'shubhi.thakur@christuniversity.in',
        'linkedin': '',
        'category': 'faculty',
        'badge': 'Co-Coordinator',
        'badge_class': 'sdg-badge-faculty',
        'avatar_color': '#0d47a1',
        'initials': 'ST'
    },
    {
        'id': 'member_4',
        'name': 'Palak',
        'role': 'President',
        'committee': 'Student Executive Council',
        'dept': 'School of Law',
        'email': 'Palak.d@law.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/palak-p-?trk=contact-info',
        'category': 'student',
        'badge': 'President',
        'badge_class': 'sdg-badge-executive',
        'avatar_color': '#831843',
        'initials': 'P'
    },
    {
        'id': 'member_5',
        'name': 'Sreelakshmi G',
        'role': 'Vice President',
        'committee': 'Student Executive Council',
        'dept': 'School of Law',
        'email': 'sreelakshmi.g@law.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/sreelakshmi-g-5927a2279',
        'category': 'student',
        'badge': 'Vice President',
        'badge_class': 'sdg-badge-executive',
        'avatar_color': '#9a3412',
        'initials': 'SG'
    },
    {
        'id': 'member_6',
        'name': 'Ashwina Janki',
        'role': 'Head of Overall Departments',
        'committee': 'Executive Coordination',
        'dept': 'B.Sc Economics & Analytics',
        'email': 'ashwina.anoor@bsceah.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/ashwinajanki/',
        'category': 'student',
        'badge': 'Head — All Depts',
        'badge_class': 'sdg-badge-executive',
        'avatar_color': '#065f46',
        'initials': 'AJ'
    },
    {
        'id': 'member_7',
        'name': 'Harsh Maheswari',
        'role': 'Logistics Head',
        'committee': 'Logistics & Infrastructure',
        'dept': 'SDG Cell — Logistics Committee',
        'email': 'harshmaheswari88@gmail.com',
        'linkedin': 'https://www.linkedin.com/in/harsh-maheswari-a9b147311',
        'category': 'student',
        'badge': 'Logistics Head',
        'badge_class': 'sdg-badge-logistics',
        'avatar_color': '#1e3a8a',
        'initials': 'HM'
    },
    {
        'id': 'member_8',
        'name': 'Manthan Parmar',
        'role': 'Logistics Head',
        'committee': 'Logistics & Infrastructure',
        'dept': 'BBA (School of Business & Management)',
        'email': 'parmar.anand@bbabah.christuniversity.in',
        'linkedin': '',
        'category': 'student',
        'badge': 'Logistics Head',
        'badge_class': 'sdg-badge-logistics',
        'avatar_color': '#1e40af',
        'initials': 'MP'
    },
    {
        'id': 'member_9',
        'name': 'Prencee',
        'role': 'Logistics Member',
        'committee': 'Logistics & Operations',
        'dept': 'Department of Science',
        'email': 'prencee@bscpsycsh.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/prencee-kirpal-980b0343a',
        'category': 'student',
        'badge': 'Logistics Member',
        'badge_class': 'sdg-badge-logistics',
        'avatar_color': '#3730a3',
        'initials': 'PK'
    },
    {
        'id': 'member_10',
        'name': 'Asmi Sinha',
        'role': 'Cultural Secretary',
        'committee': 'Cultural Affairs & Performing Arts',
        'dept': 'School of Law',
        'email': 'asmi.sinha@law.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/asmi-sinha-2250b0312',
        'category': 'student',
        'badge': 'Cultural Secretary',
        'badge_class': 'sdg-badge-cultural',
        'avatar_color': '#9d174d',
        'initials': 'AS'
    },
    {
        'id': 'member_11',
        'name': 'Param Dugar',
        'role': 'Cultural Secretary — SDG Cell',
        'committee': 'Cultural Affairs & Performing Arts',
        'dept': 'Cultural & Performing Arts Committee',
        'email': 'dugarparamdugar@gmail.com',
        'linkedin': 'https://www.linkedin.com/in/param-dugar-3b6112277/',
        'category': 'student',
        'badge': 'Cultural Secretary',
        'badge_class': 'sdg-badge-cultural',
        'avatar_color': '#86198f',
        'initials': 'PD'
    },
    {
        'id': 'member_12',
        'name': 'Akshita Jain',
        'role': 'Art & Creativity Head',
        'committee': 'Visual Arts, Design & Creative Production',
        'dept': 'B.Com (Professional Studies)',
        'email': 'akshita.jain@bcomfah.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/akshita-jain-4ab4ab31a/',
        'category': 'student',
        'badge': 'Art & Creativity',
        'badge_class': 'sdg-badge-creativity',
        'avatar_color': '#c2410c',
        'initials': 'AJ'
    },
    {
        'id': 'member_13',
        'name': 'Nivedita Rajpurohit',
        'role': 'Head of Documentation',
        'committee': 'Documentation, Reporting & Archiving',
        'dept': 'Documentation & Research Committee',
        'email': 'rajpurohitnivedita2@gmail.com',
        'linkedin': 'https://www.linkedin.com/in/nivedita-rajpurohit-32418331a',
        'category': 'student',
        'badge': 'Head — Documentation',
        'badge_class': 'sdg-badge-documentation',
        'avatar_color': '#0f766e',
        'initials': 'NR'
    },
    {
        'id': 'member_14',
        'name': 'Hiten Chawla',
        'role': 'Media, Department Coordinator',
        'committee': 'Media, PR & Digital Communications',
        'dept': 'Media & Digital Outreach',
        'email': 'sdgcell.lavasa@christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/hiten-chawla-062145430',
        'category': 'student',
        'badge': 'Media Coordinator',
        'badge_class': 'sdg-badge-media',
        'avatar_color': '#4338ca',
        'initials': 'HC'
    },
    {
        'id': 'member_15',
        'name': 'Anushree B Nair',
        'role': 'Department Coordinator — Commerce',
        'committee': 'Department Coordination & Academic Integration',
        'dept': 'Department of Commerce',
        'email': 'anushreebnair@gmail.com',
        'linkedin': 'https://www.linkedin.com/in/anushree-b-nair-852791344',
        'category': 'student',
        'badge': 'Commerce Coordinator',
        'badge_class': 'sdg-badge-member',
        'avatar_color': '#047857',
        'initials': 'AN'
    },
    {
        'id': 'member_16',
        'name': 'Lakshmi E',
        'role': 'Point of Contact (POC)',
        'committee': 'Liaison & Student Coordination',
        'dept': 'School of Law',
        'email': 'lakshmi.e@law.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/lakshmi-e-75165b42a',
        'category': 'student',
        'badge': 'Point of Contact',
        'badge_class': 'sdg-badge-member',
        'avatar_color': '#0369a1',
        'initials': 'LE'
    },
    {
        'id': 'member_17',
        'name': 'Prapti Mehta',
        'role': 'SDG Cell Member',
        'committee': 'Student Action & Outreach',
        'dept': 'Student Representative',
        'email': 'sdgcell.lavasa@christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in/prapti-mehta04',
        'category': 'student',
        'badge': 'Member',
        'badge_class': 'sdg-badge-member',
        'avatar_color': '#475569',
        'initials': 'PM'
    },
    {
        'id': 'member_18',
        'name': 'Tannishtha Mehta',
        'role': 'SDG Cell Member',
        'committee': 'Legal & Policy Initiatives',
        'dept': 'School of Law',
        'email': 'tannishtha.mehta@law.christuniversity.in',
        'linkedin': 'https://www.linkedin.com/in',
        'category': 'student',
        'badge': 'Member',
        'badge_class': 'sdg-badge-member',
        'avatar_color': '#64748b',
        'initials': 'TM'
    },
    {
        'id': 'member_19',
        'name': 'Paranitha Sri A S',
        'role': 'SDG Cell Member',
        'committee': 'Community Engagement & Field Action',
        'dept': 'Student Representative',
        'email': 'paranithasri138@gmail.com',
        'linkedin': 'https://www.linkedin.com/in/paranitha-sri-a-s-42b4b642a',
        'category': 'student',
        'badge': 'Member',
        'badge_class': 'sdg-badge-member',
        'avatar_color': '#334155',
        'initials': 'PS'
    }
]

os.makedirs('assets/images/team', exist_ok=True)
os.makedirs('SDG_Cell_Website_Assets/04_Team_Photos', exist_ok=True)

for tm in team_members:
    tm_name = html.escape(tm['name'])
    tm_role = html.escape(tm['role'])
    tm_dept = html.escape(tm['dept'])
    tm_initials = html.escape(tm['initials'])
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
  <rect width="300" height="300" fill="#f0f4f8" rx="8"/>
  <circle cx="150" cy="120" r="70" fill="{tm['avatar_color']}"/>
  <text x="150" y="138" font-family="'Open Sans', sans-serif" font-size="42" font-weight="800" fill="#FFFFFF" text-anchor="middle">{tm_initials}</text>
  
  <rect x="0" y="215" width="300" height="85" fill="#FFFFFF"/>
  <line x1="0" y1="215" x2="300" y2="215" stroke="#CFA846" stroke-width="2"/>
  
  <text x="150" y="244" font-family="'Open Sans', sans-serif" font-size="16" font-weight="800" fill="#002147" text-anchor="middle">{tm_name}</text>
  <text x="150" y="264" font-family="'Open Sans', sans-serif" font-size="12" font-weight="600" fill="#2E7D32" text-anchor="middle">{tm_role}</text>
  <text x="150" y="282" font-family="'Open Sans', sans-serif" font-size="11" fill="#666666" text-anchor="middle">{tm_dept}</text>
</svg>'''
    
    # Validate XML
    ET.fromstring(svg)
    
    p1 = f"assets/images/team/{tm['id']}.svg"
    p2 = f"SDG_Cell_Website_Assets/04_Team_Photos/{tm['id']}.svg"
    with open(p1, 'w', encoding='utf-8') as f:
        f.write(svg)
    with open(p2, 'w', encoding='utf-8') as f:
        f.write(svg)

print(f"Generated {len(team_members)} validated team SVGs!")

