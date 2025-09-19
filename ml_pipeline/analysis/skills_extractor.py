import spacy
from spacy.matcher import PhraseMatcher
from .skill_db import ALL_SKILLS

# --- AI Model and Matcher Setup ---
# This setup runs only ONCE when the server starts.
try:
    nlp = spacy.load("en_core_web_lg")
    print("[SKILL EXTRACTOR] spaCy model 'en_core_web_lg' loaded successfully.")
    
    # Create the PhraseMatcher. This is the core of our high-accuracy engine.
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    
    # Create spaCy Doc patterns for each skill in our massive database
    # This might take a few seconds during the very first server startup
    skill_patterns = [nlp.make_doc(skill) for skill in ALL_SKILLS]
    
    # Add the patterns to the matcher
    matcher.add("SKILL_MATCHER", skill_patterns)
    print(f"[SKILL EXTRACTOR] PhraseMatcher initialized with {len(ALL_SKILLS)} skills.")

except Exception as e:
    print(f"[SKILL EXTRACTOR] FATAL ERROR: Could not initialize AI model or PhraseMatcher. Reason: {e}")
    nlp = None
    matcher = None

def extract_skills(text: str) -> list:
    """
    Extracts skills using a high-precision, database-driven PhraseMatcher.
    This is the definitive and most reliable method.
    """
    if not nlp or not matcher:
        print("[SKILL EXTRACTOR] ERROR: AI Model/Matcher not available.")
        return ["Error: AI Model is not initialized."]

    # Process the text with the NLP model. We do NOT modify the text beforehand.
    doc = nlp(text)
    
    # Run the matcher on the processed text to find all matches
    matches = matcher(doc)
    
    found_skills = set()
    for match_id, start, end in matches:
        # Get the matched span of text
        span = doc[start:end]
        # Add the lowercase version of the skill to our set to avoid duplicates
        found_skills.add(span.text.lower())
        
    print(f"--- Found {len(found_skills)} skills: {found_skills} ---")
    
    # Return the unique skills, sorted alphabetically
    return sorted(list(found_skills))


def calculate_match_score(resume_skills: list, jd_skills: list) -> dict:
    """
    Calculates a matching score based on the overlap of skills.
    """
    resume_set = set(resume_skills)
    jd_set = set(jd_skills)
    
    matched_skills = list(resume_set.intersection(jd_set))
    
    if not jd_set:
        score = 0
    else:
        # Score is the ratio of matched skills to the total skills required in the JD
        score = len(matched_skills) / len(jd_set)
    
    score_percentage = int(score * 100)
    
    return {
        "score": score_percentage,
        "matched_skills": matched_skills
    }