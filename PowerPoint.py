from pptx import Presentation

prs = Presentation()
title_slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(title_slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]

title.text = "Hello, World!"
subtitle.text = "python-pptx was here!"

prs.save('test.pptx')

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import ColorFormat
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn

# Create Presentation
prs = Presentation()

# ===== COLOR THEME =====
DARK_GRAY = RGBColor(45, 45, 48)
LIGHT_GRAY = RGBColor(200, 200, 200)
WHITE = RGBColor(255, 255, 255)
SILVER = RGBColor(160, 160, 160)


# ===== FUNCTION TO APPLY GRAY BACKGROUND =====
def apply_gray_background(slide):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_GRAY


# ===== FUNCTION TO ADD TITLE =====
def add_title(slide, text):
    title = slide.shapes.title
    title.text = text
    title.text_frame.paragraphs[0].font.size = Pt(36)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = WHITE


# ===== FUNCTION TO ADD CONTENT =====
def add_content(slide, content):
    left = Inches(1)
    top = Inches(1.8)
    width = Inches(8)
    height = Inches(4)

    textbox = slide.shapes.add_textbox(left, top, width, height)
    tf = textbox.text_frame
    tf.word_wrap = True

    for line in content:
        p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(20)
        p.font.color.rgb = LIGHT_GRAY
        p.level = 1


# ===== FUNCTION TO ADD ACCENT LINE =====
def add_accent(slide):
    left = Inches(0)
    top = Inches(1.3)
    width = Inches(13.3)
    height = Inches(0.2)

    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = SILVER
    shape.line.fill.background()


# ===========================
# SLIDE 1
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
apply_gray_background(slide)
add_title(slide, "Brazilian E-Commerce Analysis")
add_accent(slide)

subtitle = slide.placeholders[1]
subtitle.text = "SQL + Power BI"
subtitle.text_frame.paragraphs[0].font.size = Pt(22)
subtitle.text_frame.paragraphs[0].font.color.rgb = LIGHT_GRAY

# ===========================
# SLIDE 2 – Business Requirement
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "Business Requirement")
add_accent(slide)

content = [
    "Conduct comprehensive E-Commerce analysis",
    "Analyze Sales Performance",
    "Measure Customer Satisfaction",
    "Evaluate Delivery Efficiency",
    "Identify Regional Performance Insights",
    "Build KPI Dashboard in Power BI"
]

add_content(slide, content)

# ===========================
# SLIDE 3 – KPI Requirements
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "KPI Requirements")
add_accent(slide)

content = [
    "Total Revenue",
    "Total Orders",
    "Average Order Value",
    "Average Delivery Time",
    "Late Delivery %",
    "Average Review Score"
]

add_content(slide, content)

# ===========================
# SLIDE 4 – Granular Requirements
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "Granular Requirements")
add_accent(slide)

content = [
    "Revenue by State",
    "Revenue by Product Category",
    "Revenue by Payment Type",
    "Delivery Time by State",
    "Review Score by Delivery Days"
]

add_content(slide, content)

# ===========================
# SLIDE 5 – Charts Requirement
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "Charts Requirements")
add_accent(slide)

content = [
    "Monthly Sales Trend",
    "Revenue by State (Map)",
    "Top 10 Cities by Revenue",
    "Late Delivery % by State",
    "Payment Type Distribution",
    "Review Score Distribution"
]

add_content(slide, content)

# ===========================
# SLIDE 6 – Dashboard Pages
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "Dashboard Pages Requirement")
add_accent(slide)

content = [
    "Page 1 – Sales Overview",
    "Page 2 – Delivery Performance",
    "Page 3 – Customer Insights"
]

add_content(slide, content)

# ===========================
# SLIDE 7 – Business Objectives
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "Business Objectives")
add_accent(slide)

content = [
    "Improve Revenue Growth",
    "Reduce Late Deliveries",
    "Increase Customer Satisfaction",
    "Optimize Logistics Performance",
    "Improve Category Strategy"
]

add_content(slide, content)

# ===========================
# SLIDE 8 – Expected Outcomes
slide = prs.slides.add_slide(prs.slide_layouts[1])
apply_gray_background(slide)
add_title(slide, "Expected Outcomes")
add_accent(slide)

content = [
    "Identify High Revenue States",
    "Detect Delivery Delay Areas",
    "Understand Payment Behavior",
    "Analyze Delivery vs Review Correlation",
    "Data-Driven Business Recommendations"
]

add_content(slide, content)

# ===== SAVE FILE =====
prs.save("Brazilian_Ecommerce_Gray_Theme_Presentation.pptx")

print("Presentation Created Successfully!")