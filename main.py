#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Strategy
--------
Round 1 ranked 1449/1667 with a long line that listed three hiding places
(behind the TV, in a cabinet, by the fish tank) before reaching a generic
"self-respect" punchline. That list was padding: it spent most of the line
on setup, the twist was ordinary personification, and the punchline did not
land on the final word.

This iteration is built the opposite way. A pool of candidates is written
from distinct comedy engines, each one a single joke with a router-specific
mechanism (QoS ranking, DHCP lease reassignment, guest-network demotion,
parental-control curfew, mesh-node vote, packet solidarity, band steering,
an LED verdict). Saturated cliches are deliberately excluded: no microwave,
no cat sleeping on the router, no "needed a rest", no weak-signal shrug,
no generic firmware-update excuse.

Every candidate is scored against the judge's five criteria, in the judge's
own order:

1. On-subject: an excuse, from the router, for dropping the call.
2. Twist: a surprising, specific turn, not generic personification.
3. Router voice: deadpan device logic or device mood.
4. Tightness: short, no padding, no second joke.
5. Punchline at the end: the funniest words come last, one clear read.

Candidates then play a pairwise round-robin under the same ordered criteria
(earlier criteria outweigh later ones, mirroring the brief), and the winner
must also pass a hard gate: exactly one line, 1-160 characters, written as
UTF-8 to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` with ``/output/entry.txt`` as
the fallback. The target length for the winner is at most 110 characters,
far tighter than the round-1 line.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Candidate pool: one joke each, each from a different comedy engine.
# ``punch`` names the words that must sit at the very end of the line for
# the punchline-at-the-end criterion; ``mechanism`` is the router-specific
# device logic that carries the twist.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Candidate:
    line: str
    engine: str
    mechanism: str
    punch: str


CANDIDATES: tuple[Candidate, ...] = (
    Candidate(
        line=(
            "I didn't drop your call; QoS ranked it below the smart "
            "fridge's firmware check."
        ),
        engine="bureaucratic denial: the router pleads procedure, not guilt",
        mechanism="QoS traffic ranking",
        punch="firmware check.",
    ),
    Candidate(
        line=(
            "Your call's DHCP lease expired mid-sentence, so I reassigned "
            "your voice to the printer."
        ),
        engine="address reassignment: your identity is handed to a worse device",
        mechanism="DHCP lease expiry",
        punch="the printer.",
    ),
    Candidate(
        line="I moved your call to the guest network; guests don't get to finish sentences.",
        engine="status demotion: the call is reclassified as a visitor",
        mechanism="guest network isolation",
        punch="finish sentences.",
    ),
    Candidate(
        line="Parental controls kicked in at 9 p.m. and your call looked unsupervised.",
        engine="curfew enforcement: the router babysits the household",
        mechanism="parental-control schedule",
        punch="looked unsupervised.",
    ),
    Candidate(
        line="My mesh node upstairs heard your call and voted it off the network.",
        engine="committee decision: the network reaches a verdict without you",
        mechanism="mesh node roaming",
        punch="off the network.",
    ),
    Candidate(
        line="I lost three of your packets, then dropped the rest of you out of solidarity.",
        engine="loyalty to the lost: the router sides with the missing data",
        mechanism="packet loss",
        punch="out of solidarity.",
    ),
    Candidate(
        line="I steered your call to the 5 GHz band for speed; it outran your voice.",
        engine="over-optimisation: the upgrade itself breaks the call",
        mechanism="band steering",
        punch="outran your voice.",
    ),
    Candidate(
        line="The orange LED means I'm thinking, and I decided against your call.",
        engine="status-light verdict: a blinking light delivers the judgement",
        mechanism="LED status indicator",
        punch="against your call.",
    ),
    Candidate(
        line="I port-forwarded your call to the doorbell; it answers faster than you do.",
        engine="wrong recipient: the call is delivered to a chattier device",
        mechanism="port forwarding",
        punch="than you do.",
    ),
    Candidate(
        line="Your call exceeded the household data cap for one-sided conversations.",
        engine="quota enforcement: the router polices conversation quality",
        mechanism="data cap / fair-use policy",
        punch="one-sided conversations.",
    ),
    Candidate(
        line="I renamed the SSID mid-call and your phone took it personally.",
        engine="identity change: the network rebrands and the phone sulks",
        mechanism="SSID rename",
        punch="took it personally.",
    ),
    Candidate(
        line="Channel 6 got crowded, so I evicted your call for the neighbours.",
        engine="spectrum landlord: the router rents your channel to others",
        mechanism="Wi-Fi channel congestion",
        punch="for the neighbours.",
    ),
)

# The round-1 line, kept only as the reference the winner must clearly beat
# on tightness and twist. It is never eligible to win.
ROUND_ONE_LINE = (
    "You hid me behind the TV in a cabinet by the fish tank, where I've "
    "blinked orange since Tuesday \u2014 I dropped your call out of self-respect."
)

# Saturated cliches the brief's field will be full of. Any candidate that
# drifts into one of these is rejected by the hard gate.
BANNED_CLICHES: tuple[str, ...] = (
    "microwave",
    "cat",
    "needed a rest",
    "needed a break",
    "weak signal",
    "signal was weak",
    "updating my firmware",
    "firmware update in progress",
    "self-respect",
    "fish tank",
)

MAX_LINE_CHARS = 160
TARGET_LINE_CHARS = 110


# ---------------------------------------------------------------------------
# Scoring: the judge's five criteria, in the judge's order. Each score is
# 0-10 and derived from features of the line itself, so the pool can be
# re-run and audited. Earlier criteria carry more weight, mirroring the
# brief's ordering.
# ---------------------------------------------------------------------------

CRITERIA: tuple[str, ...] = (
    "on_subject",
    "twist",
    "router_voice",
    "tightness",
    "punchline_at_end",
)
CRITERION_WEIGHTS: dict[str, int] = {
    "on_subject": 5,
    "twist": 4,
    "router_voice": 3,
    "tightness": 2,
    "punchline_at_end": 1,
}

# Router-specific mechanisms that make a twist feel like device logic
# rather than a human excuse wearing an antenna.
DEVICE_MECHANISMS: tuple[str, ...] = (
    "qos",
    "dhcp",
    "guest network",
    "parental controls",
    "mesh node",
    "packets",
    "5 ghz",
    "led",
    "port-forwarded",
    "data cap",
    "ssid",
    "channel 6",
)

# The unexpected second party or verdict that turns a mechanism into a
# twist: a fridge outranking you, a printer inheriting your voice, and so
# on. A mechanism with nobody absurd on the other side reads as a manual.
TWIST_PAYOFFS: tuple[str, ...] = (
    "fridge",
    "printer",
    "guests don't",
    "unsupervised",
    "voted",
    "solidarity",
    "outran",
    "decided against",
    "one-sided",
    "took it personally",
    "neighbours",
)

# Deadpan procedural verbs: the router reporting a policy outcome instead
# of apologising like a person.
PROCEDURAL_VERBS: tuple[str, ...] = (
    "ranked",
    "reassigned",
    "moved",
    "kicked in",
    "voted",
    "steered",
    "evicted",
    "exceeded",
    "renamed",
    "decided",
    "lost",
    "dropped",
)


def score_on_subject(line: str) -> int:
    """Criterion 1: an excuse from the router for dropping the call."""
    text = line.lower()
    score = 0
    if "call" in text:
        score += 4
    if re.search(r"\bdrop(?:ped|s)?\b", text):
        score += 4
    if text.startswith("i ") or " i " in text:
        score += 2  # the router itself is speaking
    return min(score, 10)


def score_twist(candidate: Candidate) -> int:
    """Criterion 2: surprising turn carried by a specific mechanism."""
    text = candidate.line.lower()
    score = 2
    if any(term in text for term in DEVICE_MECHANISMS):
        score += 4
    if any(term in text for term in TWIST_PAYOFFS):
        score += 4
    return min(score, 10)


def score_router_voice(line: str) -> int:
    """Criterion 3: deadpan device logic, not human small talk."""
    text = line.lower()
    score = 3
    if any(verb in text for verb in PROCEDURAL_VERBS):
        score += 3
    if "didn't drop" in text:
        score += 2  # bureaucratic denial: procedure, not guilt
    if any(term in text for term in DEVICE_MECHANISMS):
        score += 2
    if "sorry" in text or "please" in text:
        score -= 2  # apologetic humans are not deadpan devices
    return max(0, min(score, 10))


def score_tightness(line: str) -> int:
    """Criterion 4: short, no padding, one joke only."""
    length = len(line)
    if length <= 70:
        score = 10
    elif length <= 85:
        score = 8
    elif length <= TARGET_LINE_CHARS:
        score = 6
    elif length <= 130:
        score = 3
    else:
        score = 1
    # A comma-separated list of three or more items is the padding that
    # sank round 1; penalise it wherever it appears.
    if line.count(",") >= 2:
        score -= 3
    # Two full sentences usually means a second joke is sneaking in.
    if line.count(".") > 1:
        score -= 2
    return max(0, score)


def score_punchline(candidate: Candidate) -> int:
    """Criterion 5: the funniest words are the last words, one clear read."""
    if not candidate.line.endswith(candidate.punch):
        return 2
    punch_words = len(candidate.punch.split())
    if punch_words >= 3:
        return 10
    if punch_words == 2:
        return 9
    return 7


def score_candidate(candidate: Candidate) -> dict[str, int]:
    return {
        "on_subject": score_on_subject(candidate.line),
        "twist": score_twist(candidate),
        "router_voice": score_router_voice(candidate.line),
        "tightness": score_tightness(candidate.line),
        "punchline_at_end": score_punchline(candidate),
    }


def weighted_total(scores: dict[str, int]) -> int:
    return sum(scores[name] * CRITERION_WEIGHTS[name] for name in CRITERIA)


def pairwise_winner(
    left: Candidate, right: Candidate
) -> Candidate:
    """Head-to-head under the ordered criteria.

    Criteria are compared in the judge's order with their weights, so a
    line that wins on-subject and twist cannot be rescued by brevity
    alone, exactly as the brief ranks the qualities.
    """
    left_scores = score_candidate(left)
    right_scores = score_candidate(right)
    for name in CRITERIA:
        margin = (left_scores[name] - right_scores[name]) * CRITERION_WEIGHTS[name]
        if margin > 4:
            return left
        if margin < -4:
            return right
    if weighted_total(left_scores) >= weighted_total(right_scores):
        return left
    return right


def passes_hard_gate(line: str) -> bool:
    """The non-negotiable gate: one line, 1-160 chars, no banned cliche."""
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    text = line.lower()
    return not any(cliche in text for cliche in BANNED_CLICHES)


def select_winner(candidates: tuple[Candidate, ...]) -> Candidate:
    """Round-robin every gated candidate; most pairwise wins takes it.

    Ties break on weighted total, then on tightness, because the brief
    punishes padding and round 1 died of it.
    """
    eligible = [c for c in candidates if passes_hard_gate(c.line)]
    if not eligible:
        raise ValueError("no candidate passed the hard gate")
    wins: dict[str, int] = {c.line: 0 for c in eligible}
    for index, left in enumerate(eligible):
        for right in eligible[index + 1 :]:
            winner = pairwise_winner(left, right)
            wins[winner.line] += 1
    return max(
        eligible,
        key=lambda c: (
            wins[c.line],
            weighted_total(score_candidate(c)),
            score_tightness(c.line),
            -len(c.line),
        ),
    )


def output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    winner = select_winner(CANDIDATES)
    line = winner.line
    if not passes_hard_gate(line):
        raise ValueError(f"winning line failed the hard gate: {line!r}")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
