"""
Sample HR Documents for Testing

These documents simulate various HR records that the processor should handle.
"""

SAMPLE_DOCUMENTS = [
    # Offer letters
    """
    OFFER LETTER

    Date: 2024-01-10

    Dear John Smith,

    We are pleased to offer you the position of Software Engineer in our
    Engineering department. Your annual salary will be $150,000, with a
    start date of 2024-01-15.

    Please sign and return this letter by 2024-01-12.

    Best regards,
    HR Team
    """,

    """
    OFFER LETTER

    Date: 2024-01-18

    Dear Jane Doe,

    We are excited to extend an offer for the Product Manager role in
    our Product department. The compensation package includes a base
    salary of $140,000 annually.

    Your start date will be 2024-02-01.

    Welcome to the team!
    HR Department
    """,

    """
    OFFER OF EMPLOYMENT

    To: Sarah Chen
    Position: Data Scientist
    Department: Engineering
    Salary: $145,000/year
    Start Date: 2024-01-20

    This offer is contingent upon successful completion of background check.
    """,

    # Promotion letter
    """
    PROMOTION NOTICE

    Employee: Marcus Johnson
    Current Title: Software Engineer
    New Title: Senior Software Engineer
    Department: Engineering
    Effective Date: 2024-02-01
    New Salary: $160,000

    Congratulations on your well-deserved promotion!
    """,

    # Another offer
    """
    OFFER LETTER

    Candidate: Emily Rodriguez
    Role: UX Designer
    Department: Product
    Annual Compensation: $120,000
    Start: 2024-03-01

    We look forward to having you join our design team.
    """,
]

# Larger batch for stress testing
LARGE_BATCH = SAMPLE_DOCUMENTS * 10  # 50 documents
