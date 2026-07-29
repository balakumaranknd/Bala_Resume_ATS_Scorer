""" Pydantic models representing a structured resume. """

from pydantic import BaseModel, Field

class ContactInformation(BaseModel):
    """ Basic Contact Details from a Reusme. """

    full_name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin: str = ""
    github: str = ""

class SkillCategory(BaseModel):
    """ A named group of related skills."""

    category_name: str
    skills: list[str] = Field(default_factory=list)

class ExperienceItem(BaseModel):
    """ A single professional experience entry. """
    company: str
    job_title: str
    start_date: str = ""
    end_date: str = ""
    location: str = ""
    responsibilities: list[str] = Field(default_factory=list)

class EducationItem(BaseModel):
    """A single education entry."""

    institution: str
    qualification: str
    field_of_study: str = ""
    start_date: str = ""
    end_date: str = ""

class ProjectItem(BaseModel):
    """A project described in the resume."""

    project_name: str
    description: str = ""
    technologies: list[str] = Field(default_factory=list)

class CertificationItem(BaseModel):
    """A professional certification."""

    certification_name: str
    issuing_organization: str = ""
    issue_date: str = ""

class Resume(BaseModel):
    """Canonical structured representation of a resume."""

    contact_information: ContactInformation
    professional_summary: str = ""
    skills: list[SkillCategory] = Field(default_factory=list)
    experience: list[ExperienceItem] = Field(default_factory=list)
    projects: list[ProjectItem] = Field(default_factory=list)
    education: list[EducationItem] = Field(default_factory=list)
    certifications: list[CertificationItem] = Field(default_factory=list)