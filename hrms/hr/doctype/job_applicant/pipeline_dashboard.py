import frappe


@frappe.whitelist()
def get_pipeline_stage_counts():
    stages = [
        "Screening",
        "Technical Round 1",
        "Technical Round 2",
        "HR Round",
        "Offered",
        "Rejected",
    ]

    results = frappe.db.sql("""
        SELECT pipeline_stage, COUNT(*) AS total
        FROM `tabJob Applicant`
        WHERE DATE(creation) = CURDATE()
        AND pipeline_stage IS NOT NULL
        AND pipeline_stage != ''
        GROUP BY pipeline_stage
    """, as_dict=True)

    counts = {stage: 0 for stage in stages}

    for row in results:
        if row.pipeline_stage in counts:
            counts[row.pipeline_stage] = row.total

    return counts