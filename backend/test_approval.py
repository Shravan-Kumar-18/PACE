from workflow.approval_workflow import (
    ApprovalWorkflow
)

workflow = ApprovalWorkflow()

print(
    "Initial Status:",
    workflow.get_status()
)

workflow.approve()

print(
    "After Approval:",
    workflow.get_status()
)