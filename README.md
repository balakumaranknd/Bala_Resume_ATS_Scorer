# ATS Resume Checker

An AI-assisted resume review and tailoring application that compares a standard resume against a job description, calculates an explainable match score, identifies gaps, and rewrites only the **Professional Summary** and **Skills** sections.

The system is designed to improve resume alignment without inventing skills, experience, certifications, achievements, or responsibilities that are not already supported by the original resume.

---

## 1. Project Objective

The objective of this project is to build a production-grade resume ATS checker that:

* accepts a standard resume;
* accepts a job description;
* extracts structured information from both;
* compares the resume against the job requirements;
* calculates an explainable resume-to-job match score;
* identifies matched, missing, and underrepresented skills;
* rewrites only the Professional Summary and Skills sections;
* preserves all other resume sections unchanged;
* prevents hallucinated or unsupported claims;
* generates a tailored resume in DOCX and PDF formats.

The project will initially be developed locally and later deployed on Microsoft Azure.

---

## 2. Core Principle

The application must never add information that is not supported by the original resume.

For example, if a job description requires Kubernetes but the resume contains no Kubernetes experience, the system must not add Kubernetes to the Skills section.

Instead, it should report:

```text
Kubernetes is required by the job description but is not supported by the resume.
```

The system may:

* reorder existing skills;
* improve wording;
* group related skills;
* highlight relevant experience;
* promote skills already mentioned elsewhere in the resume;
* use job-description terminology when supported by evidence.

The system must not:

* invent skills;
* increase years of experience;
* create certifications;
* add fake achievements;
* change employment history;
* alter education details;
* modify project experience without evidence;
* convert basic familiarity into expert-level experience.

---

## 3. Scope

### Sections the system may modify

* Professional Summary
* Skills

### Sections the system must preserve

* Contact Information
* Work Experience
* Projects
* Education
* Certifications
* Dates
* Company Names
* Job Titles
* Achievements
* Numerical Metrics

---

## 4. High-Level User Flow

```text
Upload standard resume
        ↓
Paste job description
        ↓
Extract resume content
        ↓
Extract job requirements
        ↓
Convert both into structured data
        ↓
Match job requirements against resume evidence
        ↓
Calculate job-match score
        ↓
Identify strengths and gaps
        ↓
Rewrite Professional Summary
        ↓
Reorder and improve Skills section
        ↓
Validate every generated claim
        ↓
Show original vs tailored changes
        ↓
Generate tailored DOCX and PDF
```

---

## 5. Planned Technology Stack

### Programming language

* Python 3.12

### Local development

* Conda environment: `mlvenv`
* PowerShell
* Git
* GitHub

### Backend

* FastAPI
* Pydantic
* Python-dotenv

### Document processing

* `python-docx` for DOCX parsing and generation
* PyMuPDF for PDF extraction
* Azure AI Document Intelligence for production-grade document parsing

### AI and language model

* Azure OpenAI
* Structured JSON outputs
* Controlled prompt-based rewriting

### Frontend

Initial version:

* Streamlit

Possible later version:

* React or Next.js

### Cloud deployment

* Microsoft Azure

### Azure services

| Requirement         | Azure Service                  |
| ------------------- | ------------------------------ |
| LLM inference       | Azure OpenAI                   |
| Document extraction | Azure AI Document Intelligence |
| File storage        | Azure Blob Storage             |
| API hosting         | Azure Container Apps           |
| Container registry  | Azure Container Registry       |
| Secrets             | Azure Key Vault                |
| Monitoring          | Application Insights           |
| Authentication      | Microsoft Entra ID             |
| Metadata storage    | Azure Database for PostgreSQL  |
| CI/CD               | GitHub Actions                 |

---

## 6. Planned Architecture

```text
                         ┌──────────────────────┐
                         │ Streamlit / React UI │
                         └───────────┬──────────┘
                                     │
                                     ▼
                         ┌──────────────────────┐
                         │ FastAPI Backend      │
                         │ Azure Container Apps │
                         └───────────┬──────────┘
                                     │
                ┌────────────────────┼─────────────────────┐
                │                    │                     │
                ▼                    ▼                     ▼
      ┌──────────────────┐ ┌────────────────────┐ ┌──────────────────┐
      │ Azure Blob       │ │ Document           │ │ Azure OpenAI     │
      │ Storage          │ │ Intelligence       │ │                  │
      │                  │ │                    │ │ JD analysis      │
      │ Original resume  │ │ Resume extraction  │ │ Resume analysis  │
      │ Tailored resume  │ │ Layout detection   │ │ Rewriting        │
      └──────────────────┘ └────────────────────┘ └──────────────────┘
                                     │
                                     ▼
                          ┌──────────────────────┐
                          │ Validation Engine    │
                          │                      │
                          │ Evidence checking    │
                          │ Claim validation     │
                          │ Skill validation     │
                          │ Section preservation │
                          └───────────┬──────────┘
                                      │
                                      ▼
                          ┌──────────────────────┐
                          │ PostgreSQL           │
                          │                      │
                          │ Review history       │
                          │ Scores               │
                          │ Audit logs           │
                          │ Prompt versions      │
                          └──────────────────────┘
```

Supporting services:

```text
Azure Key Vault
    └── API keys and secrets

Application Insights
    └── Logs, traces, latency and errors

GitHub Actions
    └── Testing, container build and deployment
```

---

## 7. Current Project Structure

```text
ATS_ResumeChecker/
│
├── app/
│   ├── models/
│   │   ├── __init__.py
│   │   └── resume.py
│   │
│   ├── prompts/
│   │
│   ├── services/
│   │   └── __init__.py
│   │
│   ├── utils/
│   │   └── __init__.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── sample_data/
│
├── tests/
│   └── test_resume_model.py
│
├── .env.example
├── .gitignore
├── Overview.md
├── README.md
└── requirements.txt
```

The structure will expand as the project grows.

Planned structure:

```text
ATS_ResumeChecker/
│
├── app/
│   ├── api/
│   │   ├── routes_resume.py
│   │   └── routes_health.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   └── security.py
│   │
│   ├── models/
│   │   ├── resume.py
│   │   ├── job_description.py
│   │   ├── review.py
│   │   └── validation.py
│   │
│   ├── services/
│   │   ├── resume_parser.py
│   │   ├── job_description_parser.py
│   │   ├── evidence_matcher.py
│   │   ├── ats_scorer.py
│   │   ├── resume_rewriter.py
│   │   ├── claim_validator.py
│   │   └── document_generator.py
│   │
│   ├── prompts/
│   │   ├── resume_analysis.txt
│   │   ├── job_description_analysis.txt
│   │   └── controlled_rewrite.txt
│   │
│   ├── utils/
│   │   ├── file_utils.py
│   │   ├── text_utils.py
│   │   └── hashing.py
│   │
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── sample_data/
│   ├── resumes/
│   └── job_descriptions/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── evaluation/
│   └── test_documents/
│
├── infrastructure/
│   ├── bicep/
│   └── github-actions/
│
├── Dockerfile
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 8. Resume Data Model

The application converts the resume into a standard structured representation.

The main model is:

```python
class Resume(BaseModel):
    contact_information: ContactInformation
    professional_summary: str
    skills: list[SkillCategory]
    experience: list[ExperienceItem]
    projects: list[ProjectItem]
    education: list[EducationItem]
    certifications: list[CertificationItem]
```

Conceptually:

```text
Resume
├── Contact Information
├── Professional Summary
├── Skills
├── Experience
├── Projects
├── Education
└── Certifications
```

### Why structured models are required

A resume begins as unstructured document content.

For example:

```text
Python, SQL, XGBoost
Worked as a Data Scientist
Built propensity models
```

The application needs to transform this into predictable data:

```json
{
  "professional_summary": "Data Scientist with experience in machine learning.",
  "skills": [
    {
      "category_name": "Programming",
      "skills": ["Python", "SQL"]
    },
    {
      "category_name": "Machine Learning",
      "skills": ["XGBoost"]
    }
  ]
}
```

The structured representation allows the application to:

* validate fields;
* compare skills;
* calculate scores;
* create evidence mappings;
* generate JSON;
* expose API responses;
* rewrite selected sections safely.

---

## 9. Role of Pydantic

Pydantic is used to define and validate the application’s data structures.

It provides:

* field validation;
* type checking;
* nested data models;
* default values;
* JSON conversion;
* structured error messages.

Example:

```python
class ContactInformation(BaseModel):
    full_name: str = ""
    email: str = ""
    phone: str = ""
```

Creating an object:

```python
contact = ContactInformation(
    full_name="Bala",
    email="bala@example.com"
)
```

Pydantic automatically fills missing default fields:

```json
{
  "full_name": "Bala",
  "email": "bala@example.com",
  "phone": ""
}
```

Pydantic models will later validate:

* resume parser output;
* LLM JSON output;
* API requests;
* API responses;
* scoring results;
* generated rewrite output.

---

## 10. Job Description Data Model

The job description will also be converted into structured data.

Planned schema:

```python
class JobDescription(BaseModel):
    job_title: str
    company_name: str
    minimum_experience_years: float | None
    required_skills: list[str]
    preferred_skills: list[str]
    responsibilities: list[str]
    domain_keywords: list[str]
    education_requirements: list[str]
    certification_requirements: list[str]
    cloud_requirements: list[str]
    soft_skills: list[str]
```

Example output:

```json
{
  "job_title": "Senior Data Scientist",
  "company_name": "Example Company",
  "minimum_experience_years": 5,
  "required_skills": [
    "Python",
    "SQL",
    "XGBoost",
    "Machine Learning"
  ],
  "preferred_skills": [
    "Azure",
    "RAG",
    "Docker"
  ],
  "responsibilities": [
    "Build predictive models",
    "Deploy machine learning solutions",
    "Collaborate with business teams"
  ]
}
```

---

## 11. Resume Parsing Flow

### DOCX flow

```text
DOCX upload
    ↓
Read paragraphs and tables
    ↓
Identify section headings
    ↓
Extract section content
    ↓
Convert content into Resume model
    ↓
Validate using Pydantic
```

`python-docx` will be preferred for DOCX files because it allows better access to document structure and formatting.

### PDF flow

```text
PDF upload
    ↓
Extract text and layout
    ↓
Detect section boundaries
    ↓
Normalize extracted text
    ↓
Convert content into Resume model
    ↓
Validate using Pydantic
```

PyMuPDF will be used during local development.

Azure AI Document Intelligence will later be used for production-quality extraction.

---

## 12. Job Description Analysis Flow

```text
Paste job description
    ↓
Clean and normalize text
    ↓
Send text to LLM
    ↓
Request structured JSON output
    ↓
Validate with Pydantic
    ↓
Create JobDescription object
```

The job-description analyser will identify:

* job title;
* minimum experience;
* mandatory skills;
* preferred skills;
* domain requirements;
* education requirements;
* certification requirements;
* responsibilities;
* tools and technologies;
* soft skills.

---

## 13. Evidence Matching

Every job requirement will be compared against the complete resume.

The system will search:

* Professional Summary
* Skills
* Work Experience
* Projects
* Certifications
* Education

Example evidence record:

```json
{
  "requirement": "XGBoost",
  "status": "supported",
  "evidence": [
    {
      "section": "experience",
      "text": "Built propensity-to-buy models using XGBoost."
    }
  ]
}
```

Possible match statuses:

```text
exact_match
semantic_match
supported_but_not_in_skills
missing
uncertain
```

### Example

Job requirement:

```text
Experience building RAG applications
```

Resume evidence:

```text
Developed a retrieval-augmented generation pipeline using LangChain and vector search.
```

The system may classify this as:

```text
semantic_match
```

---

## 14. Match Scoring

The application will calculate an explainable job-match score.

This score is not intended to imitate one specific ATS platform. Different ATS products use different parsing and filtering rules.

The result will therefore be presented as:

```text
Resume-to-Job Match Score
```

Recommended scoring framework:

| Component                                 | Weight |
| ----------------------------------------- | -----: |
| Required skills coverage                  |    35% |
| Responsibilities and experience alignment |    25% |
| Role and domain alignment                 |    15% |
| Preferred skills coverage                 |    10% |
| Education and certifications              |     5% |
| Keyword coverage                          |     5% |
| Resume structure and parseability         |     5% |
| Total                                     |   100% |

Example output:

```text
Overall match score: 78/100

Required skills matched: 8 of 10
Preferred skills matched: 3 of 5

Strong matches:
- Python
- SQL
- XGBoost
- Propensity modelling
- RAG

Supported but underrepresented:
- Model monitoring
- SHAP
- Class-imbalance handling

Missing:
- Kubernetes
- Spark Streaming
```

---

## 15. Professional Summary Rewriting

The system will rewrite the Professional Summary using only resume-supported information.

The rewritten summary should:

* preserve the actual years of experience;
* preserve the actual job domain;
* highlight the experience most relevant to the job;
* naturally include supported keywords;
* remain concise;
* avoid generic filler statements;
* avoid unsupported claims.

Example:

Original:

```text
Data Scientist with five years of experience in machine learning and analytics.
```

Tailored:

```text
Data Scientist with five years of experience building machine-learning solutions in financial services, including propensity modelling, customer analytics, risk modelling and model explainability. Skilled in Python, SQL, XGBoost and RAG-based GenAI applications.
```

This output is valid only if all claims are supported elsewhere in the resume.

---

## 16. Skills Section Rewriting

The system may improve the Skills section by:

* reordering skills based on job relevance;
* grouping related skills;
* standardizing skill names;
* removing duplicates;
* promoting supported skills from Experience or Projects;
* placing mandatory skills before optional skills.

Example:

Original:

```text
Python, Excel, SQL, Pandas, Machine Learning, Git, XGBoost, PowerPoint
```

Tailored:

```text
Programming: Python, SQL

Machine Learning: XGBoost, Scikit-learn, Predictive Modelling

Data Processing: Pandas

Tools: Git, Excel, PowerPoint
```

Unsupported skills must not be added.

---

## 17. Claim Validation

Every generated sentence and skill must be checked against resume evidence.

Example evidence ledger:

```json
{
  "generated_claim": "Experience building RAG applications",
  "source_section": "projects",
  "source_text": "Built a retrieval-augmented generation pipeline."
}
```

A generated claim without supporting evidence must fail validation.

---

## 18. Deterministic Skill Validation

After rewriting, the application will compare:

```text
Generated skills
        versus
Resume-supported skills
```

Conceptually:

```python
unsupported_skills = generated_skills - supported_skills
```

If `unsupported_skills` is not empty, the rewrite must be rejected or corrected.

Example:

```text
Generated skills:
Python, SQL, XGBoost, Kubernetes

Supported skills:
Python, SQL, XGBoost

Unsupported:
Kubernetes
```

The final Skills section must remove Kubernetes.

---

## 19. Numerical Validation

The system must protect numerical facts such as:

* years of experience;
* project dates;
* employment dates;
* team size;
* business impact;
* revenue figures;
* accuracy values;
* model-performance values;
* percentages;
* certifications.

For example, the system must not rewrite:

```text
Five years of experience
```

as:

```text
Seven years of experience
```

unless the source resume supports seven years.

---

## 20. Section Preservation

Only the Professional Summary and Skills sections may change.

The application will compare the original and generated documents.

Protected sections may be hashed before and after rewriting.

Example:

```text
Original Experience hash
        =
Generated Experience hash
```

If the hashes differ, the document generation process should fail validation.

This ensures that:

* employment history remains unchanged;
* education remains unchanged;
* project content remains unchanged;
* certifications remain unchanged.

---

## 21. Application Output

The user should receive:

### Match report

```text
Overall score
Required skills coverage
Preferred skills coverage
Matched skills
Missing skills
Underrepresented skills
Resume formatting risks
```

### Rewrite preview

```text
Original Professional Summary
Tailored Professional Summary

Original Skills
Tailored Skills
```

### Evidence report

```text
Generated claim
Supporting resume section
Supporting source text
Validation status
```

### Downloadable files

* Tailored DOCX
* Tailored PDF
* Optional JSON review report

---

## 22. Testing Strategy

Testing will be added gradually.

### Unit tests

Unit tests will validate individual components such as:

* Pydantic models;
* resume section detection;
* job requirement extraction;
* skill normalization;
* scoring calculations;
* claim validation;
* section preservation.

### Integration tests

Integration tests will validate complete flows:

```text
Resume file
    +
Job description
    ↓
Structured resume
    ↓
Structured job requirements
    ↓
Score
    ↓
Validated rewrite
```

### Evaluation tests

An evaluation dataset will contain:

* sample resumes;
* sample job descriptions;
* manually labelled job requirements;
* expected skill matches;
* expected missing skills;
* expected evidence mappings;
* acceptable rewritten summaries.

---

## 23. Planned Evaluation Metrics

| Metric                           | Description                                           |
| -------------------------------- | ----------------------------------------------------- |
| Resume parsing success rate      | Percentage of resumes successfully parsed             |
| Requirement extraction precision | Percentage of extracted requirements that are correct |
| Requirement extraction recall    | Percentage of real requirements captured              |
| Skill grounding rate             | Percentage of generated skills supported by evidence  |
| Unsupported claim rate           | Percentage of unsupported generated claims            |
| Protected section preservation   | Percentage of protected content unchanged             |
| Keyword coverage improvement     | Improvement in supported job keywords                 |
| Human acceptance rate            | Percentage of rewrites accepted without editing       |
| End-to-end latency               | Time taken to generate the result                     |

Important release criteria:

```text
Unsupported claim rate = 0%
Protected section preservation = 100%
```

---

## 24. Development Phases

### Phase 1: Project Foundation

Status: In progress

Tasks:

* create project structure;
* configure Git;
* create GitHub repository;
* configure requirements;
* create application entry point;
* create resume Pydantic models;
* create initial tests.

### Phase 2: Resume Parsing

Tasks:

* install `python-docx`;
* read DOCX paragraphs;
* read DOCX tables;
* identify resume headings;
* extract resume sections;
* convert extracted data into Pydantic models.

### Phase 3: Job Description Parsing

Tasks:

* create JobDescription Pydantic model;
* normalize job-description text;
* integrate an LLM;
* request structured output;
* validate the returned JSON.

### Phase 4: Evidence Matching

Tasks:

* normalize skills;
* match exact skills;
* match related terms;
* search evidence across all resume sections;
* identify unsupported requirements;
* create evidence records.

### Phase 5: Match Scoring

Tasks:

* implement scoring rules;
* calculate weighted scores;
* generate explanations;
* create a gap report;
* show before-and-after keyword coverage.

### Phase 6: Controlled Rewriting

Tasks:

* create summary rewrite prompt;
* create skills rewrite prompt;
* restrict generation to supported claims;
* validate all output;
* reject unsupported content.

### Phase 7: Document Generation

Tasks:

* preserve original DOCX formatting;
* replace only Summary and Skills;
* generate new DOCX;
* convert DOCX to PDF;
* compare protected sections.

### Phase 8: User Interface

Tasks:

* create Streamlit interface;
* upload resume;
* paste job description;
* display score;
* display gaps;
* display changes;
* download tailored files.

### Phase 9: API

Tasks:

* create FastAPI application;
* add upload endpoint;
* add review endpoint;
* add health endpoint;
* validate requests and responses;
* add error handling.

### Phase 10: Azure Deployment

Tasks:

* containerize the application;
* deploy to Azure Container Apps;
* store secrets in Key Vault;
* store files in Blob Storage;
* use Azure OpenAI;
* use Azure Document Intelligence;
* configure Application Insights.

### Phase 11: Production Hardening

Tasks:

* authentication;
* rate limiting;
* audit logging;
* file-retention policy;
* automatic file deletion;
* prompt versioning;
* retries;
* model fallback;
* CI/CD;
* monitoring;
* cost tracking.

---

## 25. Current Progress

Completed:

* project folder created;
* Conda environment activated;
* Python version verified;
* Git repository created;
* GitHub repository created;
* project pushed to GitHub;
* base folder structure created;
* `.gitignore` configured;
* `.env.example` configured;
* `requirements.txt` configured;
* application entry point created;
* Pydantic resume models created;
* package exports configured;
* initial test file created;
* model serialization verified.

Current working command:

```powershell
python -m app.main
```

Current model validation command:

```powershell
python -c "from app.models import Resume, ContactInformation; r = Resume(contact_information=ContactInformation(full_name='Bala')); print(r.model_dump_json(indent=2))"
```

---

## 26. Local Setup

### Clone the repository

```powershell
git clone <repository-url>
cd ATS_ResumeChecker
```

### Activate the Conda environment

```powershell
conda activate mlvenv
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Run the application entry point

```powershell
python -m app.main
```

Expected output:

```text
ATS Resume Checker initialized successfully.
```

---

## 27. Environment Variables

The `.env.example` file contains placeholders:

```env
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_DEPLOYMENT=
```

A local `.env` file will later contain real values.

The `.env` file must never be committed to GitHub.

---

## 28. Git Workflow

Recommended workflow after each meaningful milestone:

```powershell
git status
git add .
git commit -m "Describe the completed change"
git push
```

Example commit messages:

```text
Initialize ATS Resume Checker project
Add application entry point
Add structured resume data models
Add resume model tests
Add DOCX resume parser
Add job description schema
Add evidence matching service
Add ATS scoring engine
```

---

## 29. Learning Goals

This project is intended not only to produce an application but also to teach:

* Python project structure;
* package imports;
* Pydantic;
* testing with pytest;
* document parsing;
* APIs with FastAPI;
* prompt design;
* structured LLM output;
* retrieval and evidence matching;
* hallucination prevention;
* cloud deployment;
* Docker;
* GitHub Actions;
* logging;
* monitoring;
* secure secret management;
* production-grade AI architecture.

---

## 30. Future Enhancements

Possible future improvements:

* support multiple resume templates;
* compare multiple job descriptions;
* create job-specific resume versions;
* maintain resume version history;
* generate cover letters;
* generate recruiter messages;
* provide interview preparation questions;
* extract skills from LinkedIn job descriptions;
* support multiple languages;
* allow human approval before rewriting;
* integrate with job tracking systems;
* add semantic similarity models;
* add ATS formatting checks;
* add resume bullet quality evaluation.

Automatic job application is intentionally outside the initial project scope.

The first objective is to create a reliable, transparent, and evidence-grounded resume review and tailoring system.

---

## 31. Final Product Vision

The final application should allow a user to upload a standard resume and paste a job description.

The system should then produce:

```text
Resume-to-job score
Matched requirements
Missing requirements
Underrepresented skills
Tailored Professional Summary
Tailored Skills section
Evidence for every generated claim
Downloadable DOCX
Downloadable PDF
```

The application should behave as a controlled resume assistant, not as an unrestricted text generator.

Its most important qualities are:

```text
Accuracy
Transparency
Evidence grounding
Section preservation
No hallucinated skills
Production-grade reliability
```
