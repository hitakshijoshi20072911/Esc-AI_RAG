from __future__ import annotations

import re
from dataclasses import dataclass, asdict

from escai.schemas import InjectType

CITATION_RE = re.compile(r"\[DOC-(\d+)\]", re.IGNORECASE)
GRID_RE = re.compile(r"\b\d{2}[A-Z]{2,3}\d{4,8}\b", re.IGNORECASE)

REQUIRED_HEADINGS: dict[str, tuple[str, ...]] = {
    "INTREP": ("SOURCE / SITUATION", "ANALYSIS", "ASSESSMENT", "RECOMMENDATIONS"),
    "SITREP": ("ENEMY", "FRIENDLY", "PERSONNEL", "LOGISTICS"),
    "CASREP": ("INCIDENT DETAILS", "CASUALTY SUMMARY", "EQUIPMENT DAMAGE", "NOTIFICATION"),
    "MEDIA": ("SITUATION", "CLAIMS", "ANALYSIS", "RECOMMENDED RESPONSE"),
}
REQUIRED_HEADER_FIELDS: dict[str, tuple[str, ...]] = {
    "INTREP": ("Type", "Classification", "DTG", "From", "To", "Precedence", "Subject"),
    "SITREP": ("Type", "Classification", "DTG", "From", "To", "Precedence", "Subject"),
    "CASREP": ("Type", "Classification", "DTG", "From", "To", "Subject"),
    "MEDIA": ("Type", "Classification", "DTG", "Source", "Subject"),
}
HEADER_FIELD_RE = re.compile(r"^\s*([A-Za-z][A-Za-z /_-]*)\s*:\s*(.*?)\s*$", re.MULTILINE)
DTG_VALUE_RE = re.compile(r"^\d{6}Z\s+[A-Z]{3}\s+\d{2}$", re.IGNORECASE)


@dataclass(slots=True)
class ValidationReport:
    passed: bool
    status: str
    errors: list[str]
    warnings: list[str]
    checks: dict

    def to_dict(self) -> dict:
        return asdict(self)


def _normalized(text: str) -> str:
    return re.sub(r"[^A-Z0-9]+", " ", text.upper()).strip()


def validate_report(output: str, inject_type: InjectType | str, scenario: str, retrieved_count: int) -> ValidationReport:
    """Run deterministic checks only; never present these as proof of factual correctness."""
    errors: list[str] = []
    warnings: list[str] = []
    checks: dict = {}
    normalized_output = _normalized(output)

    required = REQUIRED_HEADINGS[str(inject_type)]
    missing = [heading for heading in required if _normalized(heading) not in normalized_output]
    checks["required_headings"] = {"required": list(required), "missing": missing, "pass": not missing}
    if missing:
        errors.append(f"Missing required section heading(s): {', '.join(missing)}")

    header_values = {
        match.group(1).strip().casefold(): match.group(2).strip()
        for match in HEADER_FIELD_RE.finditer(output)
    }
    required_fields = REQUIRED_HEADER_FIELDS[str(inject_type)]
    missing_fields = [field for field in required_fields if not header_values.get(field.casefold())]
    if missing_fields:
        errors.append(f"Missing required header field(s): {', '.join(missing_fields)}")

    header_field_errors: list[str] = []
    type_value = header_values.get("type", "")
    if type_value.casefold() != str(inject_type).casefold():
        header_field_errors.append(f"Type must be {inject_type}")

    classification = header_values.get("classification", "")
    if not re.fullmatch(r"EXERCISE\s*[-–—]\s*UNCLASSIFIED", classification, re.IGNORECASE):
        header_field_errors.append("Classification must be EXERCISE - UNCLASSIFIED")

    dtg_value = header_values.get("dtg", "").upper()
    if not DTG_VALUE_RE.fullmatch(dtg_value):
        header_field_errors.append("DTG must use the format DDHHMMZ MON YY")

    precedence = header_values.get("precedence")
    if precedence and precedence.casefold() != "not provided" and precedence.upper() not in {
        "ROUTINE", "PRIORITY", "IMMEDIATE"
    }:
        header_field_errors.append("Precedence must be ROUTINE, PRIORITY, IMMEDIATE or Not Provided")

    checks["header_fields"] = {
        "required": list(required_fields),
        "missing": missing_fields,
        "errors": header_field_errors,
        "pass": not missing_fields and not header_field_errors,
    }
    errors.extend(header_field_errors)
    checks["classification_present"] = {
        "value": bool(classification),
        "pass": bool(classification) and not any("Classification" in item for item in header_field_errors),
    }

    found_citations = [int(value) for value in CITATION_RE.findall(output)]
    invalid_citations = sorted({value for value in found_citations if value < 1 or value > retrieved_count})
    checks["citation_ids"] = {
        "found": found_citations,
        "invalid": invalid_citations,
        "retrieved_source_count": retrieved_count,
        "pass": not invalid_citations,
        "entailment_verified": False,
    }
    if invalid_citations:
        errors.append(f"Citation identifier(s) do not map to retrieved evidence: {invalid_citations}")
    if not found_citations:
        warnings.append("No [DOC-N] evidence markers were generated")
    elif not invalid_citations:
        warnings.append("Citation IDs map to retrieved chunks; claim-level support has not been verified")

    generated_grids = sorted(set(GRID_RE.findall(output)))
    scenario_grids = {item.upper() for item in GRID_RE.findall(scenario)}
    unsupported_grids = [grid for grid in generated_grids if grid.upper() not in scenario_grids]
    checks["grid_references"] = {
        "found": generated_grids,
        "not_present_in_scenario": unsupported_grids,
        "pass": not unsupported_grids,
    }
    if unsupported_grids:
        errors.append(f"Grid reference(s) absent from the supplied scenario: {', '.join(unsupported_grids)}")

    has_no_casualties = bool(re.search(r"\bno (?:reported )?(?:casualties|injuries|wounded)\b", output, re.IGNORECASE))
    positive_casualty_count = bool(
        re.search(r"\b(?:[1-9]\d*|one|two|three|four|five|six|seven|eight|nine)\s+(?:KIA|WIA|casualties|wounded|injured)\b", output, re.IGNORECASE)
    )
    casualty_conflict = has_no_casualties and positive_casualty_count
    checks["casualty_statement_consistency"] = {"conflict_detected": casualty_conflict, "pass": not casualty_conflict}
    if casualty_conflict:
        errors.append("Potential contradiction between a no-casualty statement and a positive casualty count")

    placeholder_tokens = sorted(set(re.findall(r"\[(?:NUMBER|PERCENTAGE|STATUS|UNIT|LOCATION|GRID)\]", output, re.IGNORECASE)))
    checks["unresolved_placeholders"] = {"found": placeholder_tokens, "pass": not placeholder_tokens}
    if placeholder_tokens:
        warnings.append(f"Unresolved template placeholder(s): {', '.join(placeholder_tokens)}")

    checks["word_count"] = {"value": len(output.split())}
    checks["human_review"] = {
        "required": True,
        "reason": "Deterministic checks cannot establish doctrinal correctness or claim-level entailment.",
    }
    passed = len(errors) == 0
    return ValidationReport(
        passed=passed,
        status="STRUCTURAL_CHECKS_PASSED_REVIEW_REQUIRED" if passed else "STRUCTURAL_CHECKS_FAILED",
        errors=errors,
        warnings=warnings,
        checks=checks,
    )
