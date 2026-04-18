# Load Test Scenarios

## Scenario 1 — Baseline
- Users: 10
- Spawn rate: 2 users/sec
- Duration: 3 minutes
- Purpose: establish normal operating behaviour

## Scenario 2 — Moderate Burst
- Users: 50
- Spawn rate: 10 users/sec
- Duration: 2 minutes
- Purpose: test sudden increased load

## Scenario 3 — Heavy Burst
- Users: 100
- Spawn rate: 20 users/sec
- Duration: 2 minutes
- Purpose: test stronger burst-load stress

## Repetitions
- Each scenario will be run 5 times in static deployment
- Each scenario will be run 5 times in scaled deployment

## Core Metrics
- Latency
- Throughput
- Error rate