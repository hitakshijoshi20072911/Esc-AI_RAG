from escai.validation import validate_report


def test_validator_flags_fabricated_grid_and_invalid_citation():
    scenario = "A fictional patrol observed activity at grid 38SMC1234."
    output = """Type: INTREP
Classification: EXERCISE - UNCLASSIFIED
1. SOURCE / SITUATION
Grid 38SMC9999. [DOC-4]
2. ANALYSIS
3. ASSESSMENT
4. RECOMMENDATIONS
"""
    report = validate_report(output, "INTREP", scenario, retrieved_count=2)
    assert not report.passed
    assert any("Grid reference" in error for error in report.errors)
    assert any("Citation identifier" in error for error in report.errors)


def test_validator_does_not_claim_citation_entailment():
    output = """Type: MEDIA
Classification: EXERCISE - UNCLASSIFIED
1. SITUATION
2. CLAIMS
[DOC-1]
3. ANALYSIS
4. RECOMMENDED RESPONSE
"""
    report = validate_report(output, "MEDIA", "A fictional press query was received today.", retrieved_count=1)
    assert report.checks["citation_ids"]["entailment_verified"] is False
    assert report.checks["human_review"]["required"] is True


def test_validator_checks_type_specific_required_header_fields():
    output = """Type: INTREP
Classification: EXERCISE - UNCLASSIFIED
DTG: 031830Z DEC 26
From: Exercise Control
To: Training Cell
Precedence: PRIORITY
Subject: Fictional activity summary
1. SOURCE / SITUATION
2. ANALYSIS
3. ASSESSMENT
4. RECOMMENDATIONS
"""
    report = validate_report(output, "INTREP", "Fictional exercise scenario with no grid reference.", retrieved_count=0)
    assert report.checks["header_fields"]["pass"] is True
    assert report.checks["classification_present"]["pass"] is True


def test_validator_rejects_wrong_type_and_invalid_dtg():
    output = """Type: SITREP
Classification: SECRET
DTG: tomorrow
From: Not Provided
To: Not Provided
Precedence: WHATEVER
Subject: Example
1. SOURCE / SITUATION
2. ANALYSIS
3. ASSESSMENT
4. RECOMMENDATIONS
"""
    report = validate_report(output, "INTREP", "Fictional scenario with enough detail.", retrieved_count=0)
    assert report.checks["header_fields"]["pass"] is False
    assert any("Type must be INTREP" in error for error in report.checks["header_fields"]["errors"])
    assert any("DTG must use" in error for error in report.checks["header_fields"]["errors"])
