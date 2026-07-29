"""Basic checks for the Resume Pydantic model."""

import pytest
from pydantic import ValidationError

from app.models import (
    ContactInformation,
    ExperienceItem,
    Resume,
    SkillCategory,
)


def test_create_resume() -> None:
    """Verify that a valid Resume object can be created."""

    resume = Resume(
        contact_information=ContactInformation(
            full_name="Balakumaran K",
            email="balakumaran@example.com",
            phone="9999999999",
            location="Chennai",
        ),
        professional_summary=(
            "Data Scientist with experience in machine learning and analytics."
        ),
        skills=[
            SkillCategory(
                category_name="Programming",
                skills=["Python", "SQL"],
            ),
            SkillCategory(
                category_name="Machine Learning",
                skills=["XGBoost", "Scikit-learn"],
            ),
        ],
        experience=[
            ExperienceItem(
                company="Example Company",
                job_title="Data Scientist",
                start_date="2021",
                end_date="Present",
                responsibilities=[
                    "Built machine learning models.",
                    "Performed customer analytics.",
                ],
            )
        ],
    )

    assert resume.contact_information.full_name == "Balakumaran K"
    assert resume.skills[0].skills == ["Python", "SQL"]
    assert resume.experience[0].job_title == "Data Scientist"

# def test_resume_requires_contact_information() -> None:
#     """Verify that contact information is mandatory."""

#     with pytest.raises(ValidationError):
#         Resume()

#         def test_intentional_failure() -> None:
#     """Demonstrate what a failed test looks like."""

#     assert 2 + 2 == 5