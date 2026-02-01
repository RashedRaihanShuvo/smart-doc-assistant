from extractors.exam_extractor import ExamExtractor
from extractors.job_extractor import JobExtractor
from extractors.routine_extractor import RoutineExtractor
from extractors.scholarship_extractor import ScholarshipExtractor
from extractors.seminar_extractor import SeminarExtractor

def get_extractor(category: str):
    if category == "exam_notice":
        return ExamExtractor()
    if category == "job_circular":
        return JobExtractor()
    if category == "routine":
        return RoutineExtractor()
    if category == "scholarship_admission":
        return ScholarshipExtractor()
    if category == "seminar_meeting":
        return SeminarExtractor()
    return None
