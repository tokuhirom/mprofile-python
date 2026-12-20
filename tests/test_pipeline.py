import json
import subprocess
import sys

DUMP = "\n".join(
    json.dumps(rows)
    for rows in [
        [
            {"Command": "Query", "Info": "SELECT * FROM user WHERE id=1"},
            {"Command": "Query", "Info": "UPDATE item SET n=n+1 WHERE id=10"},
        ],
        [{"Command": "Query", "Info": "SELECT * FROM user WHERE id=2"}],
        [],
        [{"Command": "Query", "Info": None}],
    ]
)


def run(module, stdin):
    return subprocess.run(
        [sys.executable, "-m", module],
        input=stdin,
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def test_mpfilter_then_mpreport():
    filtered = run("mprofile.mpfilter", DUMP + "\n")
    report = run("mprofile.mpreport", filtered)
    assert report.splitlines() == [
        "50.000:SELECT * FROM user WHERE id=?",
        "25.000:UPDATE item SET n=n+? WHERE id=?",
    ]
