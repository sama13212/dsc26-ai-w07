
from __future__ import annotations

import re
from datetime import date


_DIGIT_TRANSLATION = str.maketrans(
    "٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹",
    "01234567890123456789"
)

_DIGIT = r"[0-9]"

ID_PATTERN = re.compile(r"(?<![0-9])[23][0-9]{13}(?![0-9])")

PHONE_PATTERN = re.compile(
    r"(?<![0-9+])"
    r"(?:(?:\+?2|0[ -]?0[ -]?2)[ -]?)?"
    r"0[ -]?1[ -]?[0125]"
    r"(?:[ -]?[0-9]){8}"
    r"(?![0-9])"
)

GOVERNORATES = {
    "01", "02", "03", "04",
    "11", "12", "13", "14", "15", "16", "17", "18", "19",
    "21", "22", "23", "24", "25", "26", "27", "28", "29",
    "31", "32", "33", "34", "35", "88"
}


def find_pii(text: str) -> list[dict]:
    translated = text.translate(_DIGIT_TRANSLATION)
    findings = []

    for match in ID_PATTERN.finditer(translated):
        value = match.group()

        year = int(value[1:3])
        month = int(value[3:5])
        day = int(value[5:7])
        governorate = value[7:9]

        year += 1900 if value[0] == "2" else 2000

        if governorate not in GOVERNORATES:
            continue

        try:
            date(year, month, day)
        except ValueError:
            continue

        findings.append({
            "type": "NATIONAL_ID",
            "start": match.start(),
            "end": match.end()
        })

    for match in PHONE_PATTERN.finditer(translated):
        start, end = match.span()

        if any(
            item["start"] < end and item["end"] > start
            for item in findings
        ):
            continue

        findings.append({
            "type": "PHONE",
            "start": start,
            "end": end
        })

    return sorted(findings, key=lambda item: item["start"])


def redact(text: str) -> tuple[str, list[dict]]:
    findings = find_pii(text)
    result = text

    for item in reversed(findings):
        result = (
            result[:item["start"]]
            + f'[{item["type"]}]'
            + result[item["end"]:]
        )

    return result, findings
