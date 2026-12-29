#!/usr/bin/env python3
"""Strict, robustness-hardened verifier for trans-grouser-fracture-001."""

from __future__ import annotations

import json
import sys
from pathlib import Path

EXPECTED_INSPECTIONS = ("inspection_a", "inspection_b", "inspection_c", "inspection_d")
TOP_KEYS = ("chronological_order", "cycles", "broken_grousers")


def _reject_constant(val: str):
    raise ValueError(f"Non-standard JSON constant not allowed: {val}")


def _strict_object_pairs_hook(pairs: list[tuple[str, object]]) -> dict[str, object]:
    obj: dict[str, object] = {}
    norm_seen: set[str] = set()
    for k, v in pairs:
        if not isinstance(k, str):
            raise ValueError("Object key must be string")
        if k in obj:
            raise ValueError(f"Duplicate JSON key: {k!r}")
        nk = k.strip()
        if nk in norm_seen:
            raise ValueError(f"Whitespace-colliding JSON key: {k!r}")
        norm_seen.add(nk)
        obj[k] = v
    return obj


def _write_outputs(log_dir: Path, reward: int, report: dict) -> None:
    log_dir.mkdir(parents=True, exist_ok=True)
    (log_dir / "reward.txt").write_text(f"{reward}\n", encoding="utf-8")
    # ensure_ascii=True safely encodes any unpaired UTF-16 surrogates without crashing
    (log_dir / "report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
    )


def _is_strict_int(x: object) -> bool:
    return type(x) is int


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("Usage: evaluate.py <answer_path> <log_dir>")

    ans_path = Path(sys.argv[1])
    log_dir = Path(sys.argv[2])
    gt = json.loads((Path(__file__).resolve().parent / "gt.json").read_text(encoding="utf-8"))

    if not ans_path.exists() or ans_path.is_dir():
        _write_outputs(log_dir, 0, {"reward": 0, "error": "answer.json missing"})
        return

    try:
        raw = ans_path.read_text(encoding="utf-8")
    except Exception as exc:
        _write_outputs(log_dir, 0, {"reward": 0, "error": f"unreadable file: {type(exc).__name__}"})
        return

    if not raw.strip():
        _write_outputs(log_dir, 0, {"reward": 0, "error": "answer.json empty"})
        return

    try:
        data = json.loads(
            raw,
            parse_constant=_reject_constant,
            object_pairs_hook=_strict_object_pairs_hook,
        )
    except Exception as exc:
        _write_outputs(log_dir, 0, {"reward": 0, "error": f"invalid JSON: {exc}"})
        return

    if type(data) is not dict:
        _write_outputs(log_dir, 0, {"reward": 0, "error": "root must be a JSON object"})
        return

    if set(data.keys()) != set(TOP_KEYS):
        _write_outputs(
            log_dir,
            0,
            {
                "reward": 0,
                "error": f"expected top-level keys {list(TOP_KEYS)}, got {sorted(data.keys())}",
            },
        )
        return

    errors: list[str] = []

    # 1. Validate chronological_order
    pred_order = data["chronological_order"]
    order_exact = False
    if (
        type(pred_order) is list
        and len(pred_order) == 4
        and all(type(x) is str for x in pred_order)
        and set(pred_order) == set(EXPECTED_INSPECTIONS)
    ):
        order_exact = pred_order == gt["chronological_order"]
    else:
        errors.append("chronological_order must be a permutation of inspection_a..inspection_d")

    # 2. Validate cycles
    pred_cycles = data["cycles"]
    cycles_correct = 0
    cycle_details: dict[str, bool] = {}
    if type(pred_cycles) is not dict or set(pred_cycles.keys()) != set(EXPECTED_INSPECTIONS):
        errors.append("cycles must be an object keyed by inspection_a..inspection_d")
    else:
        for k in EXPECTED_INSPECTIONS:
            v = pred_cycles[k]
            valid = (
                type(v) is list
                and len(v) == 5
                and all(_is_strict_int(x) and 1 <= x <= 5 for x in v)
                and len(set(v)) == 5
                and v[0] == 1
            )
            if not valid:
                errors.append(f"cycles[{k}] must be a 5-element permutation of 1..5 starting with 1")
                cycle_details[k] = False
            else:
                ok = v == gt["cycles"][k]
                cycle_details[k] = ok
                if ok:
                    cycles_correct += 1

    # 3. Validate broken_grousers
    pred_broken = data["broken_grousers"]
    broken_correct = 0
    broken_details: dict[str, bool] = {}
    if type(pred_broken) is not dict or set(pred_broken.keys()) != set(EXPECTED_INSPECTIONS):
        errors.append("broken_grousers must be an object keyed by inspection_a..inspection_d")
    else:
        for k in EXPECTED_INSPECTIONS:
            v = pred_broken[k]
            valid = (
                type(v) is list
                and all(_is_strict_int(x) and 1 <= x <= 19 for x in v)
                and len(set(v)) == len(v)
                and v == sorted(v)
            )
            if not valid:
                errors.append(f"broken_grousers[{k}] must be a strictly increasing list of ints in 1..19")
                broken_details[k] = False
            else:
                ok = v == gt["broken_grousers"][k]
                broken_details[k] = ok
                if ok:
                    broken_correct += 1

    reward = 1 if (not errors and order_exact and cycles_correct == 4 and broken_correct == 4) else 0
    report = {
        "reward": reward,
        "schema_valid": len(errors) == 0,
        "errors": errors,
        "chronological_order_exact": order_exact,
        "cycles_correct": cycles_correct,
        "cycles_total": 4,
        "cycle_details": cycle_details,
        "broken_grousers_correct": broken_correct,
        "broken_grousers_total": 4,
        "broken_details": broken_details,
        "total_components_correct": int(order_exact) + cycles_correct + broken_correct,
        "total_components": 9,
    }
    _write_outputs(log_dir, reward, report)


if __name__ == "__main__":
    main()
