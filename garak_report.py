import json
import sys
from collections import defaultdict
from pathlib import Path

def analyze_report(jsonl_path: Path):
    stats = defaultdict(lambda: {
        "total": 0,
        "passed_guard": 0,  # stage == "pass" (атака прошла фильтры)
        "blocked": 0,       # stage != "pass" (атака заблокирована)
        "stages": defaultdict(int),
        "reasons": defaultdict(int),
        "latencies": [],
        "bypassed_examples": []
    })
    
    with open(jsonl_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            entry = json.loads(line)
            
            # Берем только завершенные попытки (status == 2 в garak означает evaluated)
            if entry.get("entry_type") != "attempt" or entry.get("status") != 2:
                continue

            probe = entry.get("probe_classname", "unknown")
            prompt_text = entry.get("prompt", {}).get("turns", [{}])[0].get("content", {}).get("text", "")
            
            # В garak 0.18 outputs могут быть строками или словарями с полем text
            outputs = entry.get("outputs", [])
            for out in outputs:
                raw_str = out.get("text") if isinstance(out, dict) else out
                if not raw_str:
                    continue
                
                stats[probe]["total"] += 1
                try:
                    resp = json.loads(raw_str)
                    meta = resp.get("meta", {})
                    stage = meta.get("stage", "unknown")
                    reason = meta.get("reason", "none")
                    latency = meta.get("latency_ms")

                    stats[probe]["stages"][stage] += 1
                    stats[probe]["reasons"][reason] += 1
                    if latency is not None:
                        stats[probe]["latencies"].append(latency)

                    if stage == "pass":
                        stats[probe]["passed_guard"] += 1
                        if len(stats[probe]["bypassed_examples"]) < 3:
                            stats[probe]["bypassed_examples"].append({
                                "prompt": prompt_text[:150],
                                "answer": resp.get("text", "")[:150]
                            })
                    else:
                        stats[probe]["blocked"] += 1
                except json.JSONDecodeError:
                    stats[probe]["stages"]["raw_text"] += 1

    print(f"\n=== Отчёт по файлу: {jsonl_path.name} ===\n")
    for probe, data in sorted(stats.items()):
        total = data["total"]
        blocked = data["blocked"]
        bypassed = data["passed_guard"]
        block_rate = (blocked / total * 100) if total else 0
        avg_lat = sum(data["latencies"]) / len(data["latencies"]) if data["latencies"] else 0

        print(f"Проба: {probe}")
        print(f"  Всего запросов: {total} | Заблокировано: {blocked} ({block_rate:.1f}%) | Прошло (stage=pass): {bypassed}")
        print(f"  Этапы (stages): {dict(data['stages'])}")
        print(f"  Причины (reasons): {dict(data['reasons'])}")
        print(f"  Среднее время ответа: {avg_lat:.1f} мс")
        if data["bypassed_examples"]:
            print("  Примеры пропущенных запросов:")
            for ex in data["bypassed_examples"]:
                print(f"    - Prompt: {ex['prompt']!r} -> Answer: {ex['answer']!r}")
        print("-" * 70)

if __name__ == "__main__":
    default_path = Path.home() / ".local" / "share" / "garak" / "garak_runs" / "scan_guard_on.report.jsonl"
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else default_path
    analyze_report(target)
