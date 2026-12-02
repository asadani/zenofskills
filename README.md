# zenofskills

[![CI](https://github.com/asadani/zenofskills/actions/workflows/ci.yml/badge.svg)](https://github.com/asadani/zenofskills/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/zenofskills)](https://pypi.org/project/zenofskills/)

### The Zen of Skills: principles for writing agent skills: packaged instructions, scripts and resources an agent loads on demand.

A skill is know-how an agent picks up when a task calls for it. These principles cover what to put in a skill, how it gets triggered, how to structure it, and how to trust and maintain it.

`import this` gave Python a shared mindset. `import zenofskills` does the same for this corner of AI engineering: 12 short principles you can remember, cite by number and argue about.

```bash
pip install zenofskills         # or: uv pip install zenofskills / uv add zenofskills
uvx zenofskills --random        # run the CLI without installing (uv)
```

```python
>>> import zenofskills
The Zen of Skills, by Anuj Sadani

1. A skill should hold what the model can't guess.
2. One skill, one job.
...
```

---

## The principles

Numbers are stable across releases, so "see principle 3" in a review always means the same thing.

### Purpose
1. A skill should hold what the model can't guess.
2. One skill, one job.
3. Write the playbook, not the textbook.

### Trigger
4. The description is the trigger.
5. Knowing when not to fire is half the skill.
6. Overlapping skills turn every choice into a coin toss.

### Structure
7. Short at the top, deep on demand.
8. Make exact steps executable; leave judgment to the model.
9. Say what good output looks like.

### Trust
10. Review a skill before you trust it.
11. Test that it fires, and that it doesn't.

### Maintain
12. As models improve, delete what they no longer need.

Every principle comes with an explanation and a concrete do/don't example: `zenofskills --examples`.

---

## Usage

### On import

```python
import zenofskills               # prints the principles
from zenofskills import verbose  # prints them with explanations
```

Set `ZENOFSKILLS_QUIET=1` to import without printing.

### Command line

```bash
zenofskills               # the principles
zenofskills --verbose     # with explanations
zenofskills --examples    # with a do/don't example for each
zenofskills --themes      # grouped by theme
zenofskills -n 3          # one principle in full
zenofskills --random      # one at random: a daily reminder for your shell profile
zenofskills --checklist   # Markdown checklist for PRs and agent instructions
zenofskills --json        # machine-readable
```

`python -m zenofskills` works the same way.

### As data

```python
import os; os.environ["ZENOFSKILLS_QUIET"] = "1"
import zenofskills

zenofskills.get(3).text            # "Write the playbook, not the textbook."
zenofskills.by_theme("purpose")    # list of Principle objects
[p.text for p in zenofskills.PRINCIPLES]
```

---

## Putting it into your workflow

A slogan is not a process. The principles help most where decisions are made:

- **Pull requests.** Paste `zenofskills --checklist` into `.github/pull_request_template.md`. Reviewers can then point to a principle by number.
- **Coding agents.** Add the checklist (or `zenofskills --themes`) to `AGENTS.md`, `CLAUDE.md` or your editor's rules file, so your agent works by the same standard you review by.
- **Onboarding.** `zenofskills --examples` is a short read for anyone new to the team's approach.

---

## What this is, and isn't

- It **is** a compact, opinionated philosophy and a shared vocabulary for teams.
- It **isn't** a linter, a framework or a replacement for engineering judgment.
- It's **vendor-neutral**: no principle depends on a particular model, framework or vendor.

---

## Contributing

The principles should evolve through discussion, not by decree. Propose a new principle, a rewording or a better example by opening an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
