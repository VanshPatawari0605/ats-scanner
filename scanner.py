import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ATSScanner:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')
    
    def extract_keywords(self, text, top_n=20):
        text = re.sub(r'[^\w\s]', '', text.lower())
        words = text.split()
        return [w for w in words if len(w) > 3]
    
    def score(self, resume_text, jd_text):
        tfidf_matrix = self.vectorizer.fit_transform([resume_text, jd_text])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        score = round(float(similarity[0][0]) * 100, 2)
        
        jd_keywords = set(self.extract_keywords(jd_text))
        resume_keywords = set(self.extract_keywords(resume_text))
        missing = list(jd_keywords - resume_keywords)[:15]
        
        return {
            "score": score,
            "missing_keywords": missing,
            "matched_keywords": list(jd_keywords & resume_keywords)[:15]
        }