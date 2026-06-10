# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *

class JobApproval(gl.Contract):

    name: str
    jobs: TreeMap[str, str]

    def __init__(self):
        self.name = "JobApproval"
        self.jobs = TreeMap()

    @gl.public.view
    def get_name(self) -> str:
        return self.name

    @gl.public.write
    def create_job(self, job_id: str):
        self.jobs[job_id] = "OPEN"

    @gl.public.view
    def get_status(self, job_id: str) -> str:
        return self.jobs.get(job_id, "NOT_FOUND")

    @gl.public.write
    def submit_work(
        self,
        job_id: str,
        github_url: str
    ):
        self.jobs[job_id + "_submission"] = github_url
        self.jobs[job_id] = "SUBMITTED"

    @gl.public.view
    def get_submission(
        self,
        job_id: str
    ) -> str:
        return self.jobs.get(
            job_id + "_submission",
            ""
        )

    @gl.public.write
    def approve_job(
        self,
        job_id: str
    ):
        self.jobs[job_id] = "APPROVED"

    @gl.public.write
    def reject_job(
        self,
        job_id: str
    ):
        self.jobs[job_id] = "REJECTED"

    @gl.public.write
    def evaluate_submission(
        self,
        job_id: str
    ):
        submission = self.jobs.get(
            job_id + "_submission",
            ""
        )

        if submission == "":
            self.jobs[job_id] = "REJECTED"
            return

        prompt = f"""
Evaluate this GitHub repository URL:

{submission}

Reply with exactly one word:

APPROVED

or

REJECTED
"""

        def call_llm():
            response = gl.nondet.exec_prompt(prompt)
            return response.strip()

        decision = gl.eq_principle.prompt_comparative(
            call_llm,
            principle="""
Response must be either APPROVED or REJECTED.
Validators should agree on the same decision.
"""
        )

        if "APPROVED" in decision.upper():
            self.jobs[job_id] = "APPROVED"
        else:
            self.jobs[job_id] = "REJECTED"
