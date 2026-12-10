from unittest.mock import Mock

import pytest

from app import engine_worker


def test_worker_launches_rq_console_script(monkeypatch):
    redis_url = "redis://redis:6379/0"
    monkeypatch.setenv("REDIS_URL", redis_url)
    thread = Mock()
    process = Mock()
    process.wait.return_value = 0
    process.poll.return_value = 0
    popen = Mock(return_value=process)

    monkeypatch.setattr(engine_worker.threading, "Thread", Mock(return_value=thread))
    monkeypatch.setattr(engine_worker.subprocess, "Popen", popen)
    monkeypatch.setattr(engine_worker.signal, "signal", Mock())

    with pytest.raises(SystemExit) as exit_info:
        engine_worker.main()

    assert exit_info.value.code == 0
    popen.assert_called_once_with(["rq", "worker", engine_worker.QUEUE, "--url", redis_url])
    thread.start.assert_called_once_with()
    thread.join.assert_called_once_with(timeout=5)
    engine_worker.STOP.clear()


def test_execute_job_uses_persistent_worker_identity(monkeypatch):
    from app import worker

    calls=[]
    monkeypatch.setattr(worker, 'run_job', lambda job_id, worker_id=None: calls.append((job_id,worker_id)) or {'status':'done'})
    monkeypatch.setattr(worker.socket, 'gethostname', lambda: 'test-host')
    monkeypatch.setattr(worker.os, 'getpid', lambda: 4242)

    result=worker.execute_job('job-1')
    assert result['status']=='done'
    assert calls==[('job-1','test-host:4242')]
