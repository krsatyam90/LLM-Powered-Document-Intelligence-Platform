"""Highlight mismatched durations for manual review."""
import re


def differing_durations(matches):
    groups = {}
    for _, excerpt, _ in matches:
        for number, unit in re.findall(r'(?<![\d.,])\b(\d+)\s*(hour|day|week)s?\b', excerpt.lower()):
            groups.setdefault(unit, set()).add(int(number))
    return [f"{unit}s ({', '.join(map(str, sorted(values)))})"
            for unit, values in sorted(groups.items()) if len(values) > 1]
