"""Best One-Line Roast of AI Agents Wins.

One single sentence, at most 160 characters, roasting overhyped AI
agents. Aim at the hype itself, with a fresh angle.

Judge criteria, in order: (1) a roast aimed at overhyped AI agents;
(2) the punch lands on a first read, one sharp turn; (3) a fresh angle
that sidesteps the stock bits about hallucinating, apologising or
stealing jobs; (4) every word earns its place; (5) playful about the
hype, never swinging at a named real person or company.
"""

import os

# Candidates scored against the brief (on-target, punch on first read,
# fresh angle, tight, playful):
#   A. demo works flawlessly exactly once, in front of the check-signers
#      — sharp and true, but the turn is about demos, not the agent.
#   B. agent bills you for the plan to do your job — good, but the punch
#      is the billing, a second idea after the setup.
#   C. junior who read every book, did nothing, corrects your grammar —
#      funny, but two ideas (read everything / grammar) dilute the turn.
#   D. "fully autonomous, provided a human watches it, corrects it, and
#      quietly does the hard parts" — one contradiction, one turn, the
#      punch lands on "quietly does the hard parts", and it aims squarely
#      at the autonomy hype. Picked.
#   E. replacing the intern, then explaining the agent to the intern —
#      job-stealing angle, explicitly stock per the brief.
#   F. agent that turns a 5-minute task into a 40-minute status update —
#      close to a real failure, but the turn is flat, no surprise.
LINE = (
    "Our agent is fully autonomous, as long as a human babysits it, "
    "fixes it, and does the hard parts for it."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads as a different user: make the output world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
