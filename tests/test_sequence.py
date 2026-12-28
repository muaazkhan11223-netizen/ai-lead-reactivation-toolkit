import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from lead_reactivation import Lead, build_sequence  # noqa: E402


def test_three_steps_on_days_0_3_7():
    lead = Lead("Sarah Chen", "sarah@example.com", "website redesign", 8)
    steps = build_sequence(lead, "Soopabox")
    assert [step.day for step in steps] == [0, 3, 7]


def test_every_step_has_opt_out_and_first_name():
    lead = Lead("Daniel Okafor", "daniel@example.com", "automation", 5)
    for step in build_sequence(lead, "Soopabox"):
        assert "STOP" in step.body
        assert "Daniel" in step.body or "Daniel" in step.subject
