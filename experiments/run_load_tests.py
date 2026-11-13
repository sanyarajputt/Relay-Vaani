
import csv
import time
import uuid
import threading
import statistics
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

from app.capacity.manager import CapacityManager
from app.simulator.standin import StandInService


RESULTS_FILE = "experiments/results_5_scenarios.csv"
SUMMARY_FILE = "experiments/load_test_summary.csv"

RESULT_COLUMNS = [
    "request_id",
    "scenario",
    "source",
    "start_time",
    "first_token_ms",
    "total_ms",
    "status",
    "retries",
    "tokens_in",
    "tokens_out",
    "retrieval_setting",
    "answer_grade",
]

SUMMARY_COLUMNS = [
    "scenario",
    "requests",
    "duration_seconds",
    "offered_rate_rps",
    "success_count",
    "success_percent",
    "rate_limited_count",
    "rate_limited_percent",
    "timeout_count",
    "timeout_percent",
    "retries_per_request",
    "peak_in_flight",
    "total_p50_ms",
    "total_p95_ms",
    "total_p99_ms",
]


def percentile(values, p):
    if not values:
        return ""

    ordered = sorted(values)

    if len(ordered) == 1:
        return round(ordered[0], 2)

    position = (len(ordered) - 1) * p
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower

    result = (
        ordered[lower] * (1 - fraction)
        + ordered[upper] * fraction
    )
    return round(result, 2)


def run_scenario(config):
    scenario = config["name"]

    service = StandInService(
        base_latency_ms=200,
        failure_rate=0.0,
        rpm_limit=config["rpm"],
        tpm_limit=config["tpm"],
        daily_token_limit=config["daily_limit"],
        slowdown_per_request_ms=50,
    )

    manager = CapacityManager(
        service=service,
        max_concurrent=config["workers"],
        local_tpm_limit=100000,
        local_rpm_limit=1000,
    )

    rows = []
    lock = threading.Lock()
    in_flight = 0
    peak_in_flight = 0

    def make_request(index):
        nonlocal in_flight, peak_in_flight

        request_id = str(uuid.uuid4())
        start_time = datetime.now(timezone.utc).isoformat()
        started = time.perf_counter()

        with lock:
            in_flight += 1
            peak_in_flight = max(peak_in_flight, in_flight)

        row = {
            "request_id": request_id,
            "scenario": scenario,
            "source": "stand-in",
            "start_time": start_time,
            "first_token_ms": "",
            "total_ms": "",
            "status": "error",
            "retries": 0,
            "tokens_in": 0,
            "tokens_out": 0,
            "retrieval_setting": "hybrid_top5",
            "answer_grade": "",
        }

        messages = [{
            "role": "user",
            "content": (
                f"Request {index}: Explain one key idea "
                "from the research papers."
            ),
        }]

        try:
            result = manager.generate(
                messages,
                max_completion_tokens=150,
            )

            row["status"] = "ok"
            row["total_ms"] = result["total_ms"]
            row["tokens_in"] = result["tokens_in"]
            row["tokens_out"] = result["tokens_out"]

        except Exception as exc:
            status_code = getattr(exc, "status_code", None)

            if status_code == 429:
                row["status"] = "rate_limited"
            elif isinstance(exc, TimeoutError):
                row["status"] = "timeout"
            elif "capacity exhausted" in str(exc).lower():
                row["status"] = "rate_limited"    
            else:
                row["status"] = "error"

            row["total_ms"] = round(
                (time.perf_counter() - started) * 1000,
                2,
            )

        finally:
            with lock:
                in_flight -= 1
                rows.append(row)

    scenario_started = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=config["workers"]
    ) as executor:
        futures = []

        for index in range(config["requests"]):
            futures.append(
                executor.submit(make_request, index + 1)
            )

            if config["interval"] > 0:
                time.sleep(config["interval"])

        for future in futures:
            future.result()

    duration = time.perf_counter() - scenario_started

    statuses = [row["status"] for row in rows]
    success_rows = [
        row for row in rows if row["status"] == "ok"
    ]
    successful_latencies = [
        float(row["total_ms"]) for row in success_rows
    ]

    total = len(rows)
    success = statuses.count("ok")
    limited = statuses.count("rate_limited")
    timeout = statuses.count("timeout")
    retries = sum(int(row["retries"]) for row in rows)

    summary = {
        "scenario": scenario,
        "requests": total,
        "duration_seconds": round(duration, 3),
        "offered_rate_rps": round(total / duration, 3),
        "success_count": success,
        "success_percent": round(success / total * 100, 2),
        "rate_limited_count": limited,
        "rate_limited_percent": round(limited / total * 100, 2),
        "timeout_count": timeout,
        "timeout_percent": round(timeout / total * 100, 2),
        "retries_per_request": round(retries / total, 2),
        "peak_in_flight": peak_in_flight,
        "total_p50_ms": percentile(successful_latencies, 0.50),
        "total_p95_ms": percentile(successful_latencies, 0.95),
        "total_p99_ms": percentile(successful_latencies, 0.99),
    }

    print(f"\n--- {scenario.upper()} ---")
    for key, value in summary.items():
        print(f"{key}: {value}")

    print("Stand-in:", service.snapshot())
    print("Capacity:", manager.snapshot())

    return rows, summary


def main():
    scenarios = [
        {
            "name": "steady",
            "requests": 12,
            "interval": 0.5,
            "workers": 3,
            "rpm": 10,
            "tpm": 8000,
            "daily_limit": None,
        },
        {
            "name": "burst",
            "requests": 20,
            "interval": 0,
            "workers": 10,
            "rpm": 10,
            "tpm": 8000,
            "daily_limit": None,
        },
        {
            "name": "sustained_overload",
            "requests": 40,
            "interval": 0.05,
            "workers": 10,
            "rpm": 10,
            "tpm": 8000,
            "daily_limit": None,
        },
        {
            "name": "halved_rpm_limit",
            "requests": 12,
            "interval": 0.5,
            "workers": 3,
            "rpm": 5,
            "tpm": 8000,
            "daily_limit": None,
        },
        {
            "name": "daily_budget_exhausted",
            "requests": 8,
            "interval": 0,
            "workers": 4,
            "rpm": 100,
            "tpm": 10000,
            "daily_limit": 500,
        },
    ]

    all_rows = []
    all_summaries = []

    for config in scenarios:
        rows, summary = run_scenario(config)
        all_rows.extend(rows)
        all_summaries.append(summary)

    with open(
        RESULTS_FILE,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=RESULT_COLUMNS,
        )
        writer.writeheader()
        writer.writerows(all_rows)

    with open(
        SUMMARY_FILE,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=SUMMARY_COLUMNS,
        )
        writer.writeheader()
        writer.writerows(all_summaries)

    print("\n================================")
    print("ALL FIVE SCENARIOS COMPLETED")
    print(f"Request records: {len(all_rows)}")
    print(f"Raw results: {RESULTS_FILE}")
    print(f"Summary: {SUMMARY_FILE}")
    print("================================")


if __name__ == "__main__":
    main()
