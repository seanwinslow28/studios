"""The job folder maker."""
from conftest import run


def test_new_production_makes_a_lean_job_folder(tmp_path):
    job = tmp_path / "launch-film"
    run("new_production.py", job)
    assert sorted(p.name for p in job.iterdir()) == sorted(
        [".gitignore", "requirements-venv.txt", "references", "assets", "motion-experiments", "edits", "sound"])
    assert "*.mp4" in (job / ".gitignore").read_text().splitlines()
    assert not list(job.glob("*.md")), "no record files"


def test_new_production_refuses_a_folder_with_files(tmp_path):
    (tmp_path / "keep.txt").write_text("mine")
    r = run("new_production.py", tmp_path, check=False)
    assert r.returncode != 0 and "already has files" in r.stderr
