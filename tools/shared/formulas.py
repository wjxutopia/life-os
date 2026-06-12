"""Life OS game mechanic formulas — single source of truth."""
import math
import random
from datetime import date, timedelta

# ── Combo ──
def combo_multiplier(combo: int) -> float:
    """1-2→1.0, 3-5→1.5, 6-10→2.0, 11+→3.0"""
    if combo >= 11: return 3.0
    if combo >= 6:  return 2.0
    if combo >= 3:  return 1.5
    return 1.0

# ── Level ──
def calc_level(total_xp: int) -> int:
    """floor(log2(total_xp/100 + 1)) + 1"""
    if total_xp <= 0:
        return 1
    return math.floor(math.log2(total_xp / 100 + 1)) + 1

def xp_for_next_level(level: int) -> int:
    """XP needed to reach next level from current total."""
    return 100 * (2 ** (level - 1))

# ── XP ──
MAIN_XP = 10
BRANCH_XP = 5
DAILY_XP = 2

def calc_daily_xp(main_done: bool, branch_count: int, daily_count: int, combo: int) -> dict:
    """Calculate XP earned for a day. Returns breakdown dict."""
    mult = combo_multiplier(combo)
    main_earned = MAIN_XP * mult if main_done else 0
    branch_earned = branch_count * BRANCH_XP
    daily_earned = daily_count * DAILY_XP
    return {
        "main": round(main_earned),
        "branch": branch_earned,
        "daily": daily_earned,
        "total": round(main_earned) + branch_earned + daily_earned,
        "multiplier": mult,
    }

# ── Review Scheduling ──
REVIEW_INTERVALS = {1: 1, 2: 3, 3: 7, 4: 30}

def review_interval(mastery: int) -> int:
    """mastery 1→1d, 2→3d, 3→7d, 4→30d"""
    return REVIEW_INTERVALS.get(mastery, 1)

def is_review_due(last_review: date, mastery: int, today: date = None) -> bool:
    """Check if a concept is due for review."""
    if today is None:
        today = date.today()
    due_date = last_review + timedelta(days=review_interval(mastery))
    return today >= due_date

def is_graduated(last_review: date, mastery: int, today: date = None) -> bool:
    """mastery 4 and last review > 30 days ago → graduated (exit rotation)."""
    if mastery < 4:
        return False
    if today is None:
        today = date.today()
    return (today - last_review).days > 30

# ── Dice Roll ──
def roll_dice() -> tuple[str, float, bool]:
    """Returns (tier, xp_multiplier, has_knowledge_drop).
    normal: 70% ×1.0, rare: 25% ×2.0 + 40% drop, epic: 5% ×3.0"""
    r = random.randint(1, 100)
    if r >= 96:
        return ("epic", 3.0, False)
    elif r >= 71:
        has_drop = random.random() < 0.40
        return ("rare", 2.0, has_drop)
    else:
        return ("normal", 1.0, False)

# ── Boss ──
def detect_boss_phase_changes(
    active_bosses: list, branch_completed_count: int
) -> list[dict]:
    """Detect boss phase changes based on branch count.
    Returns list of {boss_name, old_phase, new_phase}."""
    changes = []
    for boss in active_bosses:
        phase = boss.get("phase", 1)
        if phase == 1 and branch_completed_count >= 3:
            changes.append({
                "boss_name": boss["name"],
                "old_phase": 1,
                "new_phase": 2,
                "reason": f"支线完成数 ≥3（本轮 {branch_completed_count} 个）",
            })
    return changes

# ── Death ──
def check_death(main_completed_streak: list[bool]) -> bool:
    """Check if 3 consecutive days with main unchecked → death."""
    if len(main_completed_streak) < 3:
        return False
    return all(not done for done in main_completed_streak[-3:])
