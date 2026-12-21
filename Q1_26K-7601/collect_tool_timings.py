"""
SaafHawa tool latency logger (Assignment Q1, Section 2.6).

Times the four tools used by the agent:
  - openmeteo_air_quality : Open-Meteo air-quality API (PM2.5, PM10, US AQI) for Karachi
  - open_meteo            : Open-Meteo weather API (temperature, humidity, wind) for Karachi
  - heat_index            : local NOAA heat-index calculation
  - kb_lookup             : local keyword lookup over the safety knowledge base

Run it on at least two different days, for example:
    python collect_tool_timings.py --runs 25
Each run appends rows to tool_timing_log.csv and prints the medians.
Needs: pip install requests
"""
import argparse
import csv
import datetime as dt
import os
import statistics
import time

import requests

LAT, LON = 24.8607, 67.0011  # Karachi
LOG = "tool_timing_log.csv"
FIELDS = ["timestamp", "date", "tool", "seconds", "http_status", "bytes"]


def t_air_quality():
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {"latitude": LAT, "longitude": LON, "current": "pm2_5,pm10,us_aqi"}
    t0 = time.perf_counter()
    r = requests.get(url, params=params, timeout=30)
    return time.perf_counter() - t0, r.status_code, len(r.content)


def t_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": LAT, "longitude": LON,
              "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"}
    t0 = time.perf_counter()
    r = requests.get(url, params=params, timeout=30)
    return time.perf_counter() - t0, r.status_code, len(r.content)


def heat_index_c(t_c, rh):
    """NOAA Rothfusz regression (computed in F, returned in C)."""
    t = t_c * 9 / 5 + 32
    hi = 0.5 * (t + 61.0 + (t - 68.0) * 1.2 + rh * 0.094)
    if hi >= 80:
        hi = (-42.379 + 2.04901523 * t + 10.14333127 * rh - 0.22475541 * t * rh
              - 6.83783e-3 * t * t - 5.481717e-2 * rh * rh + 1.22874e-3 * t * t * rh
              + 8.5282e-4 * t * rh * rh - 1.99e-6 * t * t * rh * rh)
    return (hi - 32) * 5 / 9


def t_heat_index():
    t0 = time.perf_counter()
    heat_index_c(38.0, 55.0)
    return time.perf_counter() - t0, "local", 0


KB = [
    "During a heatwave avoid outdoor activity between 12:00 and 15:00; drink water every 20 minutes.",
    "Children and elderly people should stay indoors when the heat index exceeds 41 C.",
    "Asthma patients should avoid outdoor exercise when PM2.5 exceeds 35 ug/m3 and carry inhalers.",
    "Outdoor labourers should take a 10-minute shaded break every hour when the heat index exceeds 39 C.",
    "Wear an N95 mask outdoors when the AQI is above 150.",
]


def t_kb_lookup(query="is it safe for my asthmatic child to jog by the sea"):
    t0 = time.perf_counter()
    q = set(query.lower().split())
    max(KB, key=lambda d: len(q & set(d.lower().split())))
    return time.perf_counter() - t0, "local", 0


TOOLS = {
    "openmeteo_air_quality": t_air_quality,
    "open_meteo": t_weather,
    "heat_index": t_heat_index,
    "kb_lookup": t_kb_lookup,
}


def fmt(secs):
    return f"{secs:.8f}" if secs < 0.01 else f"{secs:.4f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=25, help="rounds of all four tools")
    ap.add_argument("--gap", type=float, default=2.0, help="seconds between rounds")
    a = ap.parse_args()

    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(FIELDS)
        for i in range(1, a.runs + 1):
            for name, fn in TOOLS.items():
                now = dt.datetime.now()
                try:
                    secs, status, size = fn()
                except Exception as e:
                    print(f"{name}: failed ({type(e).__name__})")
                    continue
                w.writerow([now.isoformat(timespec="seconds"), now.date().isoformat(),
                            name, fmt(secs), status, size])
                print(f"round {i:2d}  {name:22s} {fmt(secs)} s  status {status}")
            f.flush()
            time.sleep(a.gap)

    rows = list(csv.DictReader(open(LOG)))
    ok = [r for r in rows if r["http_status"] in ("200", "local")]
    days = sorted({r["date"] for r in ok})
    print(f"\n{len(ok)} valid measurements across days {days}")
    for name in TOOLS:
        v = [float(r["seconds"]) for r in ok if r["tool"] == name]
        if v:
            print(f"  {name:22s} n={len(v):3d} median={statistics.median(v):.6f} s")
    vals = [float(r["seconds"]) for r in ok]
    if vals:
        print(f"Median of all measurements = {statistics.median(vals):.4f} s")


if __name__ == "__main__":
    main()
