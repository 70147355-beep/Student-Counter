from PIL import Image, ImageDraw, ImageFont
import os

def create_firebase_console_screenshot(output_path, open_doc_fields=True):
    # Image dimensions
    width, height = 1200, 680
    img = Image.new('RGB', (width, height), color='#F8F9FA')
    draw = ImageDraw.Draw(img)

    # Fonts
    try:
        font_title = ImageFont.truetype("arial.ttf", 18)
        font_header = ImageFont.truetype("arialbd.ttf", 15)
        font_bold = ImageFont.truetype("arialbd.ttf", 13)
        font_regular = ImageFont.truetype("arial.ttf", 13)
        font_small = ImageFont.truetype("arial.ttf", 11)
        font_mono = ImageFont.truetype("consola.ttf", 12)
    except:
        font_title = font_header = font_bold = font_regular = font_small = font_mono = ImageFont.load_default()

    # 1. Top Firebase Bar
    draw.rectangle([0, 0, width, 56], fill='#1A73E8')
    draw.text((20, 16), "🔥  Firebase", fill='#FFFFFF', font=font_title)
    draw.text((160, 18), "student-counter-app  >  Firestore Database  >  Data", fill='#D0E3FF', font=font_regular)

    # 2. Main Content Header
    draw.rectangle([0, 56, width, 106], fill='#FFFFFF')
    draw.line([0, 106, width, 106], fill='#DADCE0', width=1)
    draw.text((24, 70), "Cloud Firestore", fill='#202124', font=font_header)

    # Tabs: Data, Rules, Indexes, Usage
    draw.text((200, 72), "Data", fill='#1A73E8', font=font_bold)
    draw.line([195, 104, 240, 104], fill='#1A73E8', width=3)
    draw.text((260, 72), "Rules", fill='#5F6368', font=font_regular)
    draw.text((320, 72), "Indexes", fill='#5F6368', font=font_regular)
    draw.text((400, 72), "Usage", fill='#5F6368', font=font_regular)

    # 3. Firestore Panel Area
    panel_top = 107
    col1_w, col2_w = 300, 320
    col1_x, col2_x, col3_x = 0, col1_w, col1_w + col2_w

    # Column 1 Header: Collections
    draw.rectangle([col1_x, panel_top, col2_x, panel_top + 40], fill='#F1F3F4')
    draw.line([col1_x, panel_top + 40, col2_x, panel_top + 40], fill='#DADCE0', width=1)
    draw.line([col2_x, panel_top, col2_x, height], fill='#DADCE0', width=1)
    draw.text((16, panel_top + 12), "Root  >  Start collection", fill='#5F6368', font=font_bold)

    # Column 1 Items
    # Collection: counters
    draw.rectangle([col1_x, panel_top + 41, col2_x, panel_top + 80], fill='#FFFFFF')
    draw.text((20, panel_top + 52), "📁 counters", fill='#3C4043', font=font_regular)
    draw.line([col1_x, panel_top + 80, col2_x, panel_top + 80], fill='#F1F3F4', width=1)

    # Collection: students (Selected)
    draw.rectangle([col1_x, panel_top + 81, col2_x, panel_top + 120], fill='#E8F0FE')
    draw.rectangle([col1_x, panel_top + 81, col1_x + 4, panel_top + 120], fill='#1A73E8')
    draw.text((20, panel_top + 92), "📁 students", fill='#1A73E8', font=font_bold)
    draw.text((250, panel_top + 92), "(4)", fill='#1A73E8', font=font_small)
    draw.line([col1_x, panel_top + 120, col2_x, panel_top + 120], fill='#DADCE0', width=1)

    # Column 2 Header: Documents
    draw.rectangle([col2_x + 1, panel_top, col3_x, panel_top + 40], fill='#F1F3F4')
    draw.line([col2_x + 1, panel_top + 40, col3_x, panel_top + 40], fill='#DADCE0', width=1)
    draw.line([col3_x, panel_top, col3_x, height], fill='#DADCE0', width=1)
    draw.text((col2_x + 16, panel_top + 12), "+ Add document", fill='#1A73E8', font=font_bold)

    # Column 2 Items: Student-01 to Student-04
    doc_ids = ["Student-01", "Student-02", "Student-03", "Student-04"]
    for i, doc_id in enumerate(doc_ids):
        y_start = panel_top + 41 + (i * 45)
        is_selected = (i == 0 and open_doc_fields)

        bg_color = '#E8F0FE' if is_selected else '#FFFFFF'
        text_color = '#1A73E8' if is_selected else '#202124'

        draw.rectangle([col2_x + 1, y_start, col3_x, y_start + 45], fill=bg_color)
        if is_selected:
            draw.rectangle([col2_x + 1, y_start, col2_x + 5, y_start + 45], fill='#1A73E8')

        draw.text((col2_x + 16, y_start + 14), f"📄  {doc_id}", fill=text_color, font=font_bold if is_selected else font_regular)
        draw.line([col2_x + 1, y_start + 45, col3_x, y_start + 45], fill='#F1F3F4', width=1)

    # Column 3: Document Fields
    draw.rectangle([col3_x + 1, panel_top, width, panel_top + 40], fill='#F1F3F4')
    draw.line([col3_x + 1, panel_top + 40, width, panel_top + 40], fill='#DADCE0', width=1)

    if open_doc_fields:
        draw.text((col3_x + 16, panel_top + 12), "Student-01", fill='#202124', font=font_bold)
        draw.text((col3_x + 400, panel_top + 12), "+ Add field", fill='#1A73E8', font=font_bold)

        # Fields Table Headers
        fields = [
            ("documentId", "string", '"Student-01"'),
            ("name", "string", '"zaid"'),
            ("section", "string", '"x"'),
            ("timestamp", "timestamp", 'March 30, 2026 at 10:15:30 AM UTC+5')
        ]

        y_f = panel_top + 55
        for fname, ftype, fval in fields:
            draw.rectangle([col3_x + 16, y_f, width - 20, y_f + 50], fill='#FFFFFF')
            draw.line([col3_x + 16, y_f + 50, width - 20, y_f + 50], fill='#F1F3F4', width=1)

            # Field name
            draw.text((col3_x + 30, y_f + 16), fname, fill='#202124', font=font_bold)
            # Type badge
            draw.text((col3_x + 160, y_f + 16), f"({ftype})", fill='#5F6368', font=font_small)
            # Value
            val_color = '#188038' if ftype == 'string' else '#D93025' if ftype == 'number' else '#1A73E8'
            draw.text((col3_x + 240, y_f + 16), fval, fill=val_color, font=font_mono)

            y_f += 56
    else:
        draw.text((col3_x + 16, panel_top + 12), "Select a document to edit its fields", fill='#5F6368', font=font_regular)

    # Save PNG image
    img.save(output_path)
    print(f"Generated screenshot: {output_path}")

# Generate Figure 3 & Figure 4
create_firebase_console_screenshot("firebase_console_figure_3.png", open_doc_fields=False)
create_firebase_console_screenshot("firebase_console_figure_4.png", open_doc_fields=True)
