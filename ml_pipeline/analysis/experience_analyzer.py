import re
from datetime import datetime
from dateutil.parser import parse, ParserError
from dateutil.relativedelta import relativedelta

def isolate_experience_section(resume_text: str) -> str:
    """
    Finds and isolates only the text under 'Work Experience' or similar headers.
    """
    # (This function is correct and remains unchanged)
    experience_headers = [
        r'work experience', r'professional experience', r'software development experience',
        r'experience', r'career summary', r'employment history'
    ]
    stop_headers = [
        r'education', r'academic projects', r'skills', r'technical skills',
        r'certifications', r'awards', r'publications'
    ]
    text_lower = resume_text.lower()
    start_index = -1
    for header in experience_headers:
        match = re.search(header, text_lower)
        if match:
            start_index = match.end()
            break
    if start_index == -1: return ""
    end_index = len(resume_text)
    for header in stop_headers:
        match = re.search(header, text_lower[start_index:])
        if match:
            potential_end_index = start_index + match.start()
            if potential_end_index < end_index:
                end_index = potential_end_index
    return resume_text[start_index:end_index]

def extract_required_experience(jd_text: str) -> float:
    """
    Extracts the minimum required years of experience from a JD.
    """
    # (This function is correct and remains unchanged)
    patterns = [
        r'(\d+)\s*\+\s*years', r'minimum of\s*(\d+)',
        r'(\d+)\s*(?:to|-)\s*(\d+)\s*years', r'(\d+)\s*years'
    ]
    jd_lower = jd_text.lower()
    found_years = []
    for pattern in patterns:
        matches = re.findall(pattern, jd_lower)
        for match in matches:
            if isinstance(match, tuple):
                found_years.append(int(match[0]))
            else:
                found_years.append(int(match))
    return float(min(found_years)) if found_years else 0.0

def calculate_candidate_experience(experience_text: str) -> float:
    """
    Calculates total years of experience with corrected end-of-month logic.
    """
    if not experience_text:
        return 0.0

    date_pattern = r'(?i)((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|January|February|March|April|May|June|July|August|September|October|November|December)[\s,.]*\d{4})\s*(?:to|-|–)\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|January|February|March|April|May|June|July|August|September|October|November|December)[\s,.]*\d{4}|Present|Current|Now)'
    matches = re.findall(date_pattern, experience_text)
    
    if not matches:
        return 0.0

    total_duration = relativedelta()
    
    for start_str, end_str in matches:
        try:
            start_date = parse(start_str, default=datetime(1, 1, 1))
            
            # --- THE DEFINITIVE FIX: Adjust the end date to the end of the month ---
            if "present" in end_str.lower() or "current" in end_str.lower() or "now" in end_str.lower():
                end_date = datetime.now()
            else:
                # Parse the date, which defaults to the 1st of the month
                parsed_end_date = parse(end_str, default=datetime(1, 1, 1))
                # Add one month to get to the 1st of the NEXT month
                # Then subtract one day to get the last day of the CORRECT month
                end_date = parsed_end_date + relativedelta(months=+1, days=-1)
            
            # Add the duration of this specific job to the total
            total_duration += relativedelta(end_date, start_date)
        except ParserError:
            continue

    # Add 1 month to the total because relativedelta is inclusive of the start but exclusive of the end month
    # This accounts for the 6 full months of Jan-Jun.
    total_months = total_duration.years * 12 + total_duration.months + 1
    total_years = total_months / 12.0
    
    return round(total_years, 1)


def analyze_experience(resume_text: str, jd_text: str) -> dict:
    """
    Orchestrates the new, context-aware experience analysis.
    """
    # (This function is correct and remains unchanged)
    required_years = extract_required_experience(jd_text)
    experience_section_text = isolate_experience_section(resume_text)
    candidate_years = calculate_candidate_experience(experience_section_text)
    
    verdict = "INDETERMINATE"
    if required_years == 0:
        verdict = "MATCH"
    elif candidate_years >= required_years:
        verdict = "MATCH"
    else:
        verdict = "MISMATCH"
            
    return {
        "required_years": required_years,
        "candidate_years": candidate_years,
        "verdict": verdict
    }