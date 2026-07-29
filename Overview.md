



## Three-project cloud roadmap

| Project | Cloud | Core learning objective |
|---|---|---|
| **1. Resume ATS Reviewer** | **Microsoft Azure** | Document parsing, structured LLM outputs, controlled rewriting, API deployment and monitoring |
| **2. Production RAG System** | **AWS** | Bedrock, vector search, document ingestion, retrieval evaluation, security and observability |
| **3. Production Agentic System** | **GCP** | Vertex AI, tool-calling, workflow orchestration, agent state, approvals and evaluation |

I recommend **Azure for the Resume ATS Reviewer** because Azure Document Intelligence can extract text and document structure from PDF and DOCX files, while Azure OpenAI structured outputs can force the model response into a validated JSON schema. Azure Container Apps is suitable for deploying the containerised API with managed scaling. citeturn612785search0turn612785search2turn612785search6

---

# Project 1: Resume ATS Reviewer and Tailor

## 1. What the application will do

The user uploads:

1. A standard resume in PDF or DOCX format.
2. A job description.
3. Optionally, the target role and company name.

The application will:

- extract the resume sections;
- analyse the job description;
- identify required skills, preferred skills, responsibilities and keywords;
- calculate an explainable resume–job match score;
- rewrite **only**:
  - Professional Summary;
  - Skills;
- preserve every other section unchanged;
- generate a new tailored DOCX and PDF;
- show exactly what changed;
- warn about missing skills instead of inventing them.

That final rule is critical:

> The system must never add a technology, certification, responsibility or achievement that is not supported by the original resume.

For example, when the job asks for Kubernetes but your resume does not establish Kubernetes experience, it should say:

> “Kubernetes is requested by the job but is not evidenced in the resume.”

It must not silently add Kubernetes to the Skills section.

---

## 2. User workflow

```text
Upload standard resume
        ↓
Paste job description
        ↓
Resume and JD extraction
        ↓
Job requirement analysis
        ↓
Resume evidence matching
        ↓
ATS score and gap report
        ↓
Rewrite Summary and Skills
        ↓
Validate against original resume
        ↓
Preview changes
        ↓
Download tailored DOCX/PDF
```

---

# 3. Recommended technology stack

## Front end

**Streamlit initially**

This lets us build the first usable version quickly with:

- resume upload;
- job-description text area;
- ATS report;
- original-versus-tailored comparison;
- download buttons.

For a more polished version later:

- React or Next.js;
- Microsoft Entra ID authentication;
- FastAPI backend.

## Backend

- Python 3.11+
- FastAPI
- Pydantic
- Azure OpenAI
- Azure Document Intelligence
- `python-docx`
- PyMuPDF
- Docker

## Azure services

| Component | Azure service |
|---|---|
| Resume storage | Azure Blob Storage |
| PDF/DOCX extraction | Azure AI Document Intelligence |
| JD and resume analysis | Azure OpenAI |
| Backend API | Azure Container Apps |
| Secrets | Azure Key Vault |
| Container images | Azure Container Registry |
| Logs and telemetry | Application Insights |
| Authentication | Microsoft Entra ID |
| Metadata and job history | Azure Database for PostgreSQL |
| CI/CD | GitHub Actions |

Document Intelligence’s layout model supports structured extraction from formats including PDF and DOCX. Azure Container Apps supports containerised APIs, jobs and event-driven workloads without requiring us to manage Kubernetes infrastructure. citeturn612785search0turn612785search2

---

# 4. Production architecture

```text
                         ┌─────────────────────┐
                         │ Streamlit / React UI│
                         └──────────┬──────────┘
                                    │ HTTPS
                                    ▼
                         ┌─────────────────────┐
                         │ Azure API Management│
                         │ Optional for MVP    │
                         └──────────┬──────────┘
                                    │
                                    ▼
                     ┌───────────────────────────┐
                     │ FastAPI                   │
                     │ Azure Container Apps      │
                     └────────────┬──────────────┘
                                  │
              ┌───────────────────┼────────────────────┐
              │                   │                    │
              ▼                   ▼                    ▼
     ┌────────────────┐  ┌──────────────────┐  ┌────────────────┐
     │ Blob Storage   │  │ Document         │  │ Azure OpenAI   │
     │ Original files │  │ Intelligence     │  │ Analysis and   │
     │ Generated files│  │ Resume extraction│  │ rewriting      │
     └────────────────┘  └──────────────────┘  └────────────────┘
              │                   │                    │
              └───────────────────┼────────────────────┘
                                  ▼
                       ┌──────────────────────┐
                       │ Validation engine    │
                       │ Evidence checks      │
                       │ Hallucination checks │
                       │ Section constraints  │
                       └──────────┬───────────┘
                                  ▼
                   ┌────────────────────────────┐
                   │ PostgreSQL                 │
                   │ Scores, versions, audit log│
                   └────────────────────────────┘

       Key Vault → credentials and secrets
       Application Insights → logs, traces, latency and failures
       GitHub Actions → test, build and deploy
```

---

# 5. Internal processing pipeline

## Stage A: Resume extraction

The parser produces a canonical representation:

```json
{
  "contact_information": {},
  "professional_summary": "...",
  "skills": {
    "programming": [],
    "machine_learning": [],
    "genai": [],
    "cloud": [],
    "databases": [],
    "tools": []
  },
  "experience": [],
  "projects": [],
  "education": [],
  "certifications": []
}
```

We should use two extraction paths:

- **DOCX:** parse directly using `python-docx`, which helps preserve formatting.
- **PDF:** use PyMuPDF locally, with Azure Document Intelligence as the production extraction service.

Direct DOCX parsing is important because regenerating a Word document from unstructured PDF text often damages its layout.

## Stage B: Job-description analysis

The JD analyser will extract:

```json
{
  "job_title": "Senior Data Scientist",
  "minimum_experience_years": 5,
  "required_skills": [],
  "preferred_skills": [],
  "responsibilities": [],
  "domain_keywords": [],
  "cloud_requirements": [],
  "education_requirements": [],
  "certifications": [],
  "soft_skills": []
}
```

Structured outputs are useful here because the model can be constrained to a predefined JSON schema rather than returning unpredictable free text. citeturn612785search6turn612785search30

## Stage C: Evidence matching

Each JD requirement is compared with the complete resume, not merely its Skills section.

Example:

```json
{
  "requirement": "XGBoost",
  "status": "supported",
  "evidence": [
    {
      "section": "experience",
      "text": "Developed propensity-to-buy models using XGBoost"
    }
  ]
}
```

Possible statuses:

- `exact_match`
- `semantic_match`
- `supported_but_not_in_skills`
- `missing`
- `uncertain`

The rewriting model receives only requirements with verifiable evidence.

---

# 6. ATS scoring methodology

An “ATS score” is not a universal industry-standard score. Different applicant-tracking systems and employers use different parsing and filtering logic. Our score should therefore be described as an **explainable job-match score**, not as a guarantee of ATS selection.

Recommended scoring:

| Component | Weight |
|---|---:|
| Required skills coverage | 35% |
| Responsibilities and experience alignment | 25% |
| Role and domain alignment | 15% |
| Preferred skills coverage | 10% |
| Education and certification alignment | 5% |
| Keyword coverage | 5% |
| Resume structure and parseability | 5% |
| **Total** | **100%** |

### Additional outputs

The system should show:

- overall match score;
- mandatory-skill coverage;
- preferred-skill coverage;
- missing requirements;
- supported keywords absent from the Skills section;
- formatting risks;
- tailoring recommendations;
- score before and after tailoring.

Example:

```text
Overall job-match score: 76/100

Required skills:
8 of 10 supported

Strong matches:
Python, SQL, XGBoost, propensity modelling, AWS, RAG

Supported but underrepresented:
Model monitoring, SHAP, class-imbalance handling

Missing:
Kubernetes, Spark Streaming

Formatting:
Resume is readable, but the Skills section contains long sentences.
```

---

# 7. Controlled rewriting rules

## Professional Summary

The revised summary must:

- retain your real years of experience;
- preserve your actual domains;
- prioritise experience relevant to the JD;
- use important job terminology naturally;
- remain approximately three to five lines;
- avoid unsupported claims;
- avoid generic phrases such as “results-driven professional” unless useful.

### Example

Original:

> Data Scientist with five years of experience working on machine-learning and analytics projects.

Tailored:

> Data Scientist with five years of experience building machine-learning solutions in financial services, including propensity modelling, customer segmentation and risk analytics. Skilled in Python, SQL, XGBoost, model evaluation and explainability, with experience developing RAG-based GenAI applications and deploying cloud-based data solutions.

This rewrite would be permitted only when every claim is evidenced elsewhere in the resume.

## Skills section

The system can:

- reorder existing skills;
- group related skills;
- promote supported skills mentioned elsewhere in the resume;
- use standard technology names;
- remove irrelevant duplication;
- place JD-relevant supported skills first.

It cannot:

- insert missing skills;
- increase experience duration;
- add certifications;
- claim production experience based solely on coursework;
- convert “familiarity” into “expertise.”

---

# 8. Hallucination and safety controls

This is what will make the project genuinely production-grade.

## Evidence ledger

Every generated skill or claim must point to its resume evidence.

```json
{
  "generated_claim": "Experience building RAG applications",
  "source_section": "projects",
  "source_text": "Built a retrieval-augmented generation pipeline..."
}
```

## Deterministic skill validation

After generation:

```python
generated_skills - supported_skills
```

Any unsupported skill causes validation failure.

## Numerical validation

The system compares:

- years of experience;
- team sizes;
- revenue or business impact;
- accuracy or performance metrics;
- project dates;
- certifications.

The model cannot modify numerical claims unless the exact value exists in the source resume.

## Section-level restrictions

Only these XML or DOCX blocks may be modified:

```text
PROFESSIONAL SUMMARY
SKILLS
```

The generated document should retain hashes for all other sections. Before and after processing, we compare them to verify that Experience, Education, Projects and Certifications remain unchanged.

---

# 9. Repository structure

```text
resume-ats-reviewer/
│
├── app/
│   ├── api/
│   │   ├── routes_resume.py
│   │   └── routes_health.py
│   ├── core/
│   │   ├── config.py
│   │   ├── logging.py
│   │   └── security.py
│   ├── models/
│   │   ├── resume_schema.py
│   │   ├── job_schema.py
│   │   └── review_schema.py
│   ├── services/
│   │   ├── resume_parser.py
│   │   ├── jd_analyser.py
│   │   ├── evidence_matcher.py
│   │   ├── ats_scorer.py
│   │   ├── resume_rewriter.py
│   │   ├── claim_validator.py
│   │   └── document_generator.py
│   ├── prompts/
│   │   ├── jd_analysis.txt
│   │   ├── resume_analysis.txt
│   │   └── controlled_rewrite.txt
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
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
├── docker-compose.yml
├── requirements.txt
├── pyproject.toml
├── .env.example
└── README.md
```

---

# 10. Development phases

## Phase 1 — Local MVP

Build locally using:

- Streamlit;
- FastAPI;
- PyMuPDF;
- `python-docx`;
- Pydantic;
- an LLM API;
- local JSON files instead of a database.

Deliverables:

- upload resume;
- paste JD;
- extract sections;
- analyse JD;
- score alignment;
- rewrite Summary and Skills;
- display changes;
- download tailored DOCX.

## Phase 2 — Reliability

Add:

- evidence matching;
- unsupported-claim detection;
- deterministic skill validation;
- JSON-schema validation;
- prompt versioning;
- retries and error handling;
- unit tests;
- evaluation dataset.

## Phase 3 — Azure deployment

Deploy:

- frontend and API to Azure Container Apps;
- files to Blob Storage;
- secrets to Key Vault;
- extraction to Document Intelligence;
- model calls to Azure OpenAI;
- telemetry to Application Insights.

## Phase 4 — Production hardening

Add:

- Entra ID login;
- PostgreSQL;
- encrypted storage;
- automatic file deletion;
- rate limiting;
- audit logs;
- content filtering;
- cost tracking;
- model latency monitoring;
- blue/green deployment;
- CI/CD.

---

# 11. Evaluation framework

We will create a small test set containing:

- 10–20 job descriptions;
- several versions of your standard resume;
- manually labelled required and optional skills;
- expected evidence mappings;
- expected unsupported-skill warnings.

## Metrics

| Metric | Meaning |
|---|---|
| Requirement extraction precision | How many extracted JD requirements are correct |
| Requirement extraction recall | How many real JD requirements were captured |
| Skill grounding rate | Percentage of generated skills supported by resume evidence |
| Unsupported claim rate | Percentage of generated claims without evidence |
| Section preservation rate | Percentage of protected resume content left unchanged |
| Keyword coverage improvement | Increase in supported JD keywords |
| Human acceptance rate | Percentage of rewrites accepted without manual correction |
| Parse success rate | Percentage of resumes successfully converted into structured sections |
| End-to-end latency | Time from upload to completed tailored resume |

Our most important release criteria should be:

```text
Unsupported claim rate = 0%
Protected section preservation = 100%
```

---

# 12. First implementation milestone

We should begin with this narrowly defined version:

### Version 0.1

**Input**

- one DOCX resume;
- one pasted job description.

**Output**

- structured JD analysis;
- structured resume analysis;
- evidence-based match report;
- rewritten Professional Summary;
- reordered and tailored Skills section;
- unsupported-skill warnings;
- downloadable DOCX.

We will initially avoid:

- PDF formatting reconstruction;
- user accounts;
- database;
- multiple resume templates;
- auto-application;
- browser automation;
- LinkedIn integration.

This keeps the first milestone focused on the core intelligence rather than cloud infrastructure.

## Immediate next build step

The first code module should be the **canonical data schemas and resume parser**. Once the resume is reliably converted into structured sections, the scoring and rewriting layers become much easier to test.

For the working build, use your real standard resume plus two representative job descriptions—one close match and one partial match. That gives us an immediate way to test whether the system improves alignment without fabricating experience.