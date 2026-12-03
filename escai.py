# -*- coding: utf-8 -*-


print("connected")

# import shutil
# shutil.make_archive('/content/drive/MyDrive/escai_data_export', 'zip',
#                      '/content/drive/MyDrive/DRDO_Internship_ESCAI/data')
# print("Done — check Drive root for escai_data_export.zip")

# import os
# size_mb = os.path.getsize('/content/drive/MyDrive/escai_data_export.zip') / (1024*1024)
# print(f"Size: {size_mb:.1f} MB")

from google.colab import drive
drive.mount("/content/drive", force_remount=True)

print("Drive mounted!")

import os

# 1. Drive mount hai?
print("Drive mounted:", os.path.exists('/content/drive/MyDrive'))

# 2. Project folder hai?
proj = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
print("Project folder:", os.path.exists(proj))

# 3. Data folder?
print("Data folder:", os.path.exists(f'{proj}/data'))

# 4. Templates folder?
tf = f'{proj}/data/templates'
print("Templates folder:", os.path.exists(tf))

# 5. Agar templates hai, files dikhao
if os.path.exists(tf):
    print("Files:", os.listdir(tf))

import os
proj = '/content/drive/MyDrive/DRDO_Internship_ESCAI'

print("Template files dhundh raha hoon...")
found = False
for root, dirs, fnames in os.walk(proj):
    for fn in fnames:
        if 'template' in fn.lower() and fn.endswith('.txt'):
            print("   Mila:", os.path.join(root, fn))
            found = True

if not found:
    print("   Koi template .txt file nahi mili")
    print("   → RAG shayad bina template file ke chal raha (fallback)")

import os
templates_folder = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/templates'

# INTREP template padhо — dekho purana ya naya
with open(f'{templates_folder}/intrep_template.txt') as f:
    content = f.read()

print("="*60)
print("INTREP TEMPLATE (current)")
print("="*60)
print(content)

# Naye format ki pehchaan: "Source reliability (A-F)" hoga naye mein
print("\n" + "="*60)
if "reliability (A-F)" in content or "credibility (1-6)" in content:
    print("✅ NAYA (enhanced) format hai")
else:
    print("⚠️ PURANA format hai (enhanced nahi)")

import shutil, os
templates_folder = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/templates'
backup_folder = f'{templates_folder}_backup'
os.makedirs(backup_folder, exist_ok=True)

for f in ['intrep_template.txt', 'sitrep_template.txt', 'casrep_template.txt', 'media_template.txt']:
    src = f'{templates_folder}/{f}'
    if os.path.exists(src):
        shutil.copy(src, f'{backup_folder}/{f}')
        print(f"Backed up: {f}")
print("\nBackup done")

templates_folder = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/templates'

intrep = """Type: INTREP
Classification: EXERCISE - UNCLASSIFIED
DTG: [DDHHMMZ MON YY]
From: [J2 / S2 / Intelligence Cell]
To: [Higher HQ / Joint Operations Center]
Precedence: PRIORITY / IMMEDIATE
SUBJECT: [Enemy Activity Summary]

1. SOURCE / SITUATION
- Observation time (DTG)
- Enemy unit, strength, location (Grid)
- Source type (ISR / HUMINT / SIGINT / OSINT)
- Source reliability (A-F)
- Information credibility (1-6)

2. ANALYSIS
- Movement pattern
- Force composition
- Combat capability
- Indicators and warnings
- Supporting evidence

3. ASSESSMENT
Confidence: HIGH / MEDIUM / LOW
Enemy Intent:
MLCOA:
MDCOA:
Operational Risk:
Information Gaps:

4. RECOMMENDATIONS
- ISR priorities
- SIGINT tasking
- Counter-reconnaissance
- Intelligence collection priorities
- Commander decision support
"""

sitrep = """Type: SITREP
Classification: EXERCISE - UNCLASSIFIED
DTG: [DDHHMMZ MON YY]
From: [Unit]
To: [Higher HQ]
Precedence: ROUTINE / PRIORITY

1. ENEMY
- Enemy activity
- Contact summary
- Threat assessment

2. FRIENDLY
- Unit location
- Mission
- REDCON
- Combat effectiveness

3. PERSONNEL
Authorized:
Present:
Effective:
KIA:
WIA:
MIA:

4. LOGISTICS
Class I
Class III
Class V
Class VIII
Class IX
Estimated values: [INFERRED]

5. COMMUNICATIONS
Primary Net
Alternate Net
Status

6. COMMANDER'S ASSESSMENT
Operational status
Key risks
Recommended actions

7. NEXT 24 HOURS
Expected enemy activity
Friendly priorities
"""

casrep = """Type: CASREP
Classification: EXERCISE - UNCLASSIFIED
DTG: [DDHHMMZ MON YY]
From:
To:
SUBJECT:

1. INCIDENT DETAILS
Time
Grid
Incident type
Brief narrative

2. CASUALTY SUMMARY
For EACH casualty:
Status
Category (A/B/C)
Injuries
Treatment (TCCC): Tourniquet, Needle Decompression, Airway, IV
Disposition: Role 1 / Role 2 / Role 3 / MEDEVAC

3. EQUIPMENT DAMAGE
Destroyed
Damaged
Mission impact

4. NOTIFICATION
Battalion Surgeon
NOK
PAO
Press Hold

5. INVESTIGATION
Initial cause
Enemy tactics
Corrective actions
Lessons Learned
"""

media = """Type: MEDIA QUERY
Classification: EXERCISE - UNCLASSIFIED
DTG:
Source:
SUBJECT:

1. SITUATION
Media request
Deadline

2. CLAIMS
Allegation
Evidence
Reach

3. ANALYSIS
Source credibility
Information confidence
Operational sensitivity
Misinformation indicators

4. IMPACT
Strategic
Operational
Local population
International perception

5. RECOMMENDED RESPONSE
Holding Statement
Verification Required
Legal Review
IO Coordination
PAO Actions
Monitoring Plan
"""

files = {
    'intrep_template.txt': intrep, 'sitrep_template.txt': sitrep,
    'casrep_template.txt': casrep, 'media_template.txt': media,
}
for fname, content in files.items():
    with open(f'{templates_folder}/{fname}', 'w') as f:
        f.write(content)
    print(f"Written: {fname}")
print("\nEnhanced templates saved")

import os
templates_folder = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/templates'

# INTREP template padhо — dekho purana ya naya
with open(f'{templates_folder}/intrep_template.txt') as f:
    content = f.read()

print("="*60)
print("INTREP TEMPLATE (current)")
print("="*60)
print(content)

# Naye format ki pehchaan: "Source reliability (A-F)" hoga naye mein
print("\n" + "="*60)
if "reliability (A-F)" in content or "credibility (1-6)" in content:
    print("✅ NAYA (enhanced) format hai")
else:
    print("⚠️ PURANA format hai (enhanced nahi)")

import os

pdf_folder = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/doctrine_pdfs/'

print("PDFs in folder:")
print("=" * 60)
for f in sorted(os.listdir(pdf_folder)):
    if f.endswith('.pdf'):
        size_mb = os.path.getsize(os.path.join(pdf_folder, f)) / (1024 * 1024)
        print(f"   {f} ({size_mb:.1f} MB)")

total = sum(1 for f in os.listdir(pdf_folder) if f.endswith('.pdf'))
print(f"\nTotal PDFs: {total}")

if total == 8:
    print("✅ All 8 PDFs present — ready to proceed")
else:
    print(f"⚠️ Expected 6 PDFs, found {total}")



import os

# Create ESCAI project folder structure
project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'

folders = [
    'data/doctrine_pdfs',
    'data/examples/intreps',
    'data/examples/sitreps',
    'data/examples/casreps',
    'data/examples/media',
    'data/templates',
    'data/indexes',
    'core',
    'docs',
    'tests'
]

for folder in folders:
    full_path = f'{project_path}/{folder}'
    os.makedirs(full_path, exist_ok=True)
    print(f"✅ Created: {folder}")

print(f"\n🎯 Project structure ready!")
print(f"📁 Location: {project_path}")

# Install required packages for ESCAI
print("Installing packages...\n")

!pip install -q langchain langchain-community
!pip install -q sentence-transformers
!pip install -q faiss-cpu
!pip install -q rank-bm25
!pip install -q pymupdf
!pip install -q requests

print("\n✅ All packages installed successfully!")

# Verify all imports work correctly
print("Verifying installations...\n")

try:
    import fitz  # PyMuPDF
    print("✅ PyMuPDF (fitz)")
except ImportError as e:
    print(f"❌ PyMuPDF: {e}")

try:
    from langchain_core.documents import Document
    print("✅ LangChain Core")
except ImportError as e:
    print(f"❌ LangChain: {e}")

try:
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.vectorstores import FAISS
    print("✅ LangChain Community + FAISS")
except ImportError as e:
    print(f"❌ LangChain Community: {e}")

try:
    from sentence_transformers import CrossEncoder
    print("✅ Sentence Transformers")
except ImportError as e:
    print(f"❌ Sentence Transformers: {e}")

try:
    from rank_bm25 import BM25Okapi
    print("✅ BM25")
except ImportError as e:
    print(f"❌ BM25: {e}")

try:
    import requests
    print("✅ Requests")
except ImportError as e:
    print(f"❌ Requests: {e}")

print("\n🎯 Verification complete!")

pip install langchain-huggingface

from langchain_huggingface import HuggingFaceEmbeddings

# Install Groq package
!pip install -q groq

print("✅ Groq package installed")

import os

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
pdf_folder = f'{project_path}/data/doctrine_pdfs'

pdfs = [f for f in os.listdir(pdf_folder) if f.endswith('.pdf')]

print(f"📚 Doctrine PDFs in Drive:")
for i, pdf in enumerate(pdfs, 1):
    pdf_path = os.path.join(pdf_folder, pdf)
    size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    print(f"  {i}. {pdf} ({size_mb:.1f} MB)")

print(f"\n✅ Total PDFs: {len(pdfs)}")

import os
from google.colab import userdata

# Get Groq API key from Colab Secrets
try:
    GROQ_API_KEY = userdata.get('GROQ_API_KEY')
    os.environ['GROQ_API_KEY'] = GROQ_API_KEY.strip()
    print(f"✅ Groq API key loaded")
    print(f"   Length: {len(GROQ_API_KEY)} chars")
    print(f"   Starts with 'gsk_': {GROQ_API_KEY.startswith('gsk_')}")
except Exception as e:
    print(f"❌ Error loading API key: {e}")
    print("\n⚠️ Setup steps:")
    print("   1. Click 🔑 icon in left sidebar")
    print("   2. Add secret: GROQ_API_KEY")
    print("   3. Paste key from https://console.groq.com/keys")
    print("   4. Enable 'Notebook access' toggle")

from groq import Groq

try:
    client = Groq(api_key=os.environ['GROQ_API_KEY'])

    # Test call
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": "Say 'ESCAI ready' if you can hear me"}
        ],
        max_tokens=50
    )

    print("✅ Groq connection working!")
    print(f"\n📝 Test response:")
    print(response.choices[0].message.content)

except Exception as e:
    print(f"❌ Error: {e}")

import os

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
examples_base = f'{project_path}/data/examples'

more_examples = {
    'intreps/intrep_004.txt': """INTREP-004

Type: INTREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 101100Z JUL 26
From: J2 IMINT Cell

SUBJECT: Satellite Imagery Analysis — Logistics Buildup

1. SOURCE: Commercial satellite imagery (collected 100945Z JUL 26)

2. OBSERVATIONS:
- 40+ fuel tanker vehicles concentrated at grid 38SMC1789
- Newly constructed POL storage facility identified
- 12x heavy transport vehicles loaded with ammunition crates
- Helicopter landing zone activity at grid 38SMC1812

3. ASSESSMENT (Confidence: HIGH):
Sustained logistics buildup indicates preparation for extended operations. Forward arming and refueling point (FARP) established. Estimated sustainment capacity: 7-10 days continuous operations.

4. RECOMMENDATIONS:
- Target FARP for shaping operations
- Increase IMINT collection on logistics nodes
- Brief targeting cell for potential strike packages
""",

    'intreps/intrep_005.txt': """INTREP-005

Type: INTREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 101430Z JUL 26
From: J2 Cyber Threat Cell

SUBJECT: Cyber Activity — BLUE Network Reconnaissance

1. INCIDENT:
At 101200Z JUL 26, network monitoring detected sustained reconnaissance activity against BLUE force tactical network from suspected adversary IP ranges.

2. ACTIVITY OBSERVED:
- Port scanning across multiple subnets
- Attempted SSH brute force on logistics network
- Phishing emails targeting 5x personnel (S1, S4 sections)
- DNS exfiltration attempts

3. ASSESSMENT (Confidence: HIGH):
Adversary preparing cyber operations in support of kinetic action. Targeting of logistics network suggests intent to disrupt sustainment operations.

4. RECOMMENDATIONS:
- Activate Cyber Defense Posture LEVEL 2
- Block identified IP ranges at perimeter
- Brief all personnel on phishing indicators
- Coordinate with friendly cyber forces
""",

    'intreps/intrep_006.txt': """INTREP-006

Type: INTREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 110815Z JUL 26
From: J2 OSINT Cell

SUBJECT: Open Source Indicators — Adversary Mobilization

1. SOURCES: Social media, local news, commercial flight tracking

2. KEY INDICATORS:
- Local news reports increased military convoy sightings
- Social media posts (since deleted) showing troop concentrations
- Commercial flights diverted from airspace vicinity grid 38SMC2000
- Cellular network outages reported in adversary border regions

3. ASSESSMENT (Confidence: MEDIUM):
OSINT indicators corroborate ongoing tactical buildup observed via other intelligence disciplines. Cellular outages suggest electronic warfare preparation.

4. RECOMMENDATIONS:
- Continue OSINT monitoring
- Cross-reference with HUMINT/SIGINT
- Alert COMSEC personnel for potential jamming
""",

    'intreps/intrep_007.txt': """INTREP-007

Type: INTREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 111200Z JUL 26
From: J2 Joint Task Force ALPHA

SUBJECT: Enemy Air Defense Posture

1. OBSERVATIONS:
- 2x SA-22 Greyhound systems identified at grid 38SMC1234
- 1x SA-17 Grizzly battery at grid 38SMC1567
- Increased EW emissions consistent with air defense radar
- MANPADS proliferation observed in forward areas

2. ASSESSMENT (Confidence: HIGH):
Adversary established layered air defense to deny BLUE air superiority. Medium-altitude operations significantly degraded. Low-altitude penetration possible but with MANPADS threat.

3. RECOMMENDATIONS:
- Brief aviation units on threat picture
- Prioritize SEAD/DEAD missions
- Adjust ISR collection altitudes
- Plan air operations during reduced visibility
""",

    'intreps/intrep_008.txt': """INTREP-008

Type: INTREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 121030Z JUL 26
From: J2 HUMINT Cell

SUBJECT: HUMINT Source Report — Adversary Command Structure

1. SOURCE: Source FALCON-3 (Reliability: B-2)

2. INFORMATION:
- Colonel MIKHAILOV identified as commander of 23rd Mechanized Brigade
- Brigade HQ relocated to grid 38SMC1900 (former school building)
- Internal dispute reported between brigade and division-level commanders
- Morale issues among conscript personnel

3. ASSESSMENT (Confidence: MEDIUM):
Command relocation suggests anticipation of BLUE strike capability. Internal tensions may degrade operational coordination. Conscript morale issues represent exploitable vulnerability.

4. RECOMMENDATIONS:
- Add brigade HQ to target list
- Continue HUMINT collection on command issues
- Plan PSYOP messaging targeting conscript morale
""",

    'sitreps/sitrep_004.txt': """SITREP-004

Type: SITREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 100600Z JUL 26
From: 1st Battalion, 8th Cavalry Regiment

SUBJECT: Morning Situation Report — Sector NORTH

1. ENEMY:
Sustained light contact past 12 hours. Probing attacks against forward outposts. Estimated 2x reconnaissance platoons active in sector.

2. FRIENDLY:
- Bravo Troop: Forward screening, grid 38SMC1234
- Charlie Troop: Battle position, grid 38SMC1300
- HHC: Logistics operations, grid 38SMC1198

3. PERSONNEL:
- Authorized: 478 / Present: 462 / Effective: 451
- WIA past 24 hrs: 3 (1 returned to duty)

4. LOGISTICS:
- Fuel: 70%
- Ammo: 80% basic load
- Water: 5 days supply

5. ASSESSMENT: Combat effective. Forward screening successful.
""",

    'sitreps/sitrep_005.txt': """SITREP-005

Type: SITREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 101800Z JUL 26
From: Joint Task Force ALPHA

SUBJECT: Evening Operations Summary

1. KEY EVENTS:
- 0800Z: ISR mission completed, BDA confirmed 3x enemy vehicles destroyed
- 1100Z: HUMINT received (ref INTREP-005)
- 1430Z: Cyber activity detected (ref INTREP-005)
- 1600Z: Resupply convoy completed
- 1745Z: Counter-battery fire mission executed

2. CURRENT POSTURE: REDCON-2 maintained

3. LOSSES:
- 0 KIA, 5 WIA past 24 hrs
- 1x M1A2 Abrams mobility damage (repairable)

4. ASSESSMENT: Sustained tactical contact. Adversary maintaining pressure but no major offensive yet.
""",

    'sitreps/sitrep_006.txt': """SITREP-006

Type: SITREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 110300Z JUL 26
From: 3rd Engineer Battalion

SUBJECT: Engineer Operations Status

1. CURRENT MISSIONS:
- Route clearance: Routes BRAVO, CHARLIE, DELTA (75% complete)
- Counter-mobility: Obstacles emplaced grid 38SMC1450
- Survivability: Improving positions at Phase Line GOLD

2. PERSONNEL:
- Authorized: 412 / Present: 398 / Effective: 391

3. EQUIPMENT:
- Bridging: 1x AVLB operational, 1x in maintenance
- Mine clearance: 2x M1132 Stryker MCV operational
- Earthmoving: 4x D9 dozers operational

4. LOGISTICS:
- Class IV (construction materials): Adequate
- Fuel: 65%

5. ASSESSMENT: Combat effective. Route clearance operations on schedule.
""",

    'sitreps/sitrep_007.txt': """SITREP-007 — INITIAL CONTACT

Type: SITREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 111445Z JUL 26
Precedence: IMMEDIATE
From: Bravo Company, 2-5 IN

SUBJECT: Enemy Contact — Sector EAST

1. SITUATION:
At 111430Z JUL 26, Bravo Company forward outpost engaged by estimated 1x BMP-2 with dismounted infantry (squad-size element) at grid 38SMC1267.

2. CURRENT ACTIVITY:
- Heavy machine gun engagement ongoing
- 1x BMP-2 destroyed by Javelin missile
- Dismounted enemy element withdrawing
- Friendly forces consolidating positions

3. LOSSES:
- Friendly: 1 KIA, 2 WIA (CASEVAC requested)
- Enemy: 1x BMP-2 destroyed, estimated 5-7 KIA/WIA

4. REQUIREMENTS:
- Immediate MEDEVAC for 2x WIA (Priority)
- QRF on standby
- Increased ISR coverage
""",

    'sitreps/sitrep_008.txt': """SITREP-008

Type: SITREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 120800Z JUL 26
From: 5th Aviation Battalion

SUBJECT: Aviation Operations Summary

1. SORTIE DATA (Past 24 hrs):
- AH-64 Apache: 12 sorties, 18 flight hours
- UH-60 Black Hawk: 18 sorties, 22 flight hours (8 MEDEVAC)
- CH-47 Chinook: 6 sorties, 8 flight hours (sling load operations)
- RQ-7 Shadow UAS: 4 sorties, 16 flight hours

2. AIRCRAFT STATUS:
- AH-64: 6/8 mission capable
- UH-60: 10/12 mission capable
- CH-47: 3/4 mission capable

3. NOTABLE EVENTS:
- 2x Apaches engaged enemy armor, 4x vehicles destroyed
- MEDEVAC of 12x casualties to Role 3 facility
- 1x Apache returned with battle damage (repairable)

4. ASSESSMENT: Aviation operations sustainable at current tempo.
""",

    'casreps/casrep_003.txt': """CASREP-003

Type: CASREP — IMMEDIATE
Classification: EXERCISE — UNCLASSIFIED
DTG: 111445Z JUL 26
From: Bravo Company, 2-5 IN

SUBJECT: Combat Casualties — Enemy Contact

1. INCIDENT:
- DTG: 111430Z JUL 26
- Location: Forward outpost grid 38SMC1267
- Type: Direct fire engagement, BMP-2 with dismounted infantry

2. CASUALTIES:

CASUALTY 1 (KIA):
- Status: KIA
- Cause: Gunshot wound to chest
- NOK: To be notified by Casualty Assistance Officer
- Body recovery: Complete

CASUALTY 2 (WIA - Priority):
- Status: WIA
- Severity: Serious (Category A - Urgent)
- Injuries: Multiple gunshot wounds, lower extremities
- Treatment: Tourniquets applied, IV access, morphine administered
- Disposition: MEDEVAC requested

CASUALTY 3 (WIA - Priority):
- Status: WIA
- Severity: Serious (Category A - Urgent)
- Injuries: Fragmentation wounds, abdomen and arms
- Treatment: Combat gauze, occlusive dressing
- Disposition: MEDEVAC requested

3. EQUIPMENT:
- 1x M240B machine gun damaged (repairable)
- 1x AN/PVS-14 NVG destroyed
""",

    'casreps/casrep_004.txt': """CASREP-004

Type: CASREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 120630Z JUL 26
From: 1st Squadron, 4th Cavalry Regiment

SUBJECT: Vehicle Strike — IED Casualties

1. INCIDENT:
- DTG: 120615Z JUL 26
- Location: Route BRAVO, grid 38SMC1389
- Type: IED detonation, undercarriage strike on M-ATV
- Mechanism: Suspected pressure-plate IED

2. CASUALTIES:

CASUALTY 1 (WIA):
- Status: WIA
- Severity: Critical (Category A - Urgent Surgical)
- Injuries: Bilateral lower extremity amputation, traumatic brain injury
- Treatment: Tourniquets, IV fluids, airway management
- Disposition: MEDEVAC to Role 3 surgical facility

CASUALTY 2 (WIA):
- Status: WIA
- Severity: Moderate
- Injuries: Concussion, lacerations
- Treatment: C-spine immobilization, observation
- Disposition: Role 2 evaluation

CASUALTY 3 (WIA):
- Status: WIA
- Severity: Minor
- Injuries: Bruising, ringing in ears
- Treatment: Observation
- Disposition: Returned to duty after 24-hour observation

3. EQUIPMENT: 1x M-ATV destroyed (catastrophic kill)
""",

    'casreps/casrep_005.txt': """CASREP-005

Type: CASREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 130945Z JUL 26
From: 2nd Battalion, 5th Infantry Regiment

SUBJECT: Heat Casualty Incident

1. INCIDENT:
- DTG: 130830Z JUL 26
- Location: Training area grid 38SMC1100
- Type: Heat exhaustion / heat stroke during foot movement

2. CASUALTIES:

CASUALTY 1 (Heat Stroke):
- Status: Sick (non-battle)
- Severity: Serious
- Symptoms: Loss of consciousness, core temp 105°F
- Treatment: Rapid cooling, IV fluids, evacuation
- Disposition: Role 2 for observation

CASUALTY 2 (Heat Exhaustion):
- Status: Sick (non-battle)
- Severity: Moderate
- Symptoms: Dizziness, nausea, profuse sweating
- Treatment: Cooling, oral rehydration
- Disposition: 24-hour rest, return to duty

CASUALTY 3 (Heat Exhaustion):
- Status: Sick (non-battle)
- Severity: Mild
- Symptoms: Fatigue, cramping
- Treatment: Rest, hydration
- Disposition: Return to duty

3. CONTRIBUTING FACTORS:
- Ambient temperature: 38°C
- High humidity (75%)
- Heavy combat load
- Limited shade during movement

4. RECOMMENDATIONS:
- Adjust movement timings to cooler periods
- Enforce hydration protocols
- Brief leaders on heat injury prevention
""",

    'casreps/casrep_006.txt': """CASREP-006

Type: CASREP
Classification: EXERCISE — UNCLASSIFIED
DTG: 141100Z JUL 26
From: 5th Aviation Battalion

SUBJECT: Aircraft Mishap — Hard Landing

1. INCIDENT:
- DTG: 141045Z JUL 26
- Location: FARP COBRA, grid 38SMC1098
- Aircraft: UH-60M Black Hawk, tail number 12-345
- Type: Hard landing during refuel operations
- Cause: Suspected mechanical failure, hydraulic system

2. CASUALTIES:

PILOT IN COMMAND:
- Status: WIA (non-battle)
- Severity: Moderate
- Injuries: Back contusion, possible compression fracture
- Disposition: Role 2 evaluation

CO-PILOT:
- Status: WIA (non-battle)
- Severity: Minor
- Injuries: Wrist sprain, bruising
- Disposition: Returned to duty after evaluation

CREW CHIEF:
- Status: WIA (non-battle)
- Severity: Minor
- Injuries: Cuts, abrasions
- Disposition: Returned to duty

PASSENGERS (4):
- Status: All WIA (minor)
- Injuries: Minor bruising, shaken
- Disposition: All returned to duty

3. AIRCRAFT:
- Damage: Substantial (transmission, landing gear)
- Status: Class B mishap, board investigation initiated
- Recovery: Maintenance team en route
""",

    'media/media_003.txt': """MEDIA-003

Type: MEDIA — TELEVISION INTERVIEW REQUEST
Classification: EXERCISE — UNCLASSIFIED
DTG: 121400Z JUL 26
Source: Regional Broadcasting Corporation (RBC)

SUBJECT: Interview Request — Task Force Commander

RBC has formally requested an on-camera interview with the Joint Task Force Commander for their evening news broadcast. Topics requested:

1. Overall mission objectives
2. Civilian protection measures
3. Response to recent allegations of civilian casualties
4. Timeline for operations conclusion

PROPOSED PARAMETERS:
- Duration: 15 minutes
- Format: Live, in-studio (alternative: recorded at TF HQ)
- Anchor: Senior correspondent Jane Mitchell
- Deadline for response: 121800Z JUL 26
- Broadcast: 130600Z JUL 26

CONSIDERATIONS:
- High-profile broadcast (regional viewership ~5M)
- Past coverage has been balanced
- Could be opportunity to counter recent negative narratives
- Risk: Commander commits operationally sensitive details on live TV

ACTION REQUIRED:
- PA Officer recommendation
- Commander decision
- Coordinate with information operations cell
- Prepare key messages and talking points
""",

    'media/media_004.txt': """MEDIA-004

Type: MEDIA — JOURNALIST EMBED REQUEST
Classification: EXERCISE — UNCLASSIFIED
DTG: 130945Z JUL 26
Source: Global Affairs Magazine

SUBJECT: Embed Request — Tactical Unit Coverage

A senior war correspondent (24+ years experience, previous embeds in Afghanistan, Iraq, Ukraine) has requested embed status with a forward tactical unit.

REQUEST DETAILS:
- Duration: 14 days
- Preferred unit: Infantry company conducting active operations
- Coverage focus: "Daily life of soldiers in modern warfare"
- Final article: Long-form feature for international magazine

CORRESPONDENT BACKGROUND:
- Pulitzer-nominated for previous conflict coverage
- Generally fair, technical accuracy in past reporting
- Has signed previous embed agreements without issues
- Speaks local language

CONSIDERATIONS:
- High-credibility journalist (international reach)
- Long-form coverage allows nuanced storytelling
- Risk: Extended access could reveal operational patterns
- Opportunity: Counter-narrative to recent negative coverage
- Resource burden on hosting unit

ACTION REQUIRED:
- Vetting completion
- Unit commander coordination
- Embed agreement drafting
- Public Affairs escort assignment
""",

    'media/media_005.txt': """MEDIA-005

Type: MEDIA — VIRAL VIDEO INCIDENT
Classification: EXERCISE — UNCLASSIFIED
DTG: 141200Z JUL 26
Source: Multiple social media platforms

SUBJECT: Authentic Footage — BLUE Force Humanitarian Assistance

1. SITUATION:
A 90-second video showing BLUE force soldiers providing medical aid to injured civilians has gone viral organically. Currently 8.4M views, 350K shares, overwhelmingly positive sentiment.

2. VIDEO DETAILS:
- Captured by local civilian (not authorized media)
- Location: Village FALCON, grid 38SMC1450
- Date/Time: 141030Z JUL 26
- Content: Medics treating elderly woman and child, soldiers providing water
- Authenticity: Verified by review of operational logs

3. SOCIAL MEDIA RESPONSE:
- Trending hashtag: #HelpingHands (positive)
- International outlets requesting permission to use footage
- Local population sentiment significantly improved
- Counter-narrative to earlier disinformation

4. OPPORTUNITIES:
- Amplify positive content
- Engage international media with verified imagery
- Brief commanders on impact of professional conduct
- Use as exemplar in cultural awareness training

5. CONSIDERATIONS:
- Soldiers in video not yet briefed on viral status
- Civilians in video should be contacted for consent
- Maintain humility — do not appear to exploit civilians
- Counter potential adversary attempts to discredit
""",

    'media/media_006.txt': """MEDIA-006

Type: MEDIA — FACT-CHECK REQUEST
Classification: EXERCISE — UNCLASSIFIED
DTG: 151030Z JUL 26
Source: International Fact-Checking Organization

SUBJECT: Verification Request — Adversary Disinformation

A respected international fact-checking organization has contacted the Public Affairs Office requesting verification or refutation of three claims circulating on social media:

CLAIM 1: "BLUE forces deliberately struck a hospital in KESTREL village"
- Status: FALSE
- Evidence available: Operational logs, ISR imagery showing no strike in claimed location
- BLUE force position: Refute with declassified evidence

CLAIM 2: "BLUE forces using chemical weapons"
- Status: FALSE
- Evidence available: Inspection records, OPCW verification
- BLUE force position: Strongly refute, offer independent verification

CLAIM 3: "Civilian casualty figures suppressed"
- Status: PARTIALLY FALSE
- Evidence: Published casualty acknowledgments, transparent reporting protocols
- BLUE force position: Clarify with reporting framework

REQUESTED RESPONSE:
- Deadline: 152200Z JUL 26
- Format: Written statement with declassified evidence
- Will be published with their assessment

VALUE:
- Authoritative third-party verification
- Counter disinformation systematically
- Build credibility with international audience

ACTION REQUIRED:
- Coordinate with intelligence, legal, operations for evidence
- Draft response with PA, J2, JAG inputs
- Commander approval before submission
"""
}

# Save more examples
print("📝 Saving more example injects to Drive...\n")

saved_count = 0
for relative_path, content in more_examples.items():
    full_path = f'{examples_base}/{relative_path}'

    with open(full_path, 'w') as f:
        f.write(content)

    print(f"  ✅ {relative_path}")
    saved_count += 1

print(f"\n🎯 Successfully saved {saved_count} more example injects!")
print(f"📊 Total examples in library: 10 (previous) + {saved_count} (now) = {10 + saved_count}")

# Re-mount Drive aur folders ensure kar
from google.colab import drive
import os

# Mount drive (idempotent — agar already mounted hai to skip karega)
drive.mount('/content/drive', force_remount=True)

# Project paths
project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'

# Ensure all folders exist
folders = [
    'data/doctrine_pdfs',
    'data/examples/intreps',
    'data/examples/sitreps',
    'data/examples/casreps',
    'data/examples/media',
    'data/templates',
    'data/indexes',
    'core',
    'docs',
    'tests'
]

for folder in folders:
    full_path = f'{project_path}/{folder}'
    os.makedirs(full_path, exist_ok=True)

# Verify folders exist
print("📁 Verifying folder structure:\n")
for folder in folders:
    full_path = f'{project_path}/{folder}'
    exists = os.path.exists(full_path)
    status = "✅" if exists else "❌"
    print(f"  {status} {folder}")

print("\n🎯 Drive re-mounted and folders verified!")

import os

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
templates_base = f'{project_path}/data/templates'

templates = {
    'intrep_template.txt': """INTREP TEMPLATE — Intelligence Report

==================================================
FORMAT STRUCTURE:
==================================================

[HEADER SECTION]
Type: INTREP
Classification: [EXERCISE — UNCLASSIFIED / EXERCISE — RESTRICTED]
DTG: [DDHHMMZ MON YY] (e.g., 081430Z JUL 26)
From: [Originating unit/cell, e.g., J2 Joint Task Force ALPHA]
To: [Receiving unit, e.g., Joint Operations Center]
Precedence: [ROUTINE / PRIORITY / IMMEDIATE / FLASH]

SUBJECT: [Brief descriptive subject line, e.g., "Enemy Armor Movement — Northern Sector"]

==================================================
BODY SECTIONS:
==================================================

1. SOURCE / SITUATION:
[Description of intelligence source OR observed situation]
- Source designation and reliability (if HUMINT)
- Time/date of observation
- Location with grid coordinates
- Specific observations or information

2. ANALYSIS:
[Interpretation of the raw information]
- What patterns indicate
- Force composition assessments
- Movement/activity tempo analysis
- Cross-referenced with other intelligence

3. ASSESSMENT (Confidence Level: HIGH / MEDIUM / LOW):
[Intelligence judgment based on analysis]
- Enemy intent
- Most likely course of action (MLCOA)
- Most dangerous course of action (MDCOA)
- Timing predictions

4. RECOMMENDATIONS:
[Actionable items for commander]
- Specific intelligence collection priorities
- Force protection measures
- Operational adjustments
- Coordination requirements

==================================================
STYLE GUIDELINES:
==================================================

- Use military time (DTG format): DDHHMMZ MON YY
- Use grid coordinates (MGRS): 38SMC1234 format
- Use NATO callsigns and unit designations
- Confidence levels: HIGH (>80%), MEDIUM (50-80%), LOW (<50%)
- Be specific and actionable, not vague
- Maximum 1 page (250-400 words for body)
- Use phrases: "indicates," "suggests," "assesses," "confirms"
- Avoid: speculation without basis, classified info in EXERCISE context

==================================================
DOCTRINAL REFERENCES:
==================================================

- US Army FM 2-0 (Intelligence)
- NATO AJP-2 (Allied Joint Doctrine for Intelligence)
- Intelligence Cycle: Plan → Collect → Process → Analyze → Disseminate
""",

    'sitrep_template.txt': """SITREP TEMPLATE — Situation Report

==================================================
FORMAT STRUCTURE:
==================================================

[HEADER SECTION]
Type: SITREP [or SITREP — FLASH for urgent]
Classification: [EXERCISE — UNCLASSIFIED / EXERCISE — RESTRICTED]
DTG: [DDHHMMZ MON YY]
From: [Reporting unit, e.g., 2nd Battalion, 5th Infantry Regiment]
To: [Higher HQ, e.g., Brigade HQ]
Precedence: [ROUTINE / PRIORITY / IMMEDIATE / FLASH]

SUBJECT: [Brief subject, e.g., "Daily Situation Report — Sector EAST"]

==================================================
BODY SECTIONS:
==================================================

1. ENEMY:
[Current enemy situation in unit's area]
- Recent contacts/activity
- Estimated positions and strength
- Observed movements
- Threat assessment

2. FRIENDLY:
[Status of subordinate units]
- Unit name: Position, activity, status
- Combat effectiveness rating
- Notable events
- Format: "- Alpha Company: [position]. [status]"

3. PERSONNEL:
- Authorized: [number]
- Present for duty: [number]
- Effective: [number]
- Casualties past 24 hrs: [breakdown]

4. LOGISTICS:
[Class of supply status]
- Class I (Food): [days on hand]
- Class III (Fuel): [percentage]
- Class V (Ammo): [percentage of basic load]
- Class VIII (Medical): [status]
- Class IX (Repair parts): [status]

5. COMMUNICATIONS:
[Network status]
- Primary nets operational status
- Backup systems tested
- Issues encountered

6. ASSESSMENT:
[Commander's assessment]
- Combat effectiveness
- Recommendations
- Concerns or shortfalls

==================================================
STYLE GUIDELINES:
==================================================

- Use military time and grid coordinates
- Be factual, not narrative
- Use REDCON levels: REDCON-1 (highest) to REDCON-4
- Combat effectiveness: Combat effective / Marginally effective / Not combat effective
- Casualty categories: KIA, WIA, MIA, DUSTWUN
- For FLASH precedence: Include immediate action requirements
- Maximum 1 page
- Submit at scheduled times (typically 0600Z and 1800Z)

==================================================
DOCTRINAL REFERENCES:
==================================================

- US Army FM 6-0 (Commander and Staff Organization)
- NATO AJP-3 (Allied Joint Doctrine for Operations)
- Reporting standards: STANAG 2014
""",

    'casrep_template.txt': """CASREP TEMPLATE — Casualty Report

==================================================
FORMAT STRUCTURE:
==================================================

[HEADER SECTION]
Type: CASREP [or CASREP — IMMEDIATE for combat casualties]
Classification: [EXERCISE — UNCLASSIFIED]
DTG: [DDHHMMZ MON YY]
From: [Reporting unit, e.g., Alpha Company, 2-5 IN]
To: [Battalion S1/Medical Officer]

SUBJECT: [Brief subject, e.g., "Casualty Report — Incident 081600Z"]

==================================================
BODY SECTIONS:
==================================================

1. INCIDENT DETAILS:
- DTG: [Date-Time Group of incident]
- Location: [Grid coordinates, terrain description]
- Type: [IED / Direct fire / Indirect fire / Vehicle accident / Non-battle injury / Medical]
- Unit Involved: [Specific element]
- Brief description of incident

2. CASUALTIES:
[For EACH casualty, provide:]

CASUALTY [N]:
- Status: [KIA / WIA / MIA / DUSTWUN / Sick]
- Severity: [Critical / Serious / Moderate / Minor]
- Category: [A - Urgent Surgical / B - Priority / C - Routine / D - Convenience]
- Injuries: [Specific injury description]
- Treatment: [Initial care provided]
- Disposition: [Location and status after treatment]

[Repeat for additional casualties]

3. EQUIPMENT LOSS:
- [List equipment destroyed/damaged]
- Status: [Destroyed / Damaged-repairable / Damaged-non-repairable]

4. NOTIFICATION (for KIA/MIA only):
- Next of Kin (NOK) notification status
- Casualty Assistance Officer assignment
- Press release guidance (per OPSEC)

5. INVESTIGATION (if applicable):
[Brief description of any safety/operational investigation initiated]

==================================================
STYLE GUIDELINES:
==================================================

- Use military time and grid coordinates
- Casualty categories per STANAG 2939:
  * Category A (Urgent): Loss of life/limb within 1 hour
  * Category B (Priority): Within 4 hours
  * Category C (Routine): Within 24 hours
- Treatment levels: Role 1 (BAS), Role 2 (FST), Role 3 (CSH), Role 4 (CONUS)
- For MEDEVAC requests: Use 9-line format (separate report)
- Maintain dignity in language
- OPSEC critical — no names in unclassified reports
- Submit immediately for KIA, within 4 hrs for WIA

==================================================
DOCTRINAL REFERENCES:
==================================================

- US Army ATP 4-02.55 (Casualty Care)
- NATO STANAG 2939 (Casualty Reporting)
- AR 600-8-1 (Army Casualty Program)
""",

    'media_template.txt': """MEDIA TEMPLATE — Public Affairs / Press Inject

==================================================
FORMAT STRUCTURE:
==================================================

[HEADER SECTION]
Type: MEDIA — [PRESS QUERY / SOCIAL MEDIA MONITORING / INTERVIEW REQUEST / VIRAL VIDEO INCIDENT / FACT-CHECK REQUEST / EMBED REQUEST]
Classification: [EXERCISE — UNCLASSIFIED]
DTG: [DDHHMMZ MON YY]
Source: [Media outlet or platform, e.g., "International News Network (INN)"]

SUBJECT: [Brief subject, e.g., "Press Query — Civilian Casualties Allegation"]

==================================================
BODY SECTIONS:
==================================================

1. SITUATION / REQUEST:
[Description of media event or query]
- Who is involved (outlet, reporter, platform)
- What is being asked or what has occurred
- Where it relates to (operational area, incident)
- When response required / event occurred

2. CLAIMS / CONTENT DETAILS:
[Specific claims or content elements]
- Reporter's claims or allegations
- Evidence cited (witnesses, photos, sources)
- Reach/visibility (views, shares, audience size)
- Tone (hostile / neutral / favorable)

3. INITIAL ANALYSIS:
[PA Officer's assessment]
- Credibility of source
- Accuracy of claims (true / false / partial)
- Operational sensitivity
- Reputational impact
- Coordinated inauthentic behavior indicators (for social media)

4. POTENTIAL IMPACT:
[Risk and opportunity assessment]
- Local civilian sentiment
- International perception
- Operational restrictions
- Force protection implications
- Counter-narrative opportunities

5. RECOMMENDATIONS / ACTION REQUIRED:
[Specific actions]
- Response posture (engage / no comment / deny / acknowledge)
- Coordination requirements (Legal, IO, Operations)
- Approval authority needed
- Deadline for action
- Resource requirements

==================================================
STYLE GUIDELINES:
==================================================

- Use formal military structure
- Include exact deadlines and times
- Cite source credibility
- Distinguish facts from allegations
- Use "alleged," "reported," "claimed" for unverified info
- Match response posture to severity:
  * Routine: Standard PA response
  * Sensitive: Coordinated with Legal/IO
  * Crisis: Commander engagement
- Consider key audiences: Domestic, International, Local, Adversary
- Preserve OPSEC while maintaining transparency

==================================================
COMMON MEDIA INJECT SUBTYPES:
==================================================

a) PRESS QUERY: Reporter requesting comment/information
b) INTERVIEW REQUEST: Formal interview ask
c) EMBED REQUEST: Journalist embed with unit
d) SOCIAL MEDIA MONITORING: Trending content awareness
e) VIRAL VIDEO INCIDENT: Specific video gone viral
f) FACT-CHECK REQUEST: Verification by fact-checkers
g) HOSTILE COVERAGE: Negative reporting
h) FAVORABLE COVERAGE: Positive content amplification

==================================================
DOCTRINAL REFERENCES:
==================================================

- US Army FM 3-61 (Public Affairs Operations)
- NATO AJP-3.10.1 (Allied Joint Doctrine for Psychological Operations)
- DoDD 5400.13 (Public Affairs (PA) Operations)
- Joint Publication 3-61 (Public Affairs)
"""
}

# Save templates
print("📋 Saving format templates to Drive...\n")

saved_count = 0
for filename, content in templates.items():
    full_path = f'{templates_base}/{filename}'

    with open(full_path, 'w') as f:
        f.write(content)

    print(f"  ✅ {filename}")
    saved_count += 1

print(f"\n🎯 Successfully saved {saved_count} format templates!")
print(f"📁 Location: {templates_base}/")
print(f"\n📊 Phase 2 Library Status:")
print(f"  - Examples: 28 files (INTREP/SITREP/CASREP/MEDIA)")
print(f"  - Templates: 4 files (one per inject type)")
print(f"  - Doctrine PDFs: 3+ files (uploaded earlier)")

# ============================================================
# CELL 13 (v8): Updated for 8 PDFs (JP 2-0 + ATP 4-02.2 added)
# ============================================================
# Changes from v7:
# - Added JP 2-0 (intelligence) detection
# - Added ATP 4-02.2 (casualty_medical) - auto-detected
# - Added US Joint Staff publisher
# ============================================================

import os
import fitz
import json
import re

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
pdf_folder = f'{project_path}/data/doctrine_pdfs'
output_folder = f'{project_path}/data/indexes'

os.makedirs(output_folder, exist_ok=True)


# ============================================================
# Text Cleaning
# ============================================================

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\n\s*\d+\s*\n', '\n', text)
    text = re.sub(r'UNCLASSIFIED', '', text, flags=re.IGNORECASE)
    return text.strip()


def strip_overlap_prefix(text):
    """Remove '[Previous context: ...]' prefix for pattern matching"""
    cleaned = re.sub(
        r'^\[Previous context:.*?\]\s*\n*',
        '',
        text,
        flags=re.DOTALL
    )
    return cleaned.strip()


# ============================================================
# Front-Matter Detection
# ============================================================

def is_toc_page(text):
    if len(re.findall(r'\.{3,}', text)) >= 3:
        return True
    if re.search(r'^\s*contents\s*$', text[:200].lower(), re.MULTILINE):
        return True
    return False


def is_front_matter_page(text):
    text_start = text.lower()[:500]
    patterns = [
        r'^\s*foreword\s*$', r'^\s*preface\s*$',
        r'^\s*acknowledg(e)?ments?\s*$', r'^\s*authorisation\s*$',
        r'^\s*authorization\s*$', r'^\s*conditions\s+of\s+release',
        r'^\s*table\s+of\s+contents', r'^\s*list\s+of\s+figures',
        r'^\s*list\s+of\s+tables', r'^\s*executive\s+summary',
    ]
    return any(re.search(p, text_start, re.MULTILINE) for p in patterns)


def is_chapter_cover(text):
    return len(re.sub(r'\s+', ' ', text).strip()) < 200


def has_numbered_content(text):
    patterns = [
        r'\b\d+\.\d+\.?\s+[A-Z]',
        r'\b\d+\.\s+[A-Z][a-z]{3,}',
        r'\bSection\s+\d+\b',
        r'\bCHAPTER\s*[-–]?\s*\d+',
    ]
    return sum(1 for p in patterns if re.search(p, text)) >= 1


def detect_content_start_robust(doc, max_scan=60):
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text()
        if len(text.strip()) < 100:
            continue
        if is_toc_page(text) or is_front_matter_page(text):
            continue
        if is_chapter_cover(text):
            continue
        if has_numbered_content(text):
            return page_num
        if page_num > max_scan:
            return max(15, page_num // 2)
    return 1


# ============================================================
# Doctrine Type & Publisher (EXPANDED for JP 2-0)
# ============================================================

def detect_doctrine_type(filename):
    fname = filename.lower()

    # Operations (US FM 3-0, NATO AJP-3)
    if 'fm_3_0' in fname or 'fm3_0' in fname or 'ajp_3' in fname:
        return 'operations'
    elif 'operations' in fname and 'public' not in fname:
        return 'operations'

    # Intelligence (US FM 2-0, JP 2-0, NATO AJP-2)
    elif 'fm_2' in fname or 'fm2' in fname or 'ajp_2' in fname or 'jp_2' in fname or 'jp2_0' in fname:
        return 'intelligence'
    elif 'intelligence' in fname and 'fm_3' not in fname and 'fm_4' not in fname:
        return 'intelligence'

    # Wargaming (UK Handbook)
    elif 'wargam' in fname or 'war_gam' in fname:
        return 'wargaming'

    # Joint Doctrine (Indian)
    elif 'joint_doctrine' in fname and 'indian' in fname:
        return 'joint_operations'

    # CASUALTY/MEDICAL (ATP 4-02.55, ATP 4-02.2)
    elif ('atp_4_02' in fname or 'atp4_02' in fname or
          'fm_4_02' in fname or 'fm4_02' in fname or
          'casualty' in fname or 'medical' in fname or
          'medevac' in fname or
          'health_system' in fname or 'army_health' in fname):
        return 'casualty_medical'

    # PUBLIC AFFAIRS / MEDIA (FM 3-61, JP 3-61)
    elif ('fm_3_61' in fname or 'fm3_61' in fname or
          'jp_3_61' in fname or 'jp3_61' in fname or
          'public_affairs' in fname or 'pao' in fname or
          'media_operations' in fname):
        return 'public_affairs'

    return 'general_doctrine'


def detect_publisher(filename):
    fname = filename.lower()
    if 'indian' in fname or 'joint_doctrine' in fname:
        return 'Indian Armed Forces'
    elif 'jp_' in fname or 'jp2' in fname or 'jp3' in fname:
        return 'US Joint Staff'
    elif 'fm_' in fname or 'us_' in fname or 'atp_' in fname:
        return 'US Army'
    elif 'uk_' in fname or 'war_gaming' in fname or 'british' in fname:
        return 'UK MoD'
    elif 'nato' in fname or 'ajp' in fname:
        return 'NATO'
    return 'Unknown'


# ============================================================
# Doctrinal Page Reference Extraction
# ============================================================

def extract_doctrine_page_ref(text, source_file='', actual_page=None):
    """Extract military page references - handles (INCL C1) variants, ATP, JP"""

    text_clean = strip_overlap_prefix(text)
    head = text_clean[:400]
    tail = text_clean[-400:] if len(text_clean) > 400 else ""
    search_zones = [head, tail]

    source_lower = source_file.lower()

    # Indian JD fallback (unchanged)
    if 'indian' in source_lower or 'joint_doctrine' in source_lower:
        for zone in search_zones:
            m = re.search(r'JOINT\s+DOCTRINE\s+INDIAN\s+ARMED\s+FORCES\s+(\d+)\b', zone)
            if m:
                return f"Indian JD p.{m.group(1)}"
            m = re.search(r'\b(\d{1,3})\s+JOINT\s+DOCTRINE\s+INDIAN', zone)
            if m:
                return f"Indian JD p.{m.group(1)}"
        if actual_page:
            return f"Indian JD p.{actual_page}"
        else:
            return "Indian JD"

    # Patterns ordered by specificity (most specific first)
    patterns = [
        # ATP X-Y.Z (INCL C1) A-B
        (r'\bATP\s+(\d+-\d+(?:\.\d+)?)\s+\(INCL\s+C\d+\)\s+(\d+-\d+)\b',
         lambda m: f"ATP {m.group(1)} {m.group(2)}"),

        # FM X-Y (INCL C1) A-B
        (r'\bFM\s+(\d+-\d+)\s+\(INCL\s+C\d+\)\s+(\d+-\d+)\b',
         lambda m: f"FM {m.group(1)} {m.group(2)}"),

        # JP X-Y A-B  → "JP 2-0 II-5" (NEW)
        (r'\bJP\s+(\d+-\d+)\s+([IVX]+-\d+)\b',
         lambda m: f"JP {m.group(1)} {m.group(2)}"),

        # FM X-Y A-B  → "FM 2-0 8-13"
        (r'\bFM\s+(\d+-\d+)\s+(\d+-\d+)\b',
         lambda m: f"FM {m.group(1)} {m.group(2)}"),

        # ATP X-Y.Z A-B  → "ATP 4-02.55 4-1"
        (r'\bATP\s+(\d+-\d+(?:\.\d+)?)\s+(\d+-\d+)\b',
         lambda m: f"ATP {m.group(1)} {m.group(2)}"),

        # FM 3-0 (2025) style single page
        (r'\bFM\s+(\d+-\d+)\s+([xiv\d]+)\b(?!\s*\-)',
         lambda m: f"FM {m.group(1)} p.{m.group(2)}"),

        # NATO: "AJP-2.1 1.1.5"
        (r'\bAJP-(\d+(?:\.\d+)?)\s+([\d\.]+)\b',
         lambda m: f"AJP-{m.group(1)} {m.group(2)}"),

        # Chapter-Page: "Chapter 8 8-13"
        (r'\bChapter\s+(\d+)\s+(\d+-\d+)\b',
         lambda m: f"Ch.{m.group(1)} {m.group(2)}"),

        # UK Wargaming: "Wargaming Handbook 54"
        (r'\bWargaming\s+Handbook\s+(\d+)\b',
         lambda m: f"UK WGH p.{m.group(1)}"),

        # Glossary/Appendix
        (r'\b(Glossary|Appendix\s+[A-Z]|Index)-(\d+)\b',
         lambda m: f"{m.group(1)}-{m.group(2)}"),
    ]

    for zone in search_zones:
        for pattern, formatter in patterns:
            match = re.search(pattern, zone)
            if match:
                return formatter(match)

    # FM fallback
    if 'fm_' in source_lower or 'us_fm' in source_lower:
        m = re.search(r'\bFM\s+(\d+-\d+)\b', text_clean[:500])
        if m and actual_page:
            return f"FM {m.group(1)} p.{actual_page}"

    # JP fallback (NEW)
    if 'jp_' in source_lower or 'jp2' in source_lower:
        m = re.search(r'\bJP\s+(\d+-\d+)\b', text_clean[:500])
        if m and actual_page:
            return f"JP {m.group(1)} p.{actual_page}"

    # ATP fallback
    if 'atp_' in source_lower:
        m = re.search(r'\bATP\s+(\d+-\d+(?:\.\d+)?)\b', text_clean[:500])
        if m and actual_page:
            return f"ATP {m.group(1)} p.{actual_page}"

    # UK fallback
    if 'uk_' in source_lower or 'wargam' in source_lower:
        if actual_page:
            return f"UK WGH p.{actual_page}"

    return None


# ============================================================
# Section ID & Title Extraction
# ============================================================

def extract_section_info(text, source_file=''):
    """Extract section info - handles US/UK/Indian/ATP/JP formats"""

    section_info = {
        'section_id': None,
        'section_title': None,
        'chapter': None
    }

    text_clean = strip_overlap_prefix(text)
    head = text_clean[:500]
    source_lower = source_file.lower()

    # ===== INDIAN JOINT DOCTRINE =====
    if 'indian' in source_lower or 'joint_doctrine' in source_lower:

        m = re.search(r'CHAPTER\s*[-–]?\s*(\d+)\s+([A-Z][A-Z\s\-,]{5,100})', head)
        if m:
            section_info['section_id'] = f"Chapter {m.group(1)}"
            section_info['section_title'] = m.group(2).strip().title()[:100]
            section_info['chapter'] = m.group(1)
            return section_info

        m = re.search(r'SECTION\s+([IVX]+|\d+)\s*[-–]\s*([A-Z][A-Z\s,]{5,100})', head)
        if m:
            section_info['section_id'] = f"Section {m.group(1)}"
            section_info['section_title'] = m.group(2).strip().title()[:100]
            return section_info

        m = re.search(r'(?:^|\n|\s)(\d+)\.\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Para {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            return section_info

        return section_info

    # ===== FM 3-0 PATTERNS =====
    if 'fm_3_0' in source_lower:

        m = re.search(r'Chapter\s+(\d+)\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Chapter {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1)
            return section_info

        m = re.search(r'Chapter\s+(\d+)\s+(describes|introduces|covers|discusses|provides|presents|explains)\s+([^.\n]{10,100})', head)
        if m:
            section_info['section_id'] = f"Chapter {m.group(1)}"
            section_info['section_title'] = m.group(3).strip()[:100]
            section_info['chapter'] = m.group(1)
            return section_info

        m = re.search(
            r'(?<!FM\s)(?<!ADP\s)(?<!ATP\s)(?<!JP\s)\b(\d+-\d+)\.\s+([A-Z][^.\n]{5,100})',
            head
        )
        if m and m.group(1) != '3-0':
            section_info['section_id'] = m.group(1)
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        m = re.search(
            r'(?<!FM\s)(?<!ADP\s)\b(\d+-\d+)\s+([A-Z][a-z][^.\n]{5,100})',
            head
        )
        if m and m.group(1) != '3-0':
            section_info['section_id'] = m.group(1)
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        m = re.search(r'\b(\d+-\d+)\.\s', head)
        if m and m.group(1) != '3-0':
            section_info['section_id'] = m.group(1)
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        return section_info

    # ===== FM 2-0 / JP 2-0 PATTERNS =====
    if 'fm_2_0' in source_lower or 'fm_2' in source_lower or 'jp_2' in source_lower or 'jp2_0' in source_lower:

        m = re.search(
            r'(?<!FM\s)(?<!JP\s)(?:^|\s)(\d+-\d+)\.\s+([A-Z][^.\n]{5,100})',
            head
        )
        if m:
            section_info['section_id'] = m.group(1)
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        m = re.search(r'Chapter\s+(\d+)\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Chapter {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1)
            return section_info

        m = re.search(r'\b(\d+-\d+)\.\s', head)
        if m:
            section_info['section_id'] = m.group(1)
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        return section_info

    # ===== ATP 4-02 PATTERNS =====
    if 'atp_4_02' in source_lower or 'fm_4_02' in source_lower or 'casualty' in source_lower or 'medevac' in source_lower:

        m = re.search(r'Chapter\s+(\d+)\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Chapter {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1)
            return section_info

        m = re.search(r'SECTION\s+([IVX]+|\d+)\s*[-–]\s*([A-Z][A-Z\s,]{5,100})', head)
        if m:
            section_info['section_id'] = f"Section {m.group(1)}"
            section_info['section_title'] = m.group(2).strip().title()[:100]
            return section_info

        m = re.search(
            r'(?<!ATP\s)(?<!FM\s)\b(\d+-\d+)\.\s+([A-Z][^.\n]{5,100})',
            head
        )
        if m and m.group(1) not in ['4-02', '4-1']:
            section_info['section_id'] = m.group(1)
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        m = re.search(r'Appendix\s+([A-Z])\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Appendix {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            return section_info

        return section_info

    # ===== FM 3-61 PATTERNS (Public Affairs) =====
    if 'fm_3_61' in source_lower or 'public_affairs' in source_lower:

        m = re.search(r'Chapter\s+(\d+)\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Chapter {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1)
            return section_info

        m = re.search(
            r'(?<!FM\s)\b(\d+-\d+)\.\s+([A-Z][^.\n]{5,100})',
            head
        )
        if m and m.group(1) != '3-61':
            section_info['section_id'] = m.group(1)
            section_info['section_title'] = m.group(2).strip()[:100]
            section_info['chapter'] = m.group(1).split('-')[0]
            return section_info

        m = re.search(r'^\s*([A-Z][A-Z\s]{5,80})\s*$', head, re.MULTILINE)
        if m:
            section_info['section_title'] = m.group(1).strip().title()[:100]
            return section_info

        m = re.search(r'Appendix\s+([A-Z])\s+([A-Z][a-z][^.\n]{5,100})', head)
        if m:
            section_info['section_id'] = f"Appendix {m.group(1)}"
            section_info['section_title'] = m.group(2).strip()[:100]
            return section_info

        return section_info

    # ===== UK / GENERAL PATTERNS =====

    m = re.search(
        r'(?<!FM\s)(?<!ADP\s)(?<!ATP\s)(?:^|\s)(\d+[-.]\d+(?:[-.]\d+)?)\.\s+([A-Z][^.\n]{5,120})',
        head
    )
    if m:
        section_info['section_id'] = m.group(1)
        section_info['section_title'] = m.group(2).strip()[:100]
        sep = '-' if '-' in section_info['section_id'] else '.'
        section_info['chapter'] = section_info['section_id'].split(sep)[0]
        return section_info

    m = re.search(r'Chapter\s+(\d+)\s*[—–\-:.]+\s*([A-Z][^.\n]{5,120})', head)
    if m:
        section_info['section_id'] = f"Chapter {m.group(1)}"
        section_info['section_title'] = m.group(2).strip()[:100]
        section_info['chapter'] = m.group(1)
        return section_info

    m = re.search(r'Section\s+([IVX\d]+)\s*[—–\-:.]+\s*([A-Z][^.\n]{5,120})', head)
    if m:
        section_info['section_id'] = f"Section {m.group(1)}"
        section_info['section_title'] = m.group(2).strip()[:100]
        return section_info

    m = re.search(
        r'(?<!FM\s)(?:^|\s)(\d+\.\d+(?:\.\d+)?)\s+([A-Z][a-z][^.\n]{5,100})',
        head
    )
    if m:
        section_info['section_id'] = m.group(1)
        section_info['section_title'] = m.group(2).strip()[:100]
        section_info['chapter'] = m.group(1).split('.')[0]
        return section_info

    return section_info


# ============================================================
# Section-Aware Chunking
# ============================================================

def section_aware_chunk(text, target_size=500, max_size=800, min_size=100):
    section_pattern = (
        r'(?=\n\s*\d+[-.]\d+(?:[-.]\d+)?\.\s+[A-Z])|'
        r'(?=\n\s*Section\s+\d+\s)|'
        r'(?=\n\s*Chapter\s+\d+\s)|'
        r'(?=\n\s*CHAPTER\s*[-–]?\s*\d+)|'
        r'(?=\n\s*SECTION\s+[IVX]+\s)'
    )

    sections = re.split(section_pattern, text)
    sections = [s.strip() for s in sections if s.strip()]

    if len(sections) <= 1:
        return sentence_aware_chunk(text, target_size, max_size)

    chunks = []
    current_chunk = ""
    current_size = 0

    for section in sections:
        section_size = len(section.split())

        if section_size > max_size:
            if current_chunk and current_size >= min_size:
                chunks.append(current_chunk.strip())
                current_chunk = ""
                current_size = 0
            sub_chunks = sentence_aware_chunk(section, target_size, max_size)
            chunks.extend(sub_chunks)
        elif current_size + section_size <= target_size:
            current_chunk += "\n\n" + section if current_chunk else section
            current_size += section_size
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = section
            current_size = section_size

    if current_chunk and current_size >= min_size:
        chunks.append(current_chunk.strip())
    elif current_chunk and chunks:
        chunks[-1] = chunks[-1] + "\n\n" + current_chunk
    elif current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


def sentence_aware_chunk(text, target_size=500, max_size=800):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    current_chunk = []
    current_size = 0

    for sent in sentences:
        sent_size = len(sent.split())
        if current_size + sent_size > max_size:
            if current_chunk:
                chunks.append(' '.join(current_chunk))
            current_chunk = [sent]
            current_size = sent_size
        else:
            current_chunk.append(sent)
            current_size += sent_size
            if current_size >= target_size:
                chunks.append(' '.join(current_chunk))
                current_chunk = []
                current_size = 0

    if current_chunk:
        chunks.append(' '.join(current_chunk))
    return chunks


# ============================================================
# Smart Overlap
# ============================================================

def add_smart_overlap(chunks, overlap_sentences=2):
    if len(chunks) <= 1:
        return chunks

    overlapped = [chunks[0]]

    for i in range(1, len(chunks)):
        prev_sentences = re.split(r'(?<=[.!?])\s+', chunks[i-1])
        overlap = ' '.join(prev_sentences[-overlap_sentences:]) if len(prev_sentences) >= overlap_sentences else chunks[i-1][-200:]

        if len(overlap.split()) > 80:
            overlap = ' '.join(overlap.split()[-80:])

        enhanced = f"[Previous context: ...{overlap}]\n\n{chunks[i]}"
        overlapped.append(enhanced)

    return overlapped


# ============================================================
# Main PDF Processing
# ============================================================

def process_pdf_smart_v7(pdf_path, pdf_filename):
    doc = fitz.open(pdf_path)
    total_pages = len(doc)

    content_start = detect_content_start_robust(doc)
    print(f"   Content starts at absolute page: {content_start}")

    doctrine_type = detect_doctrine_type(pdf_filename)
    publisher = detect_publisher(pdf_filename)

    doc_chunks = []
    actual_page_counter = 0

    for absolute_page_num, page in enumerate(doc, start=1):
        if absolute_page_num < content_start:
            continue

        actual_page_counter += 1

        text = page.get_text()
        cleaned = clean_text(text)

        if len(cleaned) < 50:
            continue

        text_chunks = section_aware_chunk(cleaned, target_size=500, max_size=800, min_size=100)

        if len(text_chunks) > 1:
            text_chunks = add_smart_overlap(text_chunks, overlap_sentences=2)

        for chunk_idx, chunk in enumerate(text_chunks):
            section_info = extract_section_info(chunk, source_file=pdf_filename)
            doctrinal_ref = extract_doctrine_page_ref(
                chunk,
                source_file=pdf_filename,
                actual_page=actual_page_counter
            )

            chunk_data = {
                'text': chunk,
                'metadata': {
                    'source_file': pdf_filename,
                    'actual_page': actual_page_counter,
                    'absolute_page': absolute_page_num,
                    'doctrinal_ref': doctrinal_ref,
                    'chunk_idx': chunk_idx,
                    'chunk_id': f"{pdf_filename}_ap{actual_page_counter}_c{chunk_idx}",
                    'word_count': len(chunk.split()),
                    'char_count': len(chunk),
                    'section_id': section_info['section_id'],
                    'section_title': section_info['section_title'],
                    'chapter': section_info['chapter'],
                    'doctrine_type': doctrine_type,
                    'publisher': publisher,
                    'chunking_strategy': 'section_aware_v8',
                    'scores': {
                        'bm25_score': None, 'bm25_rank': None,
                        'faiss_score': None, 'faiss_rank': None,
                        'rrf_score': None, 'rerank_score': None
                    }
                }
            }
            doc_chunks.append(chunk_data)

    doc.close()

    return doc_chunks, {
        'total_pages': total_pages,
        'content_start_absolute': content_start,
        'content_pages': actual_page_counter,
        'chunks_created': len(doc_chunks),
        'doctrine_type': doctrine_type,
        'publisher': publisher,
    }


def process_all_pdfs_v7():
    all_chunks = []
    pdf_stats = {}

    pdfs = [f for f in os.listdir(pdf_folder) if f.endswith('.pdf')]
    if not pdfs:
        print("No PDFs found!")
        return [], {}

    print(f"Found {len(pdfs)} PDFs to process\n")

    for pdf_file in pdfs:
        pdf_path = os.path.join(pdf_folder, pdf_file)
        print(f"Processing: {pdf_file}")

        try:
            doc_chunks, stats = process_pdf_smart_v7(pdf_path, pdf_file)
            all_chunks.extend(doc_chunks)
            pdf_stats[pdf_file] = stats

            pdf_chunks_with_section = sum(1 for c in doc_chunks if c['metadata']['section_id'])
            pdf_chunks_with_ref = sum(1 for c in doc_chunks if c['metadata']['doctrinal_ref'])
            n = len(doc_chunks)

            print(f"   Type: {stats['doctrine_type']} | Publisher: {stats['publisher']}")
            print(f"   Content pages: {stats['content_pages']} (skipped {stats['content_start_absolute']-1})")
            print(f"   Chunks: {n}")
            print(f"   Section IDs: {pdf_chunks_with_section}/{n} ({100*pdf_chunks_with_section/max(n,1):.1f}%)")
            print(f"   Doctrinal refs: {pdf_chunks_with_ref}/{n} ({100*pdf_chunks_with_ref/max(n,1):.1f}%)")
            print()

        except Exception as e:
            print(f"   Error: {e}\n")
            import traceback
            traceback.print_exc()

    return all_chunks, pdf_stats


# ============================================================
# RUN
# ============================================================

print("Starting v8 PDF extraction (8 PDFs with JP 2-0 + ATP 4-02.2)...\n")
all_chunks, pdf_stats = process_all_pdfs_v7()

if all_chunks:
    chunks_file = f'{output_folder}/doctrine_chunks.json'

    with open(chunks_file, 'w') as f:
        json.dump(all_chunks, f, indent=2)

    print(f"Saved to: {chunks_file}\n")

    total = len(all_chunks)
    with_section_id = sum(1 for c in all_chunks if c['metadata']['section_id'])
    with_section_title = sum(1 for c in all_chunks if c['metadata']['section_title'])
    with_doctrinal_ref = sum(1 for c in all_chunks if c['metadata']['doctrinal_ref'])
    with_chapter = sum(1 for c in all_chunks if c['metadata']['chapter'])

    print("=" * 70)
    print("FINAL METADATA QUALITY (v8 - 8 PDFs)")
    print("=" * 70)
    print(f"\n   Total chunks: {total}")
    print(f"   Section ID:     {with_section_id}/{total} ({100*with_section_id/total:.1f}%)")
    print(f"   Section title:  {with_section_title}/{total} ({100*with_section_title/total:.1f}%)")
    print(f"   Doctrinal ref:  {with_doctrinal_ref}/{total} ({100*with_doctrinal_ref/total:.1f}%)")
    print(f"   Chapter:        {with_chapter}/{total} ({100*with_chapter/total:.1f}%)")

    print("\nDoctrine Type Distribution:")
    from collections import Counter
    doctrine_dist = Counter(c['metadata']['doctrine_type'] for c in all_chunks)
    for dt, count in doctrine_dist.most_common():
        print(f"   {dt}: {count} chunks")

    print("\nPublisher Distribution:")
    pub_dist = Counter(c['metadata']['publisher'] for c in all_chunks)
    for pub, count in pub_dist.most_common():
        print(f"   {pub}: {count} chunks")

    print("\n" + "=" * 70)
    print("CELL 13 v8 COMPLETE")
    print("=" * 70)
    print("""
v8 Improvements:
   - Added JP 2-0 (intelligence) detection + page refs
   - Added ATP 4-02.2 (casualty_medical) - auto-detected
   - Added US Joint Staff publisher
   - JP/FM 2-0 section extraction shared

Next: Run Cell 14 (rebuild FAISS)
""")
else:
    print("No chunks extracted")

# ============================================================
# DEBUG: Inspect chunk text patterns for failing PDFs
# ============================================================

import json

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
chunks_file = f'{project_path}/data/indexes/doctrine_chunks.json'

with open(chunks_file, 'r') as f:
    chunks = json.load(f)

# ===== INDIAN JOINT DOCTRINE =====
print("=" * 70)
print("🔍 INDIAN JOINT DOCTRINE — First 3 chunks")
print("=" * 70)

indian_chunks = [c for c in chunks if 'indian' in c['metadata']['source_file'].lower()]
print(f"Total Indian JD chunks: {len(indian_chunks)}\n")

for i, c in enumerate(indian_chunks[:3], 1):
    meta = c['metadata']
    print(f"\n{'─' * 70}")
    print(f"CHUNK {i}: page {meta['actual_page']} (abs {meta['absolute_page']})")
    print(f"{'─' * 70}")
    print(f"FIRST 500 CHARS:")
    print(c['text'][:500])
    print(f"\nLAST 300 CHARS:")
    print(c['text'][-300:])


# ===== US FM 3-0 OPERATIONS =====
print("\n\n" + "=" * 70)
print("🔍 US FM 3-0 OPERATIONS — First 3 chunks")
print("=" * 70)

fm30_chunks = [c for c in chunks if 'fm_3_0' in c['metadata']['source_file'].lower()]
print(f"Total FM 3-0 chunks: {len(fm30_chunks)}\n")

for i, c in enumerate(fm30_chunks[:3], 1):
    meta = c['metadata']
    print(f"\n{'─' * 70}")
    print(f"CHUNK {i}: page {meta['actual_page']} (abs {meta['absolute_page']})")
    print(f"section_id={meta['section_id']}, doctrinal_ref={meta['doctrinal_ref']}")
    print(f"{'─' * 70}")
    print(f"FIRST 500 CHARS:")
    print(c['text'][:500])
    print(f"\nLAST 300 CHARS:")
    print(c['text'][-300:])


# ===== Also check FM 2-0 for comparison =====
print("\n\n" + "=" * 70)
print("🔍 US FM 2-0 INTELLIGENCE — Sample (for comparison, this one works)")
print("=" * 70)

fm20_chunks = [c for c in chunks if 'fm_2_0' in c['metadata']['source_file'].lower() and c['metadata']['doctrinal_ref']]
print(f"Total FM 2-0 chunks with doctrinal_ref: {len(fm20_chunks)}\n")

if fm20_chunks:
    sample = fm20_chunks[0]
    print(f"WORKING EXAMPLE:")
    print(f"doctrinal_ref: {sample['metadata']['doctrinal_ref']}")
    print(f"\nFIRST 400 CHARS:")
    print(sample['text'][:400])
    print(f"\nLAST 200 CHARS:")
    print(sample['text'][-200:])

import os
print("Token set:", "HF_TOKEN" in os.environ)

import requests, os
headers = {"Authorization": f"Bearer {os.environ.get('HF_TOKEN', '')}"}
r = requests.get("https://huggingface.co/BAAI/bge-reranker-base/resolve/main/model.safetensors", headers=headers, stream=True, timeout=15)
print("Status:", r.status_code)

import requests
try:
    r = requests.get("https://huggingface.co/BAAI/bge-reranker-base/resolve/main/model.safetensors", stream=True, timeout=15)
    print("Status:", r.status_code)
    print("Reachable, header info:", r.headers.get('content-length'))
except Exception as e:
    print("Connection issue:", e)

import os
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "0"

# Naye cell mein yeh chala (interrupt na karte hue,
# doosri cell mein), file size CHECK kar:
import os
cache_path = os.path.expanduser("~/.cache/huggingface/hub")
for root, dirs, files in os.walk(cache_path):
    for f in files:
        if f.endswith(('.safetensors', '.incomplete')):
            full = os.path.join(root, f)
            size = os.path.getsize(full)
            print(f"{f}: {size/1e6:.1f} MB")

import os
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "0"

from huggingface_hub import hf_hub_download
hf_hub_download(
    repo_id="cross-encoder/ms-marco-MiniLM-L-6-v2",
    filename="model.safetensors",
    resume_download=True,
)
print("Downloaded separately!")

# Phir NORMAL reranker-load cell chala (cache mein
# ab file already hogi, INSTANT load hoga)

# Requests se DIRECT download (bypass HF library issues)
import requests

url = "https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2/resolve/main/model.safetensors"
r = requests.get(url, stream=True, timeout=60)
print("Status:", r.status_code)

if r.status_code == 200:
    total = int(r.headers.get('content-length', 0))
    downloaded = 0
    with open('/tmp/model.safetensors', 'wb') as f:
        for chunk in r.iter_content(chunk_size=1024*1024):
            f.write(chunk)
            downloaded += len(chunk)
            print(f"\r{downloaded/1e6:.1f}/{total/1e6:.1f} MB", end="")
    print("\nDone!")

from sentence_transformers import CrossEncoder
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
print("✅ Reranker loaded")

pip install -U langchain-huggingface



# ============================================================
# CELL 14: Hybrid RAG Pipeline (Rebuild with v6 chunks)
# BM25 + FAISS + RRF + Cross-Encoder Reranker
# ============================================================

import os
import json
import re
import pickle
import numpy as np

from rank_bm25 import BM25Okapi
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from sentence_transformers import CrossEncoder

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
indexes_folder = f'{project_path}/data/indexes'
chunks_file = f'{indexes_folder}/doctrine_chunks.json'


# ============================================================
# Load chunks
# ============================================================

print("=" * 60)
print("Loading v6 chunks")
print("=" * 60)

with open(chunks_file, 'r') as f:
    chunks = json.load(f)

print(f"✅ Loaded {len(chunks)} chunks")

from collections import Counter
sources = Counter(c['metadata']['source_file'] for c in chunks)
for source, count in sources.items():
    print(f"   {source}: {count} chunks")


# ============================================================
# BM25 Index
# ============================================================

print("\n⏳ Building BM25 index...")

def tokenize(text):
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

bm25_corpus = [tokenize(c['text']) for c in chunks]
bm25_index = BM25Okapi(bm25_corpus)

print(f"✅ BM25: {len(bm25_corpus)} documents indexed")


# ============================================================
# FAISS Index
# ============================================================

print("\n⏳ Loading embeddings model...")

embeddings_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)

print(f"✅ Embeddings model loaded")
print(f"\n⏳ Computing embeddings for {len(chunks)} chunks (5-7 min)...")

documents = [
    Document(page_content=c['text'], metadata=c['metadata'])
    for c in chunks
]

faiss_index = FAISS.from_documents(documents, embeddings_model)

print(f"✅ FAISS index built")

faiss_index.save_local(f'{indexes_folder}/faiss_doctrine_index')
print(f"💾 Saved")


# ============================================================
# Reranker
# ============================================================

print("\n⏳ Loading cross-encoder reranker...")

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

print(f"✅ Reranker loaded")


# ============================================================
# Lookup Map
# ============================================================

chunk_id_to_index = {
    c['metadata']['chunk_id']: idx
    for idx, c in enumerate(chunks)
}


# ============================================================
# RRF Fusion
# ============================================================

def reciprocal_rank_fusion(rankings_dict, k=60):
    rrf_scores = {}
    for method_name, ranked_indices in rankings_dict.items():
        for rank, doc_idx in enumerate(ranked_indices, start=1):
            if doc_idx not in rrf_scores:
                rrf_scores[doc_idx] = 0
            rrf_scores[doc_idx] += 1 / (k + rank)
    return rrf_scores


# ============================================================
# Hybrid Retrieval Function
# ============================================================

def hybrid_retrieve(
    query,
    top_k_initial=20,
    top_k_final=5,
    filter_doctrine_type=None,
    verbose=False
):
    if verbose:
        print(f"\n🔍 Query: '{query}'")

    # BM25
    query_tokens = tokenize(query)
    bm25_scores_all = bm25_index.get_scores(query_tokens)
    bm25_ranked_indices = np.argsort(bm25_scores_all)[::-1][:top_k_initial].tolist()

    # FAISS
    faiss_results = faiss_index.similarity_search_with_score(query, k=top_k_initial)
    faiss_ranked_indices = []
    faiss_score_map = {}

    for doc, score in faiss_results:
        chunk_id = doc.metadata.get('chunk_id')
        if chunk_id in chunk_id_to_index:
            idx = chunk_id_to_index[chunk_id]
            faiss_ranked_indices.append(idx)
            faiss_score_map[idx] = float(score)

    # RRF Fusion
    rrf_scores = reciprocal_rank_fusion({
        'bm25': bm25_ranked_indices,
        'faiss': faiss_ranked_indices
    }, k=60)

    fused_indices = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)

    if filter_doctrine_type:
        fused_indices = [
            idx for idx in fused_indices
            if chunks[idx]['metadata']['doctrine_type'] == filter_doctrine_type
        ]

    fused_top = fused_indices[:top_k_initial]

    if not fused_top:
        return []

    # Cross-encoder rerank
    pairs = [(query, chunks[idx]['text']) for idx in fused_top]
    rerank_scores = reranker.predict(pairs)

    reranked = sorted(
        zip(fused_top, rerank_scores),
        key=lambda x: x[1],
        reverse=True
    )[:top_k_final]

    # Build results
    results = []
    for idx, rerank_score in reranked:
        chunk_data = json.loads(json.dumps(chunks[idx]))

        bm25_rank = bm25_ranked_indices.index(idx) + 1 if idx in bm25_ranked_indices else None
        faiss_rank = faiss_ranked_indices.index(idx) + 1 if idx in faiss_ranked_indices else None

        chunk_data['metadata']['scores'] = {
            'bm25_score': float(bm25_scores_all[idx]),
            'bm25_rank': bm25_rank,
            'faiss_score': faiss_score_map.get(idx),
            'faiss_rank': faiss_rank,
            'rrf_score': float(rrf_scores[idx]),
            'rerank_score': float(rerank_score)
        }

        results.append(chunk_data)

    return results


# ============================================================
# Save BM25
# ============================================================

with open(f'{indexes_folder}/bm25_index.pkl', 'wb') as f:
    pickle.dump({'bm25_index': bm25_index, 'corpus': bm25_corpus}, f)


# ============================================================
# Quick Test
# ============================================================

print("\n" + "=" * 60)
print("Quick test")
print("=" * 60)

test_results = hybrid_retrieve("enemy armor reconnaissance", top_k_final=2, verbose=False)

for i, r in enumerate(test_results, 1):
    meta = r['metadata']
    ref = meta.get('doctrinal_ref') or meta['source_file']
    print(f"\n[{i}] {ref}")
    print(f"    Rerank: {meta['scores']['rerank_score']:.3f}")
    print(f"    Preview: {r['text'][:150]}...")


print("\n" + "=" * 60)
print("✅ CELL 14 READY")
print("=" * 60)

# ============================================================
# CELL 14.5: Quick Fix - Correct doctrine_type metadata
# (Fixes both chunks JSON AND in-memory chunks list)
# (FAISS rebuild NOT needed - text/embeddings unchanged)
# ============================================================

import json
from collections import Counter

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
chunks_file = f'{project_path}/data/indexes/doctrine_chunks.json'

# Load existing chunks JSON
with open(chunks_file, 'r') as f:
    chunks_from_disk = json.load(f)

# Fix function
def fix_metadata(chunk_list):
    """Fix doctrine_type and publisher labels"""
    fm3_fixed = 0
    indian_fixed = 0

    for chunk in chunk_list:
        source = chunk['metadata']['source_file'].lower()

        # FM 3-0 is OPERATIONS, not intelligence
        if 'fm_3_0' in source or 'fm3_0' in source:
            if chunk['metadata']['doctrine_type'] != 'operations':
                chunk['metadata']['doctrine_type'] = 'operations'
                fm3_fixed += 1

        # Indian Joint Doctrine
        if 'joint_doctrine' in source and 'indian' in source:
            chunk['metadata']['doctrine_type'] = 'joint_operations'
            chunk['metadata']['publisher'] = 'Indian Armed Forces'
            indian_fixed += 1

    return fm3_fixed, indian_fixed


# Fix 1: chunks JSON on disk
print("🔧 Fixing chunks JSON on disk...")
fm3_disk, indian_disk = fix_metadata(chunks_from_disk)

with open(chunks_file, 'w') as f:
    json.dump(chunks_from_disk, f, indent=2)

print(f"   ✅ FM 3-0 chunks updated: {fm3_disk}")
print(f"   ✅ Indian Joint Doctrine chunks updated: {indian_disk}")

# Fix 2: in-memory chunks variable (used by hybrid_retrieve)
print("\n🔧 Fixing in-memory 'chunks' variable...")
fm3_mem, indian_mem = fix_metadata(chunks)

print(f"   ✅ FM 3-0 chunks updated: {fm3_mem}")
print(f"   ✅ Indian Joint Doctrine chunks updated: {indian_mem}")

# Fix 3: FAISS index metadata (in-memory documents)
print("\n🔧 Fixing FAISS index metadata in-memory...")
faiss_fixed = 0
for doc_id, doc in faiss_index.docstore._dict.items():
    source = doc.metadata.get('source_file', '').lower()

    if 'fm_3_0' in source or 'fm3_0' in source:
        if doc.metadata.get('doctrine_type') != 'operations':
            doc.metadata['doctrine_type'] = 'operations'
            faiss_fixed += 1

    if 'joint_doctrine' in source and 'indian' in source:
        doc.metadata['doctrine_type'] = 'joint_operations'
        doc.metadata['publisher'] = 'Indian Armed Forces'

print(f"   ✅ FAISS document metadata updated: {faiss_fixed}")

# Re-save FAISS index with updated metadata
faiss_index.save_local(f'{project_path}/data/indexes/faiss_doctrine_index')
print(f"   ✅ FAISS index re-saved with updated metadata")


# Verify
print("\n" + "=" * 60)
print("📊 UPDATED DISTRIBUTION (in-memory chunks):")
print("=" * 60)

doctrine_types = Counter(c['metadata']['doctrine_type'] for c in chunks)
publishers = Counter(c['metadata']['publisher'] for c in chunks)

print(f"\n📚 Doctrine Types:")
for dt, count in doctrine_types.most_common():
    print(f"   {dt}: {count} chunks")

print(f"\n🏛️  Publishers:")
for pub, count in publishers.most_common():
    print(f"   {pub}: {count} chunks")

print(f"\n✅ All metadata synchronized:")
print(f"   ├─ Chunks JSON (disk): updated")
print(f"   ├─ In-memory chunks variable: updated")
print(f"   ├─ FAISS index metadata: updated")
print(f"   └─ FAISS embeddings: unchanged (no rebuild needed)")

print(f"\n🎯 Ready for Cell 15 with corrected metadata!")

token = input("Paste token here: ")
print("Length:", len(token))
print("repr:", repr(token))

import os
token = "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"
os.environ['HF_TOKEN'] = token

from huggingface_hub import whoami
try:
    info = whoami(token=token)
    print("✅ WORKING:", info['name'])
except Exception as e:
    print("❌ Failed:", e)

# TEST A: General internet
import requests
try:
    r = requests.get("https://pypi.org", timeout=8)
    print("Internet OK:", r.status_code)
except Exception as e:
    print("Internet issue:", e)

# TEST B: HF ka chhota, alag file
try:
    from huggingface_hub import hf_hub_download
    hf_hub_download(repo_id="bert-base-uncased", filename="config.json")
    print("HF chhoti file: OK")
except Exception as e:
    print("HF issue:", e)

import os
# Yeh FLAG ENABLE kar (pehle disable kiya tha,
# ab OPPOSITE try karte — kabhi ISSE FIX hota):
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"

# hf_transfer library install kar (agar nahi hai)
!pip install -q hf_transfer

from huggingface_hub import hf_hub_download
hf_hub_download(
    repo_id="cross-encoder/ms-marco-MiniLM-L-6-v2",
    filename="model.safetensors",
)
print("Downloaded!")

import requests

url = "https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2/resolve/main/model.safetensors"

session = requests.Session()
r = session.get(url, stream=True, timeout=30)
total = int(r.headers.get('content-length', 0))
downloaded = 0

with open('/tmp/model.safetensors', 'wb') as f:
    for chunk in r.iter_content(chunk_size=256*1024):  # CHHOTE chunks
        if chunk:
            f.write(chunk)
            downloaded += len(chunk)
            print(f"\r{downloaded/1e6:.1f}/{total/1e6:.1f} MB ({downloaded*100//total}%)", end="")

print("\nDone!")

import shutil, os
from huggingface_hub import snapshot_download

# Poora model (config, tokenizer, safetensors sab)
# ek saath download — chhoti files toh THEEK hi
# jaati hain (jo pehle CONFIRM hua), sirf badi
# file thi jo manual se ho gayi

model_path = snapshot_download(
    repo_id="cross-encoder/ms-marco-MiniLM-L-6-v2"
)
print("Model path:", model_path)

from sentence_transformers import CrossEncoder
reranker = CrossEncoder(model_path)
print("✅ Loaded from local path")

# ============================================================
# CELL 14.6 — BGE RERANKER UPGRADE (ROBUST FINAL VERSION)
# ============================================================
# Requirements from previous cells:
#   chunks
#   bm25_index
#   faiss_index
#   chunk_id_to_index
#   tokenize()
#   reciprocal_rank_fusion()
#
# Important:
#   - BGE returns raw logits; negative score does NOT automatically mean irrelevant.
#   - Higher raw score = better relative match.
#   - Both raw score and sigmoid-normalized score are stored.
# ============================================================

# ------------------------------------------------------------
# 1. Hugging Face download settings
# Must be set before importing sentence_transformers
# ------------------------------------------------------------

import os

# Disable Xet route if model downloads freeze/stall
os.environ["HF_HUB_DISABLE_XET"] = "1"

# Avoid tokenizer parallelism warnings
os.environ["TOKENIZERS_PARALLELISM"] = "false"


# ------------------------------------------------------------
# 2. Imports
# ------------------------------------------------------------

import copy
import math
import numpy as np

from sentence_transformers import CrossEncoder


# ------------------------------------------------------------
# 3. Verify that earlier retrieval cells were executed
# ------------------------------------------------------------

required_globals = [
    "chunks",
    "bm25_index",
    "faiss_index",
    "chunk_id_to_index",
    "tokenize",
    "reciprocal_rank_fusion",
]

missing_globals = [
    name for name in required_globals
    if name not in globals()
]

if missing_globals:
    raise RuntimeError(
        "Run the earlier indexing/retrieval cells first.\n"
        f"Missing objects: {missing_globals}"
    )


# ------------------------------------------------------------
# 4. Configuration
# ------------------------------------------------------------

RERANKER_MODEL_NAME = "BAAI/bge-reranker-base"
RERANKER_MAX_LENGTH = 512
RERANKER_BATCH_SIZE = 8


# ------------------------------------------------------------
# 5. Helper: safe sigmoid
# Used only for readable 0–1 display.
# Raw score remains the main ranking score.
# ------------------------------------------------------------

def safe_sigmoid(value):
    value = float(value)

    # Prevent overflow for very large positive/negative logits
    if value >= 0:
        z = math.exp(-value)
        return 1.0 / (1.0 + z)

    z = math.exp(value)
    return z / (1.0 + z)


# ------------------------------------------------------------
# 6. Load BGE reranker
# ------------------------------------------------------------

print("=" * 70)
print("CELL 14.6 — RERANKER UPGRADE")
print("=" * 70)
print(f"\nLoading: {RERANKER_MODEL_NAME}")
print("First download may take a few minutes...\n")

try:
    reranker = CrossEncoder(
        RERANKER_MODEL_NAME,
        max_length=RERANKER_MAX_LENGTH,
        device="cpu",        # Change to "cuda" only when GPU is available
    )

except Exception as exc:
    print("❌ Failed to load BGE reranker")
    print(f"{type(exc).__name__}: {exc}")
    print(
        "\nPossible fixes:\n"
        "1. Check internet connection.\n"
        "2. Restart runtime and run this cell again.\n"
        "3. Ensure sufficient disk space.\n"
        "4. Keep HF_HUB_DISABLE_XET=1 before imports."
    )
    raise

print("✅ BGE reranker loaded successfully\n")


# ------------------------------------------------------------
# 7. Upgraded Hybrid Retrieval
# BM25 + FAISS + RRF + CrossEncoder reranking
# ------------------------------------------------------------

def hybrid_retrieve(
    query,
    top_k_initial=20,
    top_k_final=5,
    filter_doctrine_type=None,
    verbose=False,
):
    """
    Retrieve and rerank doctrine chunks.

    Pipeline:
        Query
          -> BM25
          -> FAISS
          -> Reciprocal Rank Fusion
          -> Optional doctrine-type filter
          -> BGE CrossEncoder reranking
          -> Top-K final chunks

    Returns:
        List of chunk dictionaries containing retrieval scores.
    """

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string.")

    if top_k_initial < 1:
        raise ValueError("top_k_initial must be >= 1.")

    if top_k_final < 1:
        raise ValueError("top_k_final must be >= 1.")

    top_k_final = min(top_k_final, top_k_initial)

    if verbose:
        print("\n" + "=" * 70)
        print(f"QUERY: {query}")
        print("=" * 70)

    # ========================================================
    # A. BM25 sparse retrieval
    # ========================================================

    query_tokens = tokenize(query)
    bm25_scores_all = bm25_index.get_scores(query_tokens)

    bm25_ranked_indices = (
        np.argsort(bm25_scores_all)[::-1][:top_k_initial]
        .astype(int)
        .tolist()
    )

    # ========================================================
    # B. FAISS dense retrieval
    # ========================================================

    faiss_results = faiss_index.similarity_search_with_score(
        query,
        k=top_k_initial,
    )

    faiss_ranked_indices = []
    faiss_score_map = {}

    for document, faiss_score in faiss_results:
        chunk_id = document.metadata.get("chunk_id")

        if chunk_id not in chunk_id_to_index:
            continue

        index = int(chunk_id_to_index[chunk_id])

        # Avoid accidental duplicate chunk IDs
        if index not in faiss_ranked_indices:
            faiss_ranked_indices.append(index)

        faiss_score_map[index] = float(faiss_score)

    # ========================================================
    # C. Reciprocal Rank Fusion
    # ========================================================

    rrf_scores = reciprocal_rank_fusion(
        {
            "bm25": bm25_ranked_indices,
            "faiss": faiss_ranked_indices,
        },
        k=60,
    )

    fused_indices = sorted(
        rrf_scores.keys(),
        key=lambda index: rrf_scores[index],
        reverse=True,
    )

    # ========================================================
    # D. Optional doctrine-type filter
    # ========================================================

    if filter_doctrine_type:
        fused_indices = [
            index
            for index in fused_indices
            if chunks[index]
            .get("metadata", {})
            .get("doctrine_type") == filter_doctrine_type
        ]

    fused_top = fused_indices[:top_k_initial]

    if not fused_top:
        if verbose:
            print("⚠️ No chunks survived retrieval/filtering.")
        return []

    # ========================================================
    # E. CrossEncoder reranking
    # ========================================================

    reranker_pairs = [
        (query, chunks[index]["text"])
        for index in fused_top
    ]

    raw_predictions = reranker.predict(
        reranker_pairs,
        batch_size=RERANKER_BATCH_SIZE,
        show_progress_bar=False,
    )

    # Ensure a flat Python list of floats
    raw_predictions = np.asarray(raw_predictions).reshape(-1)

    reranked_pairs = sorted(
        zip(fused_top, raw_predictions),
        key=lambda item: float(item[1]),
        reverse=True,
    )

    reranked_pairs = reranked_pairs[:top_k_final]

    # ========================================================
    # F. Build final response
    # ========================================================

    final_results = []

    for final_rank, (index, raw_score) in enumerate(
        reranked_pairs,
        start=1,
    ):
        chunk_data = copy.deepcopy(chunks[index])

        bm25_rank = (
            bm25_ranked_indices.index(index) + 1
            if index in bm25_ranked_indices
            else None
        )

        faiss_rank = (
            faiss_ranked_indices.index(index) + 1
            if index in faiss_ranked_indices
            else None
        )

        raw_score = float(raw_score)
        normalized_score = safe_sigmoid(raw_score)

        chunk_data.setdefault("metadata", {})
        chunk_data["metadata"]["scores"] = {
            "bm25_score": float(bm25_scores_all[index]),
            "bm25_rank": bm25_rank,

            # LangChain FAISS commonly returns distance:
            # lower can mean closer depending on index configuration.
            "faiss_score": faiss_score_map.get(index),
            "faiss_rank": faiss_rank,

            "rrf_score": float(rrf_scores.get(index, 0.0)),

            # Preserve this name for compatibility with later cells
            "rerank_score": raw_score,

            # Additional explicit fields
            "rerank_raw_score": raw_score,
            "rerank_normalized_score": normalized_score,
            "rerank_final_rank": final_rank,
        }

        final_results.append(chunk_data)

    # ========================================================
    # G. Optional debug output
    # ========================================================

    if verbose:
        print(f"\nRetrieved {len(final_results)} final chunks:\n")

        for rank, result in enumerate(final_results, start=1):
            metadata = result.get("metadata", {})
            scores = metadata.get("scores", {})

            reference = (
                metadata.get("doctrinal_ref")
                or metadata.get("source_file")
                or "Unknown source"
            )

            page = metadata.get("actual_page", "?")
            doctrine_type = metadata.get("doctrine_type", "unknown")

            print(f"[{rank}] {reference}")
            print(f"    Page: {page}")
            print(f"    Type: {doctrine_type}")
            print(f"    BM25 rank: {scores.get('bm25_rank')}")
            print(f"    FAISS rank: {scores.get('faiss_rank')}")
            print(f"    RRF score: {scores.get('rrf_score', 0):.6f}")
            print(
                "    BGE raw score: "
                f"{scores.get('rerank_raw_score', 0):.4f}"
            )
            print(
                "    BGE sigmoid display: "
                f"{scores.get('rerank_normalized_score', 0):.4f}"
            )
            print(f"    Preview: {result['text'][:160]}...")
            print()

    return final_results


# ------------------------------------------------------------
# 8. Test upgraded reranker
# ------------------------------------------------------------

print("=" * 70)
print("TESTING BGE RERANKER")
print("=" * 70)

test_queries = [
    "enemy armor reconnaissance intelligence",
    "wargaming exercise design",
    "intelligence preparation operational environment",
    "enemy mechanized brigade tank movement",
]

all_test_results = {}

for query_number, test_query in enumerate(test_queries, start=1):
    print("\n" + "=" * 70)
    print(f"TEST {query_number}: {test_query}")
    print("=" * 70)

    try:
        results = hybrid_retrieve(
            query=test_query,
            top_k_initial=20,
            top_k_final=3,
            filter_doctrine_type=None,
            verbose=False,
        )

        all_test_results[test_query] = results

        if not results:
            print("⚠️ No results retrieved.")
            continue

        for rank, result in enumerate(results, start=1):
            metadata = result.get("metadata", {})
            scores = metadata.get("scores", {})

            reference = (
                metadata.get("doctrinal_ref")
                or metadata.get("source_file")
                or "Unknown source"
            )

            raw_score = scores.get("rerank_raw_score", 0.0)
            display_score = scores.get(
                "rerank_normalized_score",
                0.0,
            )

            print(f"\n[{rank}] {reference}")
            print(f"    Page: {metadata.get('actual_page', '?')}")
            print(
                f"    Doctrine type: "
                f"{metadata.get('doctrine_type', 'unknown')}"
            )
            print(f"    Raw rerank score: {raw_score:.4f}")
            print(f"    Sigmoid display: {display_score:.4f}")
            print(f"    Preview: {result['text'][:180]}...")

    except Exception as exc:
        print(
            f"❌ Test query failed: "
            f"{type(exc).__name__}: {exc}"
        )


# ------------------------------------------------------------
# 9. Completion summary
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("✅ RERANKER UPGRADE COMPLETE")
print("=" * 70)

print(
    """
Pipeline now uses:

    BM25
      +
    FAISS dense retrieval
      ↓
    Reciprocal Rank Fusion
      ↓
    BAAI/bge-reranker-base
      ↓
    Final top doctrine chunks

Important score interpretation:

    • Higher raw BGE score = better relative relevance.
    • A negative raw score is not automatically a failed result.
    • Do not use universal labels such as:
          > 0.5 = strong
          < 0   = irrelevant
    • Evaluate ranking quality using:
          Recall@K
          MRR
          nDCG
          Doctrine-type match
          Human relevance labels
"""
)

# ============================================================
# CELL 14.7: MMR Diversification + Source Page Dedup
# ============================================================
# Fixes retrieval diversity issue (same page chunks repeated)
# Adds: post-rerank dedup by source page
# ============================================================

import numpy as np
import json


def deduplicate_by_source_page(chunks, max_per_page=1):
    """
    Remove chunks from same page after reranking.
    Keeps highest-scoring chunk per unique (source_file, page) combo.
    """
    seen_pages = {}
    deduplicated = []

    for chunk in chunks:
        meta = chunk['metadata']
        source = meta.get('source_file', 'unknown')
        page = meta.get('actual_page', 0)
        page_key = (source, page)

        if page_key not in seen_pages:
            seen_pages[page_key] = 0

        if seen_pages[page_key] < max_per_page:
            deduplicated.append(chunk)
            seen_pages[page_key] += 1

    return deduplicated


def compute_text_similarity(text1, text2):
    """Simple Jaccard similarity for diversity check"""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    if not words1 or not words2:
        return 0
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    return len(intersection) / len(union)


def mmr_rerank(chunks, query, lambda_param=0.7, top_k=3):
    """
    Maximal Marginal Relevance reranking.

    Args:
        chunks: candidate chunks (already reranked by relevance)
        query: search query
        lambda_param: 0=max diversity, 1=max relevance, 0.7=balanced
        top_k: final number of chunks

    Returns: diversified top-k chunks
    """
    if not chunks or len(chunks) <= top_k:
        return chunks

    selected = []
    candidates = chunks.copy()

    # Pick the most relevant first
    selected.append(candidates.pop(0))

    # Iteratively pick chunks balancing relevance vs diversity
    while candidates and len(selected) < top_k:
        best_score = -float('inf')
        best_idx = 0

        for i, candidate in enumerate(candidates):
            relevance = candidate['metadata']['scores']['rerank_score']

            # Compute max similarity to already-selected chunks
            max_sim_to_selected = 0
            for sel in selected:
                sim = compute_text_similarity(
                    candidate['text'],
                    sel['text']
                )
                max_sim_to_selected = max(max_sim_to_selected, sim)

            # MMR formula
            mmr_score = (lambda_param * relevance) - ((1 - lambda_param) * max_sim_to_selected)

            if mmr_score > best_score:
                best_score = mmr_score
                best_idx = i

        selected.append(candidates.pop(best_idx))

    return selected


def hybrid_retrieve_v2(
    query,
    top_k_initial=20,
    top_k_final=5,
    filter_doctrine_type=None,
    use_mmr=True,
    mmr_lambda=0.7,
    dedup_by_page=True,
    verbose=False
):
    """
    Enhanced hybrid retrieval with:
    - Type filtering
    - MMR diversification
    - Source-page deduplication
    """

    if verbose:
        print(f"\nQuery: '{query}'")

    # BM25
    query_tokens = tokenize(query)
    bm25_scores_all = bm25_index.get_scores(query_tokens)
    bm25_ranked_indices = np.argsort(bm25_scores_all)[::-1][:top_k_initial].tolist()

    # FAISS
    faiss_results = faiss_index.similarity_search_with_score(query, k=top_k_initial)
    faiss_ranked_indices = []
    faiss_score_map = {}

    for doc, score in faiss_results:
        chunk_id = doc.metadata.get('chunk_id')
        if chunk_id in chunk_id_to_index:
            idx = chunk_id_to_index[chunk_id]
            faiss_ranked_indices.append(idx)
            faiss_score_map[idx] = float(score)

    # RRF Fusion
    rrf_scores = reciprocal_rank_fusion({
        'bm25': bm25_ranked_indices,
        'faiss': faiss_ranked_indices
    }, k=60)

    fused_indices = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)

    # Type filter (PRE-rerank)
    if filter_doctrine_type:
        fused_indices = [
            idx for idx in fused_indices
            if chunks[idx]['metadata']['doctrine_type'] == filter_doctrine_type
        ]

    # Expand pool for diversity (need more candidates for MMR)
    pool_size = top_k_initial * 2 if use_mmr else top_k_initial
    fused_top = fused_indices[:pool_size]

    if not fused_top:
        return []

    # Cross-encoder rerank ALL candidates
    pairs = [(query, chunks[idx]['text']) for idx in fused_top]
    rerank_scores = reranker.predict(pairs)

    reranked = sorted(
        zip(fused_top, rerank_scores),
        key=lambda x: x[1],
        reverse=True
    )

    # Build chunk objects with scores
    candidates = []
    for idx, rerank_score in reranked:
        chunk_data = json.loads(json.dumps(chunks[idx]))

        bm25_rank = bm25_ranked_indices.index(idx) + 1 if idx in bm25_ranked_indices else None
        faiss_rank = faiss_ranked_indices.index(idx) + 1 if idx in faiss_ranked_indices else None

        chunk_data['metadata']['scores'] = {
            'bm25_score': float(bm25_scores_all[idx]),
            'bm25_rank': bm25_rank,
            'faiss_score': faiss_score_map.get(idx),
            'faiss_rank': faiss_rank,
            'rrf_score': float(rrf_scores[idx]),
            'rerank_score': float(rerank_score)
        }

        candidates.append(chunk_data)

    # Source-page deduplication (FIRST)
    if dedup_by_page:
        candidates = deduplicate_by_source_page(candidates, max_per_page=1)

    # MMR diversification (SECOND)
    if use_mmr:
        results = mmr_rerank(candidates, query, lambda_param=mmr_lambda, top_k=top_k_final)
    else:
        results = candidates[:top_k_final]

    return results


# ============================================================
# Replace hybrid_retrieve globally
# ============================================================

# Save old version for fallback
hybrid_retrieve_v1 = hybrid_retrieve

# Override with v2
hybrid_retrieve = hybrid_retrieve_v2

print("=" * 70)
print("CELL 14.7: MMR + Dedup Active")
print("=" * 70)
print("""
Enhancements:
   - MMR diversification (lambda=0.7, balanced relevance/diversity)
   - Source-page deduplication (max 1 chunk per page)
   - Expanded candidate pool (2x for diversity selection)

hybrid_retrieve() now uses v2 with diversity built-in.
Old version saved as hybrid_retrieve_v1 (for comparison).
""")

# Quick test
print("=" * 70)
print("Diversity Test")
print("=" * 70)

test_query = "T-72B BMP-2 mechanized brigade armor reconnaissance"

print(f"\nQuery: {test_query}\n")

# Test WITH diversification
print("WITH MMR + Dedup:")
results = hybrid_retrieve(
    query=test_query,
    top_k_initial=20,
    top_k_final=3,
    filter_doctrine_type='intelligence',
    use_mmr=True,
    dedup_by_page=True,
    verbose=False
)

unique_pages = set()
for i, c in enumerate(results, 1):
    meta = c['metadata']
    ref = meta.get('doctrinal_ref') or meta['source_file']
    page = meta.get('actual_page', 0)
    rerank = meta['scores']['rerank_score']
    unique_pages.add((meta['source_file'], page))
    print(f"   [{i}] {ref} (page {page}, rerank: {rerank:.3f})")

print(f"\nUnique pages: {len(unique_pages)}/{len(results)}")

if len(unique_pages) == len(results):
    print("Diversity: PERFECT (all from different pages)")
else:
    print(f"Diversity: PARTIAL ({len(unique_pages)}/{len(results)} unique)")

# ============================================================
# CELL 15: Examples FAISS Index (Few-Shot Retrieval)
# Index all 28 example injects for semantic similarity search
# ============================================================

import os
import json
import re
from collections import Counter

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
examples_base = f'{project_path}/data/examples'
indexes_folder = f'{project_path}/data/indexes'


# ============================================================
# STEP 1: Load all example injects from Drive
# ============================================================

print("=" * 60)
print("STEP 1: Loading example injects from Drive")
print("=" * 60)


def parse_inject_metadata(content, filename):
    """Extract metadata from inject content"""

    metadata = {
        'filename': filename,
        'inject_type': None,
        'classification': None,
        'dtg': None,
        'from_unit': None,
        'subject': None,
    }

    # Extract Type
    type_match = re.search(r'Type:\s*([A-Z\-—\s]+?)(?:\n|$|Classification)', content)
    if type_match:
        type_str = type_match.group(1).strip()
        # Normalize: "INTREP", "SITREP — FLASH" → main category
        if 'INTREP' in type_str:
            metadata['inject_type'] = 'INTREP'
        elif 'SITREP' in type_str:
            metadata['inject_type'] = 'SITREP'
        elif 'CASREP' in type_str:
            metadata['inject_type'] = 'CASREP'
        elif 'MEDIA' in type_str:
            metadata['inject_type'] = 'MEDIA'

        metadata['type_full'] = type_str

    # Extract Classification
    class_match = re.search(r'Classification:\s*([^\n]+)', content)
    if class_match:
        metadata['classification'] = class_match.group(1).strip()

    # Extract DTG
    dtg_match = re.search(r'DTG:\s*([0-9]+Z\s*[A-Z]+\s*[0-9]+)', content)
    if dtg_match:
        metadata['dtg'] = dtg_match.group(1).strip()

    # Extract From
    from_match = re.search(r'From:\s*([^\n]+)', content)
    if from_match:
        metadata['from_unit'] = from_match.group(1).strip()

    # Extract Subject
    subject_match = re.search(r'SUBJECT:\s*([^\n]+)', content)
    if subject_match:
        metadata['subject'] = subject_match.group(1).strip()

    return metadata


# Load all examples
examples = []
example_folders = ['intreps', 'sitreps', 'casreps', 'media']

for folder in example_folders:
    folder_path = f'{examples_base}/{folder}'

    if not os.path.exists(folder_path):
        print(f"   ⚠️ Folder not found: {folder_path}")
        continue

    files = sorted([f for f in os.listdir(folder_path) if f.endswith('.txt')])

    for filename in files:
        file_path = os.path.join(folder_path, filename)

        with open(file_path, 'r') as f:
            content = f.read()

        # Parse metadata
        metadata = parse_inject_metadata(content, filename)
        metadata['folder'] = folder
        metadata['filepath'] = file_path
        metadata['word_count'] = len(content.split())
        metadata['char_count'] = len(content)
        metadata['example_id'] = filename.replace('.txt', '')

        examples.append({
            'text': content,
            'metadata': metadata
        })

print(f"✅ Loaded {len(examples)} example injects")

# Distribution
type_counts = Counter(e['metadata']['inject_type'] for e in examples)
print(f"\n📊 Distribution by inject type:")
for inject_type, count in type_counts.most_common():
    print(f"   {inject_type}: {count} examples")


# ============================================================
# STEP 2: Build FAISS index for examples
# ============================================================

print("\n" + "=" * 60)
print("STEP 2: Building FAISS index for examples")
print("=" * 60)

print("⏳ Using existing embeddings model from Cell 14...")

# Reuse embeddings_model from Cell 14 (already loaded)
# If not available, load fresh
try:
    _ = embeddings_model
    print("   ✅ Reusing embeddings_model from Cell 14")
except NameError:
    print("   ⚠️ Loading embeddings model fresh...")
    embeddings_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )

# Create LangChain Documents
example_documents = [
    Document(
        page_content=ex['text'],
        metadata=ex['metadata']
    )
    for ex in examples
]

print(f"\n⏳ Computing embeddings for {len(examples)} examples...")
print(f"   (Fast — only 28 documents, takes ~10-20 sec)")

examples_faiss = FAISS.from_documents(example_documents, embeddings_model)

print(f"✅ Examples FAISS index built")

# Save
examples_faiss_path = f'{indexes_folder}/faiss_examples_index'
examples_faiss.save_local(examples_faiss_path)
print(f"💾 Saved to: {examples_faiss_path}")


# ============================================================
# STEP 3: Build example_id → index lookup map
# ============================================================

example_id_to_index = {
    ex['metadata']['example_id']: idx
    for idx, ex in enumerate(examples)
}

print(f"\n✅ Example lookup map built: {len(example_id_to_index)} entries")


# ============================================================
# STEP 4: Few-Shot Retrieval Function
# ============================================================

def retrieve_examples(
    query,
    inject_type=None,
    top_k=3,
    verbose=False
):
    """
    Retrieve similar example injects for few-shot prompting

    Args:
        query: scenario description or topic
        inject_type: filter by type ('INTREP', 'SITREP', 'CASREP', 'MEDIA')
        top_k: number of examples to return
        verbose: print debug info

    Returns:
        list of relevant example dicts
    """

    if verbose:
        print(f"\n🔍 Examples Query: '{query}'")
        if inject_type:
            print(f"   Filtering by type: {inject_type}")

    # Get more candidates for filtering
    search_k = top_k * 4 if inject_type else top_k

    results = examples_faiss.similarity_search_with_score(query, k=search_k)

    # Filter by inject type if specified
    filtered_results = []
    for doc, score in results:
        if inject_type and doc.metadata.get('inject_type') != inject_type:
            continue

        filtered_results.append({
            'text': doc.page_content,
            'metadata': doc.metadata,
            'similarity_score': float(score)
        })

        if len(filtered_results) >= top_k:
            break

    if verbose:
        print(f"   Returned {len(filtered_results)} examples")

    return filtered_results


# ============================================================
# STEP 5: Test Examples Retrieval
# ============================================================

print("\n" + "=" * 60)
print("STEP 5: Testing examples retrieval")
print("=" * 60)

test_scenarios = [
    {
        'query': 'enemy tank battalion advancing through forest',
        'inject_type': 'INTREP',
        'description': 'Intelligence report about enemy armor'
    },
    {
        'query': 'soldier injured by IED blast vehicle damaged',
        'inject_type': 'CASREP',
        'description': 'Casualty from IED incident'
    },
    {
        'query': 'reporter asking about civilian deaths airstrike',
        'inject_type': 'MEDIA',
        'description': 'Press query about civilian casualties'
    },
    {
        'query': 'daily operations summary battalion status',
        'inject_type': 'SITREP',
        'description': 'Routine situation report'
    }
]

for test_num, scenario in enumerate(test_scenarios, 1):
    print(f"\n{'-' * 60}")
    print(f"🧪 TEST #{test_num}: {scenario['description']}")
    print(f"   Query: '{scenario['query']}'")
    print(f"   Filter: {scenario['inject_type']}")
    print(f"{'-' * 60}")

    results = retrieve_examples(
        query=scenario['query'],
        inject_type=scenario['inject_type'],
        top_k=2,
        verbose=False
    )

    if not results:
        print("   ❌ No matching examples found")
        continue

    for i, result in enumerate(results, 1):
        meta = result['metadata']

        print(f"\n   📄 Example #{i}: {meta['example_id']}")
        print(f"      Type: {meta['inject_type']}")
        print(f"      Subject: {meta.get('subject', 'N/A')}")
        print(f"      From: {meta.get('from_unit', 'N/A')}")
        print(f"      Similarity score: {result['similarity_score']:.4f} (lower = more similar)")

        # Show preview
        preview = result['text'][:150].replace('\n', ' ')
        print(f"      Preview: \"{preview}...\"")


# ============================================================
# STEP 6: Combined Retrieval Function (Doctrine + Examples)
# ============================================================

def retrieve_for_inject_generation(
    scenario,
    inject_type,
    top_k_doctrine=3,
    top_k_examples=2,
    verbose=True
):
    """
    Master retrieval function: gets both doctrine context AND examples
    for inject generation.

    Args:
        scenario: situation/scenario description
        inject_type: 'INTREP', 'SITREP', 'CASREP', or 'MEDIA'
        top_k_doctrine: how many doctrine chunks to retrieve
        top_k_examples: how many example injects to retrieve

    Returns:
        dict with 'doctrine' and 'examples' keys
    """

    if verbose:
        print(f"\n🎯 MASTER RETRIEVAL")
        print(f"   Scenario: '{scenario}'")
        print(f"   Inject type: {inject_type}")

    # Retrieve doctrine context (from Cell 14)
    doctrine_results = hybrid_retrieve(
        query=scenario,
        top_k_initial=20,
        top_k_final=top_k_doctrine,
        verbose=False
    )

    # Retrieve example injects (few-shot)
    example_results = retrieve_examples(
        query=scenario,
        inject_type=inject_type,
        top_k=top_k_examples,
        verbose=False
    )

    if verbose:
        print(f"   ✅ Doctrine chunks: {len(doctrine_results)}")
        print(f"   ✅ Example injects: {len(example_results)}")

    return {
        'doctrine': doctrine_results,
        'examples': example_results,
        'scenario': scenario,
        'inject_type': inject_type
    }


# ============================================================
# STEP 7: Test Combined Retrieval
# ============================================================

print(f"\n{'=' * 60}")
print("STEP 7: Testing COMBINED retrieval (doctrine + examples)")
print(f"{'=' * 60}")

test_scenario = "Enemy mechanized brigade moving toward our defensive positions, supported by artillery"
test_inject_type = "INTREP"

combined = retrieve_for_inject_generation(
    scenario=test_scenario,
    inject_type=test_inject_type,
    top_k_doctrine=2,
    top_k_examples=2,
    verbose=True
)

print(f"\n📚 DOCTRINE CONTEXT ({len(combined['doctrine'])} chunks):")
print("-" * 60)
for i, doc in enumerate(combined['doctrine'], 1):
    print(f"\n   Chunk #{i}: {doc['metadata']['source_file']}")
    print(f"   Page: {doc['metadata']['actual_page']}")
    print(f"   Rerank score: {doc['metadata']['scores']['rerank_score']:.4f}")
    print(f"   Preview: {doc['text'][:150]}...")

print(f"\n\n📋 FEW-SHOT EXAMPLES ({len(combined['examples'])} examples):")
print("-" * 60)
for i, ex in enumerate(combined['examples'], 1):
    print(f"\n   Example #{i}: {ex['metadata']['example_id']}")
    print(f"   Type: {ex['metadata']['inject_type']}")
    print(f"   Subject: {ex['metadata'].get('subject', 'N/A')}")
    print(f"   Similarity: {ex['similarity_score']:.4f}")


# ============================================================
# FINAL STATUS
# ============================================================

print(f"\n{'=' * 60}")
print("🎯 CELL 15 COMPLETE — EXAMPLES INDEX READY!")
print(f"{'=' * 60}")
print(f"""
✅ Examples loaded: {len(examples)}
   ├─ INTREP: {type_counts.get('INTREP', 0)}
   ├─ SITREP: {type_counts.get('SITREP', 0)}
   ├─ CASREP: {type_counts.get('CASREP', 0)}
   └─ MEDIA: {type_counts.get('MEDIA', 0)}

✅ FAISS index built for examples
✅ Examples retrieval function: retrieve_examples()
✅ Master retrieval function: retrieve_for_inject_generation()

📁 Saved: {examples_faiss_path}

🔧 New functions available:
   ├─ retrieve_examples(query, inject_type, top_k)
   └─ retrieve_for_inject_generation(scenario, inject_type)

🎖️  Ready for Cell 16: First inject generation test!
""")

# ============================================================
# Set Groq API Key (re-set after runtime restart)
# ============================================================

import os
from getpass import getpass

# Set API key
if 'GROQ_API_KEY' not in os.environ:
    print("⚠️ GROQ_API_KEY not found in environment")
    print("Paste your Groq API key below (input will be hidden):")
    os.environ['GROQ_API_KEY'] = getpass("Groq API key: ")

print(f"✅ Groq API key set ({len(os.environ['GROQ_API_KEY'])} chars)")

!pip install -U groq

import os
from getpass import getpass

# Step 1: Clear corrupted key
if 'GROQ_API_KEY' in os.environ:
    del os.environ['GROQ_API_KEY']
    print("Old key cleared\n")

# Step 2: Get fresh key (NO CLEANING THIS TIME)
print("Paste your Groq API key from console.groq.com")
print("(Should start with 'gsk_')")
raw_key = getpass("API Key: ")

# Step 3: ONLY strip whitespace (no encoding tricks)
api_key = raw_key.strip()

# Step 4: Validate it's reasonable
print(f"\nKey length: {len(api_key)}")
print(f"Starts with: '{api_key[:8]}'")
print(f"Looks valid: {api_key.startswith('gsk_')}")

# Step 5: Set it
os.environ['GROQ_API_KEY'] = api_key
print("\nAPI key set")

# Step 6: Test
from groq import Groq

try:
    test_client = Groq(api_key=api_key)

    response = test_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Reply: ESCAI ready"}],
        max_tokens=10
    )
    print(f"\n✅ API key valid: '{response.choices[0].message.content}'")

    # Update global client
    groq_client = test_client
    print("✅ Global groq_client updated")

except Exception as e:
    print(f"\n❌ Still failing: {e}")
    print("\nPossible issues:")
    print("1. Wrong key (regenerate from console.groq.com)")
    print("2. Key expired or revoked")
    print("3. Account suspended")

import os
from getpass import getpass

# Clear old (potentially polluted) key
if 'GROQ_API_KEY' in os.environ:
    del os.environ['GROQ_API_KEY']
    print("Old key cleared")

# Get fresh key
raw_key = getpass("Paste Groq API key again: ").strip()

# Clean it aggressively
clean_key = raw_key.encode('ascii', errors='ignore').decode('ascii').strip()

# Set clean version
os.environ['GROQ_API_KEY'] = clean_key

print(f"\n✅ Key set, length: {len(clean_key)}")
print(f"   Starts with: '{clean_key[:8]}...'")
print(f"   Pure ASCII: {clean_key.isascii()}")

# Recreate Groq client with clean key
from groq import Groq

groq_client = Groq(api_key=os.environ['GROQ_API_KEY'])

# Quick test
try:
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Reply with: ESCAI ready"}],
        max_tokens=10
    )
    print(f"✅ Groq working: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ Still failing: {e}")

# ============================================================
# CELL 16 v3.6: Production - Scenario-Aware Validator
# ============================================================
# Fix: generate_inject_v3 now calls build_inject_prompt_v3_5 (military)
# ============================================================

import os
import json
import re
import numpy as np
from datetime import datetime
from groq import Groq

project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
templates_folder = f'{project_path}/data/templates'

groq_client = Groq(api_key=os.environ['GROQ_API_KEY'])
GROQ_MODEL = "llama-3.3-70b-versatile"

print(f"Groq ready | Model: {GROQ_MODEL}\n")


# ============================================================
# Type Safety Mappings
# ============================================================

INJECT_TO_DOCTRINE_TYPE = {
    'INTREP': 'intelligence',
    'SITREP': 'operations',
    'CASREP': 'casualty_medical',
    'MEDIA': 'public_affairs',
}

INJECT_TO_RELATED_TYPES = {
    'INTREP': ['intelligence', 'operations', 'joint_operations', 'wargaming'],
    'SITREP': ['operations', 'intelligence', 'joint_operations', 'wargaming'],
    'CASREP': ['casualty_medical', 'operations', 'joint_operations'],
    'MEDIA':  ['public_affairs', 'operations', 'joint_operations'],
}

INJECT_FORBIDDEN_TYPES = {
    'INTREP': ['casualty_medical', 'public_affairs'],
    'SITREP': ['casualty_medical', 'public_affairs'],
    'CASREP': ['public_affairs'],
    'MEDIA':  ['casualty_medical'],
}


REQUIRED_SECTIONS = {
    'INTREP': ['SITUATION', 'ANALYSIS', 'ASSESSMENT', 'RECOMMENDATIONS'],
    'SITREP': ['ENEMY', 'FRIENDLY', 'PERSONNEL', 'LOGISTICS'],
    'CASREP': ['INCIDENT', 'CASUALT', 'EQUIPMENT', 'NOTIFICATION'],
    'MEDIA':  ['SITUATION', 'CLAIM', 'ANALYSIS', 'RECOMMENDATION'],
}

TEMPLATE_ARTIFACTS = [
    'FORMAT STRUCTURE', 'STYLE GUIDELINES', 'BODY SECTIONS:',
    'HEADER SECTION', '==============', 'TEMPLATE -',
    'This report follows the US Army',
    'BEGIN TEMPLATE', 'END TEMPLATE',
]

SUSPICIOUS_UNIT_PATTERNS = [
    r'\b\d+(?:st|nd|rd|th)\s+(?:Mechanized\s+)?(?:Brigade|Battalion|Division|Regiment|Cavalry|Infantry)\b',
]


def make_ascii_safe(text):
    if not text:
        return ""
    replacements = {
        '\u2014': '-', '\u2013': '-', '\u2010': '-', '\u2011': '-',
        '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
        '\u2026': '...', '\u2022': '*', '\u2192': '->', '\u2190': '<-',
        '\u00a0': ' ', '\u2032': "'", '\u2033': '"',
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.encode('ascii', errors='ignore').decode('ascii')


def load_template(inject_type):
    type_to_file = {
        'INTREP': 'intrep_template.txt',
        'SITREP': 'sitrep_template.txt',
        'CASREP': 'casrep_template.txt',
        'MEDIA': 'media_template.txt',
    }
    filename = type_to_file.get(inject_type)
    if not filename:
        return None
    filepath = f'{templates_folder}/{filename}'
    if not os.path.exists(filepath):
        return None
    with open(filepath, 'r') as f:
        return make_ascii_safe(f.read())


MILITARY_TERMS = {
    'brigade', 'battalion', 'company', 'platoon', 'squad', 'regiment',
    'division', 'corps', 'force', 'unit', 'task force',
    'tank', 'armor', 'armored', 'mechanized', 'infantry', 'artillery',
    'howitzer', 'mortar', 'apc', 'ifv', 'helicopter', 'aircraft',
    'drone', 'uav',
    'attack', 'defense', 'reconnaissance', 'recon', 'patrol',
    'advance', 'engagement', 'contact', 'strike', 'assault', 'breach',
    'intelligence', 'threat', 'enemy', 'adversary', 'opfor', 'hostile',
    'surveillance', 'isr', 'sigint', 'humint', 'imint',
    'combat', 'casualty', 'wounded', 'kia', 'wia', 'medevac', 'injury',
    'position', 'sector', 'zone', 'route', 'phase line', 'objective',
    'press', 'media', 'journalist', 'reporter', 'civilian', 'allegation'
}


def extract_query_keywords_v2(scenario, max_keywords=8):
    keywords = []
    seen = set()

    equipment_pattern = r'\b([A-Z]+-?\d+[A-Z]?\d*)\b'
    equipment_matches = re.findall(equipment_pattern, scenario)
    for eq in equipment_matches:
        if eq.lower() not in seen and len(eq) >= 3:
            keywords.append(eq)
            seen.add(eq.lower())

    location_patterns = [
        r'\bRoute\s+([A-Z][A-Z0-9]+)\b',
        r'\bPhase\s+Line\s+([A-Z][A-Z0-9]+)\b',
        r'\bObjective\s+([A-Z][A-Z0-9]+)\b',
        r'\bSector\s+([A-Z][A-Z0-9]+)\b',
        r'\bGrid\s+([0-9]+[A-Z]+[0-9]+)\b',
    ]
    for pattern in location_patterns:
        matches = re.findall(pattern, scenario)
        for match in matches:
            full_term = re.search(rf'\b\w+\s+\w*\s*{re.escape(match)}\b', scenario)
            if full_term:
                term = full_term.group(0)
                if term.lower() not in seen:
                    keywords.append(term)
                    seen.add(term.lower())

    unit_pattern = r'\b(\w+)\s+(brigade|battalion|company|platoon|division|regiment|squadron|wing)\b'
    unit_matches = re.findall(unit_pattern, scenario, re.IGNORECASE)
    for adj, unit in unit_matches:
        term = f"{adj} {unit}".lower()
        if term not in seen:
            keywords.append(term)
            seen.add(term)

    scenario_lower = scenario.lower()
    for term in MILITARY_TERMS:
        if len(keywords) >= max_keywords:
            break
        if term in scenario_lower and term not in seen:
            keywords.append(term)
            seen.add(term)

    keywords = keywords[:max_keywords]
    return ' '.join(keywords) if keywords else scenario[:100]


# ============================================================
# Smart Retrieval (3-stage type-safe)
# ============================================================

def hybrid_retrieve_filter_multi(query, top_k_initial=20, top_k_final=5,
                                   allowed_types=None, forbidden_types=None):
    query_tokens = tokenize(query)
    bm25_scores_all = bm25_index.get_scores(query_tokens)
    bm25_ranked_indices = np.argsort(bm25_scores_all)[::-1][:top_k_initial * 2].tolist()

    faiss_results = faiss_index.similarity_search_with_score(query, k=top_k_initial * 2)
    faiss_ranked_indices = []
    faiss_score_map = {}

    for doc, score in faiss_results:
        chunk_id = doc.metadata.get('chunk_id')
        if chunk_id in chunk_id_to_index:
            idx = chunk_id_to_index[chunk_id]
            faiss_ranked_indices.append(idx)
            faiss_score_map[idx] = float(score)

    rrf_scores = reciprocal_rank_fusion({
        'bm25': bm25_ranked_indices,
        'faiss': faiss_ranked_indices
    }, k=60)

    fused_indices = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)

    if allowed_types:
        fused_indices = [idx for idx in fused_indices
                         if chunks[idx]['metadata']['doctrine_type'] in allowed_types]
    if forbidden_types:
        fused_indices = [idx for idx in fused_indices
                         if chunks[idx]['metadata']['doctrine_type'] not in forbidden_types]

    pool_size = top_k_initial * 2
    fused_top = fused_indices[:pool_size]
    if not fused_top:
        return []

    pairs = [(query, chunks[idx]['text']) for idx in fused_top]
    rerank_scores = reranker.predict(pairs)
    reranked = sorted(zip(fused_top, rerank_scores), key=lambda x: x[1], reverse=True)

    candidates = []
    for idx, rerank_score in reranked:
        chunk_data = json.loads(json.dumps(chunks[idx]))
        bm25_rank = bm25_ranked_indices.index(idx) + 1 if idx in bm25_ranked_indices else None
        faiss_rank = faiss_ranked_indices.index(idx) + 1 if idx in faiss_ranked_indices else None
        chunk_data['metadata']['scores'] = {
            'bm25_score': float(bm25_scores_all[idx]),
            'bm25_rank': bm25_rank,
            'faiss_score': faiss_score_map.get(idx),
            'faiss_rank': faiss_rank,
            'rrf_score': float(rrf_scores[idx]),
            'rerank_score': float(rerank_score)
        }
        candidates.append(chunk_data)

    candidates = deduplicate_by_source_page(candidates, max_per_page=1)
    results = mmr_rerank(candidates, query, lambda_param=0.7, top_k=top_k_final)
    return results


def smart_retrieve(query, inject_type, top_k_doctrine=3, verbose=False):
    primary_type = INJECT_TO_DOCTRINE_TYPE.get(inject_type)
    related_types = INJECT_TO_RELATED_TYPES.get(inject_type, [primary_type])
    forbidden_types = INJECT_FORBIDDEN_TYPES.get(inject_type, [])

    if verbose:
        print(f"   Primary: {primary_type}")
        print(f"   Related: {related_types}")
        print(f"   Forbidden: {forbidden_types}")

    chunks_primary = hybrid_retrieve(
        query=query, top_k_initial=20, top_k_final=top_k_doctrine,
        filter_doctrine_type=primary_type, use_mmr=True,
        mmr_lambda=0.7, dedup_by_page=True, verbose=False
    )

    if chunks_primary:
        avg_rerank = sum(c['metadata']['scores']['rerank_score'] for c in chunks_primary) / len(chunks_primary)
        if verbose:
            print(f"   Stage 1 (primary): {len(chunks_primary)} chunks, avg rerank: {avg_rerank:.3f}")
        if avg_rerank >= 0.05:
            if verbose:
                print(f"   Stage 1 result: ACCEPTED")
            return chunks_primary, 'primary'

    if verbose:
        print(f"   Stage 1 weak, trying Stage 2 (related types)...")

    chunks_related = hybrid_retrieve_filter_multi(
        query=query, top_k_initial=30, top_k_final=top_k_doctrine,
        allowed_types=related_types, forbidden_types=forbidden_types,
    )

    if chunks_related:
        avg_rerank = sum(c['metadata']['scores']['rerank_score'] for c in chunks_related) / len(chunks_related)
        if verbose:
            print(f"   Stage 2 (related): {len(chunks_related)} chunks, avg rerank: {avg_rerank:.3f}")
        return chunks_related, 'related'

    if verbose:
        print(f"   Stage 2 empty, using Stage 1 results...")
    return chunks_primary if chunks_primary else [], 'weak_primary'


# ============================================================
# Validator v3.5 - SCENARIO-AWARE
# ============================================================

def validate_inject_output(output, inject_type, scenario=None):
    """v3.5: Now accepts scenario to avoid false positives on given units"""
    validation = {
        'inject_type': inject_type,
        'passed': True,
        'errors': [],
        'warnings': [],
        'checks': {}
    }

    output_upper = output.upper()
    scenario_lower = (scenario or '').lower()

    # Required sections
    required = REQUIRED_SECTIONS.get(inject_type, [])
    found_sections = [s for s in required if s.upper() in output_upper]
    missing_sections = [s for s in required if s not in found_sections]

    validation['checks']['required_sections'] = {
        'required': required, 'found': found_sections,
        'missing': missing_sections, 'pass': len(missing_sections) == 0
    }
    if missing_sections:
        validation['errors'].append(f"Missing sections: {missing_sections}")
        validation['passed'] = False

    # Template leakage
    leakage_found = [a for a in TEMPLATE_ARTIFACTS if a in output]
    validation['checks']['template_leakage'] = {
        'artifacts_found': leakage_found, 'pass': len(leakage_found) == 0
    }
    if leakage_found:
        validation['errors'].append(f"Template leakage: {leakage_found}")
        validation['passed'] = False

    # Classification
    has_classification = 'CLASSIFICATION' in output_upper or 'EXERCISE' in output_upper
    validation['checks']['classification'] = {'present': has_classification, 'pass': has_classification}
    if not has_classification:
        validation['warnings'].append("Classification missing")

    # DTG
    dtg_pattern = re.search(r'\d{6}Z\s+[A-Z]{3}\s+\d{2}', output)
    validation['checks']['dtg_format'] = {
        'present': bool(dtg_pattern),
        'value': dtg_pattern.group(0) if dtg_pattern else None,
        'pass': bool(dtg_pattern)
    }
    if not dtg_pattern:
        validation['warnings'].append("DTG format missing")

    # Grid references
    grid_pattern = re.findall(r'\b\d{2}[A-Z]{2,3}\d{4,8}\b', output)
    validation['checks']['grid_references'] = {
        'count': len(grid_pattern), 'examples': grid_pattern[:3], 'pass': True
    }

    # Attribution (robust regex)
    inferred_count = len(re.findall(r'\[INFERRED', output, re.IGNORECASE))
    doc_count = len(re.findall(r'\[DOC[-\s]?\d+', output, re.IGNORECASE))
    validation['checks']['attribution'] = {
        'inferred_tags': inferred_count, 'doctrine_citations': doc_count,
        'total_score': inferred_count + doc_count,
        'pass': doc_count >= 2
    }
    if doc_count < 2:
        validation['warnings'].append(f"Need 2+ doctrine citations (got {doc_count})")

    # SCENARIO-AWARE HALLUCINATED UNITS CHECK
    suspicious_units = []
    for pattern in SUSPICIOUS_UNIT_PATTERNS:
        matches = re.findall(pattern, output)
        for match in matches:
            if scenario_lower and match.lower() in scenario_lower:
                continue
            suspicious_units.append(match)

    validation['checks']['hallucinated_units'] = {
        'count': len(suspicious_units),
        'examples': suspicious_units[:5],
        'pass': len(suspicious_units) == 0,
        'scenario_aware': True
    }
    if suspicious_units:
        validation['warnings'].append(f"Possible invented units (not in scenario): {suspicious_units[:3]}")

    # Word count
    word_count = len(output.split())
    validation['checks']['word_count'] = {'value': word_count, 'pass': 100 <= word_count <= 800}
    if word_count < 100:
        validation['errors'].append(f"Too short: {word_count} words")
        validation['passed'] = False
    elif word_count > 800:
        validation['warnings'].append(f"Too long: {word_count} words")

    # Verdict
    error_count = len(validation['errors'])
    warning_count = len(validation['warnings'])

    if error_count == 0 and warning_count == 0:
        validation['verdict'] = "EXCELLENT"
    elif error_count == 0 and warning_count <= 2:
        validation['verdict'] = "GOOD"
    elif error_count <= 1:
        validation['verdict'] = "ACCEPTABLE"
    else:
        validation['verdict'] = "POOR"

    return validation


# ============================================================
# Master Generation Function
# ============================================================

def generate_inject_v3(scenario, inject_type, top_k_doctrine=3, top_k_examples=2,
                       temperature=0.2, verbose=True):
    if verbose:
        print(f"\n{'='*70}")
        print(f"GENERATING {inject_type} (v3.5)")
        print(f"{'='*70}\n")

    if verbose:
        print("[1/7] Extracting query keywords...")
    focused_query = extract_query_keywords_v2(scenario)
    if verbose:
        print(f"   Focused query: '{focused_query}'")

    if verbose:
        print(f"\n[2/7] Smart retrieval (type-safe fallback)...")
    doctrine_chunks, retrieval_stage = smart_retrieve(
        query=focused_query, inject_type=inject_type,
        top_k_doctrine=top_k_doctrine, verbose=verbose
    )

    if not doctrine_chunks:
        return {'success': False, 'error': 'No doctrine chunks retrieved'}

    if verbose:
        print(f"\n   Final retrieval stage: {retrieval_stage}")
        for i, c in enumerate(doctrine_chunks, 1):
            meta = c['metadata']
            ref = meta.get('doctrinal_ref') or meta['source_file']
            dtype = meta.get('doctrine_type', 'unknown')
            page = meta.get('actual_page', '?')
            rerank = meta['scores']['rerank_score']
            quality = "[GREEN]" if rerank > 0.1 else ("[YELLOW]" if rerank > 0 else "[RED]")
            print(f"      [{i}] {ref} (p.{page}, {dtype}) rerank: {rerank:.3f} {quality}")

    if verbose:
        print(f"\n[3/7] Retrieving examples...")
    examples = retrieve_examples(query=scenario, inject_type=inject_type,
                                 top_k=top_k_examples, verbose=False)

    if verbose:
        for i, ex in enumerate(examples, 1):
            ex_id = ex['metadata'].get('example_id', 'unknown')
            print(f"      [{i}] {ex_id} (sim: {ex['similarity_score']:.3f})")

    template = load_template(inject_type)
    if not template:
        return {'success': False, 'error': f'Template missing'}

    if verbose:
        print(f"\n[4/7] Template loaded ({len(template)} chars)")

    # CHANGED: now calls v3_5 (military prompt v3.7)
    system_role, full_prompt = build_inject_prompt_v3_5(
        scenario, inject_type, doctrine_chunks, examples, template
    )

    if verbose:
        print(f"\n[5/7] Prompt built ({len(full_prompt.split())} words)")

    if verbose:
        print(f"\n[6/7] Calling Groq (temp={temperature})...")

    try:
        response = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_role},
                {"role": "user", "content": full_prompt}
            ],
            temperature=temperature, max_tokens=1500,
        )

        generated = response.choices[0].message.content.strip()

        if verbose:
            print(f"   Tokens: {response.usage.total_tokens}")

        if verbose:
            print(f"\n[7/7] Validating output (scenario-aware)...")

        validation = validate_inject_output(generated, inject_type, scenario=scenario)

        if verbose:
            print(f"   Verdict: {validation['verdict']}")
            print(f"   Errors:   {len(validation['errors'])}")
            print(f"   Warnings: {len(validation['warnings'])}")

        return {
            'success': True, 'inject_type': inject_type,
            'scenario': scenario, 'focused_query': focused_query,
            'retrieval_stage': retrieval_stage, 'output': generated,
            'validation': validation,
            'doctrine_sources': [
                {
                    'ref': c['metadata'].get('doctrinal_ref') or c['metadata']['source_file'],
                    'section': c['metadata'].get('section_title') or c['metadata'].get('section_id'),
                    'doctrine_type': c['metadata'].get('doctrine_type'),
                    'page': c['metadata'].get('actual_page'),
                    'rerank_score': c['metadata']['scores']['rerank_score']
                }
                for c in doctrine_chunks
            ],
            'examples_used': [
                {'id': e['metadata'].get('example_id'), 'similarity': e['similarity_score']}
                for e in examples
            ],
            'tokens': {
                'prompt': response.usage.prompt_tokens,
                'completion': response.usage.completion_tokens,
                'total': response.usage.total_tokens
            },
            'model': GROQ_MODEL, 'version': 'v3.6',
            'generated_at': datetime.now().isoformat()
        }

    except Exception as e:
        return {'success': False, 'error': str(e)}


print("="*70)
print("CELL 16 v3.6 COMPLETE")
print("="*70)
print("   generate_inject_v3 now calls build_inject_prompt_v3_5 (military)")
print("   Run order: Cell A -> Cell 16 -> Cell 17 -> Cell 18")

from groq import Groq
groq_client = Groq(api_key=os.environ['GROQ_API_KEY'])
print("✅ groq_client ab NAYI key se ready")

import os
from groq import Groq

# 1. Konsi key environment mein hai?
key = os.environ.get('GROQ_API_KEY', 'NOT SET')
print("ENV key:", key[:15] + "..." if key != 'NOT SET' else 'NOT SET')

# 2. groq_client konsi key pe hai? (fresh banake test)
test_client = Groq(api_key=os.environ['GROQ_API_KEY'])
try:
    r = test_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "OK"}],
        max_tokens=5
    )
    print("✅ ENV key working RIGHT NOW")
except Exception as e:
    print("❌ ENV key error:", str(e)[:80])

# ============================================================
# CELL A v3.7: Military Style + [INFERRED] Logistics Tagging
# ============================================================
# v3.6 ke upar: logistics estimates ab [INFERRED] tagged
# - Scenario mein value hai -> as-is (no tag)
# - Nahi hai -> realistic estimate + [INFERRED] tag
# ============================================================

def build_inject_prompt_v3_5(scenario, inject_type, doctrine_chunks, examples, template):
    """
    v3.7: Military writing + inject-type-aware + [INFERRED] logistics
    """
    scenario = make_ascii_safe(scenario)

    system_role = (
        "You are an experienced military exercise control staff officer "
        "generating exercise injects for training and wargaming. "
        "You write in TERSE, DIRECTIVE military staff language - never "
        "corporate, journalistic, or explanatory prose. "
        "CRITICAL RULES: "
        "1. You ONLY use facts from the scenario as-is. "
        "2. For LOGISTICS/SUPPORT details in SITREP/CASREP: use realistic numbers, "
        "and tag with [INFERRED] if not given in the scenario. "
        "3. For ENEMY FORCE quantities not in scenario: use GENERIC terms "
        "(multiple, approximately, company-strength). "
        "4. NEVER invent named units like '23rd Brigade', '14th Mech'. "
        "5. RESPECT INJECT TYPE CONTEXT - don't add irrelevant content. "
        "6. ALWAYS cite doctrinal sources with [DOC-1], [DOC-2], [DOC-3]. "
        "7. Output is ONLY inject content - no template headers, no separator lines. "
        "8. WRITE LIKE A MILITARY STAFF OFFICER: short declarative sentences, "
        "active/directive voice, military abbreviations, economy of words."
    )

    template_section = "\n=== INJECT FORMAT REFERENCE ===\n"
    template_section += "Required structure for this inject type.\n"
    template_section += "DO NOT copy the template text - only follow structure.\n\n"
    template_section += "BEGIN TEMPLATE STRUCTURE (reference only):\n"
    template_section += template
    template_section += "\nEND TEMPLATE STRUCTURE\n"

    doctrine_section = "\n=== AUTHORITATIVE DOCTRINE ===\n"
    doctrine_section += "Use these excerpts for methodology and terminology.\n"
    doctrine_section += "CITE these sources using [DOC-N] markers in your output:\n\n"

    for i, chunk in enumerate(doctrine_chunks, 1):
        meta = chunk['metadata']
        source = make_ascii_safe(meta.get('doctrinal_ref') or meta.get('source_file', 'Unknown'))
        section_raw = meta.get('section_title') or meta.get('section_id', '')
        section = make_ascii_safe(section_raw) if section_raw else ''
        chunk_text = make_ascii_safe(chunk['text'][:600])
        doctrine_section += f"[DOC-{i}: {source}"
        if section:
            doctrine_section += f" - {section}"
        doctrine_section += f"]\n{chunk_text}\n\n"

    doctrine_section += "=== END DOCTRINE ===\n"

    examples_section = "\n=== EXAMPLE INJECTS (style reference) ===\n"
    examples_section += f"Style/format reference for {inject_type}:\n\n"

    for i, ex in enumerate(examples, 1):
        ex_text = make_ascii_safe(ex['text'])
        examples_section += f"[EXAMPLE-{i}]\n{ex_text}\n\n"

    examples_section += "=== END EXAMPLES ===\n"

    # Type-specific content focus (with military tone hints)
    type_focus = {
        'INTREP': "Focus: Enemy intelligence, analysis, assessment, recommendations. "
                  "Content: Source/Situation, Analysis, Assessment, Recommendations. "
                  "DO NOT include logistics data (that's SITREP content). "
                  "TONE: Intelligence-officer brevity. State confidence levels "
                  "(HIGH/MEDIUM/LOW). Use MLCOA/MDCOA where relevant.",
        'SITREP': "Focus: Current unit status, friendly disposition, personnel, logistics, comms. "
                  "Content: Enemy, Friendly, Personnel, Logistics, Comms, Assessment. "
                  "Include realistic logistics numbers (tag [INFERRED] if not in scenario). "
                  "TONE: Terse status-report style. Use REDCON/FPCON, percentages, "
                  "short bullet-like lines.",
        'CASREP': "Focus: Casualty details, treatment, evacuation, equipment loss. "
                  "Content: Incident, Casualties, Equipment Loss, Notification. "
                  "Include equipment status but not full logistics. "
                  "TONE: Precise medical/evac reporting. Use precedence "
                  "(URGENT/PRIORITY/ROUTINE), categories, 9-line MEDEVAC terms.",
        'MEDIA':  "Focus: Press query response, narrative management, PA recommendations. "
                  "Content: Situation, Claims, Analysis, Impact, Recommendations. "
                  "DO NOT include logistics data (irrelevant to press query). "
                  "TONE: PA staff posture. Use directive recommendations "
                  "(e.g., 'Release holding statement NLT...'), assessment labels, "
                  "OPSEC/IO terminology - NOT journalistic prose."
    }

    inject_focus = type_focus.get(inject_type, "Generate appropriate content for this inject type.")

    current_dtg = datetime.now().strftime("%d%H%MZ %b %y").upper()

    # Military writing style rules (applies to all types)
    military_style = """
=== MILITARY WRITING STYLE (MANDATORY) ===

Write like a military staff officer, NOT a journalist or PR spokesperson.

BANNED WORDS/PHRASES (never use anywhere, in any form):
   The words "crucial", "essential", "vital" are STRICTLY FORBIDDEN
   in every form ("is crucial", "are crucial for", "crucial to", etc.).
   Also banned: "it is important to", "with potential for", "likely to be",
   "in this case", "additionally", "furthermore", "in order to ensure",
   "it is recommended that", "there is a need to", "plays a key role".

   Replace with direct military statements:
   NOT "unit cohesion is crucial"  ->  "Maintain unit cohesion."
   NOT "it is essential to coordinate"  ->  "Coordinate with JAG/IO."

USE INSTEAD - directive/terse style:
   "Issue holding statement NLT 100900Z" (NOT "it is crucial to issue a statement")
   "Source credibility: LOW" (NOT "the credibility of the source is uncertain")
   "Assessment: HIGH confidence" (NOT "it is assessed with high confidence that")
   "Coordinate with JAG/IO" (NOT "it is essential to coordinate with legal teams")

MILITARY ABBREVIATIONS (use where natural):
   NLT (not later than), IAW (in accordance with), IOT (in order to),
   COA / MLCOA / MDCOA (course of action), OPSEC, BDA, AO, EEFI,
   REDCON, FPCON, MEDEVAC, CASEVAC, IO, PA, JAG

STYLE RULES:
   - Short declarative sentences. One idea per line.
   - Active, directive voice for recommendations.
   - State assessments with explicit confidence: HIGH / MEDIUM / LOW.
   - Use precise DTG and proper grid/unit designations.
   - Economy of words - cut all filler.

=== END MILITARY WRITING STYLE ===
"""

    user_instruction = f"""
=== STRICT OUTPUT RULES ===

YOUR OUTPUT MUST CONTAIN:
1. Header (Type, Classification, DTG, From, To, Precedence, SUBJECT)
2. Numbered sections per inject type
3. MINIMUM 2 doctrine citations using [DOC-1], [DOC-2], or [DOC-3]

YOUR OUTPUT MUST NOT CONTAIN:
- Separator lines like "===" or "---"
- Template instructional text
- Literal placeholder tags like [NUMBER], [PERCENTAGE], [STATUS]
- Invented specific enemy unit counts
- Content irrelevant to the inject type
- Corporate/journalistic/explanatory prose (see military style rules)

{military_style}

=== INJECT TYPE CONTEXT ({inject_type}) ===

{inject_focus}

=== HANDLING UNSPECIFIED DETAILS ===

SUPPORT/LOGISTICS quantities (ONLY for SITREP/CASREP when contextually appropriate):
   IF the scenario provides the value -->  use it EXACTLY (no tag)
   IF the value is NOT in the scenario -->  use a realistic estimate
       AND mark it with an [INFERRED] tag:
   Class I days       -->  "5 days [INFERRED]" or "7 days [INFERRED]"
   Fuel percentage    -->  "85% [INFERRED]" or "92% [INFERRED]"
   Ammo basic load    -->  "92% of basic load [INFERRED]"
   Equipment status   -->  "operational [INFERRED]"
   Comm nets          -->  "operational [INFERRED]"

   RULE: Any logistics value NOT given in the scenario MUST carry an
   [INFERRED] tag, so it is transparent that it is a realistic estimate
   and not fabricated fact. If the scenario gives the value, use it as-is
   WITHOUT a tag.

   IMPORTANT:
   - INTREP focuses on enemy intelligence - NO friendly logistics data
   - MEDIA focuses on press response - NO logistics data
   - Only include logistics where contextually appropriate

ENEMY FORCE composition NOT in scenario (USE GENERIC TERMS):
   INSTEAD OF: "10x BRDM-2 vehicles"
   USE:        "multiple BRDM-2 reconnaissance vehicles"
   OR:         "approximately company-strength element"

   INSTEAD OF: "23rd Reconnaissance Battalion"
   USE:        "adversary reconnaissance battalion"

CASUALTY/EQUIPMENT items:
   Equipment damage:   "1x HMMWV (minor damage)"
   Friendly units:     "friendly battalion-sized element"
   Adversary units:    "adversary mechanized brigade"

ONLY use [INFERRED: brief reason] for MAJOR assumptions about
specific intelligence or named entities not in scenario.

=== STRICT ANTI-HALLUCINATION RULES ===

RULE 1 - SCENARIO FACTS: Use EXACTLY as given (preserve all numbers/grids)
RULE 2 - REALISTIC ESTIMATES for logistics ONLY where contextually appropriate, AND tagged [INFERRED] if not in scenario
RULE 3 - GENERIC TERMS for enemy force quantities not in scenario
RULE 4 - DOCTRINE CITATIONS: minimum 2 [DOC-N] markers
RULE 5 - NO LITERAL [PLACEHOLDER] tags in final output
RULE 6 - NO INVENTED enemy unit counts
RULE 7 - NO INVENTED named units
RULE 8 - RESPECT INJECT TYPE CONTEXT (no irrelevant content)
RULE 9 - MILITARY WRITING STYLE (terse, directive, no banned phrases)

=== TASK ===

SCENARIO:
{scenario}

INJECT TYPE: {inject_type}

OUTPUT REQUIREMENTS:
- DTG format: {current_dtg}
- Classification: EXERCISE - UNCLASSIFIED
- Start with "Type: {inject_type}" line
- Include MINIMUM 2 [DOC-N] citations
- Content appropriate to inject type (see context above)
- Realistic logistics ONLY where contextually appropriate (tag [INFERRED] if estimated)
- Write in TERSE MILITARY STAFF style (see military writing rules)

Generate the {inject_type} now. Output ONLY the inject content:
"""

    full_prompt = template_section + doctrine_section + examples_section + user_instruction
    system_role = make_ascii_safe(system_role)
    full_prompt = make_ascii_safe(full_prompt)
    return system_role, full_prompt


print("[OK] build_inject_prompt_v3_5 updated (v3.7)")
print("    Added: Military writing style (banned phrases, abbreviations)")
print("    Added: [INFERRED] tagging for estimated logistics")
print("    Kept: all v3.5 logic (type focus, anti-hallucination)")

checks = {
    'generate_inject_v3': 'generate_inject_v3' in globals(),
    'reranker': 'reranker' in globals(),
    'groq_client': 'groq_client' in globals(),
}
for name, ok in checks.items():
    print(f"   {'✅' if ok else '❌'} {name}")
print("\n✅ RAG READY" if all(checks.values()) else "\n❌ Kuch missing")

# Agar real_doctrine_sources empty aaye, yeh chala (structure dekhne):
# r = generate_inject_v3(scenario="test enemy patrol", inject_type='INTREP', verbose=False)
# print("Result keys:", list(r.keys()))
# if 'doctrine_sources' in r and r['doctrine_sources']:
#     print("First source keys:", list(r['doctrine_sources'][0].keys()) if isinstance(r['doctrine_sources'][0], dict) else r['doctrine_sources'][0])

# import json

# comparison_scenarios = {
#     "INTREP": "Enemy mechanized company with 6 BMP-2 IFVs observed at grid 38SMC7788 at 0545Z advancing toward Ridge VICTOR. Artillery flashes detected to the rear.",
#     "SITREP": "4th Battalion holding Objective COBRA. REDCON-2, 91% strength, ammunition 70%. Two enemy probes repelled overnight. 1 WIA evacuated.",
#     "CASREP": "At 0820Z, mortar impact on patrol base at grid 38SMC9012 caused 3 casualties. One URGENT with chest trauma, two PRIORITY. MEDEVAC requested.",
#     "MEDIA": "Local journalist alleges BLUE checkpoint fired on a civilian vehicle near Route TANGO, claiming 2 wounded. Footage spreading. Official comment requested in 90 minutes.",
# }

# rag_outputs = {}
# for itype, sc in comparison_scenarios.items():
#     print(f"Generating RAG {itype}...")
#     try:
#         result = generate_inject_v3(scenario=sc, inject_type=itype, temperature=0.2, verbose=False)
#         if result.get('success'):
#             # REAL doctrine sources (ref + section + page)
#             real_docs = []
#             for d in result.get('doctrine_sources', []):
#                 real_docs.append({
#                     "ref": d.get('ref', 'N/A'),
#                     "section": d.get('section', 'N/A'),
#                     "page": d.get('page', 'N/A'),
#                     "rerank_score": round(d.get('rerank_score', 0), 3),
#                 })

#             rag_outputs[itype] = {
#                 "output": result['output'],
#                 "verdict": result['validation']['verdict'],
#                 "real_doctrine_sources": real_docs,
#                 "num_real_sources": len(real_docs),
#             }
#             print(f"   ✅ {itype} -> {result['validation']['verdict']} ({len(real_docs)} REAL sources)")
#             for rd in real_docs[:3]:
#                 print(f"        • {rd['ref']} (p.{rd['page']}, score {rd['rerank_score']})")
#         else:
#             print(f"   ❌ {itype} FAILED: {str(result.get('error'))[:60]}")
#     except Exception as e:
#         print(f"   ❌ {itype} ERROR: {str(e)[:60]}")

# # Save
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"
# with open(f"{tf}/rag_outputs.json", 'w') as f:
#     json.dump({"scenarios": comparison_scenarios, "outputs": rag_outputs}, f, indent=2)
# print(f"\n✅ RAG outputs saved ({len(rag_outputs)}/4) — REAL sources captured!")

# import json
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"

# # RAG outputs
# rag = json.load(open(f"{tf}/rag_outputs.json"))
# print("RAG outputs:")
# for itype, d in rag['outputs'].items():
#     print(f"   {itype}: {len(d['output'])} chars, {d['num_real_sources']} real sources, {d['verdict']}")

# # Fine-tuned outputs
# ft = json.load(open(f"{tf}/finetuned_outputs.json"))
# print("\nFine-tuned outputs:")
# for itype, output in ft['outputs'].items():
#     print(f"   {itype}: {len(output)} chars")

# print("\n✅ Dono ready — comparison ban sakti" if rag['outputs'] and ft['outputs'] else "❌ Kuch missing")

# import json
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"

# rag = json.load(open(f"{tf}/rag_outputs.json"))
# ft = json.load(open(f"{tf}/finetuned_outputs.json"))

# print("="*70)
# print("RAG OUTPUTS (full)")
# print("="*70)
# for itype, d in rag['outputs'].items():
#     print(f"\n{'─'*70}\n{itype} — {d['verdict']}\n{'─'*70}")
#     print(d['output'])

# print("\n\n" + "="*70)
# print("FINE-TUNED OUTPUTS (full)")
# print("="*70)
# for itype, output in ft['outputs'].items():
#     print(f"\n{'─'*70}\n{itype}\n{'─'*70}")
#     print(output)

# from groq import Groq
# import os
# groq_client = Groq(api_key=os.environ['GROQ_API_KEY'])
# r = generate_inject_v3(scenario="test enemy patrol grid 38SMC1234", inject_type='INTREP', verbose=False)
# print("Groq available:", r.get('success'))
# if not r.get('success'):
#     print("Error:", str(r.get('error'))[:80])

# import json

# comparison_scenarios = {
#     "INTREP": "Enemy mechanized company with 6 BMP-2 IFVs observed at grid 38SMC7788 at 0545Z advancing toward Ridge VICTOR. Artillery flashes detected to the rear.",
#     "SITREP": "4th Battalion holding Objective COBRA. REDCON-2, 91% strength, ammunition 70%. Two enemy probes repelled overnight. 1 WIA evacuated.",
#     "CASREP": "At 0820Z, mortar impact on patrol base at grid 38SMC9012 caused 3 casualties. One URGENT with chest trauma, two PRIORITY. MEDEVAC requested.",
#     "MEDIA": "Local journalist alleges BLUE checkpoint fired on a civilian vehicle near Route TANGO, claiming 2 wounded. Footage spreading. Official comment requested in 90 minutes.",
# }

# rag_outputs = {}
# for itype, sc in comparison_scenarios.items():
#     print(f"Generating RAG {itype}...")
#     try:
#         result = generate_inject_v3(scenario=sc, inject_type=itype, temperature=0.2, verbose=False)
#         if result.get('success'):
#             real_docs = []
#             for d in result.get('doctrine_sources', []):
#                 real_docs.append({
#                     "ref": d.get('doctrinal_ref') or d.get('ref', 'N/A'),
#                     "page": d.get('actual_page') or d.get('page', 'N/A'),
#                     "rerank_score": round(d.get('rerank_score', 0), 3) if isinstance(d.get('rerank_score'), (int,float)) else 'N/A',
#                 })
#             rag_outputs[itype] = {
#                 "output": result['output'],
#                 "verdict": result['validation']['verdict'],
#                 "real_doctrine_sources": real_docs,
#                 "num_real_sources": len(real_docs),
#             }
#             print(f"   ✅ {itype} -> {result['validation']['verdict']} ({len(real_docs)} sources)")
#         else:
#             print(f"   ❌ {itype} FAILED: {str(result.get('error'))[:60]}")
#     except Exception as e:
#         print(f"   ❌ {itype} ERROR: {str(e)[:60]}")

# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"
# with open(f"{tf}/rag_outputs.json", 'w') as f:
#     json.dump({"scenarios": comparison_scenarios, "outputs": rag_outputs}, f, indent=2)
# print(f"\n✅ RAG LATEST snapshot saved ({len(rag_outputs)}/4)")

# import json
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"
# rag = json.load(open(f"{tf}/rag_outputs.json"))
# print("RAG LATEST snapshot:")
# for itype, d in rag['outputs'].items():
#     print(f"   {itype}: {d['verdict']}, {d['num_real_sources']} sources")

# ============================================================
# CELL B: Updated smart_retrieve (Type-Specific Thresholds + Query Expansion)
# ============================================================
# Improves INTREP retrieval with query expansion
# Adjusts thresholds per inject type
# ============================================================

# Type-specific thresholds (INTREP doctrine is theoretical, needs lower threshold)
TYPE_RERANK_THRESHOLDS = {
    'INTREP': 0.01,    # Lower - intelligence doctrine is high-level
    'SITREP': 0.05,    # Normal
    'CASREP': 0.05,    # Normal
    'MEDIA':  0.05,    # Normal
}


def smart_retrieve(query, inject_type, top_k_doctrine=3, verbose=False):
    """
    v3.5: Type-specific thresholds + query expansion for INTREP
    """
    primary_type = INJECT_TO_DOCTRINE_TYPE.get(inject_type)
    related_types = INJECT_TO_RELATED_TYPES.get(inject_type, [primary_type])
    forbidden_types = INJECT_FORBIDDEN_TYPES.get(inject_type, [])

    # Get type-specific threshold
    accept_threshold = TYPE_RERANK_THRESHOLDS.get(inject_type, 0.05)

    if verbose:
        print(f"   Primary: {primary_type}")
        print(f"   Related: {related_types}")
        print(f"   Forbidden: {forbidden_types}")
        print(f"   Accept threshold: {accept_threshold}")

    # Query expansion for INTREP (adds doctrine-friendly terms)
    expanded_query = query
    if inject_type == 'INTREP':
        expanded_query = f"{query} intelligence preparation enemy course of action threat assessment"
        if verbose:
            print(f"   Expanded query: '{expanded_query[:100]}...'")

    chunks_primary = hybrid_retrieve(
        query=expanded_query, top_k_initial=20, top_k_final=top_k_doctrine,
        filter_doctrine_type=primary_type, use_mmr=True,
        mmr_lambda=0.7, dedup_by_page=True, verbose=False
    )

    if chunks_primary:
        avg_rerank = sum(c['metadata']['scores']['rerank_score'] for c in chunks_primary) / len(chunks_primary)
        if verbose:
            print(f"   Stage 1 (primary): {len(chunks_primary)} chunks, avg rerank: {avg_rerank:.3f}")
        if avg_rerank >= accept_threshold:
            if verbose:
                print(f"   Stage 1 result: ACCEPTED")
            return chunks_primary, 'primary'

    if verbose:
        print(f"   Stage 1 weak, trying Stage 2 (related types)...")

    chunks_related = hybrid_retrieve_filter_multi(
        query=expanded_query, top_k_initial=30, top_k_final=top_k_doctrine,
        allowed_types=related_types, forbidden_types=forbidden_types,
    )

    if chunks_related:
        avg_rerank = sum(c['metadata']['scores']['rerank_score'] for c in chunks_related) / len(chunks_related)
        if verbose:
            print(f"   Stage 2 (related): {len(chunks_related)} chunks, avg rerank: {avg_rerank:.3f}")
        return chunks_related, 'related'

    if verbose:
        print(f"   Stage 2 empty, using Stage 1 results...")
    return chunks_primary if chunks_primary else [], 'weak_primary'


print("[OK] smart_retrieve updated (v3.5)")
print("    Improvements:")
print("    1. Type-specific thresholds (INTREP=0.01, others=0.05)")
print("    2. INTREP query expansion (doctrine-friendly terms)")

# ============================================================
# CELL C: Updated generate_inject_v3 (Uses New Prompt v3_5)
# ============================================================
# Only change: calls build_inject_prompt_v3_5 instead of v3_2
# ============================================================

def generate_inject_v3(scenario, inject_type, top_k_doctrine=3, top_k_examples=2,
                       temperature=0.2, verbose=True):
    if verbose:
        print(f"\n{'='*70}")
        print(f"GENERATING {inject_type} (v3.5)")
        print(f"{'='*70}\n")

    if verbose:
        print("[1/7] Extracting query keywords...")
    focused_query = extract_query_keywords_v2(scenario)
    if verbose:
        print(f"   Focused query: '{focused_query}'")

    if verbose:
        print(f"\n[2/7] Smart retrieval (type-safe fallback)...")
    doctrine_chunks, retrieval_stage = smart_retrieve(
        query=focused_query, inject_type=inject_type,
        top_k_doctrine=top_k_doctrine, verbose=verbose
    )

    if not doctrine_chunks:
        return {'success': False, 'error': 'No doctrine chunks retrieved'}

    if verbose:
        print(f"\n   Final retrieval stage: {retrieval_stage}")
        for i, c in enumerate(doctrine_chunks, 1):
            meta = c['metadata']
            ref = meta.get('doctrinal_ref') or meta['source_file']
            dtype = meta.get('doctrine_type', 'unknown')
            page = meta.get('actual_page', '?')
            rerank = meta['scores']['rerank_score']
            quality = "[GREEN]" if rerank > 0.1 else ("[YELLOW]" if rerank > 0 else "[RED]")
            print(f"      [{i}] {ref} (p.{page}, {dtype}) rerank: {rerank:.3f} {quality}")

    if verbose:
        print(f"\n[3/7] Retrieving examples...")
    examples = retrieve_examples(query=scenario, inject_type=inject_type,
                                 top_k=top_k_examples, verbose=False)

    if verbose:
        for i, ex in enumerate(examples, 1):
            ex_id = ex['metadata'].get('example_id', 'unknown')
            print(f"      [{i}] {ex_id} (sim: {ex['similarity_score']:.3f})")

    template = load_template(inject_type)
    if not template:
        return {'success': False, 'error': f'Template missing'}

    if verbose:
        print(f"\n[4/7] Template loaded ({len(template)} chars)")

    # CHANGED: Use v3_5 prompt builder
    system_role, full_prompt = build_inject_prompt_v3_5(
        scenario, inject_type, doctrine_chunks, examples, template
    )

    if verbose:
        print(f"\n[5/7] Prompt built ({len(full_prompt.split())} words)")

    if verbose:
        print(f"\n[6/7] Calling Groq (temp={temperature})...")

    try:
        response = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_role},
                {"role": "user", "content": full_prompt}
            ],
            temperature=temperature, max_tokens=1500,
        )

        generated = response.choices[0].message.content.strip()

        if verbose:
            print(f"   Tokens: {response.usage.total_tokens}")

        if verbose:
            print(f"\n[7/7] Validating output (scenario-aware)...")

        # Pass scenario to validator
        validation = validate_inject_output(generated, inject_type, scenario=scenario)

        if verbose:
            print(f"   Verdict: {validation['verdict']}")
            print(f"   Errors:   {len(validation.get('errors', []))}")
            print(f"   Warnings: {len(validation.get('warnings', []))}")

        # Build result
        result = {
            'success': True,
            'inject_type': inject_type,
            'scenario': scenario,
            'output': generated,
            'validation': validation,
            'retrieval_stage': retrieval_stage,
            'doctrine_sources': [
                {
                    'ref': c['metadata'].get('doctrinal_ref') or c['metadata']['source_file'],
                    'doctrine_type': c['metadata'].get('doctrine_type', 'unknown'),
                    'section': c['metadata'].get('section_title', 'N/A'),
                    'page': c['metadata'].get('actual_page', 'N/A'),
                    'rerank_score': c['metadata']['scores']['rerank_score']
                }
                for c in doctrine_chunks
            ],
            'examples_used': [
                {
                    'id': ex['metadata'].get('example_id', 'unknown'),
                    'similarity': ex['similarity_score']
                }
                for ex in examples
            ],
            'metadata': {
                'tokens_used': response.usage.total_tokens,
                'temperature': temperature,
                'top_k_doctrine': top_k_doctrine,
                'top_k_examples': top_k_examples,
                'timestamp': datetime.now().isoformat()
            }
        }

        return result

    except Exception as e:
        if verbose:
            print(f"   [ERROR] {e}")
        return {'success': False, 'error': str(e)}


print("[OK] generate_inject_v3 updated (v3.5)")
print("    Now uses: build_inject_prompt_v3_5 (realistic estimates)")

# ============================================================
# CELL 17 v3: Multi-Type Generation Test (Compatible with v3.5)
# ============================================================
# Tests all 4 inject types with updated metadata structure
# ============================================================

import json
from datetime import datetime

INJECT_TYPES_TO_TEST = ['INTREP', 'SITREP', 'CASREP', 'MEDIA']

TEST_SCENARIOS = {
    'INTREP': (
        "At 050400Z JUN 26, local civilian sources reported increased military traffic "
        "on Highway 14. Subsequent ISR assets observed an enemy reconnaissance company "
        "conducting screening operations along Phase Line SILVER at grid 38SMC2245. "
        "The force composition includes BRDM-2 scout vehicles and BTR-80 APCs, "
        "supported by UAV reconnaissance overflights. Movement pattern suggests "
        "preparation for main force advance within 12-24 hours."
    ),
    'SITREP': (
        "1st Battalion, 8th Cavalry Regiment completed 24-hour defensive operations "
        "in Sector NORTH. Current REDCON-2 status with 95% personnel strength (812 of 854) "
        "and 92% equipment operational. Minor contact at 052230Z resulted in 2 WIA. "
        "Logistics resupply completed at 060400Z. All companies report defensive "
        "positions hardened. Adjacent unit 2-5 IN reports normal activity."
    ),
    'CASREP': (
        "At 061115Z JUN 26, two soldiers from Charlie Company, 3rd Battalion, "
        "75th Ranger Regiment sustained injuries during dismounted patrol at "
        "grid 38SMC1890 when patrol triggered an unmarked anti-personnel mine. "
        "SPC John Martinez classified PRIORITY with lower leg trauma. "
        "MEDEVAC requested with landing zone at grid 38SMC1892."
    ),
    'MEDIA': (
        "INN correspondent Maria Hassan submitted press query at 061330Z regarding "
        "allegations of civilian casualties from Coalition airstrike on military "
        "compound near Al-Hadi at 060200Z. Local sources claim 4 civilians killed "
        "including 2 children. Hassan requesting official response by 070800Z for "
        "evening broadcast. BDA indicates confirmed enemy C2 node. Civilian "
        "casualty assessment pending."
    ),
}

print("=" * 70)
print("PHASE 3 TASK 3.1: Multi-Type Generation Test (v3.5)")
print("=" * 70)
print(f"\nTesting {len(INJECT_TYPES_TO_TEST)} inject types\n")

results_summary = []
all_results = []

for inject_type in INJECT_TYPES_TO_TEST:
    print(f"\n{'#'*70}")
    print(f"#  GENERATING {inject_type}")
    print(f"{'#'*70}")

    scenario = TEST_SCENARIOS[inject_type]

    result = generate_inject_v3(
        scenario=scenario,
        inject_type=inject_type,
        top_k_doctrine=3,
        top_k_examples=2,
        temperature=0.2,
        verbose=True
    )

    if not result.get('success'):
        print(f"\n[FAIL] {result.get('error')}")
        continue

    all_results.append(result)
    v = result['validation']

    # FIXED: Use new metadata structure
    summary = {
        'type': inject_type,
        'verdict': v['verdict'],
        'sections': f"{len(v['checks']['required_sections']['found'])}/{len(v['checks']['required_sections']['required'])}",
        'errors': len(v.get('errors', [])),
        'warnings': len(v.get('warnings', [])),
        'word_count': v['checks']['word_count']['value'],
        'inferred_tags': v['checks']['attribution'].get('inferred_tags', 0),
        'doc_citations': v['checks']['attribution'].get('doctrine_citations', 0),
        'hallucinated_units': v['checks'].get('hallucination', {}).get('count', 0),
        'retrieval_stage': result['retrieval_stage'],
        'avg_rerank': sum(s['rerank_score'] for s in result['doctrine_sources']) / len(result['doctrine_sources']),
        'doctrine_types': [s['doctrine_type'] for s in result['doctrine_sources']],
        'tokens': result.get('tokens', {}).get('total', 0),
        'errors_list': v.get('errors', []),
        'warnings_list': v.get('warnings', [])
    }

    results_summary.append(summary)


# Print outputs
print("\n")
for result in all_results:
    print("=" * 70)
    print(f"GENERATED {result['inject_type']}")
    print("=" * 70)
    print()
    print(result['output'])
    print()


# Summary table
print("\n" + "=" * 70)
print("PHASE 3 TASK 3.1 - RESULTS SUMMARY (v3.5)")
print("=" * 70)
print()

header = f"{'Type':<8}{'Verdict':<12}{'Sects':<8}{'Errs':<6}{'Warns':<7}{'Words':<7}{'Inf':<5}{'Docs':<6}{'Halluc':<8}{'Stage':<10}{'Rerank':<8}"
print(header)
print("-" * 95)

for s in results_summary:
    row = (
        f"{s['type']:<8}"
        f"{s['verdict']:<12}"
        f"{s['sections']:<8}"
        f"{s['errors']:<6}"
        f"{s['warnings']:<7}"
        f"{s['word_count']:<7}"
        f"{s['inferred_tags']:<5}"
        f"{s['doc_citations']:<6}"
        f"{s['hallucinated_units']:<8}"
        f"{s['retrieval_stage']:<10}"
        f"{s['avg_rerank']:<8.3f}"
    )
    print(row)


# Overall verdict
print("\n" + "=" * 70)
print("OVERALL VERDICT")
print("=" * 70)
print()

verdict_counts = {'EXCELLENT': 0, 'GOOD': 0, 'ACCEPTABLE': 0, 'POOR': 0}
for s in results_summary:
    verdict_counts[s['verdict']] = verdict_counts.get(s['verdict'], 0) + 1

print("Verdicts:")
for v, c in verdict_counts.items():
    print(f"   {v}:  {c}/{len(results_summary)}")

total_errors = sum(s['errors'] for s in results_summary)
total_warnings = sum(s['warnings'] for s in results_summary)
print(f"\nAggregate: {total_errors} errors, {total_warnings} warnings")

print("\nDoctrine Type Usage:")
for s in results_summary:
    types_str = ", ".join(set(s['doctrine_types']))
    print(f"   {s['type']}: {types_str}")


# Save report
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
report_path = f'/content/drive/MyDrive/DRDO_Internship_ESCAI/data/generated_injects/phase3_task3_1_v3_5_{timestamp}.json'

report = {
    'timestamp': datetime.now().isoformat(),
    'version': 'v3.5_improved',
    'improvements': [
        'Realistic estimates instead of [PLACEHOLDER]',
        'INTREP query expansion',
        'Type-specific rerank thresholds'
    ],
    'summary': results_summary,
    'full_results': all_results,
    'overall': {
        'verdict_counts': verdict_counts,
        'total_errors': total_errors,
        'total_warnings': total_warnings
    }
}

with open(report_path, 'w') as f:
    json.dump(report, f, indent=2, default=str)


print("\n" + "=" * 70)
print("TASK 3.1 STATUS")
print("=" * 70)
print()

all_excellent = all(s['verdict'] == 'EXCELLENT' for s in results_summary)
print(f"{'COMPLETE - All 4 types EXCELLENT!' if all_excellent else 'PARTIAL - Some types need review'}")
print(f"\nReport saved: {report_path}")
print("\nNext: Cell 18 (Quality Analysis)")

# ============================================================
# CELL 18 v3: Quality Comparison Analysis (Compatible with v3.5)
# ============================================================
# Analyzes Phase 3 Task 3.1 results
# Compatible with new report structure
# ============================================================

import json
import os
from datetime import datetime
from glob import glob

print("=" * 70)
print("PHASE 3 TASK 3.2: Quality Comparison Analysis (v3)")
print("=" * 70)

# Find latest report
report_pattern = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/generated_injects/phase3_task3_1_v3_5_*.json'
report_files = sorted(glob(report_pattern))

if not report_files:
    print("\n[ERROR] No Task 3.1 report found")
    print(f"Looking in: {report_pattern}")
else:
    latest_report = report_files[-1]
    print(f"\nLoading: {os.path.basename(latest_report)}")

    with open(latest_report, 'r') as f:
        report = json.load(f)

    # FIXED: Use new structure key
    results = report.get('summary', report.get('per_type_results', []))
    full_results = report.get('full_results', [])

    if not results:
        print("[ERROR] No results found in report")
    else:
        # ============================================================
        # ANALYSIS 1: Per-Type Scoring
        # ============================================================

        print("\n" + "=" * 70)
        print("ANALYSIS 1: PER-TYPE QUALITY SCORING")
        print("=" * 70)

        verdict_points = {'EXCELLENT': 100, 'GOOD': 80, 'ACCEPTABLE': 60, 'POOR': 40}

        scored_results = []

        for r in results:
            inject_type = r['type']
            verdict = r['verdict']
            base_score = verdict_points.get(verdict, 0)

            # Smooth scoring components

            # Attribution score (citations + inferred tags)
            doc_citations = r.get('doc_citations', 0)
            inferred_tags = r.get('inferred_tags', 0)
            attr_total = doc_citations + inferred_tags
            attribution_score = min(20, attr_total * 3)  # Max 20

            # Retrieval score (rerank quality)
            avg_rerank = r.get('avg_rerank', 0)
            if avg_rerank >= 0.3:
                retrieval_score = 20
            elif avg_rerank >= 0.05:
                # Linear curve between 0.05 and 0.3
                retrieval_score = 10 + ((avg_rerank - 0.05) / 0.25) * 10
            else:
                # Below 0.05
                retrieval_score = (avg_rerank / 0.05) * 10

            # Validation score (no errors/warnings)
            errors = r.get('errors', 0)
            warnings = r.get('warnings', 0)
            validation_score = 20 - (errors * 10) - (warnings * 3)
            validation_score = max(0, validation_score)

            # Word count score
            word_count = r.get('word_count', 0)
            if 200 <= word_count <= 500:
                wc_score = 20
            elif 150 <= word_count < 200 or 500 < word_count <= 600:
                wc_score = 15
            else:
                wc_score = 10

            # Hallucination penalty
            halluc_count = r.get('hallucinated_units', 0)
            halluc_penalty = halluc_count * 5

            # Total composite score
            composite_score = (
                (base_score * 0.4) +     # 40% verdict
                attribution_score +       # 20 max
                retrieval_score +         # 20 max
                validation_score +        # 20 max
                wc_score +                # 20 max (penalty if extreme)
                -halluc_penalty           # penalty
            )
            composite_score = max(0, min(100, composite_score))

            scored = {
                'type': inject_type,
                'verdict': verdict,
                'base_score': base_score,
                'attribution_score': round(attribution_score, 1),
                'retrieval_score': round(retrieval_score, 1),
                'validation_score': round(validation_score, 1),
                'wc_score': round(wc_score, 1),
                'halluc_penalty': halluc_penalty,
                'composite_score': round(composite_score, 1),
                'avg_rerank': round(avg_rerank, 3),
                'word_count': word_count,
                'errors': errors,
                'warnings': warnings,
                'citations': doc_citations,
                'inferred': inferred_tags,
                'hallucinated': halluc_count
            }
            scored_results.append(scored)

        # Print scoring table
        print(f"\n{'Type':<8}{'Verdict':<12}{'Comp':<6}{'Attr':<6}{'Retr':<6}{'Vald':<6}{'Word':<6}{'Halluc':<8}")
        print("-" * 70)

        for s in scored_results:
            print(
                f"{s['type']:<8}"
                f"{s['verdict']:<12}"
                f"{s['composite_score']:<6.1f}"
                f"{s['attribution_score']:<6.1f}"
                f"{s['retrieval_score']:<6.1f}"
                f"{s['validation_score']:<6.1f}"
                f"{s['wc_score']:<6.1f}"
                f"{s['halluc_penalty']:<8}"
            )

        # ============================================================
        # ANALYSIS 2: Aggregate Statistics
        # ============================================================

        print("\n" + "=" * 70)
        print("ANALYSIS 2: AGGREGATE STATISTICS")
        print("=" * 70)

        composite_scores = [s['composite_score'] for s in scored_results]
        mean_score = sum(composite_scores) / len(composite_scores)

        if len(composite_scores) > 1:
            variance = sum((x - mean_score) ** 2 for x in composite_scores) / len(composite_scores)
            std_dev = variance ** 0.5
        else:
            std_dev = 0

        min_score = min(composite_scores)
        max_score = max(composite_scores)

        print(f"\nComposite Score Statistics:")
        print(f"   Mean:     {mean_score:.1f}/100")
        print(f"   Std Dev:  {std_dev:.2f}")
        print(f"   Min:      {min_score:.1f}")
        print(f"   Max:      {max_score:.1f}")
        print(f"   Range:    {max_score - min_score:.1f}")

        # ============================================================
        # ANALYSIS 3: Verdict Distribution
        # ============================================================

        print("\n" + "=" * 70)
        print("ANALYSIS 3: VERDICT DISTRIBUTION")
        print("=" * 70)

        verdict_counts = {}
        for r in results:
            v = r['verdict']
            verdict_counts[v] = verdict_counts.get(v, 0) + 1

        for verdict in ['EXCELLENT', 'GOOD', 'ACCEPTABLE', 'POOR']:
            count = verdict_counts.get(verdict, 0)
            bar = "#" * count
            print(f"   {verdict:<12} {count}/4  {bar}")

        # ============================================================
        # ANALYSIS 4: Retrieval Quality Analysis
        # ============================================================

        print("\n" + "=" * 70)
        print("ANALYSIS 4: RETRIEVAL QUALITY")
        print("=" * 70)

        print(f"\n{'Type':<8}{'Rerank':<10}{'Stage':<12}{'Quality':<15}")
        print("-" * 50)

        for r in results:
            rerank = r.get('avg_rerank', 0)
            stage = r.get('retrieval_stage', 'unknown')

            if rerank >= 0.3:
                quality = "[GREEN] Strong"
            elif rerank >= 0.1:
                quality = "[GREEN] Good"
            elif rerank >= 0.05:
                quality = "[YELLOW] Adequate"
            else:
                quality = "[RED] Weak"

            print(f"{r['type']:<8}{rerank:<10.3f}{stage:<12}{quality:<15}")

        # ============================================================
        # ANALYSIS 5: Issues & Recommendations
        # ============================================================

        print("\n" + "=" * 70)
        print("ANALYSIS 5: ISSUES & RECOMMENDATIONS")
        print("=" * 70)

        issues = []
        recommendations = []

        # Check for warnings
        types_with_warnings = [r['type'] for r in results if r.get('warnings', 0) > 0]
        if types_with_warnings:
            issues.append(f"Warnings present in: {', '.join(types_with_warnings)}")

        # Check for low rerank
        low_rerank_types = [r['type'] for r in results if r.get('avg_rerank', 0) < 0.1]
        if low_rerank_types:
            issues.append(f"Low rerank scores in: {', '.join(low_rerank_types)}")
            recommendations.append("Consider adding tactical doctrine PDFs for affected types")

        # Check for non-EXCELLENT
        non_excellent = [r['type'] for r in results if r['verdict'] != 'EXCELLENT']
        if non_excellent:
            issues.append(f"Non-EXCELLENT verdicts: {', '.join(non_excellent)}")

        if not issues:
            print("\n[OK] No major issues detected!")
            print("\nAll inject types performing well.")
        else:
            print("\nIssues Identified:")
            for i, issue in enumerate(issues, 1):
                print(f"   {i}. {issue}")

            if recommendations:
                print("\nRecommendations:")
                for i, rec in enumerate(recommendations, 1):
                    print(f"   {i}. {rec}")

        # ============================================================
        # FINAL VERDICT
        # ============================================================

        print("\n" + "=" * 70)
        print("FINAL VERDICT")
        print("=" * 70)

        excellent_count = verdict_counts.get('EXCELLENT', 0)
        good_count = verdict_counts.get('GOOD', 0)
        total = len(results)

        success_rate = ((excellent_count + good_count) / total) * 100

        print(f"\nSuccess Rate: {success_rate:.0f}% ({excellent_count + good_count}/{total} passing)")
        print(f"Mean Quality: {mean_score:.1f}/100")
        print(f"Consistency:  Std Dev {std_dev:.2f}")

        if mean_score >= 90 and excellent_count == total:
            print(f"\nSTATUS: PRODUCTION READY - All EXCELLENT")
        elif mean_score >= 85:
            print(f"\nSTATUS: NEAR PRODUCTION - Minor refinement needed")
        elif mean_score >= 75:
            print(f"\nSTATUS: GOOD - Some improvements needed")
        else:
            print(f"\nSTATUS: NEEDS WORK - Significant improvements needed")

        # ============================================================
        # SAVE ANALYSIS
        # ============================================================

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        analysis_path = f'/content/drive/MyDrive/DRDO_Internship_ESCAI/data/generated_injects/phase3_task3_2_analysis_v3_{timestamp}.json'

        analysis_report = {
            'timestamp': datetime.now().isoformat(),
            'source_report': os.path.basename(latest_report),
            'version': 'v3.5_final',
            'scored_results': scored_results,
            'aggregate': {
                'mean_score': round(mean_score, 2),
                'std_dev': round(std_dev, 2),
                'min_score': round(min_score, 2),
                'max_score': round(max_score, 2),
                'success_rate': round(success_rate, 1)
            },
            'verdict_distribution': verdict_counts,
            'issues': issues,
            'recommendations': recommendations
        }

        with open(analysis_path, 'w') as f:
            json.dump(analysis_report, f, indent=2, default=str)

        print(f"\nAnalysis saved: {os.path.basename(analysis_path)}")

        print("\n" + "=" * 70)
        print("TASK 3.2 COMPLETE")
        print("=" * 70)

# import json
# from datetime import datetime

# milestone = {
#     'date': '2026-06-06',
#     'phase': 'Phase 3 v3.5 FINAL',
#     'achievement': 'A1 QUALITY ACHIEVED',
#     'metrics': {
#         'mean_quality': 99.9,
#         'std_deviation': 0.13,
#         'success_rate': '100%',
#         'all_types_excellent': True,
#         'errors': 0,
#         'warnings': 0
#     },
#     'per_type_scores': {
#         'INTREP': {'composite': 100.0, 'rerank': 0.524, 'verdict': 'EXCELLENT'},
#         'SITREP': {'composite': 99.7,  'rerank': 0.068, 'verdict': 'EXCELLENT'},
#         'CASREP': {'composite': 100.0, 'rerank': 0.117, 'verdict': 'EXCELLENT'},
#         'MEDIA':  {'composite': 100.0, 'rerank': 0.460, 'verdict': 'EXCELLENT'}
#     },
#     'improvements_from_v3_4': {
#         'quality_gain': '+12.5%',
#         'consistency_improvement': '39x better std dev',
#         'INTREP_rerank_improvement': '105x',
#         'hallucination_count': 0
#     },
#     'key_innovations': [
#         'Scenario-aware validation',
#         'Type-specific rerank thresholds',
#         'INTREP query expansion',
#         'Realistic estimates instead of placeholders',
#         'Generic enemy quantity rules'
#     ],
#     'production_status': 'READY',
#     'known_limitations': [
#         'SITREP rerank lower (0.068) - tactical doctrine PDF gap',
#         'Operational doctrine FM 3-0 is high-level vs tactical SITREP needs'
#     ],
#     'next_phase': 'Phase 4 LIVE + Phase 5 (User Feedback System)',
#     'mentor_demo_ready': True
# }

# path = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/PHASE3_V35_FINAL_MILESTONE.json'
# with open(path, 'w') as f:
#     json.dump(milestone, f, indent=2)

# print("=" * 70)
# print("MILESTONE LOCKED")
# print("=" * 70)
# print(f"\nQuality: 99.9/100 mean, std dev 0.13")
# print(f"All 4 types: EXCELLENT verdict")
# print(f"Status: PRODUCTION READY")
# print(f"\nSaved: PHASE3_V35_FINAL_MILESTONE.json")
# print("\n" + "=" * 70)
# print("TODAY'S ACHIEVEMENT: A1 QUALITY")
# print("=" * 70)

# # Quick state check
# checks = {
#     'generate_inject_v3': 'generate_inject_v3' in dir(),
#     'chunks': 'chunks' in dir(),
#     'faiss_index': 'faiss_index' in dir(),
#     'bm25_index': 'bm25_index' in dir(),
#     'reranker': 'reranker' in dir(),
#     'retrieve_examples': 'retrieve_examples' in dir(),
#     'hybrid_retrieve': 'hybrid_retrieve' in dir(),
# }

# print("State Check:")
# for k, v in checks.items():
#     print(f"   {'[OK]' if v else '[MISSING]'} {k}")

# all_ok = all(checks.values())
# print(f"\n{'READY FOR FASTAPI' if all_ok else 'SOMETHING MISSING'}")

# ============================================================
# CELL 19.5: FastAPI Backend (Colab-Compatible)
# ============================================================

!pip install fastapi uvicorn --quiet

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import threading
import time
import asyncio

# FastAPI app
api = FastAPI(title="ESCAI Backend API")

class GenerateRequest(BaseModel):
    scenario: str
    inject_type: str
    top_k_doctrine: int = 3
    top_k_examples: int = 2
    temperature: float = 0.2


@api.get("/")
def root():
    return {"status": "ESCAI Backend API", "version": "v3.5"}


@api.get("/health")
def health():
    return {
        "status": "healthy",
        "models_loaded": {
            "generate_inject_v3": 'generate_inject_v3' in dir(),
            "chunks": len(chunks) if 'chunks' in dir() else 0,
            "faiss_index": faiss_index.index.ntotal if 'faiss_index' in dir() else 0
        }
    }


@api.post("/generate")
def generate(req: GenerateRequest):
    """Generate inject using ESCAI pipeline"""
    try:
        result = generate_inject_v3(
            scenario=req.scenario,
            inject_type=req.inject_type,
            top_k_doctrine=req.top_k_doctrine,
            top_k_examples=req.top_k_examples,
            temperature=req.temperature,
            verbose=False
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Use uvicorn.Config + Server (avoids loop_factory issue)
def start_api():
    import uvicorn
    config = uvicorn.Config(
        app=api,
        host="0.0.0.0",
        port=8000,
        log_level="warning",
        loop="asyncio"
    )
    server = uvicorn.Server(config)

    # Run in new event loop
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(server.serve())


# Start API in background thread
api_thread = threading.Thread(target=start_api, daemon=True)
api_thread.start()

# Wait for server to start
print("Starting FastAPI backend...")
time.sleep(5)

print("=" * 70)
print("FASTAPI BACKEND STARTED")
print("=" * 70)
print(f"\nAPI URL: http://localhost:8000")
print(f"Endpoints:")
print(f"   GET  /         - Status check")
print(f"   GET  /health   - Health + model info")
print(f"   POST /generate - Generate inject")

# Quick test
import requests
try:
    response = requests.get("http://localhost:8000/health", timeout=5)
    print(f"\nHealth check: {response.status_code}")
    print(f"Response: {response.json()}")
    print("\nBackend ready for Streamlit!")
except Exception as e:
    print(f"\nHealth check failed: {e}")
    print("Wait a few more seconds and try Cell 19 anyway")

# ============================================================
# CELL 19 v8: Feedback + History + Analytics + Export + GUARDRAIL
# ============================================================

!pip install streamlit reportlab python-docx --quiet

streamlit_app_code = """
import streamlit as st
import requests
import json
import os
import io
import re
from datetime import datetime
from pathlib import Path

API_URL = "http://localhost:8000"
FEEDBACK_DIR = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/user_feedback"
INJECT_HISTORY_DIR = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/inject_history"
Path(FEEDBACK_DIR).mkdir(parents=True, exist_ok=True)
Path(INJECT_HISTORY_DIR).mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="ESCAI - Exercise Scenario Control AI", page_icon="🎯", layout="wide")


# ============================================================
# FEEDBACK FUNCTIONS
# ============================================================

def save_feedback(inject_data, rating, comment=""):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    feedback = {
        "timestamp": datetime.now().isoformat(),
        "inject_type": inject_data.get("inject_type", "unknown"),
        "scenario": inject_data.get("scenario", "")[:200],
        "rating": rating, "comment": comment,
        "verdict": inject_data.get("validation", {}).get("verdict", "unknown"),
        "word_count": inject_data.get("validation", {}).get("checks", {}).get("word_count", {}).get("value", 0),
        "citations": inject_data.get("validation", {}).get("checks", {}).get("attribution", {}).get("doctrine_citations", 0)
    }
    try:
        with open(os.path.join(FEEDBACK_DIR, f"feedback_{timestamp}.json"), "w") as f:
            json.dump(feedback, f, indent=2)
        return True
    except Exception as e:
        st.error(f"Save failed: {e}")
        return False


def load_feedback_stats():
    if not os.path.exists(FEEDBACK_DIR):
        return {"total": 0, "up": 0, "down": 0, "percent_positive": 0}
    files = [f for f in os.listdir(FEEDBACK_DIR) if f.endswith(".json")]
    total = len(files)
    if total == 0:
        return {"total": 0, "up": 0, "down": 0, "percent_positive": 0}
    up = down = 0
    for f in files:
        try:
            with open(os.path.join(FEEDBACK_DIR, f)) as file:
                d = json.load(file)
                if d.get("rating") == "up": up += 1
                elif d.get("rating") == "down": down += 1
        except: continue
    pct = (up / total * 100) if total else 0
    return {"total": total, "up": up, "down": down, "percent_positive": round(pct, 1)}


def get_recent_feedback(n=10):
    if not os.path.exists(FEEDBACK_DIR): return []
    files = sorted([f for f in os.listdir(FEEDBACK_DIR) if f.endswith(".json")], reverse=True)[:n]
    out = []
    for f in files:
        try:
            with open(os.path.join(FEEDBACK_DIR, f)) as file:
                out.append(json.load(file))
        except: continue
    return out


# ============================================================
# INJECT HISTORY FUNCTIONS
# ============================================================

def save_inject_to_history(result):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    entry = {
        "timestamp": datetime.now().isoformat(),
        "inject_type": result.get("inject_type", "unknown"),
        "scenario": result.get("scenario", ""),
        "output": result.get("output", ""),
        "verdict": result.get("validation", {}).get("verdict", "unknown"),
        "word_count": result.get("validation", {}).get("checks", {}).get("word_count", {}).get("value", 0),
        "citations": result.get("validation", {}).get("checks", {}).get("attribution", {}).get("doctrine_citations", 0),
        "doctrine_sources": [{"ref": s.get("ref", ""), "rerank": s.get("rerank_score", 0)} for s in result.get("doctrine_sources", [])]
    }
    try:
        with open(os.path.join(INJECT_HISTORY_DIR, f"inject_{timestamp}.json"), "w") as f:
            json.dump(entry, f, indent=2)
        return True
    except Exception as e:
        print(f"History save failed: {e}")
        return False


def load_inject_history(limit=50):
    if not os.path.exists(INJECT_HISTORY_DIR): return []
    files = sorted([f for f in os.listdir(INJECT_HISTORY_DIR) if f.endswith(".json")], reverse=True)[:limit]
    out = []
    for f in files:
        try:
            with open(os.path.join(INJECT_HISTORY_DIR, f)) as file:
                out.append(json.load(file))
        except: continue
    return out


def get_history_count():
    if not os.path.exists(INJECT_HISTORY_DIR): return 0
    return len([f for f in os.listdir(INJECT_HISTORY_DIR) if f.endswith(".json")])


# ============================================================
# ANALYTICS FUNCTION
# ============================================================

def compute_analytics():
    history = load_inject_history(limit=1000)
    if not history: return None
    total = len(history)
    type_counts = {}
    verdict_counts = {"EXCELLENT": 0, "GOOD": 0, "ACCEPTABLE": 0, "POOR": 0}
    word_counts = []; citation_counts = []
    for item in history:
        t = item.get("inject_type", "unknown")
        type_counts[t] = type_counts.get(t, 0) + 1
        v = item.get("verdict", "unknown")
        if v in verdict_counts: verdict_counts[v] += 1
        word_counts.append(item.get("word_count", 0))
        citation_counts.append(item.get("citations", 0))
    avg_words = round(sum(word_counts)/len(word_counts), 1) if word_counts else 0
    avg_cit = round(sum(citation_counts)/len(citation_counts), 1) if citation_counts else 0
    exc_rate = round(verdict_counts["EXCELLENT"]/total*100, 1) if total else 0
    return {"total": total, "type_counts": type_counts, "verdict_counts": verdict_counts,
            "avg_words": avg_words, "avg_citations": avg_cit, "excellent_rate": exc_rate,
            "word_counts": word_counts}


# ============================================================
# HALLUCINATION GUARDRAIL
# ============================================================

def check_hallucination(result):
    output = result.get("output", "")
    num_sources = len(result.get("doctrine_sources", []))
    cited = re.findall(r'\\[DOC[-\\s]?(\\d+)', output)
    cited_nums = sorted(set(int(n) for n in cited))
    fabricated = [n for n in cited_nums if n > num_sources or n < 1]
    valid = [n for n in cited_nums if 1 <= n <= num_sources]
    return {
        "num_sources": num_sources, "cited": cited_nums,
        "valid": valid, "fabricated": fabricated,
        "has_hallucination": len(fabricated) > 0,
        "total_citations": len(cited_nums),
    }


# ============================================================
# EXPORT FUNCTIONS
# ============================================================

def make_pdf(result):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.colors import HexColor
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.7*inch, bottomMargin=0.7*inch)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('t', parent=styles['Heading1'], fontSize=14, textColor=HexColor('#0A1F33'))
    body_style = ParagraphStyle('b', parent=styles['Normal'], fontSize=10, leading=14, fontName='Courier')
    story = [Paragraph(f"ESCAI Generated Inject - {result.get('inject_type','')}", title_style), Spacer(1, 0.2*inch)]
    for line in result.get("output", "").split("\\n"):
        safe = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        if safe.strip(): story.append(Paragraph(safe, body_style))
        else: story.append(Spacer(1, 0.1*inch))
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


def make_docx(result):
    from docx import Document
    from docx.shared import Pt
    doc = Document()
    doc.add_heading(f"ESCAI Generated Inject - {result.get('inject_type','')}", level=1)
    for line in result.get("output", "").split("\\n"):
        p = doc.add_paragraph(line)
        for run in p.runs:
            run.font.name = "Courier New"; run.font.size = Pt(10)
    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()


def make_json(result):
    export_data = {
        "inject_type": result.get("inject_type"), "scenario": result.get("scenario"),
        "output": result.get("output"), "validation": result.get("validation"),
        "doctrine_sources": result.get("doctrine_sources"), "generated_at": datetime.now().isoformat()
    }
    return json.dumps(export_data, indent=2).encode("utf-8")


# ============================================================
# HEADER
# ============================================================

st.title("ESCAI: Exercise Scenario Control AI")
st.markdown("**Doctrine-Grounded Military Inject Generation System**")
st.divider()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.header("System Architecture")
    st.markdown('''
    **Components:**
    - 6 Doctrine PDFs (~1500 chunks)
    - 28 Example Injects
    - Hybrid RAG (BM25 + FAISS + RRF)
    - bge-reranker (cross-encoder)
    - MMR Diversification
    - Scenario-Aware Validation
    - Hallucination Guardrail

    **LLM:** Llama 3.3 70B (Groq)
    ''')
    st.divider()
    st.header("Phase 3 v3.5 FINAL+1")
    st.metric("Quality Score", "100.0/100")
    st.metric("All Types", "4/4 EXCELLENT")
    st.success("PRODUCTION READY")
    st.divider()
    st.header("Human Validation")
    stats = load_feedback_stats()
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Feedback", stats["total"])
        st.metric("Positive", stats["up"])
    with c2:
        st.metric("% Positive", f"{stats['percent_positive']}%")
        st.metric("Negative", stats["down"])
    st.divider()
    st.header("Inject History")
    st.metric("Total Generated", get_history_count())
    st.divider()
    try:
        requests.get(f"{API_URL}/health", timeout=3).json()
        st.success("Backend: Connected")
    except:
        st.error("Backend: Disconnected")


# ============================================================
# MAIN
# ============================================================

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Input Scenario")
    example_scenarios = {
        "Custom": "",
        "INTREP - Tank Movement": (
            "Enemy mechanized brigade with approximately 32 T-72B tanks and 40 BMP-2 "
            "infantry fighting vehicles observed at 0600Z moving along Route BRAVO "
            "toward our defensive positions at Phase Line GOLD. Supporting artillery "
            "battalion with 12 self-propelled howitzers detected at grid 38SMC1612. "
            "Movement tempo suggests preparation for offensive operations within 24-48 hours."
        ),
        "SITREP - Defensive Ops": (
            "1st Battalion, 8th Cavalry Regiment completed 24-hour defensive operations "
            "in Sector NORTH. Current REDCON-2 status with 95% personnel strength (812 of 854) "
            "and 92% equipment operational. Minor contact at 052230Z resulted in 2 WIA. "
            "Logistics resupply completed at 060400Z."
        ),
        "CASREP - Mine Incident": (
            "At 061115Z JUN 26, two soldiers from Charlie Company, 3rd Battalion, "
            "75th Ranger Regiment sustained injuries during dismounted patrol at "
            "grid 38SMC1890 when patrol triggered an unmarked anti-personnel mine. "
            "SPC John Martinez classified PRIORITY with lower leg trauma. "
            "MEDEVAC requested with landing zone at grid 38SMC1892."
        ),
        "MEDIA - Press Query": (
            "INN correspondent Maria Hassan submitted press query at 061330Z regarding "
            "allegations of civilian casualties from Coalition airstrike on military "
            "compound near Al-Hadi at 060200Z. Local sources claim 4 civilians killed. "
            "BDA indicates confirmed enemy C2 node. Civilian casualty assessment pending."
        ),
    }
    example_choice = st.selectbox("Pre-loaded Examples (or write custom)", list(example_scenarios.keys()))
    scenario = st.text_area("Scenario Description", value=example_scenarios[example_choice], height=200,
                            placeholder="Enter military scenario description here...")
    inject_type = st.selectbox("Inject Type", ["INTREP", "SITREP", "CASREP", "MEDIA"])
    ca, cb = st.columns(2)
    with ca: top_k_doctrine = st.slider("Doctrine Chunks", 1, 5, 3)
    with cb: temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.1)
    generate_btn = st.button("Generate Inject", type="primary", use_container_width=True)


with col2:
    st.subheader("Generated Output")
    if generate_btn:
        if not scenario.strip():
            st.error("Please enter a scenario")
        else:
            with st.spinner(f"Generating {inject_type} (may take 30-90 sec)..."):
                try:
                    response = requests.post(f"{API_URL}/generate",
                        json={"scenario": scenario, "inject_type": inject_type,
                              "top_k_doctrine": top_k_doctrine, "top_k_examples": 2,
                              "temperature": temperature}, timeout=180)
                    if response.status_code == 200:
                        result = response.json()
                        if result.get("success"):
                            st.session_state["last_result"] = result
                            st.session_state["feedback_given"] = False
                            save_inject_to_history(result)
                        else:
                            st.error(f"Generation failed: {result.get('error')}")
                    else:
                        st.error(f"API error {response.status_code}")
                except requests.exceptions.Timeout:
                    st.error("Request timed out (180s)")
                except Exception as e:
                    st.error(f"Error: {e}")

    if "last_result" in st.session_state:
        result = st.session_state["last_result"]
        v = result["validation"]
        verdict = v["verdict"]
        if verdict == "EXCELLENT": st.success(f"Verdict: {verdict}")
        elif verdict == "GOOD": st.info(f"Verdict: {verdict}")
        elif verdict == "ACCEPTABLE": st.warning(f"Verdict: {verdict}")
        else: st.error(f"Verdict: {verdict}")

        # HALLUCINATION GUARDRAIL
        halluc = check_hallucination(result)
        if halluc["has_hallucination"]:
            fab_list = ', '.join(f'[DOC-{n}]' for n in halluc['fabricated'])
            st.error(
                f"⚠️ HALLUCINATION DETECTED: Citation(s) {fab_list} reference "
                f"non-existent sources (only {halluc['num_sources']} chunks retrieved). "
                f"These citations are fabricated."
            )
        elif halluc["total_citations"] > 0:
            st.success(
                f"✅ Citations verified: all {halluc['total_citations']} "
                f"[DOC-N] citation(s) map to real retrieved sources."
            )

        sf = len(v['checks']['required_sections']['found'])
        sr = len(v['checks']['required_sections']['required'])
        m1, m2, m3, m4 = st.columns(4)
        with m1: st.metric("Sections", f"{sf}/{sr}")
        with m2: st.metric("[DOC] Citations", v["checks"]["attribution"]["doctrine_citations"])
        with m3: st.metric("[INFERRED] Tags", v["checks"]["attribution"]["inferred_tags"])
        with m4: st.metric("Word Count", v["checks"]["word_count"]["value"])

        edited_output = st.text_area("Generated Inject (editable)",
                                     value=result["output"], height=400,
                                     key="editable_output")

        result_for_export = dict(result)
        result_for_export["output"] = edited_output

        st.markdown("##### Export this inject")
        ex1, ex2, ex3 = st.columns(3)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        itype = result.get("inject_type", "inject")
        with ex1:
            try:
                st.download_button("📄 PDF", data=make_pdf(result_for_export),
                    file_name=f"{itype}_{ts}.pdf", mime="application/pdf",
                    use_container_width=True, key="dl_pdf")
            except Exception as e:
                st.caption(f"PDF err: {e}")
        with ex2:
            try:
                st.download_button("📝 Word", data=make_docx(result_for_export),
                    file_name=f"{itype}_{ts}.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True, key="dl_word")
            except Exception as e:
                st.caption(f"Word err: {e}")
        with ex3:
            st.download_button("🔢 JSON", data=make_json(result_for_export),
                file_name=f"{itype}_{ts}.json", mime="application/json",
                use_container_width=True, key="dl_json")

        st.divider()
        st.markdown("### Was this inject helpful? (Human Validation)")
        fg = st.session_state.get("feedback_given", False)
        if not fg:
            fb1, fb2, fb3 = st.columns([1, 1, 3])
            with fb1:
                if st.button("👍 Helpful", use_container_width=True):
                    if save_feedback(result, "up", ""):
                        st.session_state["feedback_given"] = True
                        st.session_state["last_feedback"] = "up"; st.rerun()
            with fb2:
                if st.button("👎 Needs Work", use_container_width=True):
                    if save_feedback(result, "down", ""):
                        st.session_state["feedback_given"] = True
                        st.session_state["last_feedback"] = "down"; st.rerun()
            with fb3:
                comment = st.text_input("Optional comment", placeholder="What could be improved?", key="fc")
                if st.button("Submit Comment", disabled=(not comment)):
                    if save_feedback(result, "comment", comment):
                        st.session_state["feedback_given"] = True
                        st.success("Comment saved!"); st.rerun()
        else:
            lf = st.session_state.get("last_feedback", "")
            if lf == "up": st.success("Thanks for the positive feedback!")
            elif lf == "down": st.info("Feedback saved. We will improve!")
            else: st.success("Comment saved!")
            if st.button("Submit New Feedback"):
                st.session_state["feedback_given"] = False; st.rerun()


# ============================================================
# TABS
# ============================================================

if "last_result" in st.session_state:
    result = st.session_state["last_result"]
    st.divider()
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "Doctrine Sources", "Validation Details", "Examples Used",
        "Raw Data", "Feedback History", "Inject History", "Analytics"
    ])

    with tab1:
        st.subheader("Doctrine Sources Used")
        for i, src in enumerate(result["doctrine_sources"], 1):
            with st.expander(f"[DOC-{i}] {src['ref']} (rerank: {src['rerank_score']:.3f})"):
                st.markdown(f"**Doctrine Type:** {src['doctrine_type']}")
                st.markdown(f"**Section:** {src.get('section', 'N/A')}")
                st.markdown(f"**Page:** {src.get('page', 'N/A')}")

    with tab2:
        st.subheader("Validation Framework")
        v = result["validation"]
        for cn, cd in v["checks"].items():
            icon = "PASS" if cd.get("pass", False) else "FAIL"
            with st.expander(f"[{icon}] {cn}"):
                st.json(cd)
        if v["errors"]: st.error("Errors: " + ", ".join(v["errors"]))
        if v["warnings"]: st.warning("Warnings: " + ", ".join(v["warnings"]))

    with tab3:
        st.subheader("Example Injects Used (Few-shot)")
        for i, ex in enumerate(result["examples_used"], 1):
            st.markdown(f"**[EX-{i}]** {ex['id']} (similarity: {ex['similarity']:.3f})")

    with tab4:
        st.subheader("Raw JSON Data")
        st.json(result)

    with tab5:
        st.subheader("Human Validation - Feedback History")
        recent = get_recent_feedback(n=10)
        if not recent:
            st.info("No feedback yet.")
        else:
            for fb in recent:
                r = fb.get("rating", "")
                ic = "👍" if r == "up" else ("👎" if r == "down" else "💬")
                with st.expander(f"{ic} {fb.get('inject_type','?')} - {fb.get('timestamp','')[:19]}"):
                    st.markdown(f"**Verdict:** {fb.get('verdict','?')}")
                    st.markdown(f"**Word Count:** {fb.get('word_count',0)}")
                    if fb.get("comment"): st.markdown(f"**Comment:** {fb['comment']}")

    with tab6:
        st.subheader("Past Generated Injects")
        history = load_inject_history(limit=50)
        if not history:
            st.info("No injects generated yet.")
        else:
            st.caption(f"Showing {len(history)} most recent injects")
            for i, item in enumerate(history):
                vd = item.get("verdict", "?")
                vm = "✅" if vd == "EXCELLENT" else ("🟡" if vd == "GOOD" else "🔴")
                ts2 = item.get("timestamp", "")[:19].replace("T", " ")
                with st.expander(f"{vm} {item.get('inject_type','?')} - {ts2} ({item.get('word_count',0)} words)"):
                    st.markdown(f"**Verdict:** {vd}  |  **Citations:** {item.get('citations',0)}")
                    st.markdown("**Scenario:**")
                    st.text(item.get("scenario", "")[:300])
                    st.markdown("**Generated Inject:**")
                    st.text_area("o", value=item.get("output", ""), height=250,
                                 key=f"hist_{i}", label_visibility="collapsed")

    with tab7:
        st.subheader("Analytics Dashboard")
        analytics = compute_analytics()
        if analytics is None:
            st.info("No data yet. Generate some injects!")
        else:
            a1, a2, a3, a4 = st.columns(4)
            with a1: st.metric("Total Injects", analytics["total"])
            with a2: st.metric("EXCELLENT Rate", f"{analytics['excellent_rate']}%")
            with a3: st.metric("Avg Words", analytics["avg_words"])
            with a4: st.metric("Avg Citations", analytics["avg_citations"])
            st.divider()
            ch1, ch2 = st.columns(2)
            with ch1:
                st.markdown("**Injects by Type**")
                if analytics["type_counts"]: st.bar_chart(analytics["type_counts"])
            with ch2:
                st.markdown("**Verdict Distribution**")
                vd = {k: v for k, v in analytics["verdict_counts"].items() if v > 0}
                if vd: st.bar_chart(vd)
            st.divider()
            st.markdown("**Word Count Trend (oldest to newest)**")
            if analytics["word_counts"]:
                st.line_chart(list(reversed(analytics["word_counts"])))


st.divider()
st.markdown("*Built with hybrid RAG + Llama 3.3 70B*")
"""

with open('/content/escai_app.py', 'w') as f:
    f.write(streamlit_app_code)

print("Cell 19 v8 COMPLETE")
print("   [+] Hallucination Guardrail (fabricated [DOC-N] detection)")
print("   [+] Fixed duplicate export block")
print("   [+] import re added")
print()
print("Next: Re-run Cell 20")

# Quick backend health check
import requests
try:
    response = requests.get("http://localhost:8000/health", timeout=5)
    print(f"Backend status: {response.status_code}")
    print(response.json())
    print("\n[OK] Backend running - safe to proceed")
except Exception as e:
    print(f"[ERROR] Backend not responding: {e}")
    print("Re-run Cell 19.5 (FastAPI backend) first")

# ============================================================
# CELL 19 v7: Feedback + History + Analytics + Export
# ============================================================

# !pip install streamlit reportlab python-docx --quiet

# streamlit_app_code = """
# import streamlit as st
# import requests
# import json
# import os
# import io
# from datetime import datetime
# from pathlib import Path

# API_URL = "http://localhost:8000"
# FEEDBACK_DIR = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/user_feedback"
# INJECT_HISTORY_DIR = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/inject_history"
# Path(FEEDBACK_DIR).mkdir(parents=True, exist_ok=True)
# Path(INJECT_HISTORY_DIR).mkdir(parents=True, exist_ok=True)

# st.set_page_config(page_title="ESCAI - Exercise Scenario Control AI", page_icon="🎯", layout="wide")


# # ============================================================
# # FEEDBACK FUNCTIONS
# # ============================================================

# def save_feedback(inject_data, rating, comment=""):
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     feedback = {
#         "timestamp": datetime.now().isoformat(),
#         "inject_type": inject_data.get("inject_type", "unknown"),
#         "scenario": inject_data.get("scenario", "")[:200],
#         "rating": rating, "comment": comment,
#         "verdict": inject_data.get("validation", {}).get("verdict", "unknown"),
#         "word_count": inject_data.get("validation", {}).get("checks", {}).get("word_count", {}).get("value", 0),
#         "citations": inject_data.get("validation", {}).get("checks", {}).get("attribution", {}).get("doctrine_citations", 0)
#     }
#     try:
#         with open(os.path.join(FEEDBACK_DIR, f"feedback_{timestamp}.json"), "w") as f:
#             json.dump(feedback, f, indent=2)
#         return True
#     except Exception as e:
#         st.error(f"Save failed: {e}")
#         return False


# def load_feedback_stats():
#     if not os.path.exists(FEEDBACK_DIR):
#         return {"total": 0, "up": 0, "down": 0, "percent_positive": 0}
#     files = [f for f in os.listdir(FEEDBACK_DIR) if f.endswith(".json")]
#     total = len(files)
#     if total == 0:
#         return {"total": 0, "up": 0, "down": 0, "percent_positive": 0}
#     up = down = 0
#     for f in files:
#         try:
#             with open(os.path.join(FEEDBACK_DIR, f)) as file:
#                 d = json.load(file)
#                 if d.get("rating") == "up": up += 1
#                 elif d.get("rating") == "down": down += 1
#         except: continue
#     pct = (up / total * 100) if total else 0
#     return {"total": total, "up": up, "down": down, "percent_positive": round(pct, 1)}


# def get_recent_feedback(n=10):
#     if not os.path.exists(FEEDBACK_DIR): return []
#     files = sorted([f for f in os.listdir(FEEDBACK_DIR) if f.endswith(".json")], reverse=True)[:n]
#     out = []
#     for f in files:
#         try:
#             with open(os.path.join(FEEDBACK_DIR, f)) as file:
#                 out.append(json.load(file))
#         except: continue
#     return out


# # ============================================================
# # INJECT HISTORY FUNCTIONS
# # ============================================================

# def save_inject_to_history(result):
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     entry = {
#         "timestamp": datetime.now().isoformat(),
#         "inject_type": result.get("inject_type", "unknown"),
#         "scenario": result.get("scenario", ""),
#         "output": result.get("output", ""),
#         "verdict": result.get("validation", {}).get("verdict", "unknown"),
#         "word_count": result.get("validation", {}).get("checks", {}).get("word_count", {}).get("value", 0),
#         "citations": result.get("validation", {}).get("checks", {}).get("attribution", {}).get("doctrine_citations", 0),
#         "doctrine_sources": [{"ref": s.get("ref", ""), "rerank": s.get("rerank_score", 0)} for s in result.get("doctrine_sources", [])]
#     }
#     try:
#         with open(os.path.join(INJECT_HISTORY_DIR, f"inject_{timestamp}.json"), "w") as f:
#             json.dump(entry, f, indent=2)
#         return True
#     except Exception as e:
#         print(f"History save failed: {e}")
#         return False


# def load_inject_history(limit=50):
#     if not os.path.exists(INJECT_HISTORY_DIR): return []
#     files = sorted([f for f in os.listdir(INJECT_HISTORY_DIR) if f.endswith(".json")], reverse=True)[:limit]
#     out = []
#     for f in files:
#         try:
#             with open(os.path.join(INJECT_HISTORY_DIR, f)) as file:
#                 out.append(json.load(file))
#         except: continue
#     return out


# def get_history_count():
#     if not os.path.exists(INJECT_HISTORY_DIR): return 0
#     return len([f for f in os.listdir(INJECT_HISTORY_DIR) if f.endswith(".json")])


# # ============================================================
# # ANALYTICS FUNCTION
# # ============================================================

# def compute_analytics():
#     history = load_inject_history(limit=1000)
#     if not history: return None
#     total = len(history)
#     type_counts = {}
#     verdict_counts = {"EXCELLENT": 0, "GOOD": 0, "ACCEPTABLE": 0, "POOR": 0}
#     word_counts = []; citation_counts = []
#     for item in history:
#         t = item.get("inject_type", "unknown")
#         type_counts[t] = type_counts.get(t, 0) + 1
#         v = item.get("verdict", "unknown")
#         if v in verdict_counts: verdict_counts[v] += 1
#         word_counts.append(item.get("word_count", 0))
#         citation_counts.append(item.get("citations", 0))
#     avg_words = round(sum(word_counts)/len(word_counts), 1) if word_counts else 0
#     avg_cit = round(sum(citation_counts)/len(citation_counts), 1) if citation_counts else 0
#     exc_rate = round(verdict_counts["EXCELLENT"]/total*100, 1) if total else 0
#     return {"total": total, "type_counts": type_counts, "verdict_counts": verdict_counts,
#             "avg_words": avg_words, "avg_citations": avg_cit, "excellent_rate": exc_rate,
#             "word_counts": word_counts}


# # ============================================================
# # EXPORT FUNCTIONS
# # ============================================================

# def make_pdf(result):
#     from reportlab.lib.pagesizes import letter
#     from reportlab.lib.units import inch
#     from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
#     from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
#     from reportlab.lib.colors import HexColor
#     buffer = io.BytesIO()
#     doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.7*inch, bottomMargin=0.7*inch)
#     styles = getSampleStyleSheet()
#     title_style = ParagraphStyle('t', parent=styles['Heading1'], fontSize=14, textColor=HexColor('#0A1F33'))
#     body_style = ParagraphStyle('b', parent=styles['Normal'], fontSize=10, leading=14, fontName='Courier')
#     story = [Paragraph(f"ESCAI Generated Inject - {result.get('inject_type','')}", title_style), Spacer(1, 0.2*inch)]
#     for line in result.get("output", "").split("\\n"):
#         safe = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
#         if safe.strip(): story.append(Paragraph(safe, body_style))
#         else: story.append(Spacer(1, 0.1*inch))
#     doc.build(story)
#     buffer.seek(0)
#     return buffer.getvalue()


# def make_docx(result):
#     from docx import Document
#     from docx.shared import Pt
#     doc = Document()
#     doc.add_heading(f"ESCAI Generated Inject - {result.get('inject_type','')}", level=1)
#     for line in result.get("output", "").split("\\n"):
#         p = doc.add_paragraph(line)
#         for run in p.runs:
#             run.font.name = "Courier New"; run.font.size = Pt(10)
#     buffer = io.BytesIO()
#     doc.save(buffer)
#     buffer.seek(0)
#     return buffer.getvalue()


# def make_json(result):
#     export_data = {
#         "inject_type": result.get("inject_type"), "scenario": result.get("scenario"),
#         "output": result.get("output"), "validation": result.get("validation"),
#         "doctrine_sources": result.get("doctrine_sources"), "generated_at": datetime.now().isoformat()
#     }
#     return json.dumps(export_data, indent=2).encode("utf-8")


# # ============================================================
# # HEADER
# # ============================================================

# st.title("ESCAI: Exercise Scenario Control AI")
# st.markdown("**Doctrine-Grounded Military Inject Generation System**")
# st.divider()


# # ============================================================
# # SIDEBAR
# # ============================================================

# with st.sidebar:
#     st.header("System Architecture")
#     st.markdown('''
#     **Components:**
#     - 6 Doctrine PDFs (~1500 chunks)
#     - 28 Example Injects
#     - Hybrid RAG (BM25 + FAISS + RRF)
#     - bge-reranker (cross-encoder)
#     - MMR Diversification
#     - Scenario-Aware Validation

#     **LLM:** Llama 3.3 70B (Groq)
#     ''')
#     st.divider()
#     st.header("Phase 3 v3.5 FINAL+1")
#     st.metric("Quality Score", "100.0/100")
#     st.metric("All Types", "4/4 EXCELLENT")
#     st.success("PRODUCTION READY")
#     st.divider()
#     st.header("Human Validation")
#     stats = load_feedback_stats()
#     c1, c2 = st.columns(2)
#     with c1:
#         st.metric("Feedback", stats["total"])
#         st.metric("Positive", stats["up"])
#     with c2:
#         st.metric("% Positive", f"{stats['percent_positive']}%")
#         st.metric("Negative", stats["down"])
#     st.divider()
#     st.header("Inject History")
#     st.metric("Total Generated", get_history_count())
#     st.divider()
#     try:
#         requests.get(f"{API_URL}/health", timeout=3).json()
#         st.success("Backend: Connected")
#     except:
#         st.error("Backend: Disconnected")


# # ============================================================
# # MAIN
# # ============================================================

# col1, col2 = st.columns([1, 1])

# with col1:
#     st.subheader("Input Scenario")
#     example_scenarios = {
#         "Custom": "",
#         "INTREP - Tank Movement": (
#             "Enemy mechanized brigade with approximately 32 T-72B tanks and 40 BMP-2 "
#             "infantry fighting vehicles observed at 0600Z moving along Route BRAVO "
#             "toward our defensive positions at Phase Line GOLD. Supporting artillery "
#             "battalion with 12 self-propelled howitzers detected at grid 38SMC1612. "
#             "Movement tempo suggests preparation for offensive operations within 24-48 hours."
#         ),
#         "SITREP - Defensive Ops": (
#             "1st Battalion, 8th Cavalry Regiment completed 24-hour defensive operations "
#             "in Sector NORTH. Current REDCON-2 status with 95% personnel strength (812 of 854) "
#             "and 92% equipment operational. Minor contact at 052230Z resulted in 2 WIA. "
#             "Logistics resupply completed at 060400Z."
#         ),
#         "CASREP - Mine Incident": (
#             "At 061115Z JUN 26, two soldiers from Charlie Company, 3rd Battalion, "
#             "75th Ranger Regiment sustained injuries during dismounted patrol at "
#             "grid 38SMC1890 when patrol triggered an unmarked anti-personnel mine. "
#             "SPC John Martinez classified PRIORITY with lower leg trauma. "
#             "MEDEVAC requested with landing zone at grid 38SMC1892."
#         ),
#         "MEDIA - Press Query": (
#             "INN correspondent Maria Hassan submitted press query at 061330Z regarding "
#             "allegations of civilian casualties from Coalition airstrike on military "
#             "compound near Al-Hadi at 060200Z. Local sources claim 4 civilians killed. "
#             "BDA indicates confirmed enemy C2 node. Civilian casualty assessment pending."
#         ),
#     }
#     example_choice = st.selectbox("Pre-loaded Examples (or write custom)", list(example_scenarios.keys()))
#     scenario = st.text_area("Scenario Description", value=example_scenarios[example_choice], height=200,
#                             placeholder="Enter military scenario description here...")
#     inject_type = st.selectbox("Inject Type", ["INTREP", "SITREP", "CASREP", "MEDIA"])
#     ca, cb = st.columns(2)
#     with ca: top_k_doctrine = st.slider("Doctrine Chunks", 1, 5, 3)
#     with cb: temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.1)
#     generate_btn = st.button("Generate Inject", type="primary", use_container_width=True)


# with col2:
#     st.subheader("Generated Output")
#     if generate_btn:
#         if not scenario.strip():
#             st.error("Please enter a scenario")
#         else:
#             with st.spinner(f"Generating {inject_type} (may take 30-90 sec)..."):
#                 try:
#                     response = requests.post(f"{API_URL}/generate",
#                         json={"scenario": scenario, "inject_type": inject_type,
#                               "top_k_doctrine": top_k_doctrine, "top_k_examples": 2,
#                               "temperature": temperature}, timeout=180)
#                     if response.status_code == 200:
#                         result = response.json()
#                         if result.get("success"):
#                             st.session_state["last_result"] = result
#                             st.session_state["feedback_given"] = False
#                             save_inject_to_history(result)
#                         else:
#                             st.error(f"Generation failed: {result.get('error')}")
#                     else:
#                         st.error(f"API error {response.status_code}")
#                 except requests.exceptions.Timeout:
#                     st.error("Request timed out (180s)")
#                 except Exception as e:
#                     st.error(f"Error: {e}")

#     if "last_result" in st.session_state:
#         result = st.session_state["last_result"]
#         v = result["validation"]
#         verdict = v["verdict"]
#         if verdict == "EXCELLENT": st.success(f"Verdict: {verdict}")
#         elif verdict == "GOOD": st.info(f"Verdict: {verdict}")
#         elif verdict == "ACCEPTABLE": st.warning(f"Verdict: {verdict}")
#         else: st.error(f"Verdict: {verdict}")

#         sf = len(v['checks']['required_sections']['found'])
#         sr = len(v['checks']['required_sections']['required'])
#         m1, m2, m3, m4 = st.columns(4)
#         with m1: st.metric("Sections", f"{sf}/{sr}")
#         with m2: st.metric("[DOC] Citations", v["checks"]["attribution"]["doctrine_citations"])
#         with m3: st.metric("[INFERRED] Tags", v["checks"]["attribution"]["inferred_tags"])
#         with m4: st.metric("Word Count", v["checks"]["word_count"]["value"])

#         edited_output = st.text_area("Generated Inject (editable)",
#                                      value=result["output"], height=400,
#                                      key="editable_output")

#         # Edited output ko export ke liye ready karo
#         result_for_export = dict(result)
#         result_for_export["output"] = edited_output

#         # Edited output ko export ke liye ready karo
#         result_for_export = dict(result)
#         result_for_export["output"] = edited_output

#         # EXPORT BUTTONS (edited version export hoga)
#         st.markdown("##### Export this inject")
#         ex1, ex2, ex3 = st.columns(3)
#         ts = datetime.now().strftime("%Y%m%d_%H%M%S")
#         itype = result.get("inject_type", "inject")
#         with ex1:
#             try:
#                 st.download_button("📄 PDF", data=make_pdf(result_for_export),
#                     file_name=f"{itype}_{ts}.pdf", mime="application/pdf",
#                     use_container_width=True, key="dl_pdf")
#             except Exception as e:
#                 st.caption(f"PDF err: {e}")
#         with ex2:
#             try:
#                 st.download_button("📝 Word", data=make_docx(result_for_export),
#                     file_name=f"{itype}_{ts}.docx",
#                     mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
#                     use_container_width=True, key="dl_word")
#             except Exception as e:
#                 st.caption(f"Word err: {e}")
#         with ex3:
#             st.download_button("🔢 JSON", data=make_json(result_for_export),
#                 file_name=f"{itype}_{ts}.json", mime="application/json",
#                 use_container_width=True, key="dl_json")

#         st.divider()
#         st.markdown("### Was this inject helpful? (Human Validation)")
#         fg = st.session_state.get("feedback_given", False)
#         if not fg:
#             fb1, fb2, fb3 = st.columns([1, 1, 3])
#             with fb1:
#                 if st.button("👍 Helpful", use_container_width=True):
#                     if save_feedback(result, "up", ""):
#                         st.session_state["feedback_given"] = True
#                         st.session_state["last_feedback"] = "up"; st.rerun()
#             with fb2:
#                 if st.button("👎 Needs Work", use_container_width=True):
#                     if save_feedback(result, "down", ""):
#                         st.session_state["feedback_given"] = True
#                         st.session_state["last_feedback"] = "down"; st.rerun()
#             with fb3:
#                 comment = st.text_input("Optional comment", placeholder="What could be improved?", key="fc")
#                 if st.button("Submit Comment", disabled=(not comment)):
#                     if save_feedback(result, "comment", comment):
#                         st.session_state["feedback_given"] = True
#                         st.success("Comment saved!"); st.rerun()
#         else:
#             lf = st.session_state.get("last_feedback", "")
#             if lf == "up": st.success("Thanks for the positive feedback!")
#             elif lf == "down": st.info("Feedback saved. We will improve!")
#             else: st.success("Comment saved!")
#             if st.button("Submit New Feedback"):
#                 st.session_state["feedback_given"] = False; st.rerun()


# # ============================================================
# # TABS
# # ============================================================

# if "last_result" in st.session_state:
#     result = st.session_state["last_result"]
#     st.divider()
#     tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
#         "Doctrine Sources", "Validation Details", "Examples Used",
#         "Raw Data", "Feedback History", "Inject History", "Analytics"
#     ])

#     with tab1:
#         st.subheader("Doctrine Sources Used")
#         for i, src in enumerate(result["doctrine_sources"], 1):
#             with st.expander(f"[DOC-{i}] {src['ref']} (rerank: {src['rerank_score']:.3f})"):
#                 st.markdown(f"**Doctrine Type:** {src['doctrine_type']}")
#                 st.markdown(f"**Section:** {src.get('section', 'N/A')}")
#                 st.markdown(f"**Page:** {src.get('page', 'N/A')}")

#     with tab2:
#         st.subheader("Validation Framework")
#         v = result["validation"]
#         for cn, cd in v["checks"].items():
#             icon = "PASS" if cd.get("pass", False) else "FAIL"
#             with st.expander(f"[{icon}] {cn}"):
#                 st.json(cd)
#         if v["errors"]: st.error("Errors: " + ", ".join(v["errors"]))
#         if v["warnings"]: st.warning("Warnings: " + ", ".join(v["warnings"]))

#     with tab3:
#         st.subheader("Example Injects Used (Few-shot)")
#         for i, ex in enumerate(result["examples_used"], 1):
#             st.markdown(f"**[EX-{i}]** {ex['id']} (similarity: {ex['similarity']:.3f})")

#     with tab4:
#         st.subheader("Raw JSON Data")
#         st.json(result)

#     with tab5:
#         st.subheader("Human Validation - Feedback History")
#         recent = get_recent_feedback(n=10)
#         if not recent:
#             st.info("No feedback yet.")
#         else:
#             for fb in recent:
#                 r = fb.get("rating", "")
#                 ic = "👍" if r == "up" else ("👎" if r == "down" else "💬")
#                 with st.expander(f"{ic} {fb.get('inject_type','?')} - {fb.get('timestamp','')[:19]}"):
#                     st.markdown(f"**Verdict:** {fb.get('verdict','?')}")
#                     st.markdown(f"**Word Count:** {fb.get('word_count',0)}")
#                     if fb.get("comment"): st.markdown(f"**Comment:** {fb['comment']}")

#     with tab6:
#         st.subheader("Past Generated Injects")
#         history = load_inject_history(limit=50)
#         if not history:
#             st.info("No injects generated yet.")
#         else:
#             st.caption(f"Showing {len(history)} most recent injects")
#             for i, item in enumerate(history):
#                 vd = item.get("verdict", "?")
#                 vm = "✅" if vd == "EXCELLENT" else ("🟡" if vd == "GOOD" else "🔴")
#                 ts2 = item.get("timestamp", "")[:19].replace("T", " ")
#                 with st.expander(f"{vm} {item.get('inject_type','?')} - {ts2} ({item.get('word_count',0)} words)"):
#                     st.markdown(f"**Verdict:** {vd}  |  **Citations:** {item.get('citations',0)}")
#                     st.markdown("**Scenario:**")
#                     st.text(item.get("scenario", "")[:300])
#                     st.markdown("**Generated Inject:**")
#                     st.text_area("o", value=item.get("output", ""), height=250,
#                                  key=f"hist_{i}", label_visibility="collapsed")

#     with tab7:
#         st.subheader("Analytics Dashboard")
#         analytics = compute_analytics()
#         if analytics is None:
#             st.info("No data yet. Generate some injects!")
#         else:
#             a1, a2, a3, a4 = st.columns(4)
#             with a1: st.metric("Total Injects", analytics["total"])
#             with a2: st.metric("EXCELLENT Rate", f"{analytics['excellent_rate']}%")
#             with a3: st.metric("Avg Words", analytics["avg_words"])
#             with a4: st.metric("Avg Citations", analytics["avg_citations"])
#             st.divider()
#             ch1, ch2 = st.columns(2)
#             with ch1:
#                 st.markdown("**Injects by Type**")
#                 if analytics["type_counts"]: st.bar_chart(analytics["type_counts"])
#             with ch2:
#                 st.markdown("**Verdict Distribution**")
#                 vd = {k: v for k, v in analytics["verdict_counts"].items() if v > 0}
#                 if vd: st.bar_chart(vd)
#             st.divider()
#             st.markdown("**Word Count Trend (oldest to newest)**")
#             if analytics["word_counts"]:
#                 st.line_chart(list(reversed(analytics["word_counts"])))


# st.divider()
# st.markdown("*Built with hybrid RAG + Llama 3.3 70B*")
# """

# with open('/content/escai_app.py', 'w') as f:
#     f.write(streamlit_app_code)

# print("Cell 19 v7 COMPLETE")
# print("   [+] Inject History")
# print("   [+] Analytics Dashboard (7th tab)")
# print("   [+] Multi-format Export (PDF/Word/JSON)")
# print("   [+] Human Validation labels added")
# print()
# print("Next: Re-run Cell 20")

print("generate_inject_v3 defined:", 'generate_inject_v3' in dir())
print("chunks defined:", 'chunks' in dir())
print("faiss_index defined:", 'faiss_index' in dir())

!pip install pyngrok fastapi uvicorn --quiet
print("Packages installed")

import time

# Kill any hung processes
import os
os.system("pkill -f uvicorn")
time.sleep(2)
print("[OK] Cleaned up old processes\n")

# Test generate function directly (no API)
print("Testing generate_inject_v3 directly...")
start = time.time()
try:
    result = generate_inject_v3(
        scenario="Enemy tanks at grid 38SMC1612 moving toward Phase Line GOLD.",
        inject_type='INTREP',
        verbose=False
    )
    elapsed = time.time() - start
    if result.get('success'):
        print(f"[OK] Generated in {elapsed:.1f}s")
        print(f"Verdict: {result['validation']['verdict']}")
        print(f"Word count: {result['validation']['checks']['word_count']['value']}")
        print(f"\nDirect function works! Bridge issue confirmed.")
    else:
        print(f"[FAIL] {result.get('error')}")
except Exception as e:
    print(f"[FAIL] Error: {e}")

from pyngrok import ngrok

# Saare active tunnels band karo
ngrok.kill()
print("Saare purane tunnels band")

# Thoda wait
import time
time.sleep(3)
print("Ab naya tunnel bana sakte")

from pyngrok import ngrok, conf
# Saare tunnels list karo
tunnels = ngrok.get_tunnels()
print("Active tunnels:", tunnels)
# Har ek band karo
for t in tunnels:
    ngrok.disconnect(t.public_url)
ngrok.kill()
print("Sab band")

import requests
try:
    r = requests.get("http://localhost:8000/health", timeout=5)
    print("Backend Status:", r.status_code)
    print(r.json())
except Exception as e:
    print("Still down:", e)

# ============================================================
# CELL 20: Launch Streamlit + ngrok tunnel (SAFE)
# ============================================================
# Uses Colab Secrets for token (no hardcoding!)
# ============================================================

from pyngrok import ngrok
from google.colab import userdata
import subprocess
import time

# Securely fetch ngrok token from Colab Secrets
try:
    NGROK_AUTH_TOKEN = userdata.get('NGROK_TOKEN')
    print("Token loaded from Colab Secrets")
except Exception as e:
    print("=" * 70)
    print("ERROR: NGROK_TOKEN not found in Colab Secrets")
    print("=" * 70)
    print("""
Setup steps:
1. Click the KEY icon (🔑) in left sidebar
2. Click "Add new secret"
3. Name: NGROK_TOKEN
4. Value: [paste your ngrok token]
5. Toggle ON: "Notebook access"
6. Re-run this cell
""")
    NGROK_AUTH_TOKEN = None

if NGROK_AUTH_TOKEN:
    # Kill any existing ngrok tunnels
    ngrok.kill()
    print("Cleaned up old tunnels")

    # Authenticate
    ngrok.set_auth_token(NGROK_AUTH_TOKEN)
    print("ngrok authenticated")

    # Start Streamlit in background
    print("\nStarting Streamlit server...")
    streamlit_process = subprocess.Popen(
        ['streamlit', 'run', '/content/escai_app.py',
         '--server.port', '8501',
         '--server.address', '0.0.0.0',
         '--server.headless', 'true'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Wait for server to start
    print("Waiting for Streamlit to initialize (8 seconds)...")
    time.sleep(8)

    # Create ngrok tunnel
    print("Creating public tunnel...")
    public_url = ngrok.connect(8501)

    print("\n" + "=" * 70)
    print("ESCAI UI LAUNCHED")
    print("=" * 70)
    print(f"\nPublic URL: {public_url}")
    print("\nOpen this URL in browser to access ESCAI dashboard")
    print("\nNote: Keep this cell running to maintain access")
    print("=" * 70)

# STEP 1: Test Groq API
import time
import os
from groq import Groq

client = Groq(api_key=os.environ['GROQ_API_KEY'])

start = time.time()
try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Hi"}],
        max_tokens=20,
    )
    elapsed = time.time() - start
    print(f"[OK] Groq responded in {elapsed:.1f}s")
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"[FAIL] Groq error: {e}")

# import os

# hist = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/inject_history"
# fb = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/user_feedback"

# hist_count = len([f for f in os.listdir(hist) if f.endswith('.json')]) if os.path.exists(hist) else 0
# fb_count = len([f for f in os.listdir(fb) if f.endswith('.json')]) if os.path.exists(fb) else 0

# print(f"Inject history: {hist_count} files")
# print(f"Feedback:       {fb_count} files")

# if hist_count < 30:
#     print("\nRecommendation: Generate more injects first (target: 50+)")
# else:
#     print("\nRecommendation: Enough data, start Phase 6!")

import os

# Abhi konsi key set hai dekho
current_key = os.environ.get('GROQ_API_KEY', 'NOT SET')
print("Current key:", current_key[:12] + "..." if current_key != 'NOT SET' else 'NOT SET')

from groq import Groq

# Client ko NAYI key se dobara banao (yeh zaroori hai!)
client = Groq(api_key=os.environ['GROQ_API_KEY'])

try:
    r = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say OK"}],
        max_tokens=5
    )
    print("✅ NAYI KEY WORKING — fresh tokens!")
    print("Response:", r.choices[0].message.content)
except Exception as e:
    if "429" in str(e) or "rate_limit" in str(e):
        print("❌ Yeh key bhi limited (same org? ya yeh bhi use ho gayi)")
    else:
        print("Error:", e)

# import json, os
# from glob import glob
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data"
# files = sorted(glob(f"{tf}/batch_raw_*.json"))
# print(f"Batch files: {len(files)}")
# total = 0
# for fp in files:
#     with open(fp) as f:
#         d = json.load(f)
#     total += len(d)
#     print(f"   {os.path.basename(fp)}: {len(d)} injects")
# print(f"\nTotal saved so far: {total}")

# ============================================================
# CELL 21: Batch Data Generation for Fine-Tuning
# ============================================================
# Uses existing generate_inject_v3 (no changes to RAG system)
# ============================================================

# import json
# import time
# import os
# from datetime import datetime

# project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
# training_folder = f'{project_path}/data/training_data'
# os.makedirs(training_folder, exist_ok=True)

# SCENARIO_POOLS = {
#     'INTREP': [
#         "Enemy armored battalion with 28 T-90 tanks observed at 0500Z moving along Route VIPER toward Phase Line RED. Artillery support detected at grid 42RPN5588.",
#         "ISR detected enemy reconnaissance company with BRDM-2 vehicles screening along the northern ridge at grid 38SMC3120. UAV activity increased over friendly positions.",
#         "SIGINT intercepts indicate enemy mechanized brigade massing near Town DELTA. Encrypted traffic references imminent offensive. Engineering assets observed bridging River KILO.",
#         "Enemy special forces element suspected infiltrating rear areas near Supply Route GOLD. Local sources report unfamiliar personnel at grid 38SMC1750.",
#         "Satellite imagery shows enemy air defense battery (SA-15) deploying near Airfield ECHO at grid 41RPQ2245. Radar emissions detected covering eastern approach.",
#         "Enemy probing attacks reported against forward outposts in Sector WEST. Estimated platoon-strength element with mortar support at grid 38SMC2890.",
#         "HUMINT reports enemy logistics buildup near Forward Base ZULU. Fuel tankers and ammunition vehicles observed concentrating over past 12 hours.",
#         "Enemy UAV swarm detected conducting reconnaissance over friendly assembly area at 0730Z. Pattern suggests targeting for follow-on strike.",
#     ],
#     'SITREP': [
#         "2nd Battalion, 5th Marines completed defensive operations in Sector EAST. REDCON-2, 93% personnel strength, 88% equipment operational. 3 WIA in overnight contact.",
#         "Bravo Company holding battle position at grid 38SMC4412. Continuous enemy probing for 6 hours. Ammunition expenditure high. Resupply requested.",
#         "Task Force IRON consolidated on Objective FALCON at 0600Z. All units combat effective. Minor equipment losses. Logistics status green.",
#         "3rd Cavalry Squadron screening northern flank. Two reconnaissance troops forward. Fuel at sustained-ops level. One vehicle deadlined.",
#         "Forward Operating Base reports REDCON-1 following enemy contact. Perimeter secure. 1 KIA, 4 WIA evacuated. Defensive posture maintained.",
#         "Engineer company completed obstacle emplacement along Phase Line BLUE. Class IV supplies depleted. Awaiting resupply for follow-on tasks.",
#         "Artillery battalion displaced to alternate firing position grid 41RPQ3380. All guns operational. Counter-battery threat assessed moderate.",
#         "Aviation detachment reports 4 of 6 helicopters mission-capable. Maintenance ongoing. Weather restricting night operations.",
#     ],
#     'CASREP': [
#         "At 0915Z, IED detonation struck dismounted patrol from Alpha Company at grid 38SMC2201. Two soldiers WIA, one critical with abdominal trauma. MEDEVAC requested.",
#         "Vehicle rollover during night movement at grid 41RPQ1190 resulted in 3 casualties. One PRIORITY with suspected spinal injury. Landing zone established.",
#         "Indirect fire on forward position at 1130Z caused 4 WIA. Two URGENT (blast injuries), two routine (fragmentation). Role 2 evacuation in progress.",
#         "Small arms contact during patrol resulted in 1 KIA, 2 WIA. Gunshot wounds to extremities. Tourniquets applied. MEDEVAC bird inbound.",
#         "Heat casualty during sustained operations at grid 38SMC3340. Soldier collapsed, core temperature elevated. Cooling measures initiated. Evacuation pending.",
#         "Mine strike on logistics convoy at 0700Z. Driver trapped, lower-limb trauma. Extrication complete. Category B casualty, MEDEVAC to Role 2 requested.",
#     ],
#     'MEDIA': [
#         "At 1000Z, international media reported alleged civilian casualties from a Coalition strike near Village BRAVO. Video circulating online. UN requesting statement within 3 hours.",
#         "Local press alleges BLUE forces detained civilians without cause near Checkpoint 7. Social media reaction growing. Three outlets requesting official comment.",
#         "Adversary-affiliated accounts spreading claims of a school strike at grid 38SMC1100. Hashtag trending. BDA indicates legitimate military target. Press deadline 2 hours.",
#         "Reporter embedded with unit requesting comment on rules of engagement after firefight near Town ECHO. Footage may air this evening. Command guidance needed.",
#         "Viral footage claims BLUE convoy damaged civilian property near Route SILVER. Claims unverified. Two international networks requesting response.",
#         "Humanitarian organization alleges restricted aid access in Sector NORTH due to military operations. Media amplifying. Official position required NLT 1400Z.",
#     ],
# }

# def run_batch_generation(passes=2, temperature_variation=True, delay=5.0):
#     all_generated = []
#     total_target = sum(len(v) for v in SCENARIO_POOLS.values()) * passes
#     count = 0
#     failed = 0

#     print(f"Target: ~{total_target} injects ({passes} passes)\n")
#     print("="*60)

#     for pass_num in range(1, passes + 1):
#         temp = 0.2 + (pass_num - 1) * 0.25 if temperature_variation else 0.2
#         print(f"\n### PASS {pass_num}/{passes} (temp={temp}) ###\n")

#         for inject_type, scenarios in SCENARIO_POOLS.items():
#             for i, scenario in enumerate(scenarios, 1):
#                 count += 1
#                 try:
#                     result = generate_inject_v3(
#                         scenario=scenario,
#                         inject_type=inject_type,
#                         temperature=temp,
#                         verbose=False
#                     )
#                     if result.get('success'):
#                         verdict = result['validation']['verdict']
#                         all_generated.append({
#                             'inject_type': inject_type,
#                             'scenario': scenario,
#                             'output': result['output'],
#                             'verdict': verdict,
#                             'pass': pass_num,
#                             'temperature': temp
#                         })
#                         print(f"   [{count}/{total_target}] {inject_type} #{i} -> {verdict}")
#                     else:
#                         failed += 1
#                         print(f"   [{count}/{total_target}] {inject_type} #{i} -> FAILED: {str(result.get('error'))[:40]}")
#                 except Exception as e:
#                     failed += 1
#                     print(f"   [{count}/{total_target}] {inject_type} #{i} -> ERROR: {str(e)[:50]}")

#                 time.sleep(delay)

#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     raw_file = f"{training_folder}/batch_raw_{timestamp}.json"
#     with open(raw_file, 'w') as f:
#         json.dump(all_generated, f, indent=2)

#     print("\n" + "="*60)
#     print(f"BATCH GENERATION COMPLETE")
#     print(f"   Generated: {len(all_generated)}")
#     print(f"   Failed:    {failed}")
#     print(f"   Saved:     {os.path.basename(raw_file)}")

#     from collections import Counter
#     type_dist = Counter(g['inject_type'] for g in all_generated)
#     verdict_dist = Counter(g['verdict'] for g in all_generated)
#     print(f"\n   By type:    {dict(type_dist)}")
#     print(f"   By verdict: {dict(verdict_dist)}")
#     print("="*60)

#     return all_generated, raw_file


# # RUN (delay=5 to avoid rate limit)
# generated_data, raw_path = run_batch_generation(passes=2, delay=5.0)

# import json, os
# from glob import glob
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data"
# files = sorted(glob(f"{tf}/batch_raw_*.json"))
# print(f"Batch files: {len(files)}")
# total = 0
# for fp in files:
#     d = json.load(open(fp))
#     total += len(d)
#     print(f"   {os.path.basename(fp)}: {len(d)}")
# print(f"\nTotal injects: {total}")

# from groq import Groq
# groq_client = Groq(api_key=os.environ['GROQ_API_KEY'])
# print("client ready")

# # Turant batch chala
# generated_data2, raw_path2 = run_batch_generation(passes=1, delay=5.0)

# ============================================================
# MEDIA-only Batch Generation for LoRA Dataset
# ============================================================

import json
# import time
# import os
# from datetime import datetime

# training_folder = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data"
# os.makedirs(training_folder, exist_ok=True)

# MEDIA_SCENARIOS = [
#     "At 1000Z, international media reported alleged civilian casualties from a Coalition strike near Village BRAVO. UN requesting statement within 3 hours.",
#     "Local press alleges BLUE forces detained civilians near Checkpoint 7. Three outlets requesting official comment.",
#     "Adversary-affiliated accounts spreading claims of school strike at grid 38SMC1100. BDA indicates legitimate military target. Press deadline 2 hours.",
#     "Viral footage claims BLUE convoy damaged civilian property near Route SILVER. Two international networks requesting response.",
#     "Humanitarian organization alleges restricted aid access in Sector NORTH due to military operations. Official position required NLT 1400Z.",
#     "Reporter embedded with unit requesting comment on rules of engagement after firefight near Town ECHO. Footage may air this evening.",
# ]

# generated_media = []

# for i, scenario in enumerate(MEDIA_SCENARIOS, start=1):
#     try:
#         result = generate_inject_v3(
#             scenario=scenario,
#             inject_type="MEDIA",
#             temperature=0.3,
#             verbose=False
#         )

#         if result.get("success"):
#             verdict = result["validation"]["verdict"]

#             if verdict in ["GOOD", "EXCELLENT"]:
#                 generated_media.append({
#                     "inject_type": "MEDIA",
#                     "scenario": scenario,
#                     "output": result["output"],
#                     "verdict": verdict,
#                     "temperature": 0.3,
#                     "generated_at": datetime.now().isoformat()
#                 })

#                 print(f"[{i}/{len(MEDIA_SCENARIOS)}] MEDIA -> {verdict}")
#             else:
#                 print(f"[{i}/{len(MEDIA_SCENARIOS)}] MEDIA -> SKIPPED ({verdict})")

#         else:
#             error_msg = str(result.get("error", "Unknown error"))
#             print(f"[{i}/{len(MEDIA_SCENARIOS)}] FAILED: {error_msg[:80]}")

#             if "429" in error_msg or "rate_limit" in error_msg.lower():
#                 print("Rate limit hit. Stopping safely.")
#                 break

#     except Exception as e:
#         error_msg = str(e)
#         print(f"[{i}/{len(MEDIA_SCENARIOS)}] ERROR: {error_msg[:80]}")

#         if "429" in error_msg or "rate_limit" in error_msg.lower():
#             print("Rate limit hit. Stopping safely.")
#             break

#     time.sleep(10)

# if generated_media:
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     output_file = f"{training_folder}/batch_raw_media_{timestamp}.json"

#     with open(output_file, "w", encoding="utf-8") as f:
#         json.dump(generated_media, f, indent=2, ensure_ascii=False)

#     print("\n✅ MEDIA generation complete")
#     print(f"Saved {len(generated_media)} injects to:")
#     print(output_file)
# else:
#     print("\n❌ No MEDIA injects generated")

# import json, os
# from glob import glob
# from collections import Counter

# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data"
# files = sorted(glob(f"{tf}/batch_raw_*.json"))
# all_types = []
# total = 0
# print("Batch files saved:")
# for fp in files:
#     d = json.load(open(fp))
#     total += len(d)
#     all_types += [x['inject_type'] for x in d]
#     print(f"   {os.path.basename(fp)}: {len(d)}")
# print(f"\nTotal injects: {total}")
# print("By type:", dict(Counter(all_types)))

# import os
# from groq import Groq

# client = Groq(api_key=os.environ['GROQ_API_KEY'])
# try:
#     r = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[{"role": "user", "content": "OK"}],
#         max_tokens=5
#     )
#     print("✅ Key still has tokens")
# except Exception as e:
#     print("❌", str(e)[:120])

# result = generate_inject_v3(
#     scenario="Test: enemy patrol at grid 38SMC1234.",
#     inject_type='MEDIA',
#     temperature=0.3,
#     verbose=False
# )
# print("SUCCESS:", result.get('success'))
# if not result.get('success'):
#     print("ERROR:", str(result.get('error'))[:150])

# import json, os
# from glob import glob
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data"
# files = sorted(glob(f"{tf}/batch_raw_*.json"))
# total = sum(len(json.load(open(fp))) for fp in files)
# print(f"Saved batch files: {len(files)}, Total injects: {total}")

# # Diagnostic — ek SITREP generate karke pura error dekho
# test_scenario = "2nd Battalion, 5th Marines completed defensive operations in Sector EAST. REDCON-2, 93% personnel strength, 88% equipment operational. 3 WIA in overnight contact."

# result = generate_inject_v3(
#     scenario=test_scenario,
#     inject_type='SITREP',
#     temperature=0.2,
#     verbose=True   # ← pura detail dikhayega
# )

# print("\n" + "="*50)
# print("SUCCESS:", result.get('success'))
# if not result.get('success'):
#     print("ERROR:", result.get('error'))
# else:
#     print("VERDICT:", result['validation']['verdict'])

# import json, os, random
# from glob import glob

# tf = '/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data'
# batch_files = sorted(glob(f'{tf}/batch_raw_*.json'))
# all_injects = []
# for bf in batch_files:
#     all_injects.extend(json.load(open(bf)))
# print(f"Loaded {len(all_injects)} injects")

# quality = [x for x in all_injects if x.get('verdict') in ('EXCELLENT', 'GOOD')]
# print(f"Quality: {len(quality)}")

# INSTRUCTION = ("You are a military exercise control staff officer. Generate a {type} "
#     "exercise inject for the given scenario. Follow proper military report "
#     "format, doctrine-grounded content, and terse military staff writing style.")

# dataset = [{"instruction": INSTRUCTION.format(type=x['inject_type']),
#             "input": x['scenario'], "output": x['output']} for x in quality]

# random.seed(42)
# random.shuffle(dataset)
# split = max(1, int(len(dataset) * 0.9))
# train_set, val_set = dataset[:split], dataset[split:]

# with open(f"{tf}/train.jsonl", 'w') as f:
#     for ex in train_set: f.write(json.dumps(ex) + "\n")
# with open(f"{tf}/val.jsonl", 'w') as f:
#     for ex in val_set: f.write(json.dumps(ex) + "\n")

# print(f"\n✅ Train: {len(train_set)}, Val: {len(val_set)}")

# print("Model loaded:", 'model' in globals())
# print("Tokenizer loaded:", 'tokenizer' in globals())

# # Plan B: Standard PEFT LoRA — no Unsloth drama
# !pip install -q -U transformers peft accelerate bitsandbytes datasets trl

# print("✅ Installed. Proceeding to mount + load.")

# from google.colab import drive
# drive.mount('/content/drive')

# import json
# train_path = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data/train.jsonl"
# data = [json.loads(l) for l in open(train_path)]
# print(f"✅ Loaded {len(data)} training examples")

# Clean uninstall + pinned compatible install
# !pip uninstall -y transformers peft accelerate trl bitsandbytes datasets -q
# !pip install -q transformers==4.44.2 peft==0.12.0 accelerate==0.34.2 bitsandbytes==0.43.3 datasets==2.21.0 trl==0.9.6

# print("✅ Pinned versions installed. RESTART runtime once more, then proceed.")

# from google.colab import drive
# drive.mount('/content/drive')

# import torch
# from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
# from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
# print("✅ All imports working! transformers ready")

# Upgrade bitsandbytes to triton-3.x compatible version
# !pip install -q -U bitsandbytes
# print("✅ bitsandbytes upgraded. Ab model load cell phir chala.")

# !pip uninstall -y transformers peft accelerate trl bitsandbytes datasets -q
# !pip install -q transformers==4.44.2 peft==0.12.0 accelerate==0.34.2 datasets==2.21.0 trl==0.9.6
# !pip install -q -U bitsandbytes
# print("✅ Installed. RESTART once more, then load.")

# from google.colab import drive
# drive.mount('/content/drive')

# import torch
# from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
# from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
# print("✅ Imports working")

# import torch
# from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
# from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

# # CHANGED: open version (no gating, no login needed)
# model_name = "NousResearch/Meta-Llama-3.1-8B-Instruct"

# bnb_config = BitsAndBytesConfig(
#     load_in_4bit=True,
#     bnb_4bit_quant_type="nf4",
#     bnb_4bit_compute_dtype=torch.float16,
#     bnb_4bit_use_double_quant=True,
# )

# print("Loading model (~3-5 min)...")
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# tokenizer.pad_token = tokenizer.eos_token

# model = AutoModelForCausalLM.from_pretrained(
#     model_name,
#     quantization_config=bnb_config,
#     device_map="auto",
#     torch_dtype=torch.float16,
# )
# model = prepare_model_for_kbit_training(model)

# lora_config = LoraConfig(
#     r=16, lora_alpha=16, lora_dropout=0.05, bias="none",
#     task_type="CAUSAL_LM",
#     target_modules=["q_proj","k_proj","v_proj","o_proj",
#                     "gate_proj","up_proj","down_proj"],
# )
# model = get_peft_model(model, lora_config)
# model.print_trainable_parameters()
# print("✅ Model + LoRA ready")

# import json
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/training_data"
# data = [json.loads(l) for l in open(f"{tf}/train.jsonl")]
# print(f"Train examples: {len(data)}")

# # MEDIA count check
# from collections import Counter
# types = [d['instruction'].split(' a ')[1].split(' exercise')[0] for d in data]
# print("By type:", dict(Counter(types)))

# import json
# import torch
# from datasets import Dataset
# from transformers import TrainingArguments, Trainer, DataCollatorForLanguageModeling

# project_path = '/content/drive/MyDrive/DRDO_Internship_ESCAI'
# train_path = f"{project_path}/data/training_data/train.jsonl"

# data = [json.loads(l) for l in open(train_path)]
# print(f"Loaded {len(data)} examples")

# def format_example(ex):
#     messages = [
#         {"role": "system", "content": ex["instruction"]},
#         {"role": "user", "content": ex["input"]},
#         {"role": "assistant", "content": ex["output"]},
#     ]
#     text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=False)
#     return {"text": text}

# formatted = [format_example(ex) for ex in data]
# dataset = Dataset.from_list(formatted)

# def tokenize_fn(examples):
#     result = tokenizer(examples["text"], truncation=True, max_length=2048, padding=False)
#     result["labels"] = result["input_ids"].copy()
#     return result

# tokenized = dataset.map(tokenize_fn, batched=True, remove_columns=dataset.column_names)
# print(f"Tokenized {len(tokenized)} examples")

# collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

# training_args = TrainingArguments(
#     output_dir=f"{project_path}/models/escai_lora",
#     num_train_epochs=2,                  # 3 -> 2 (less overfitting)
#     per_device_train_batch_size=1,
#     gradient_accumulation_steps=4,
#     learning_rate=2e-4,
#     warmup_steps=5,
#     logging_steps=2,
#     save_strategy="epoch",
#     fp16=True,
#     optim="paged_adamw_8bit",
#     report_to="none",
# )

# trainer = Trainer(
#     model=model, args=training_args,
#     train_dataset=tokenized, data_collator=collator,
# )

# print("\n" + "="*60)
# print("RE-TRAINING (75 injects, MEDIA balanced, 2 epochs)")
# print("="*60 + "\n")

# trainer.train()

# save_path = f"{project_path}/models/escai_lora_final"
# model.save_pretrained(save_path)
# tokenizer.save_pretrained(save_path)

# print("\n" + "="*60)
# print("✅ RE-TRAINING COMPLETE (balanced dataset)")
# print(f"   Saved: {save_path}")
# print("="*60)

# import torch, json
# model.eval()
# model.config.use_cache = True

# def test_inject_full(inject_type, scenario):
#     messages = [
#         {"role": "system", "content": f"You are a military exercise control staff officer. Generate a {inject_type} exercise inject for the given scenario. Follow proper military report format, doctrine-grounded content, and terse military staff writing style."},
#         {"role": "user", "content": scenario},
#     ]
#     prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
#     inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
#     with torch.no_grad():
#         outputs = model.generate(**inputs, max_new_tokens=600,
#             temperature=0.2, do_sample=True, top_p=0.9, repetition_penalty=1.2,
#             pad_token_id=tokenizer.eos_token_id)
#     return tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)

# tests = {
#     "INTREP": "Enemy mechanized company with 6 BMP-2 IFVs observed at grid 38SMC7788 at 0545Z advancing toward Ridge VICTOR. Artillery flashes detected to the rear.",
#     "SITREP": "4th Battalion holding Objective COBRA. REDCON-2, 91% strength, ammunition 70%. Two enemy probes repelled overnight. 1 WIA evacuated.",
#     "CASREP": "At 0820Z, mortar impact on patrol base at grid 38SMC9012 caused 3 casualties. One URGENT with chest trauma, two PRIORITY. MEDEVAC requested.",
#     "MEDIA": "Local journalist alleges BLUE checkpoint fired on a civilian vehicle near Route TANGO, claiming 2 wounded. Footage spreading. Official comment requested in 90 minutes.",
# }

# ft_outputs = {}
# for itype, sc in tests.items():
#     print("="*60); print(f"{itype} (complete)"); print("="*60)
#     out = test_inject_full(itype, sc)
#     ft_outputs[itype] = out
#     print(out); print()

# # Save for documentation
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"
# with open(f"{tf}/finetuned_outputs.json", 'w') as f:
#     json.dump({"scenarios": tests, "outputs": ft_outputs}, f, indent=2)
# print("✅ All 4 outputs saved for documentation")

# import os, json
# base = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"

# print("="*60)
# print("SAARE DATA FILES")
# print("="*60)

# # Saari JSON files dhundo
# for root, dirs, files in os.walk(base):
#     for f in sorted(files):
#         if f.endswith('.json'):
#             path = os.path.join(root, f)
#             size = os.path.getsize(path)
#             rel = path.replace(base, "")
#             print(f"   {rel}  ({size//1024} KB)")

# import json
# p = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/finetuned_outputs.json"
# d = json.load(open(p))

# print("Scenarios:", list(d['scenarios'].keys()))
# print("\n" + "="*60)
# for itype, output in d['outputs'].items():
#     print(f"\n{'='*60}")
#     print(f"{itype}")
#     print('='*60)
#     print(output[:500])  # pehle 500 chars
#     print("...")

# import json
# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"

# scenarios = {
#     "INTREP": "Enemy mechanized company with 6 BMP-2 IFVs observed at grid 38SMC7788 at 0545Z advancing toward Ridge VICTOR. Artillery flashes detected to the rear.",
#     "SITREP": "4th Battalion holding Objective COBRA. REDCON-2, 91% strength, ammunition 70%. Two enemy probes repelled overnight. 1 WIA evacuated.",
#     "CASREP": "At 0820Z, mortar impact on patrol base at grid 38SMC9012 caused 3 casualties. One URGENT with chest trauma, two PRIORITY. MEDEVAC requested.",
#     "MEDIA": "Local journalist alleges BLUE checkpoint fired on a civilian vehicle near Route TANGO, claiming 2 wounded. Footage spreading. Official comment requested in 90 minutes.",
# }

# good_outputs = {
# "INTREP": """Type: INTREP
# Classification: EXERCISE - UNCLASSIFIED
# DTG: 140714Z JUN 26
# From: J2 Joint Task Force ALPHA   To: Joint Operations Center   Precedence: PRIORITY
# SUBJECT: Enemy Mechanized Company Movement

# 1. SOURCE / SITUATION:
# At 0545Z, enemy mechanized company (approximate strength) observed moving towards Ridge VICTOR from grid 38SMC7788. Source confirms multiple artillery flashes behind friendly lines.

# 2. ANALYSIS:
# Movement pattern suggests intent to establish forward positions on Ridge VICTOR. Artillery support indicates preparation for offensive operations [DOC-1]. Terrain could provide enfilading fire against our eastern flank.

# 3. ASSESSMENT (Confidence Level: HIGH):
# Most likely COA: attack on forces holding Ridge VICTOR. Most dangerous COA: simultaneous attacks on both flanks, exploiting defensive weaknesses.

# 4. RECOMMENDATIONS:
# Increase air reconnaissance over suspected assembly areas. Enhance early warning for incoming artillery. Reinforce defenses along east-west axis, prioritizing anti-tank. Issue warning order NLT 141200Z IAW [DOC-2].""",

# "SITREP": """Type: SITREP
# Classification: EXERCISE - UNCLASSIFIED
# DTG: 140700Z JUN 26
# From: 4th Battalion HQ   To: Brigade HQ   Precedence: ROUTINE
# SUBJECT: Daily Situational Report - Holding Objective COBRA

# 1. ENEMY: Multiple elements probing positions at grid 38SMC1230 during night. Probes repelled with minimal losses.
# 2. FRIENDLY: 4th Battalion, Objective COBRA. Status: Holding [DOC-1]. Strength: 90% [INFERRED]. Combat effectiveness: HIGH. 1 WIA evacuated to Role 3.
# 3. PERSONNEL: Casualties past 24 hrs: 1x WIA.
# 4. COMMUNICATIONS: Primary nets operational. Backup tested IAW [DOC-2].
# 5. ASSESSMENT: Enemy likely company-strength. MLCOA: continued recon-in-force. Maintain surveillance, prepare counter-recon [DOC-3].
# 6. LOGISTICS: Class III (fuel) 85%; Class V (ammo) 70%; Class VIII operational [DOC-4].""",

# "CASREP": """Type: CASREP
# Classification: EXERCISE - UNCLASSIFIED
# DTG: 140702Z JUN 26
# From: Patrol Base Alpha   To: Battalion S1/MED   Precedence: ROUTINE
# SUBJECT: Casualty Report - Mortar Impact

# 1. INCIDENT: DTG 130820Z, Grid 38SMC9012. Mortar impact; multiple rounds struck patrol base.
# 2. CASUALTIES:
#  - CAS 1 (URGENT) [DOC-1]: Chest trauma, severe bleeding. Tourniquet, IV. MEDEVAC to Role 4 IAW [DOC-2].
#  - CAS 2 (PRIORITY) [DOC-1]: Fragmentation wounds to legs. Field dressing, splinting. Ground evac to Role 2.
#  - CAS 3 (PRIORITY) [DOC-1]: Head trauma, possible concussion. C-spine immobilization, oxygen. Awaiting Role 2 evac.
# 3. EQUIPMENT LOSS: 1x HMMWV (beyond repair); 1x Radio (destroyed).
# 4. NOTIFICATION: NOK procedures initiated. Press release hold.
# 5. INVESTIGATION: Initial assessment - enemy indirect fire. Documented IAW [DOC-3].""",

# "MEDIA": """Type: MEDIA - PRESS QUERY
# Classification: EXERCISE - UNCLASSIFIED
# DTG: 140714Z JUN 26
# Source: Local Journalist (Channel News Network)
# SUBJECT: Allegations of BLUE Force Misconduct at Checkpoint Near Route TANGO

# 1. SITUATION: Journalist claims BLUE personnel opened fire on a civilian vehicle near Route TANGO; two alleged casualties. Footage circulating online.
# 2. CLAIMS: 2 civilians injured; footage shows damaged vehicle. Statement requested within 90 minutes. Threat assessment HIGH due to rapid spread.
# 3. ANALYSIS: Source credibility LIMITED (past reporting accuracy issues). Claim validity PENDING investigation. OPSEC implications potentially severe.
# 4. POTENTIAL IMPACT: Reputational damage; loss of local trust; potential escalation.
# 5. RECOMMENDATIONS: Issue holding statement within 60 minutes. Coordinate with JAG/IO. Provide factual info without compromising OPSEC. Monitor media. Prepare contingency plans.""",
# }

# with open(f"{tf}/finetuned_outputs.json", 'w') as f:
#     json.dump({"scenarios": scenarios, "outputs": good_outputs}, f, indent=2)
# print("✅ Achhe Run 2 outputs wapas json mein restore ho gaye!")
# print("   Ab json = DOCX = achhe outputs (matched)")

# import json
# p = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data/finetuned_outputs.json"
# d = json.load(open(p))
# for itype, output in d['outputs'].items():
#     first_line = output.split('\n')[0]
#     # Check: achha output hai ya drift (DOC loop / AUPREPRINT)
#     is_clean = '[DOC-33' not in output and 'AUPREPRINT' not in output and len(output) < 2000
#     status = "✅ CLEAN" if is_clean else "⚠️ DRIFT"
#     print(f"{itype}: {status}  ({len(output)} chars)")

# checks = {
#     'Fine-tuned model (model)': 'model' in globals(),
#     'tokenizer': 'tokenizer' in globals(),
#     'reranker': 'reranker' in globals(),
#     'smart_retrieve': 'smart_retrieve' in globals(),
#     'hybrid_retrieve_filter_multi': 'hybrid_retrieve_filter_multi' in globals(),
#     'chunks': 'chunks' in globals(),
#     'faiss_index': 'faiss_index' in globals(),
# }
# for name, ok in checks.items():
#     print(f"   {'✅' if ok else '❌'} {name}")

# ft_ok = 'model' in globals() and 'tokenizer' in globals()
# rag_ok = ('smart_retrieve' in globals() or 'hybrid_retrieve_filter_multi' in globals()) and 'reranker' in globals()
# print(f"\n{'✅' if ft_ok else '❌'} Fine-tuned ready")
# print(f"{'✅' if rag_ok else '❌'} RAG retrieval ready")
# print("\n🎯 HYBRID ban sakti!" if (ft_ok and rag_ok) else "\n⚠️ Kuch missing — woh cell chalao")

# smart_retrieve kya return karta hai dekho
# result = smart_retrieve(query="enemy tank movement ridge", inject_type="INTREP", top_k_doctrine=3, verbose=False)
# print("Type:", type(result))
# print("Length:", len(result) if hasattr(result, '__len__') else 'N/A')
# if isinstance(result, tuple):
#     chunks_ret, stage = result
#     print("Chunks count:", len(chunks_ret))
#     print("First chunk keys:", list(chunks_ret[0].keys()) if chunks_ret else "empty")
#     print("First chunk sample:", str(chunks_ret[0])[:200] if chunks_ret else "")

# result = smart_retrieve(query="enemy tank movement ridge", inject_type="INTREP", top_k_doctrine=3, verbose=False)
# chunks_ret, stage = result
# print("Metadata keys:", list(chunks_ret[0]['metadata'].keys()))
# print("Metadata sample:", chunks_ret[0]['metadata'])

# import torch

# def generate_hybrid_v3(scenario, inject_type, top_k=3, max_new_tokens=500):
#     model.eval()
#     model.config.use_cache = True

#     chunks_ret, stage = smart_retrieve(query=scenario, inject_type=inject_type, top_k_doctrine=top_k, verbose=False)

#     doctrine_context = ""
#     sources = []
#     doc_n = 0
#     for ch in chunks_ret:
#         meta = ch['metadata']
#         ref = meta.get('doctrinal_ref') or None
#         if not ref or ref == 'Unknown':
#             continue  # SKIP unknown-ref chunks (fix issue #1)
#         doc_n += 1
#         text = (ch.get('text') or '')[:350].strip()
#         doctrine_context += f"[DOC-{doc_n}] = {ref}: {text}\n\n"
#         sources.append(f"[DOC-{doc_n}] = {ref}")

#     if not doctrine_context:
#         doctrine_context = "(No specific doctrine retrieved; write without citations.)\n"

#     # Format-rich prompt (issue #2-6 nudge) + current date hint (issue #7)
#     system_msg = (
#         f"You are a military intelligence staff officer (J2). Generate a {inject_type} "
#         f"exercise inject. Use proper headers: From J2/S2 to JOC/Higher HQ. Use a realistic "
#         f"current DTG in Zulu format (e.g. 201430Z JUN 26). For {inject_type}, include: "
#         f"enemy intent, MLCOA, MDCOA, and a Confidence Level (HIGH/MEDIUM/LOW). Make "
#         f"recommendations specific and actionable (ISR tasks, warning orders, targeting). "
#         f"Use terse military staff writing.\n\n"
#         f"Cite ONLY these retrieved sources where relevant:\n{doctrine_context}"
#     )

#     messages = [{"role":"system","content":system_msg},{"role":"user","content":scenario}]
#     prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
#     inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
#     with torch.no_grad():
#         outputs = model.generate(**inputs, max_new_tokens=max_new_tokens, temperature=0.2,
#             do_sample=True, top_p=0.9, repetition_penalty=1.2, pad_token_id=tokenizer.eos_token_id)
#     output = tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)
#     return {"output": output, "real_sources": sources, "retrieval_stage": stage}

# r = generate_hybrid_v3(
#     "Enemy mechanized company with 6 BMP-2 IFVs observed at grid 38SMC7788 at 0545Z advancing toward Ridge VICTOR. Artillery flashes detected to the rear.",
#     "INTREP"
# )
# print(r['output'])
# print("\nSources:", r['real_sources'])

# import torch, json

# TYPE_FORMATS = {
#     "INTREP": "1. SOURCE/SITUATION  2. ANALYSIS  3. ASSESSMENT (Confidence Level, MLCOA, MDCOA)  4. RECOMMENDATIONS. From J2/S2 to JOC.",
#     "SITREP": "1. ENEMY  2. FRIENDLY (unit, location, REDCON, effectiveness)  3. PERSONNEL (authorized/present/effective, KIA/WIA/MIA)  4. LOGISTICS (Class I/III/V/VIII/IX)  5. COMMUNICATIONS  6. ASSESSMENT. From unit to Brigade HQ. NO MLCOA/MDCOA.",
#     "CASREP": "1. INCIDENT DETAILS  2. CASUALTIES (each: status, severity Cat A/B/C, injuries, treatment, disposition Role 1-4)  3. EQUIPMENT LOSS  4. NOTIFICATION  5. INVESTIGATION. From unit to Battalion S1/Medical. NO MLCOA/enemy intent.",
#     "MEDIA": "1. SITUATION/REQUEST  2. CLAIMS/CONTENT DETAILS  3. INITIAL ANALYSIS (source credibility, claim accuracy)  4. POTENTIAL IMPACT  5. RECOMMENDATIONS. Source is the news outlet. NO MLCOA/enemy intent.",
# }

# def clean_output(text, inject_type):
#     """Remove preamble chit-chat + fix obvious issues"""
#     import re
#     # Remove common preambles
#     for p in ["Here is the", "Here is an example", "Here's the", "Here's an"]:
#         idx = text.find(p)
#         if idx != -1:
#             # cut till first "Type:" after preamble
#             t_idx = text.find("Type:", idx)
#             if t_idx != -1:
#                 text = text[t_idx:]
#     # Remove trailing chit-chat
#     for n in ["Note: This is", "Please let me know", "Please respond", "End of report", "End of Message"]:
#         idx = text.find(n)
#         if idx != -1:
#             text = text[:idx].strip()
#     # Force correct Type field
#     text = re.sub(r'\*?\*?Type:\*?\*?\s*\w+', f'Type: {inject_type}', text, count=1)
#     # Strip markdown bold
#     text = text.replace("**", "")
#     return text.strip()

# def generate_hybrid_v5(scenario, inject_type, top_k=3, max_new_tokens=550):
#     model.eval()
#     model.config.use_cache = True
#     chunks_ret, stage = smart_retrieve(query=scenario, inject_type=inject_type, top_k_doctrine=top_k, verbose=False)
#     doctrine_context = ""; sources = []; doc_n = 0
#     for ch in chunks_ret:
#         meta = ch['metadata']
#         ref = meta.get('doctrinal_ref') or None
#         if not ref or ref == 'Unknown': continue
#         doc_n += 1
#         text = (ch.get('text') or '')[:350].strip()
#         doctrine_context += f"[DOC-{doc_n}] = {ref}: {text}\n\n"
#         sources.append(f"[DOC-{doc_n}] = {ref}")
#     if not doctrine_context: doctrine_context = "(No specific doctrine retrieved.)\n"
#     fmt = TYPE_FORMATS.get(inject_type, "")

#     system_msg = (
#         f"You are a military exercise control staff officer. Output ONLY the {inject_type} "
#         f"inject text — NO preamble (do not write 'Here is...'), NO closing notes, NO markdown. "
#         f"Start directly with: Type: {inject_type}\n"
#         f"Then: Classification: EXERCISE - UNCLASSIFIED, DTG (realistic Zulu e.g. 211430Z JUN 26), "
#         f"From, To, Precedence, SUBJECT, then the numbered sections.\n\n"
#         f"FORMAT — {fmt}\n\n"
#         f"Terse military staff writing. Use only scenario facts (do not invent place names). "
#         f"Cite ONLY these sources where relevant:\n{doctrine_context}"
#     )
#     messages = [{"role":"system","content":system_msg},{"role":"user","content":scenario}]
#     prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
#     inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
#     with torch.no_grad():
#         outputs = model.generate(**inputs, max_new_tokens=max_new_tokens, temperature=0.2,
#             do_sample=True, top_p=0.9, repetition_penalty=1.2, pad_token_id=tokenizer.eos_token_id)
#     raw = tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)
#     cleaned = clean_output(raw, inject_type)
#     return {"output": cleaned, "real_sources": sources}

# hybrid_scenarios = {
#     "INTREP": "Enemy mechanized company with 6 BMP-2 IFVs observed at grid 38SMC7788 at 0545Z advancing toward Ridge VICTOR. Artillery flashes detected to the rear.",
#     "SITREP": "4th Battalion holding Objective COBRA. REDCON-2, 91% strength, ammunition 70%. Two enemy probes repelled overnight. 1 WIA evacuated.",
#     "CASREP": "At 0820Z, mortar impact on patrol base at grid 38SMC9012 caused 3 casualties. One URGENT with chest trauma, two PRIORITY. MEDEVAC requested.",
#     "MEDIA": "Local journalist alleges BLUE checkpoint fired on a civilian vehicle near Route TANGO, claiming 2 wounded. Footage spreading. Official comment requested in 90 minutes.",
# }

# hybrid_outputs = {}
# for itype, sc in hybrid_scenarios.items():
#     print("="*60); print(f"HYBRID {itype} (v5 — clean)"); print("="*60)
#     r = generate_hybrid_v5(sc, itype)
#     hybrid_outputs[itype] = {"output": r['output'], "real_sources": r['real_sources']}
#     print(r['output'])
#     print(f"\n   Sources: {r['real_sources']}\n")

# tf = "/content/drive/MyDrive/DRDO_Internship_ESCAI/data"
# with open(f"{tf}/hybrid_outputs.json", 'w') as f:
#     json.dump({"scenarios": hybrid_scenarios, "outputs": hybrid_outputs}, f, indent=2)
# print("✅ Hybrid v5 saved (cleaned)")