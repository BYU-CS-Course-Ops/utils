import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "docker_updates"))

from build_dockers import collect_docker_files


def test_a_deleted_build_script_is_not_built(tmp_path):
    project = tmp_path / "project-a"
    project.mkdir()
    kept = project / "build_kept_docker.sh"
    kept.write_text("echo kept\n")

    # The push changed both scripts and deleted one of them.
    files = "project-a/build_kept_docker.sh project-a/build_deleted_docker.sh"

    assert collect_docker_files(files, tmp_path) == {kept.resolve()}
