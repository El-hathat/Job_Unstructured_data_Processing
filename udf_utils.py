import re
from datetime import datetime

def extract_section(file_content, section_name):
    """
reusable function
    """
    pattern = rf"{section_name}\s*-+\n(.*?)(?=\n-+\n[A-Z ])"
    match = re.search(pattern, file_content, flags=re.S)
    return match.group(1).strip() if match else None


def extarct_file_name(file_content):
    file_content=file_content.strip()
    return file_content.split('\n')[0]

def extract_position(file_content):
    file_content=file_content.strip()
    return file_content.split('\n')[0]

def extract_classcode(file_content):
    try :
        matches=re.search(r'Class Code:\s*(\d+)',file_content)
        if matches:
            return matches.group(1)
        else:
            return None
    except Exception as e:
       raise ValueError(f"Error : {e}")

def extract_salary(file_content):
    #$49,005 to $71,618
    salary_matches=re.search(r'\$(\d{1,3},\d{1,3})',file_content)

def extract_start_date(file_content):
    #Open Date: 07 - 13 - 18
    try:
        start_date_matches=re.search(r'Open [Dd]ate:\s*(\d{2}-\d{2}-\d{2})',file_content)
        if start_date_matches:
            start_date_str=start_date_matches.group(1)
            start_date=datetime.strptime(start_date_str,'%m-%d-%y').date()
            return start_date
        else:
            return None
    except Exception as e:
        raise ValueError(f"Error : {e}")

def extract_end_date(file_content):
    try:
        end_date_matches = re.search(r'Close [Dd]ate:\s*(\d{2}-\d{2}-\d{2})',file_content)
        if end_date_matches:
            end_date_str = end_date_matches.group(1)
            end_date = datetime.strptime(end_date_str, '%m-%d-%y').date()
            return end_date
        else:
            return None
    except Exception as e:
        raise ValueError(f"Error : {e}")


def extract_req(file_content):
    pattern = r"REQUIREMENT\s*/?\s*MINIMUM\s*QUALIFICATION\s*-+\n(.*?)(?=\n-+\n[A-Z ])"
    req = re.search(pattern, file_content, re.DOTALL | re.IGNORECASE)
    if req:
        return req.group(1).strip()
    else:
        return None

import re

def extract_notes(file_content):
    pattern = r'PROCESS\s*NOTES?\s*-+\n(.*?)(?=\n[A-Z ])'
    match = re.search(pattern, file_content, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip().replace('-','')
    else:
        return "No notes section found"


def extract_duties(file_content):
    return extract_section(file_content, "DUTIES")


def extract_selection(file_content):
    return extract_section(file_content, "SELECTION\s+PROCESS")


def extract_experience_length(file_content):
    pattern = r"Experience Length:\s*(.*)"
    match = re.search(pattern, file_content)
    return match.group(1).strip() if match else None


def extract_job_type(file_content):
    pattern = r"Job Type:\s*(.*)"
    match = re.search(pattern, file_content)
    return match.group(1).strip() if match else None


def extract_education_length(file_content):
    pattern = r"Education Length:\s*(.*)"
    match = re.search(pattern, file_content)
    return match.group(1).strip() if match else None


def extract_school_type(file_content):
    pattern = r"School Type:\s*(.*)"
    match = re.search(pattern, file_content)
    return match.group(1).strip() if match else None

def extract_application_location(file_content):
    pattern = r"Application Location:\s*(.*)"
    match = re.search(pattern, file_content)
    return match.group(1).strip() if match else None

