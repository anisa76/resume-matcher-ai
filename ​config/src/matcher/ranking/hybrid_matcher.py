from dataclasses import dataclass
from pathlib import Path
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


@dataclass
class HybridConfig:
    w_mandatory: float = 0.55
    w_preferred: float = 0.20
    w_text: float = 0.15
    w_experience: float = 0.10
    mandatory_threshold: float = 0.50
    score_cap: float = 55.0
    semantic_enabled: bool = False

    @classmethod
    def from_file(cls, path: str | Path) -> "HybridConfig":
        p = Path(path)
        raw = p.read_text(encoding="utf-8")
        data = yaml.safe_load(raw) if p.suffix in {".yaml", ".yml"} and yaml else json.loads(raw)
        w = data.get("weights", {})
        g = data.get("guardrail", {})
        s = data.get("semantic", {})
        return cls(
            w_mandatory=float(w.get("mandatory", 0.55)),
            w_preferred=float(w.get("preferred", 0.20)),
            w_text=float(w.get("text_similarity", 0.15)),
            w_experience=float(w.get("experience", 0.10)),
            mandatory_threshold=float(g.get("mandatory_threshold", 0.50)),
            score_cap=float(g.get("score_cap", 55.0)),
            semantic_enabled=bool(s.get("enabled", False)),
        )


def _tokenize_skills(text: str) -> set[str]:
    if not text:
        return set()
    return {t.strip().lower() for t in re.split(r"[,;/|\n]+", text) if t.strip()}


def _coverage(required: set[str], candidate: set[str]) -> tuple[float, list[str], list[str]]:
    if not required:
        return 1.0, [], []
    matched = sorted(required & candidate)
    missing = sorted(required - candidate)
    return len(matched) / len(required), matched, missing


def tfidf_cosine(resume_text: str, job_text: str) -> float:
    if not resume_text.strip() or not job_text.strip():
        return 0.0
    vec = TfidfVectorizer(sublinear_tf=True, ngram_range=(1, 2), stop_words="english")
    mat = vec.fit_transform([resume_text, job_text])
    return float(max(0.0, min(1.0, cosine_similarity(mat[0:1], mat[1:2])[0][0])))


def score_match(
    candidate_skills: str | set[str],
    mandatory_skills: str | set[str],
    preferred_skills: str | set[str],
    resume_text: str,
    job_text: str,
    experience_alignment: float = 0.0,
    config: HybridConfig | None = None,
) -> dict:
    cfg = config or HybridConfig()
    cand_set = candidate_skills if isinstance(candidate_skills, set) else _tokenize_skills(candidate_skills)
    mand_set = mandatory_skills if isinstance(mandatory_skills, set) else _tokenize_skills(mandatory_skills)
    pref_set = preferred_skills if isinstance(preferred_skills, set) else _tokenize_skills(preferred_skills)

    mand_cov, mand_matched, mand_missing = _coverage(mand_set, cand_set)
    pref_cov, pref_matched, pref_missing = _coverage(pref_set, cand_set)
    text_sim = tfidf_cosine(resume_text, job_text)
    exp_align = max(0.0, min(1.0, float(experience_alignment or 0.0)))

    breakdown = {
        "mandatory": round(mand_cov * 100.0, 2),
        "preferred": round(pref_cov * 100.0, 2),
        "text_similarity": round(text_sim * 100.0, 2),
        "experience": round(exp_align * 100.0, 2),
    }

    raw_score = (
        cfg.w_mandatory * breakdown["mandatory"]
        + cfg.w_preferred * breakdown["preferred"]
        + cfg.w_text * breakdown["text_similarity"]
        + cfg.w_experience * breakdown["experience"]
    )

    guardrail_applied = mand_cov < cfg.mandatory_threshold
    final_score = min(raw_score, cfg.score_cap) if guardrail_applied else raw_score
    final_score = round(max(0.0, min(100.0, final_score)), 2)

    return {
        "final_score": final_score,
        "raw_score": round(raw_score, 2),
        "guardrail_applied": guardrail_applied,
        "breakdown": breakdown,
        "matched_mandatory": mand_matched,
        "missing_mandatory": mand_missing,
        "matched_preferred": pref_matched,
        "missing_preferred": pref_missing,
    }
