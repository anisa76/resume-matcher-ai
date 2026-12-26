from matcher.ranking.hybrid_matcher import HybridConfig, score_match


def test_guardrail_caps_low_mandatory_coverage():
    res = score_match(
        candidate_skills={"python"},
        mandatory_skills={"python", "sql", "docker", "aws"},
        preferred_skills={"git"},
        resume_text="Python developer",
        job_text="Python SQL Docker AWS engineer",
        experience_alignment=1.0,
        config=HybridConfig(),
    )
    assert res["guardrail_applied"] is True
    assert res["final_score"] <= 55.0


def test_bounds_and_empty_inputs():
    res = score_match(
        candidate_skills="",
        mandatory_skills="",
        preferred_skills="",
        resume_text="",
        job_text="",
        experience_alignment=-2.0,
    )
    assert 0.0 <= res["final_score"] <= 100.0
    for val in res["breakdown"].values():
        assert 0.0 <= val <= 100.0
