from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypdf import PdfReader
import io

app = FastAPI(title="Placement Analysis API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------- HOME ----------------

@app.get("/")
def home():
    return {
        "message": "Placement Analysis API is running!"
    }


# ---------------- STUDENT PROFILE ----------------

class StudentProfile(BaseModel):
    fullName: str
    email: str
    phone: str = ""
    college: str = ""
    degree: str = ""
    department: str = ""
    cgpa: str = ""
    graduationYear: str = ""
    skills: str = ""
    careerInterest: str = ""


@app.post("/profile")
def save_profile(profile: StudentProfile):

    return {
        "success": True,
        "message": "Student profile saved successfully!",
        "profile": profile
    }


# ---------------- RESUME ANALYSIS ----------------

@app.post("/analyze-resume")
async def analyze_resume(
    file: UploadFile = File(...)
):

    if file.content_type != "application/pdf":
        return {
            "success": False,
            "message": "Please upload a PDF file only."
        }

    file_data = await file.read()

    try:

        pdf = PdfReader(
            io.BytesIO(file_data)
        )

        resume_text = ""

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        if not resume_text.strip():

            return {
                "success": False,
                "message": "Could not read text from this PDF."
            }

        return {
            "success": True,
            "message": "Resume analyzed successfully!",
            "fileName": file.filename,
            "resumeText": resume_text[:5000]
        }

    except Exception as error:

        return {
            "success": False,
            "message": "Error reading resume.",
            "error": str(error)
        }
    