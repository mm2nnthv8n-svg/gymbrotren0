# -*- coding: utf-8 -*-
import copy
from reportlab.lib.units import inch
from reportlab.platypus import Spacer, PageBreak, NextPageTemplate, Table, KeepTogether
from brand import (BrandDoc, cover_flowables, toc_flowables, disclaimer_block,
                    std_table, P, section_rule, styles, ACCENT, CHARCOAL, WHITE, STEEL)

OUT = "/home/claude/gymbro/pdfs"


def exercise_table(exercises):
    header = [P("Exercise", "CellHead"), P("Sets", "CellHead"), P("Reps", "CellHead"),
              P("Rest", "CellHead"), P("Coaching cue", "CellHead")]
    rows = [header]
    for ex in exercises:
        rows.append([
            P(ex["name"], "CellBold"),
            P(ex["sets"], "Cell"),
            P(ex["reps"], "Cell"),
            P(ex["rest"], "Cell"),
            P(ex.get("notes", ""), "Cell"),
        ])
    return std_table(rows, [1.7 * inch, 0.55 * inch, 0.7 * inch, 0.75 * inch, 1.95 * inch])


def sub_table(exercises):
    header = [P("If you can't do…", "CellHead"), P("Try instead", "CellHead")]
    rows = [header]
    for ex in exercises:
        if ex.get("sub"):
            rows.append([P(ex["name"], "Cell"), P(ex["sub"], "Cell")])
    if len(rows) == 1:
        return None
    return std_table(rows, [2.8 * inch, 2.85 * inch])


def build_program(p):
    doc = BrandDoc(f"{OUT}/{p['id']}.pdf", doc_title=p["title"].replace("\n", " "))
    story = []

    # Cover
    story += cover_flowables(
        kicker=f"{p['level']} · {p['days_per_week']}-Day Split",
        title=p["title"],
        subtitle=p["subtitle"],
        meta_lines=[p["length"], p["equipment"]],
    )
    story.append(NextPageTemplate("Body"))
    story.append(PageBreak())

    # Disclaimer
    story += disclaimer_block()

    # TOC
    toc_entries = ["Program Overview & Weekly Schedule", "Warm-Up Guidance", "How to Progress",
                   "How to Track Your Progress"]
    toc_entries += [d["name"] for d in p["days"]]
    toc_entries.append("Blank Progress Log")
    story += toc_flowables(toc_entries)
    story.append(PageBreak())

    # Overview
    story.append(P("Program Overview", "H1"))
    story.append(P(p["overview"], "Body"))
    story.append(Spacer(1, 6))
    overview_rows = [
        [P("Level", "CellHead"), P("Length", "CellHead"), P("Frequency", "CellHead"), P("Equipment", "CellHead")],
        [P(p["level"], "Cell"), P(p["length"], "Cell"), P(f"{p['days_per_week']} days / week", "Cell"), P(p["equipment"], "Cell")],
    ]
    story.append(std_table(overview_rows, [1.1 * inch, 1.3 * inch, 1.5 * inch, 1.85 * inch]))
    story.append(Spacer(1, 14))
    story.append(P("Weekly Schedule", "H2"))
    sched_rows = [[P("Day", "CellHead"), P("Focus", "CellHead")]]
    for day, focus in p["schedule"]:
        sched_rows.append([P(day, "CellBold"), P(focus, "Cell")])
    story.append(std_table(sched_rows, [1.6 * inch, 4.15 * inch]))
    story.append(PageBreak())

    # Warm-up
    story.append(P("Warm-Up Guidance", "H1"))
    story.append(P("Spend 8–12 minutes preparing your body before every session. A good warm-up "
                    "raises your heart rate, primes the specific joints and muscles you're about to "
                    "train, and gives you a couple of light sets to rehearse the movement pattern before "
                    "you load it up.", "Body"))
    for step in p["warmup"]:
        story.append(P(f"•  {step}", "Body"))
    story.append(Spacer(1, 8))
    story.append(P("On your main lifts, add 1–2 progressively heavier warm-up sets (around 50% and "
                    "75% of your working weight) before your first working set. These don't count "
                    "toward your working sets.", "Body"))
    story.append(PageBreak())

    # Progression
    story.append(P("How to Progress", "H1"))
    story.append(P(p["progression"], "Body"))
    story.append(PageBreak())

    # Tracking
    story.append(P("How to Track Your Progress", "H1"))
    story.append(P(p["tracking"], "Body"))
    story.append(Spacer(1, 6))
    story.append(P("Each week, aim to beat one number from the week before: a rep, a small amount "
                    "of weight, or an extra set completed with good form. Small, consistent wins compound.", "Body"))
    story.append(PageBreak())

    # Days
    for d in p["days"]:
        story.append(P(d["name"], "H1"))
        if d.get("intro"):
            story.append(P(d["intro"], "Body"))
        story.append(exercise_table(d["exercises"]))
        st = sub_table(d["exercises"])
        if st:
            story.append(Spacer(1, 12))
            story.append(P("Exercise Substitutions", "H3"))
            story.append(st)
        story.append(PageBreak())

    # Blank tracker
    story.append(P("Blank Progress Log", "H1"))
    story.append(P("Photocopy this page or rebuild it in a notes app — log your top set each session "
                    "so you can see your progression at a glance.", "Body"))
    story.append(Spacer(1, 8))
    tracker_header = [P("Date", "CellHead"), P("Exercise", "CellHead"), P("Weight", "CellHead"),
                       P("Reps", "CellHead"), P("How it felt (1-10)", "CellHead")]
    rows = [tracker_header] + [["", "", "", "", ""] for _ in range(16)]
    story.append(std_table(rows, [0.85 * inch, 1.75 * inch, 0.8 * inch, 0.7 * inch, 1.55 * inch], zebra=True))

    doc.build(story)
    print("built", p["id"])


# ---------------------------------------------------------------------------
# PROGRAM 1 — Beginner 3-Day Full Body
# ---------------------------------------------------------------------------
beginner_3day = {
    "id": "beginner-3day-foundations",
    "title": "Beginner 3-Day\nFoundations",
    "subtitle": "A simple, full-body strength program to build a base of muscle, technique, and confidence in the gym.",
    "level": "Beginner",
    "length": "8 weeks",
    "days_per_week": 3,
    "equipment": "Full gym (barbell, dumbbells, machines)",
    "overview": (
        "This program is built for someone in their first year of consistent training. You'll train your "
        "whole body three times a week on non-consecutive days (for example Monday / Wednesday / Friday), "
        "which gives you enough frequency to practice each movement pattern often, plus a full rest day "
        "between sessions to recover. The focus is on learning the big compound lifts, building a strength "
        "base, and forming a consistent habit — not on chasing fatigue."
    ),
    "schedule": [
        ("Monday", "Full Body A — squat, push, pull, core"),
        ("Tuesday", "Rest or light walking / mobility"),
        ("Wednesday", "Full Body B — hinge, push, pull, core"),
        ("Thursday", "Rest"),
        ("Friday", "Full Body C — squat, push, pull, core"),
        ("Saturday / Sunday", "Rest or optional light cardio"),
    ],
    "warmup": [
        "3–5 minutes of light cardio (bike, incline walk, or rowing) to raise your heart rate.",
        "Bodyweight hip circles, leg swings, and shoulder rolls, 10 reps each direction.",
        "5 slow bodyweight squats and 5 slow push-ups to wake up the movement pattern.",
    ],
    "progression": (
        "For your first 2–3 sessions on each lift, focus entirely on technique with a weight that feels "
        "comfortable for all prescribed reps. From there, use 'double progression': once you can complete "
        "every set at the top of the rep range with good form, add a small amount of weight next session "
        "(2.5–5 lb / 1–2.5 kg on upper-body lifts, 5–10 lb / 2.5–5 kg on lower-body lifts) and drop back to "
        "the bottom of the rep range. If a lift stalls for 2–3 sessions in a row, take that exercise's "
        "weight down by about 10% and build back up."
    ),
    "tracking": (
        "Keep a simple log (notes app, spreadsheet, or the blank tracker at the end of this guide). For "
        "every working set, write down the weight and reps completed. Take a front, side, and back photo "
        "in the same lighting every 2–4 weeks — the mirror lies day-to-day, but photos and your logged "
        "numbers don't."
    ),
    "days": [
        {"name": "Day 1 — Full Body A", "exercises": [
            {"name": "Barbell Back Squat", "sets": "3", "reps": "8-10", "rest": "2 min", "notes": "Bar on upper traps, brace core, sit hips back.", "sub": "Leg press or goblet squat"},
            {"name": "Flat Dumbbell Bench Press", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "Control the lowering phase.", "sub": "Machine chest press or push-ups"},
            {"name": "Seated Cable Row", "sets": "3", "reps": "10-12", "rest": "90 sec", "notes": "Squeeze shoulder blades together.", "sub": "Chest-supported row or resistance band row"},
            {"name": "Dumbbell Romanian Deadlift", "sets": "2", "reps": "10-12", "rest": "90 sec", "notes": "Soft knees, push hips back, feel hamstrings stretch.", "sub": "Back extension"},
            {"name": "Plank", "sets": "3", "reps": "20-40 sec", "rest": "45 sec", "notes": "Ribs down, glutes squeezed.", "sub": "Dead bug"},
        ]},
        {"name": "Day 2 — Full Body B", "exercises": [
            {"name": "Barbell Romanian Deadlift", "sets": "3", "reps": "8-10", "rest": "2 min", "notes": "Bar close to legs, hinge at hips.", "sub": "Dumbbell RDL"},
            {"name": "Seated Overhead Dumbbell Press", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "Ribs down, avoid over-arching.", "sub": "Machine shoulder press"},
            {"name": "Lat Pulldown", "sets": "3", "reps": "10-12", "rest": "90 sec", "notes": "Pull to upper chest, control the return.", "sub": "Assisted pull-up"},
            {"name": "Walking Lunge", "sets": "2", "reps": "10 per leg", "rest": "90 sec", "notes": "Knee tracks over toes.", "sub": "Bodyweight split squat"},
            {"name": "Cable Woodchop", "sets": "3", "reps": "12 per side", "rest": "45 sec", "notes": "Rotate from the torso, not the arms.", "sub": "Russian twist"},
        ]},
        {"name": "Day 3 — Full Body C", "exercises": [
            {"name": "Leg Press", "sets": "3", "reps": "10-12", "rest": "2 min", "notes": "Feet shoulder-width, don't lock knees out.", "sub": "Barbell back squat"},
            {"name": "Incline Dumbbell Press", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "30-45 degree bench angle.", "sub": "Machine incline press"},
            {"name": "Single-Arm Dumbbell Row", "sets": "3", "reps": "10-12 per side", "rest": "90 sec", "notes": "Flat back, pull elbow to hip.", "sub": "Seated cable row"},
            {"name": "Glute Bridge", "sets": "2", "reps": "12-15", "rest": "60 sec", "notes": "Squeeze glutes at the top, pause 1 sec.", "sub": "Hip thrust machine"},
            {"name": "Hanging Knee Raise", "sets": "3", "reps": "10-15", "rest": "45 sec", "notes": "Avoid swinging.", "sub": "Lying leg raise"},
        ]},
    ],
}

# ---------------------------------------------------------------------------
# PROGRAM 2 — 4-Day Upper / Lower
# ---------------------------------------------------------------------------
upper_lower_4day = {
    "id": "upper-lower-4day",
    "title": "4-Day Upper / Lower\nSplit",
    "subtitle": "A balanced intermediate program alternating upper- and lower-body days for steady strength and muscle gains.",
    "level": "Intermediate",
    "length": "10 weeks",
    "days_per_week": 4,
    "equipment": "Full gym (barbell, dumbbells, cables, machines)",
    "overview": (
        "This split hits each muscle group twice per week — once with a heavier, lower-rep emphasis and "
        "once with a lighter, higher-rep emphasis — which research and coaching experience both point to "
        "as a sweet spot for people who already have a few months of consistent training behind them. "
        "You'll need roughly 45–60 minutes per session, four days a week."
    ),
    "schedule": [
        ("Monday", "Upper Body A — heavier"),
        ("Tuesday", "Lower Body A — heavier"),
        ("Wednesday", "Rest"),
        ("Thursday", "Upper Body B — lighter, higher rep"),
        ("Friday", "Lower Body B — lighter, higher rep"),
        ("Saturday / Sunday", "Rest or optional light cardio"),
    ],
    "warmup": [
        "5 minutes of light cardio to raise your heart rate.",
        "On upper days: band pull-aparts, arm circles, and 10 slow push-ups.",
        "On lower days: bodyweight squats, glute bridges, and leg swings, 10 reps each.",
    ],
    "progression": (
        "Use double progression on every main lift: work within the prescribed rep range, and once you "
        "hit the top of the range on all sets with clean form, add weight the next session (2.5–5 lb / "
        "1–2.5 kg upper body, 5–10 lb / 2.5–5 kg lower body) and drop back to the bottom of the range. "
        "Every 4th week, consider a lighter 'deload' week at about 60% of your usual working weights to "
        "help you recover and come back stronger."
    ),
    "tracking": (
        "Log weight and reps for every working set. Because this split trains each muscle group twice a "
        "week, track your heavier day (A) as your main progress marker, and use the lighter day (B) to "
        "practice technique and accumulate volume without needing to hit personal records every time."
    ),
    "days": [
        {"name": "Day 1 — Upper Body A (Heavier)", "exercises": [
            {"name": "Barbell Bench Press", "sets": "4", "reps": "6-8", "rest": "2-3 min", "notes": "Feet planted, slight arch, bar to mid-chest.", "sub": "Dumbbell bench press"},
            {"name": "Barbell Row", "sets": "4", "reps": "6-8", "rest": "2 min", "notes": "Hinge to ~45°, pull to lower ribs.", "sub": "Chest-supported row"},
            {"name": "Seated Dumbbell Shoulder Press", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "Avoid flaring elbows past 90°.", "sub": "Machine shoulder press"},
            {"name": "Lat Pulldown", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "Pull with elbows, not hands.", "sub": "Assisted pull-up"},
            {"name": "Barbell Curl", "sets": "2", "reps": "10-12", "rest": "60 sec", "notes": "No swinging.", "sub": "Dumbbell curl"},
            {"name": "Overhead Cable Triceps Extension", "sets": "2", "reps": "10-12", "rest": "60 sec", "notes": "Keep elbows fixed.", "sub": "Dumbbell skullcrusher"},
        ]},
        {"name": "Day 2 — Lower Body A (Heavier)", "exercises": [
            {"name": "Barbell Back Squat", "sets": "4", "reps": "6-8", "rest": "2-3 min", "notes": "Depth to at least parallel.", "sub": "Leg press"},
            {"name": "Romanian Deadlift", "sets": "3", "reps": "8-10", "rest": "2 min", "notes": "Bar tight to legs.", "sub": "Dumbbell RDL"},
            {"name": "Walking Lunge", "sets": "3", "reps": "8 per leg", "rest": "90 sec", "notes": "Controlled descent.", "sub": "Bulgarian split squat"},
            {"name": "Seated Leg Curl", "sets": "3", "reps": "10-12", "rest": "60 sec", "notes": "Full stretch and squeeze.", "sub": "Lying leg curl"},
            {"name": "Standing Calf Raise", "sets": "3", "reps": "12-15", "rest": "45 sec", "notes": "Pause at the top.", "sub": "Seated calf raise"},
            {"name": "Hanging Knee Raise", "sets": "3", "reps": "12-15", "rest": "45 sec", "notes": "Control the swing.", "sub": "Cable crunch"},
        ]},
        {"name": "Day 3 — Upper Body B (Lighter, Higher Rep)", "exercises": [
            {"name": "Incline Dumbbell Press", "sets": "3", "reps": "10-12", "rest": "90 sec", "notes": "Full stretch at the bottom.", "sub": "Machine incline press"},
            {"name": "Single-Arm Dumbbell Row", "sets": "3", "reps": "10-12 per side", "rest": "90 sec", "notes": "Pause and squeeze at the top.", "sub": "Cable row"},
            {"name": "Cable Lateral Raise", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "Lead with the elbow.", "sub": "Dumbbell lateral raise"},
            {"name": "Face Pull", "sets": "3", "reps": "15-20", "rest": "60 sec", "notes": "Pull to eye level, rotate hands back.", "sub": "Rear delt fly"},
            {"name": "EZ-Bar Curl", "sets": "2", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Cable curl"},
            {"name": "Cable Triceps Pushdown", "sets": "2", "reps": "12-15", "rest": "60 sec", "notes": "Elbows pinned to sides.", "sub": "Dumbbell kickback"},
        ]},
        {"name": "Day 4 — Lower Body B (Lighter, Higher Rep)", "exercises": [
            {"name": "Leg Press", "sets": "4", "reps": "10-12", "rest": "90 sec", "notes": "Feet mid-platform.", "sub": "Goblet squat"},
            {"name": "Hip Thrust", "sets": "3", "reps": "10-12", "rest": "90 sec", "notes": "Full lockout, squeeze glutes.", "sub": "Glute bridge"},
            {"name": "Bulgarian Split Squat", "sets": "3", "reps": "10 per leg", "rest": "90 sec", "notes": "Rear foot elevated on bench.", "sub": "Walking lunge"},
            {"name": "Leg Extension", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "Pause at the top.", "sub": "Sissy squat (light)"},
            {"name": "Seated Calf Raise", "sets": "3", "reps": "15-20", "rest": "45 sec", "notes": "", "sub": "Standing calf raise"},
            {"name": "Cable Crunch", "sets": "3", "reps": "15", "rest": "45 sec", "notes": "Curl spine, don't just hinge hips.", "sub": "Plank"},
        ]},
    ],
}

# ---------------------------------------------------------------------------
# PROGRAM 3 — 5-Day Hypertrophy (Bro Split)
# ---------------------------------------------------------------------------
hypertrophy_5day = {
    "id": "hypertrophy-5day",
    "title": "5-Day Hypertrophy\nSplit",
    "subtitle": "A body-part focused program for lifters who want maximum focus and volume on each muscle group, once per week.",
    "level": "Intermediate / Advanced",
    "length": "10 weeks",
    "days_per_week": 5,
    "equipment": "Full gym (barbell, dumbbells, cables, machines)",
    "overview": (
        "This is a classic 'bro split' — one dedicated day per major muscle group — built for lifters who "
        "already have solid technique and want to pile focused volume onto each area with plenty of "
        "exercise variety. Because each muscle group only gets one direct session a week, make it count: "
        "training close to muscular failure on your last 1–2 sets of each exercise is where this style of "
        "program earns its results."
    ),
    "schedule": [
        ("Monday", "Chest"),
        ("Tuesday", "Back"),
        ("Wednesday", "Legs"),
        ("Thursday", "Shoulders"),
        ("Friday", "Arms"),
        ("Saturday / Sunday", "Rest or optional light cardio"),
    ],
    "warmup": [
        "5 minutes of light cardio to raise your heart rate.",
        "2 light warm-up sets of that day's first exercise before your working sets.",
        "Dynamic stretching for the specific joints you're about to load (shoulders, hips, etc.).",
    ],
    "progression": (
        "Aim to leave 1–2 reps 'in the tank' on most sets, and push your final set of each exercise closer "
        "to failure. Track total volume (sets × reps × weight) per muscle group week to week — if it's "
        "trending up over a month, you're progressing even if the weight on any single exercise stays flat. "
        "Add weight or reps when a set starts feeling noticeably easier than it did two weeks ago."
    ),
    "tracking": (
        "Because this split has more exercises per session, focus your log on your top 2-3 'anchor' lifts "
        "per muscle group (for example, bench press for chest, barbell row for back, squat for legs). "
        "Track weight and reps for those every week; the accessory work can be logged more loosely."
    ),
    "days": [
        {"name": "Day 1 — Chest", "exercises": [
            {"name": "Barbell Bench Press", "sets": "4", "reps": "6-8", "rest": "2-3 min", "notes": "Anchor lift — track weekly.", "sub": "Dumbbell bench press"},
            {"name": "Incline Dumbbell Press", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "", "sub": "Incline machine press"},
            {"name": "Cable Fly", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "Slight bend in elbow throughout.", "sub": "Pec deck"},
            {"name": "Dips (chest-leaning)", "sets": "3", "reps": "8-12", "rest": "90 sec", "notes": "Lean forward to bias chest.", "sub": "Machine dip"},
            {"name": "Push-Up (burnout set)", "sets": "1", "reps": "to near-failure", "rest": "—", "notes": "Finisher, last set of the day.", "sub": "Incline push-up"},
        ]},
        {"name": "Day 2 — Back", "exercises": [
            {"name": "Barbell Row", "sets": "4", "reps": "6-8", "rest": "2-3 min", "notes": "Anchor lift — track weekly.", "sub": "Chest-supported row"},
            {"name": "Pull-Up or Lat Pulldown", "sets": "3", "reps": "8-10", "rest": "2 min", "notes": "Full stretch at the top.", "sub": "Assisted pull-up"},
            {"name": "Seated Cable Row", "sets": "3", "reps": "10-12", "rest": "90 sec", "notes": "", "sub": "T-bar row"},
            {"name": "Single-Arm Dumbbell Row", "sets": "3", "reps": "10-12 per side", "rest": "90 sec", "notes": "", "sub": "Chest-supported row"},
            {"name": "Straight-Arm Cable Pulldown", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "Lats only, minimal elbow bend.", "sub": "Dumbbell pullover"},
        ]},
        {"name": "Day 3 — Legs", "exercises": [
            {"name": "Barbell Back Squat", "sets": "4", "reps": "6-8", "rest": "2-3 min", "notes": "Anchor lift — track weekly.", "sub": "Leg press"},
            {"name": "Romanian Deadlift", "sets": "3", "reps": "8-10", "rest": "2 min", "notes": "", "sub": "Dumbbell RDL"},
            {"name": "Walking Lunge", "sets": "3", "reps": "10 per leg", "rest": "90 sec", "notes": "", "sub": "Bulgarian split squat"},
            {"name": "Leg Extension", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Sissy squat"},
            {"name": "Lying Leg Curl", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Seated leg curl"},
            {"name": "Standing Calf Raise", "sets": "4", "reps": "12-15", "rest": "45 sec", "notes": "", "sub": "Seated calf raise"},
        ]},
        {"name": "Day 4 — Shoulders", "exercises": [
            {"name": "Seated Barbell or Dumbbell Press", "sets": "4", "reps": "6-8", "rest": "2 min", "notes": "Anchor lift — track weekly.", "sub": "Machine shoulder press"},
            {"name": "Cable Lateral Raise", "sets": "4", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Dumbbell lateral raise"},
            {"name": "Rear Delt Fly", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Face pull"},
            {"name": "Front Raise", "sets": "2", "reps": "12-15", "rest": "45 sec", "notes": "", "sub": "Plate raise"},
            {"name": "Shrugs", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "Straight up and down, no rolling.", "sub": "Cable shrug"},
        ]},
        {"name": "Day 5 — Arms", "exercises": [
            {"name": "Close-Grip Bench Press", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "Triceps anchor lift.", "sub": "Dumbbell floor press"},
            {"name": "Barbell or EZ-Bar Curl", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "Biceps anchor lift.", "sub": "Dumbbell curl"},
            {"name": "Overhead Cable Triceps Extension", "sets": "3", "reps": "10-12", "rest": "60 sec", "notes": "", "sub": "Dumbbell skullcrusher"},
            {"name": "Incline Dumbbell Curl", "sets": "3", "reps": "10-12", "rest": "60 sec", "notes": "", "sub": "Preacher curl"},
            {"name": "Cable Triceps Pushdown", "sets": "2", "reps": "12-15", "rest": "45 sec", "notes": "", "sub": "Dips"},
            {"name": "Hammer Curl", "sets": "2", "reps": "12-15", "rest": "45 sec", "notes": "", "sub": "Rope hammer curl"},
        ]},
    ],
}

# ---------------------------------------------------------------------------
# PROGRAM 4 — Strength-Focused (4-Day)
# ---------------------------------------------------------------------------
strength_4day = {
    "id": "strength-focused-4day",
    "title": "Strength-Focused\nProgram",
    "subtitle": "A 4-day program built around the squat, bench, deadlift, and overhead press for lifters chasing heavier numbers.",
    "level": "Intermediate / Advanced",
    "length": "12 weeks",
    "days_per_week": 4,
    "equipment": "Full gym with a barbell, squat rack, and bench",
    "overview": (
        "This program centers on the four foundational barbell lifts, trained with lower reps and longer "
        "rest periods to prioritize strength over pure muscle fatigue. Each main lift is trained once per "
        "week at a heavier top set, with lighter volume work to reinforce technique and build supporting "
        "muscle. Expect sessions to run 60–75 minutes because of the longer rest periods strength work "
        "requires."
    ),
    "schedule": [
        ("Monday", "Squat Day"),
        ("Tuesday", "Bench Day"),
        ("Wednesday", "Rest"),
        ("Thursday", "Deadlift Day"),
        ("Friday", "Overhead Press Day"),
        ("Saturday / Sunday", "Rest or optional light cardio"),
    ],
    "warmup": [
        "5-8 minutes of light cardio to raise your heart rate.",
        "Build up to your working weight with 3-4 progressively heavier warm-up sets on the main lift "
        "of the day (for example: bar only, 40%, 60%, 80% of your top set).",
        "Mobility work for the joints involved: hips and ankles on squat/deadlift days, shoulders on "
        "bench/press days.",
    ],
    "progression": (
        "Use a simple linear approach: if you complete all working sets and reps with good form, add "
        "2.5-5 lb (1-2.5 kg) to that lift next week. If you miss reps two sessions in a row, repeat the "
        "same weight once more before adding again — and if you miss three sessions in a row, reduce the "
        "weight by about 10% and build back up. Because strength training is demanding on the joints and "
        "nervous system, plan a lighter deload week every 4-6 weeks (about 60% of your working weights)."
    ),
    "tracking": (
        "Log the weight, sets, and reps of your top working set for each of the four main lifts every "
        "week — this is the clearest signal of whether the program is working. A simple line going up over "
        "weeks and months matters far more than any single session."
    ),
    "days": [
        {"name": "Day 1 — Squat", "exercises": [
            {"name": "Barbell Back Squat", "sets": "5", "reps": "5", "rest": "3 min", "notes": "Main lift — heaviest working sets of the day.", "sub": "Safety-bar squat"},
            {"name": "Front Squat", "sets": "3", "reps": "6-8", "rest": "2 min", "notes": "Lighter volume work.", "sub": "Goblet squat"},
            {"name": "Romanian Deadlift", "sets": "3", "reps": "8", "rest": "2 min", "notes": "", "sub": "Dumbbell RDL"},
            {"name": "Walking Lunge", "sets": "2", "reps": "10 per leg", "rest": "90 sec", "notes": "", "sub": "Leg press"},
            {"name": "Hanging Knee Raise", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Cable crunch"},
        ]},
        {"name": "Day 2 — Bench", "exercises": [
            {"name": "Barbell Bench Press", "sets": "5", "reps": "5", "rest": "3 min", "notes": "Main lift — heaviest working sets of the day.", "sub": "Dumbbell bench press"},
            {"name": "Close-Grip Bench Press", "sets": "3", "reps": "6-8", "rest": "2 min", "notes": "Triceps and lockout strength.", "sub": "Dips"},
            {"name": "Barbell Row", "sets": "3", "reps": "8", "rest": "2 min", "notes": "Balances pushing volume.", "sub": "Chest-supported row"},
            {"name": "Face Pull", "sets": "3", "reps": "15", "rest": "60 sec", "notes": "Shoulder health.", "sub": "Rear delt fly"},
            {"name": "Cable Triceps Pushdown", "sets": "2", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Overhead extension"},
        ]},
        {"name": "Day 3 — Deadlift", "exercises": [
            {"name": "Barbell Deadlift", "sets": "5", "reps": "3", "rest": "3 min", "notes": "Main lift — heaviest working sets of the day.", "sub": "Trap-bar deadlift"},
            {"name": "Barbell Back Squat (light)", "sets": "3", "reps": "8", "rest": "2 min", "notes": "Recovery-focused volume.", "sub": "Leg press"},
            {"name": "Pull-Up or Lat Pulldown", "sets": "3", "reps": "8-10", "rest": "90 sec", "notes": "", "sub": "Assisted pull-up"},
            {"name": "Back Extension", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Glute bridge"},
            {"name": "Plank", "sets": "3", "reps": "30-45 sec", "rest": "45 sec", "notes": "", "sub": "Dead bug"},
        ]},
        {"name": "Day 4 — Overhead Press", "exercises": [
            {"name": "Standing Barbell Overhead Press", "sets": "5", "reps": "5", "rest": "3 min", "notes": "Main lift — heaviest working sets of the day.", "sub": "Seated dumbbell press"},
            {"name": "Incline Dumbbell Press", "sets": "3", "reps": "8", "rest": "2 min", "notes": "", "sub": "Machine incline press"},
            {"name": "Cable Lateral Raise", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Dumbbell lateral raise"},
            {"name": "Barbell Curl", "sets": "2", "reps": "10-12", "rest": "60 sec", "notes": "", "sub": "Dumbbell curl"},
            {"name": "Shrugs", "sets": "3", "reps": "12-15", "rest": "60 sec", "notes": "", "sub": "Cable shrug"},
        ]},
    ],
}

if __name__ == "__main__":
    for prog in [beginner_3day, upper_lower_4day, hypertrophy_5day, strength_4day]:
        build_program(prog)
