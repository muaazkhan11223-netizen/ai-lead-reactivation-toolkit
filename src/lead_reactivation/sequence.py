"""Turn one dormant lead into a short, reviewable follow-up plan.

The toolkit never sends anything. It drafts steps a human checks first,
and every draft carries a plain opt-out line.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Lead:
    name: str
    email: str
    last_service: str
    months_dormant: int


@dataclass(frozen=True)
class Step:
    day: int
    subject: str
    body: str


def _first_name(name: str) -> str:
    return name.strip().split()[0] if name.strip() else "there"


def build_sequence(lead: Lead, business_name: str) -> list[Step]:
    """Return three follow-up steps: day 0, day 3 and day 7."""
    first = _first_name(lead.name)
    opt_out = "Reply STOP and I won't message again."
    return [
        Step(
            day=0,
            subject=f"Quick check-in, {first}",
            body=(
                f"Hi {first}, it's {business_name}. You looked at "
                f"{lead.last_service} with us about {lead.months_dormant} "
                f"months ago — is it still on your list? Happy to pick it "
                f"back up if the timing is better now. {opt_out}"
            ),
        ),
        Step(
            day=3,
            subject=f"One idea for your {lead.last_service}",
            body=(
                f"Hi {first}, one small idea since we last spoke: most "
                f"people get the fastest win from fixing the follow-up "
                f"step first, before spending on anything new. Want me to "
                f"show you what that would look like for you? {opt_out}"
            ),
        ),
        Step(
            day=7,
            subject="Should I close your file?",
            body=(
                f"Hi {first}, I'll close your file after this so I'm not "
                f"bothering you. If {lead.last_service} comes back up, "
                f"just reply to this thread and we'll restart from where "
                f"we left off. {opt_out}"
            ),
        ),
    ]
