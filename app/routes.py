import shutil
from fastapi import APIRouter, Request, UploadFile, File, Form, HTTPException, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

# Import our complete processing pipeline
from ml_pipeline.preprocessing.parser import parse_resume
from ml_pipeline.analysis.skills_extractor import extract_skills, calculate_match_score
from ml_pipeline.analysis.summarizer import generate_summary
from ml_pipeline.utils.report_generator import generate_pdf_report
# --- IMPORT THE NEW EXPERIENCE ANALYZER ---
from ml_pipeline.analysis.experience_analyzer import analyze_experience

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

UPLOAD_DIR = Path("ml_pipeline/data/resumes")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

analysis_results_cache = {}

@router.get("/", response_class=HTMLResponse, tags=["Frontend"])
async def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.post("/upload", tags=["AI Pipeline"])
async def handle_upload(
    resume: UploadFile = File(...),
    jd: str = Form(...)
):
    # (File validation and saving remains the same)
    if resume.content_type not in ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]:
        raise HTTPException(status_code=400, detail="Invalid file type.")
    file_path = UPLOAD_DIR / resume.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)
    
    # --- FULL PIPELINE WITH EXPERIENCE ANALYSIS ---
    # 1. Parsing
    print("--- [1/5] Parsing resume ---")
    resume_text = parse_resume(file_path)
    
    # 2. Experience Analysis (NEW STEP)
    print("--- [2/5] Analyzing experience match ---")
    experience_analysis = analyze_experience(resume_text, jd)
    
    # 3. Skill Extraction
    print("--- [3/5] Extracting skills ---")
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd)
    
    # 4. Scoring
    print("--- [4/5] Calculating skill-based match score ---")
    skill_match_result = calculate_match_score(resume_skills, jd_skills)

    # 5. Summarization & Final Recommendation
    print("--- [5/5] Generating summary and final recommendation ---")
    summary = generate_summary(resume_text)
    
    # --- CRITICAL "KNOCK-OUT" LOGIC ---
    if experience_analysis['verdict'] == "MISMATCH":
        recommendation = "Not a Strong Match"
    else:
        # If experience is a match or indeterminate, use the score-based logic
        score = skill_match_result["score"]
        if score >= 70: recommendation = "Excellent Match"
        elif 40 <= score < 70: recommendation = "Good Match"
        elif 20 <= score < 40: recommendation = "Potential Match"
        else: recommendation = "Not a Strong Match"

    # Storing all results for the frontend
    analysis_results_cache[resume.filename] = {
        "resume_filename": resume.filename,
        "score": skill_match_result["score"],
        "recommendation": recommendation,
        "summary": summary,
        "experience": experience_analysis, # Pass the entire experience dict
        "matched_skills": skill_match_result["matched_skills"],
        "resume_skills": resume_skills,
        "jd_skills": jd_skills
    }

    return RedirectResponse(url=f"/results/{resume.filename}", status_code=303)

# (The show_results and download_report endpoints remain unchanged)
@router.get("/results/{resume_id}", response_class=HTMLResponse, tags=["Frontend"])
async def show_results(request: Request, resume_id: str):
    result_data = analysis_results_cache.get(resume_id)
    if not result_data:
        return RedirectResponse(url="/")
    return templates.TemplateResponse("results.html", {"request": request, "results": result_data})

@router.get("/download-report/{resume_id}", tags=["Reporting"])
async def download_report(resume_id: str):
    result_data = analysis_results_cache.get(resume_id)
    if not result_data:
        raise HTTPException(status_code=404, detail="Analysis not found.")
    pdf_bytes = generate_pdf_report(result_data)
    report_filename = f"Analysis_Report_{result_data['resume_filename'].split('.')[0]}.pdf"
    return Response(content=pdf_bytes, media_type='application/pdf',
                    headers={'Content-Disposition': f'attachment; filename="{report_filename}"'})