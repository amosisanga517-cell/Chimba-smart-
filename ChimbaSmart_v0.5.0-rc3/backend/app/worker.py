"""Durable RQ worker entry point."""
import os
import socket
from .main import run_job


def execute_job(job_id: str) -> dict:
    worker_id = f"{socket.gethostname()}:{os.getpid()}"
    return run_job(job_id, worker_id=worker_id)
