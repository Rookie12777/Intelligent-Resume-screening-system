import io
import matplotlib.pyplot as plt
from fpdf import FPDF
from pathlib import Path

# Define the path to our fonts directory
FONT_DIR = Path(__file__).parent / 'fonts'

def create_skill_chart(matched_count: int, jd_only_count: int, resume_only_count: int) -> io.BytesIO:
    """Generates a donut chart of the skill analysis as an in-memory image."""
    labels = ['Matched Skills', 'Missing Skills', 'Extra Skills']
    sizes = [matched_count, jd_only_count, resume_only_count]
    if all(s == 0 for s in sizes):
        sizes = [1, 1, 1]
    colors = ['#4facfe', '#ff5252', '#a0a0a0']

    fig, ax = plt.subplots(figsize=(4, 4))
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    wedges, texts, autotexts = ax.pie(
        sizes, labels=None, autopct='%1.0f%%', startangle=90, pctdistance=0.85, colors=colors,
        wedgeprops=dict(width=0.4, edgecolor='w')
    )
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')

    ax.text(0, 0, 'Skill\nBreakdown', ha='center', va='center', fontsize=14, color='white', fontweight='bold')
    ax.axis('equal')
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    buf.seek(0)
    return buf

class PDF(FPDF):
    def header(self):
        self.set_font('NotoSansBold', '', 16)
        self.cell(0, 10, 'Intelligent Resume Analysis Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('NotoSansItalic', '', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_report(analysis_data: dict) -> bytes:
    """Generates the full PDF report with the new experience section."""
    pdf = PDF('P', 'mm', 'A4')

    pdf.add_font('NotoSans', '', FONT_DIR / 'NotoSans-Regular.ttf', uni=True)
    pdf.add_font('NotoSansBold', '', FONT_DIR / 'NotoSans-Bold.ttf', uni=True)
    pdf.add_font('NotoSansItalic', '', FONT_DIR / 'NotoSans-Italic.ttf', uni=True)

    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # --- Section 1: Candidate Title ---
    candidate_name = analysis_data['resume_filename'].split('.')[0].replace('_', ' ')
    pdf.set_font('NotoSansBold', '', 18)
    pdf.cell(0, 10, f"Candidate: {candidate_name}", 0, 1, 'L')
    pdf.ln(5)

    # --- Section 2: Top-Level Verdict ---
    score = analysis_data['score']
    recommendation = analysis_data['recommendation']
    pdf.set_font('NotoSansBold', '', 12)
    pdf.cell(95, 10, "AI Recommendation:", 0, 0, 'C')
    pdf.cell(95, 10, "Skill Match Score:", 0, 1, 'C')
    pdf.set_font('NotoSansBold', '', 20)
    pdf.cell(95, 15, recommendation, 1, 0, 'C')
    pdf.cell(95, 15, f"{score}%", 1, 1, 'C')
    pdf.ln(10)

    # --- Section 3: Experience Analysis ---
    experience = analysis_data['experience']
    pdf.set_font('NotoSansBold', '', 14)
    pdf.cell(0, 10, "Experience Analysis", 0, 1, 'L')
    pdf.set_font('NotoSans', '', 10)
    pdf.cell(0, 6, f"Required by JD: {experience['required_years']}+ years", 0, 1, 'L')
    pdf.cell(0, 6, f"Calculated from Resume: ~{experience['candidate_years']} years", 0, 1, 'L')
    pdf.set_font('NotoSansBold', '', 10)
    pdf.cell(0, 6, f"Verdict: {experience['verdict']}", 0, 1, 'L')
    pdf.ln(5)

    # --- Section 4: Visual Skill Breakdown ---
    pdf.set_font('NotoSansBold', '', 14)
    pdf.cell(0, 10, "Visual Skill Breakdown", 0, 1, 'L')
    
    resume_skills = set(analysis_data['resume_skills'])
    jd_skills = set(analysis_data['jd_skills'])
    matched_skills = set(analysis_data['matched_skills'])
    
    jd_only_count = len(jd_skills - resume_skills)
    resume_only_count = len(resume_skills - jd_skills)

    chart_buffer = create_skill_chart(len(matched_skills), jd_only_count, resume_only_count)
    
    pdf.image(chart_buffer, x=70, y=pdf.get_y(), w=70)
    pdf.ln(75)

    # --- Chart Legend ---
    pdf.set_font('NotoSansBold', '', 12)
    pdf.cell(0, 8, "Chart Legend:", 0, 1, 'L')
    left_margin = pdf.l_margin
    rect_size = 4
    text_indent = left_margin + rect_size + 2
    
    def draw_legend_item(r, g, b, text):
        pdf.set_fill_color(r, g, b)
        pdf.set_x(left_margin)
        pdf.cell(rect_size, rect_size, "", 0, 0, 'L', fill=True)
        pdf.set_xy(text_indent, pdf.get_y())
        pdf.set_text_color(0, 0, 0)
        pdf.multi_cell(0, 4, text)
        
    pdf.set_font('NotoSans', '', 10)
    draw_legend_item(79, 172, 254, "Matched Skills: Skills found in both the resume and the job description.")
    draw_legend_item(255, 82, 82, "Missing Skills: Key requirements from the JD NOT found in the resume.")
    draw_legend_item(160, 160, 160, "Additional skills the candidate possesses that were NOT required by the JD.")
    pdf.ln(8)

    # --- Section 5: AI Candidate Summary ---
    pdf.set_font('NotoSansBold', '', 14)
    pdf.cell(0, 10, "AI Candidate Summary", 0, 1, 'L')
    pdf.set_font('NotoSans', '', 10)
    pdf.multi_cell(0, 5, analysis_data['summary'])
    pdf.ln(5)

    # --- Section 6: Matched Skills List ---
    pdf.set_font('NotoSansBold', '', 14)
    pdf.cell(0, 10, f"Matched Skills ({len(matched_skills)}):", 0, 1, 'L')
    pdf.set_font('NotoSans', '', 10)
    skills_text = ", ".join(sorted(list(matched_skills))) if matched_skills else "No direct skills matched."
    pdf.multi_cell(0, 5, skills_text)
    
    return bytes(pdf.output())