# GenLayer Job Approval Intelligent Contract

A simple GenLayer Intelligent Contract that manages a job approval workflow.

## Features

* Create jobs
* Submit GitHub repository URLs
* Store submission status on-chain
* Approve or reject submissions
* Experimental AI-powered evaluation using:

  * `gl.nondet.exec_prompt()`
  * `gl.eq_principle.prompt_comparative()`

## Workflow

OPEN

↓

SUBMITTED

↓

APPROVED / REJECTED

## Contract Functions

### create_job(job_id)

Creates a new job.

### submit_work(job_id, github_url)

Stores a GitHub repository submission.

### get_status(job_id)

Returns current job status.

### get_submission(job_id)

Returns submitted repository URL.

### approve_job(job_id)

Marks submission as approved.

### reject_job(job_id)

Marks submission as rejected.

### evaluate_submission(job_id)

Experimental AI-based evaluation using GenLayer validator consensus.

## Network

Tested on GenLayer Bradbury Testnet.
