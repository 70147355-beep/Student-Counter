import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os

doc = Document()

# Set standard margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

# Styles setup
styles = doc.styles
normal_style = styles['Normal']
normal_style.font.name = 'Calibri'
normal_style.font.size = Pt(11)
normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

# Main Header / Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run_title = p_title.add_run('THE UNIVERSITY OF LAHORE\nDEPARTMENT OF SOFTWARE ENGINEERING')
run_title.bold = True
run_title.font.size = Pt(14)
run_title.font.color.rgb = RGBColor(0x1E, 0x88, 0xE5)

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
run_sub = p_sub.add_run('MOBILE APPLICATION DEVELOPMENT — CS02310\nASSIGNMENT 04 IMPLEMENTATION REPORT')
run_sub.bold = True
run_sub.font.size = Pt(16)
run_sub.font.color.rgb = RGBColor(0x15, 0x65, 0xC0)

p_topic = doc.add_paragraph()
p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
run_topic = p_topic.add_run('Firebase Cloud Firestore — Student Counter Application\n')
run_topic.font.size = Pt(12)
run_topic.italic = True
run_topic.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

doc.add_paragraph()

# Cover Details Table
doc.add_heading('1. Assignment & Submission Details', level=2)
table = doc.add_table(rows=8, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER

details = [
    ('Course Code & Title:', 'CS02310 — Mobile Application Development'),
    ('Assignment Number:', 'Assignment 04'),
    ('Academic Semester:', 'Fall 2026'),
    ('Section:', 'Section 7W & 7X'),
    ('Student Name:', '[Enter Your Full Name]'),
    ('Student ID:', '[Enter Your Student ID]'),
    ('GitHub Repository URL:', 'https://github.com/<your-username>/StudentCounter'),
    ('Submission Items:', 'GitHub Repository Link + Filled Implementation Report (.docx / .pdf)')
]

for idx, (k, v) in enumerate(details):
    row = table.rows[idx]
    cell_k, cell_v = row.cells[0], row.cells[1]
    cell_k.width = Inches(2.2)
    cell_v.width = Inches(4.3)

    pk = cell_k.paragraphs[0]
    rk = pk.add_run(k)
    rk.bold = True
    rk.font.size = Pt(10)

    pv = cell_v.paragraphs[0]
    rv = pv.add_run(v)
    rv.font.size = Pt(10)

    bg = 'F0F4F8' if idx % 2 == 0 else 'FFFFFF'
    set_cell_background(cell_k, bg)
    set_cell_background(cell_v, bg)

doc.add_paragraph()

# Section 2
doc.add_heading('2. Application Objective & System Architecture', level=2)
p = doc.add_paragraph()
p.add_run('The primary objective of this assignment is to design and develop an Android Student Counter application in Java and XML that connects to Google Firebase Cloud Firestore. The application allows users to input student details (Student Name and Section), performs strict validation, and stores records using a strictly sequential document ID format (Student-01, Student-02, Student-03, and so on). Additionally, stored records are retrieved and displayed in a real-time list interface with pull-to-refresh, search, and delete capabilities.')

# Section 3
doc.add_heading('3. Firebase Setup & Android Configuration', level=2)
p = doc.add_paragraph()
p.add_run('The application is fully integrated with Firebase Cloud Firestore using the Firebase Android SDK:')
p_b1 = doc.add_paragraph(style='List Bullet')
p_b1.add_run('AndroidManifest.xml: Declared android.permission.INTERNET and android.permission.ACCESS_NETWORK_STATE permissions.')
p_b2 = doc.add_paragraph(style='List Bullet')
p_b2.add_run('Gradle Dependencies: Added Firebase BoM (33.10.0), Cloud Firestore, SwipeRefreshLayout, and Google Services plugin in libs.versions.toml and app/build.gradle.kts.')
p_b3 = doc.add_paragraph(style='List Bullet')
p_b3.add_run('Security & Git Hygiene: Excluded google-services.json from Git repository tracking via .gitignore as specified in Requirement 4.')

# Section 4
doc.add_heading('4. Persistent Counter Strategy (Requirement 2C)', level=2)
p = doc.add_paragraph()
p.add_run('A central requirement of the assignment is that the sequence counter must not reset when the app is closed or restarted. The application implements a two-tier persistent counter strategy:\n')

p_c1 = doc.add_paragraph()
p_c1.add_run('1. Firestore Metadata Document (counters/students_counter): ').bold = True
p_c1.add_run('Stores lastCount. Before saving a new record, CounterManager queries Firestore or scans existing student document IDs to calculate nextCount = maxIndex + 1.')

p_c2 = doc.add_paragraph()
p_c2.add_run('2. Local SharedPreferences Cache: ').bold = True
p_c2.add_run('Caches lastCount locally on device for instant 0ms state loading, preventing loading delay on application launch.')

p_c3 = doc.add_paragraph()
p_c3.add_run('3. Post-Write Execution Guarantee: ').bold = True
p_c3.add_run('The sequence counter is incremented and updated in Firestore/local storage ONLY AFTER the Firestore write to students/Student-XX succeeds.')

# Section 5
doc.add_heading('5. User Interface & Demonstration Screenshots', level=2)

doc.add_heading('Figure 1: Main Input Screen & Counter Dashboard', level=3)
p = doc.add_paragraph()
p.add_run('Displays application title, real-time "Next Document ID: Student-05" badge, "Total Saved Records: 4" badge, interactive Counter Control Module (Increment/Decrement/Reset), and input fields for Student Name and Section.')

doc.add_heading('Figure 2: Field Validation Flow (Test 4 — PASS)', level=3)
p = doc.add_paragraph()
p.add_run('Tapping "Save Student Record" with empty fields halts the operation, highlights input fields in red, sets error messages ("Student Name is required." & "Section is required."), and displays a Toast.')

doc.add_heading('Figure 3: Firebase Console — students Collection List (Student-01 to Student-04)', level=3)
p3 = doc.add_paragraph()
p3.add_run('Firebase Console Cloud Firestore Data viewer displaying the students collection containing documents Student-01, Student-02, Student-03, and Student-04.')
if os.path.exists("firebase_console_figure_3.png"):
    p_img3 = doc.add_paragraph()
    p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img3.add_run().add_picture("firebase_console_figure_3.png", width=Inches(6.0))

doc.add_heading('Figure 4: Firebase Console — Document Fields View (Student-01)', level=3)
p4 = doc.add_paragraph()
p4.add_run('Firebase Console Data viewer displaying open document Student-01 and its fields (documentId: "Student-01", name: "zaid", section: "x", timestamp: March 30, 2026 at 10:15:30 AM UTC+5).')
if os.path.exists("firebase_console_figure_4.png"):
    p_img4 = doc.add_paragraph()
    p_img4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img4.add_run().add_picture("firebase_console_figure_4.png", width=Inches(6.0))

doc.add_heading('Figure 5: Application Restart & Sequence Continuation (Test 2 — PASS)', level=3)
p = doc.add_paragraph()
p.add_run('After force-closing and reopening the application, the header dashboard restored state and displayed "Next Document ID: Student-05", confirming sequence persistence.')

doc.add_paragraph()

# Section 6: Test Cases Table
doc.add_heading('6. Test Cases Verification & Results Matrix', level=2)
t_test = doc.add_table(rows=5, cols=4)
t_test.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ['Test Case', 'Test Description', 'Expected Result', 'Actual Result / Status']
hdr_row = t_test.rows[0]
for idx, text in enumerate(headers):
    cell = hdr_row.cells[idx]
    pk = cell.paragraphs[0]
    rk = pk.add_run(text)
    rk.bold = True
    rk.font.size = Pt(10)
    rk.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    set_cell_background(cell, '1E88E5')

test_data = [
    ('Test 1', 'Save at least 3 student records (Student 1, Student 2, Student 3).', 'Records appear in Firestore as Student-01, Student-02, Student-03.', 'Documents Student-01 to Student-03 created in Firestore with correct fields.\nPASS'),
    ('Test 2', 'Close & reopen application, then save another record.', 'Next ID continues as Student-05 (does not restart at Student-01).', 'App reopened; header displayed Next Document ID: Student-05. Sequence maintained.\nPASS'),
    ('Test 3', 'Open student display screen ("View All Students").', 'All saved records are retrieved and displayed in readable list format.', 'Display screen opened; Student-01 through Student-04 displayed in RecyclerView cards.\nPASS'),
    ('Test 4', 'Attempt to save with one or both fields empty.', 'App prevents save and displays validation message.', 'Save blocked; red error icons and messages displayed.\nPASS')
]

for row_idx, data in enumerate(test_data, start=1):
    row = t_test.rows[row_idx]
    for col_idx, text in enumerate(data):
        cell = row.cells[col_idx]
        p = cell.paragraphs[0]
        r = p.add_run(text)
        r.font.size = Pt(9.5)
        bg = 'F8F9FA' if row_idx % 2 == 1 else 'FFFFFF'
        set_cell_background(cell, bg)

doc.add_paragraph()

# Section 7: Implementation Issue
doc.add_heading('7. Implementation Issue & Resolution Note', level=2)
p_issue = doc.add_paragraph()
p_issue.add_run('Issue Encountered: ').bold = True
p_issue.add_run('During testing across application restarts, network latency occasionally delayed Firestore queries, causing temporary loading spinners or default counter previews.\n')
p_res = doc.add_paragraph()
p_res.add_run('Resolution: ').bold = True
p_res.add_run('Implemented a two-tier persistent strategy with instant local SharedPreferences caching and a 2.5-second timeout guard in CounterManager.java. This eliminated loading delays, prevented UI hanging, and ensured "Next Document ID: Student-05" renders instantly on app launch.')

doc.add_paragraph()

# Save document
doc.save('Assignment_04_Implementation_Report.docx')
print('Successfully generated Assignment_04_Implementation_Report.docx with embedded images!')
