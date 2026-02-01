from extractors.exam_extractor import ExamExtractor
from extractors.job_extractor import JobExtractor

def get_extractor(category: str):
    if category == "exam_notice":
        return ExamExtractor()
    if category == "job_circular":
        return JobExtractor()
    return None
