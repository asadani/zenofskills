"""The principles as structured data."""

from dataclasses import dataclass
from typing import Dict, List, Tuple

THEMES: Dict[str, str] = {
    'purpose': 'Purpose',
    'trigger': 'Trigger',
    'structure': 'Structure',
    'trust': 'Trust',
    'maintain': 'Maintain',
}


@dataclass(frozen=True)
class Principle:
    number: int
    text: str
    explanation: str
    theme: str
    do: str
    dont: str


PRINCIPLES: Tuple[Principle, ...] = (
    Principle(
        1, "A skill should hold what the model can't guess.",
        "Spend a skill's words on your procedures, conventions and context, not on what the model already knows. General advice wastes context; specifics change outcomes.",
        'purpose',
        do='"Release notes go in CHANGELOG.md under Unreleased, grouped as Added, Changed, Fixed."',
        dont='Explain what a changelog is.',
    ),
    Principle(
        2, 'One skill, one job.',
        'A skill with one coherent purpose is easier to trigger correctly, test and maintain. Split skills that do unrelated things.',
        'purpose',
        do='Separate "write release notes" from "publish a release".',
        dont='Build one "project helper" skill for everything.',
    ),
    Principle(
        3, 'Write the playbook, not the textbook.',
        'A skill should say what to do, in order, with the decisions that matter—not teach the theory behind the domain.',
        'purpose',
        do='Numbered steps, with the check to run at each one.',
        dont='Three pages of background before the first instruction.',
    ),
    Principle(
        4, 'The description is the trigger.',
        'Agents often decide whether to load a skill from its name and description alone. Say what it does and when to use it, in the words users actually say.',
        'trigger',
        do='"Create Word documents (.docx). Use when the user asks for a Word file or a .docx, or edits to one."',
        dont='"Document utilities."',
    ),
    Principle(
        5, 'Knowing when not to fire is half the skill.',
        'A skill that triggers on the wrong requests does damage. Say when not to use it, especially where a neighboring skill fits better.',
        'trigger',
        do='"Not for PDFs or spreadsheets."',
        dont='Write a description so broad it matches any file request.',
    ),
    Principle(
        6, 'Overlapping skills turn every choice into a coin toss.',
        'When two skills claim the same requests, the agent picks one more or less at random. Give each a distinct territory and settle overlaps in the descriptions.',
        'trigger',
        do='Merge two near-identical "write a blog post" skills, or split them by platform.',
        dont='Install three skills that all say "use for writing".',
    ),
    Principle(
        7, 'Short at the top, deep on demand.',
        'Keep the main file brief: what the skill is for and the core steps. Put long references, examples and data in separate files the agent opens only when needed.',
        'structure',
        do='A one-page main file that links to reference files.',
        dont='Put a 2,000-line API reference in the main file.',
    ),
    Principle(
        8, 'Make exact steps executable; leave judgment to the model.',
        'Work that must be exact and repeatable—conversion, validation, formatting—belongs in scripts the agent runs. Work that needs judgment stays in the instructions.',
        'structure',
        do='Ship a validation script and tell the agent to run it.',
        dont='Describe a 12-step file transformation in prose.',
    ),
    Principle(
        9, 'Say what good output looks like.',
        'Give the skill a target: a sample of finished output, the checks it must pass, or the criteria for done.',
        'structure',
        do='Include one finished example and a checklist it must meet.',
        dont='End the instructions with "make it good".',
    ),
    Principle(
        10, 'Review a skill before you trust it.',
        "Skills can contain instructions and scripts that run with the agent's access. Read someone else's skill before you enable it, as you would any code.",
        'trust',
        do="Read a downloaded skill's instructions and scripts before enabling it.",
        dont='Enable a popular skill unread because it has many stars.',
    ),
    Principle(
        11, "Test that it fires, and that it doesn't.",
        "Check that the skill triggers on the requests it should and stays quiet on the ones it shouldn't—then check its output.",
        'trust',
        do="Keep a list of requests that should and shouldn't trigger it, and test both.",
        dont='Test only the happy path you wrote it for.',
    ),
    Principle(
        12, 'As models improve, delete what they no longer need.',
        "Instructions that worked around a weaker model become noise for a stronger one. Revisit skills after model upgrades and cut what's no longer needed.",
        'maintain',
        do="Re-run the skill's tests on a new model and remove steps it now handles unaided.",
        dont='Keep piling up workarounds for problems the model no longer has.',
    ),
)


def by_theme(theme: str) -> List[Principle]:
    """Return the principles in one theme (purpose, trigger, structure, trust, maintain)."""
    if theme not in THEMES:
        raise ValueError("unknown theme %r; choose from %s" % (theme, ", ".join(THEMES)))
    return [p for p in PRINCIPLES if p.theme == theme]


def get(number: int) -> Principle:
    """Return a principle by its stable number."""
    for p in PRINCIPLES:
        if p.number == number:
            return p
    raise KeyError(number)
