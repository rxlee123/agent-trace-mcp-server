"""Offline OTLP/agent trace analysis; accepts OTLP JSON and JSONL spans."""
import json
import math


def _num(value):
    if isinstance(value, dict):
        value = value.get("uintValue", value.get("intValue", value.get("doubleValue", value.get("value", 0))))
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def _attrs(attrs):
    if isinstance(attrs, dict):
        return attrs
    return {x.get("key", ""): x.get("value", {}) for x in attrs or [] if isinstance(x, dict)}


def normalize_spans(data):
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except json.JSONDecodeError:
            data = [json.loads(line) for line in data.splitlines() if line.strip()]
    if isinstance(data, list):
        spans = data
    else:
        spans = data.get("spans", []) if isinstance(data, dict) else []
        if not spans and isinstance(data, dict):
            spans = [s for rs in data.get("resourceSpans", []) for ss in rs.get("scopeSpans", rs.get("instrumentationLibrarySpans", [])) for s in ss.get("spans", [])]
    result = []
    for i, raw in enumerate(spans):
        a = _attrs(raw.get("attributes", {}))
        start_ms_explicit = "start_ms" in raw
        end_ms_explicit = "end_ms" in raw
        start = _num(raw.get("startTimeUnixNano", raw.get("start_time_unix_nano", raw.get("start_ns", raw.get("start_ms", raw.get("startTime", 0))))))
        end = _num(raw.get("endTimeUnixNano", raw.get("end_time_unix_nano", raw.get("end_ms", raw.get("endTime", 0)))))
        # OTLP timestamps are nanoseconds; explicit *_ms is milliseconds.
        start_ms = start if start_ms_explicit else start / 1e6
        end_ms = end if end_ms_explicit else end / 1e6
        parent = raw.get("parentSpanId", raw.get("parent_span_id", "")) or ""
        status = raw.get("status", {})
        code = status.get("code", 0) if isinstance(status, dict) else status
        error = bool(raw.get("error", False)) or str(code).upper() in ("2", "ERROR", "STATUS_CODE_ERROR")
        token = sum(_num(v) for k, v in a.items() if "token" in k.lower())
        cost = sum(_num(v) for k, v in a.items() if "cost" in k.lower())
        result.append({"span_id": str(raw.get("spanId", raw.get("span_id", raw.get("id", i)))), "parent_span_id": str(parent), "name": str(raw.get("name", raw.get("operation", "span"))), "start_ms": start_ms, "end_ms": end_ms, "duration_ms": max(0, end_ms-start_ms), "error": error, "attributes": a, "tokens": token, "cost": cost})
    return result


def _tree(spans):
    byid = {s["span_id"]: dict(s, children=[]) for s in spans}
    roots = []
    for s in byid.values():
        p = byid.get(s["parent_span_id"])
        (p["children"] if p else roots).append(s)
    return roots, byid


def _critical(spans):
    roots, _ = _tree(spans)
    best = (0.0, [])
    def walk(node, total, path):
        nonlocal best
        total += node["duration_ms"]
        path = path + [node["span_id"]]
        if total > best[0]: best = (total, path)
        for child in node["children"]: walk(child, total, path)
    for r in roots: walk(r, 0, [])
    return best


def parse_otlp_trace(trace):
    spans = normalize_spans(trace)
    roots, _ = _tree(spans)
    critical, path = _critical(spans)
    return {"span_count": len(spans), "error_spans": sum(s["error"] for s in spans), "total_duration_ms": round(max((s["end_ms"] for s in spans), default=0)-min((s["start_ms"] for s in spans), default=0), 3), "critical_path_ms": round(critical, 3), "critical_path": path, "token_sum": sum(s["tokens"] for s in spans), "cost_sum": round(sum(s["cost"] for s in spans), 8), "roots": roots, "spans": spans}


def detect_trace_anomalies(trace, tail_factor=3.0):
    spans = normalize_spans(trace)
    ids = {s["span_id"] for s in spans}
    durations = sorted(s["duration_ms"] for s in spans)
    median = durations[len(durations)//2] if durations else 0
    flags = []
    counts = {}
    for s in spans:
        if s["parent_span_id"] and s["parent_span_id"] not in ids:
            flags.append({"type":"orphaned_span", "span_id":s["span_id"], "parent_span_id":s["parent_span_id"]})
        counts[s["name"]] = counts.get(s["name"], 0)+1
        if median > 0 and s["duration_ms"] > median*tail_factor:
            flags.append({"type":"tail_latency_outlier", "span_id":s["span_id"], "duration_ms":s["duration_ms"], "median_ms":median})
        if s["error"]:
            flags.append({"type":"error", "span_id":s["span_id"], "name":s["name"]})
    for name, count in counts.items():
        if count >= 3:
            flags.append({"type":"retry_loop", "name":name, "count":count})
        if count >= 2:
            flags.append({"type":"duplicate_tool_invocation", "name":name, "count":count})
    if sum(s["error"] for s in spans) >= 2:
        flags.append({"type":"error_cascade", "error_count":sum(s["error"] for s in spans)})
    return {"anomaly_count":len(flags), "anomalies":flags}


def compute_span_waterfall(trace):
    spans = normalize_spans(trace)
    roots, _ = _tree(spans)
    rows = []
    def visit(s, depth):
        child_union = 0.0
        intervals = sorted((max(s["start_ms"], c["start_ms"]), min(s["end_ms"], c["end_ms"])) for c in s["children"] if c["end_ms"] > s["start_ms"] and c["start_ms"] < s["end_ms"])
        cursor = s["start_ms"]
        for a,b in intervals:
            a=max(a,cursor)
            if b>a: child_union += b-a; cursor=b
        rows.append({"span_id":s["span_id"], "name":s["name"], "parent_span_id":s["parent_span_id"], "depth":depth, "offset_ms":round(s["start_ms"]-(min((x["start_ms"] for x in spans),default=0)),3), "duration_ms":round(s["duration_ms"],3), "self_time_ms":round(max(0,s["duration_ms"]-child_union),3), "error":s["error"]})
        for child in sorted(s["children"], key=lambda x:x["start_ms"]): visit(child, depth+1)
    for r in sorted(roots,key=lambda x:x["start_ms"]): visit(r,0)
    return {"rows":rows, "span_count":len(rows)}


def diff_agent_traces(baseline, candidate, max_latency_regression_pct=20, max_span_growth_pct=30, max_new_errors=0, max_tool_repeats=3):
    b, c = parse_otlp_trace(baseline), parse_otlp_trace(candidate)
    ba, ca = detect_trace_anomalies(baseline), detect_trace_anomalies(candidate)
    base_ms, cand_ms = b["critical_path_ms"], c["critical_path_ms"]
    latency_pct = ((cand_ms-base_ms)/base_ms*100) if base_ms else (100.0 if cand_ms else 0.0)
    span_pct = ((c["span_count"]-b["span_count"])/b["span_count"]*100) if b["span_count"] else (100.0 if c["span_count"] else 0.0)
    new_errors=max(0,c["error_spans"]-b["error_spans"])
    repeats=sum(x["count"] for x in ca["anomalies"] if x["type"]=="retry_loop")
    checks={"latency_regression":latency_pct <= max_latency_regression_pct, "span_count_bloat":span_pct <= max_span_growth_pct, "new_errors":new_errors <= max_new_errors, "tool_loop_regression":repeats <= max_tool_repeats}
    return {"passed":all(checks.values()), "checks":checks, "baseline_critical_path_ms":base_ms, "candidate_critical_path_ms":cand_ms, "latency_change_pct":round(latency_pct,2), "baseline_span_count":b["span_count"], "candidate_span_count":c["span_count"], "span_count_change_pct":round(span_pct,2), "new_errors":new_errors, "tool_repeats":repeats}
