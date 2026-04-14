markdown
# PAPDI: A Multi-Layered Proactive Framework for Securing LLMs

## Overview
This repository contains the core algorithmic implementation of the PAPDI framework, a 5-layer proactive security pipeline designed to shield Large Language Models (LLMs) from advanced cyber threats such as Prompt Injection, Obfuscation (Base64), and Policy Violations.

## Architecture
The system is built as a lightweight Python library (`papdi_engine.py`) consisting of:
* **Layer 1:** Structural Gatekeeper (Size & Null-byte validation)
* **Layer 2:** QFAA Fast Path (O(1) SHA-256 Hash Lookup)
* **Layer 3:** Policy Enforcement (Topic restrictions)
* **Layer 4:** Deep Verification (Sequential Blocking Queue for Base64 decoding)
* **Layer 5:** Intelligence Layer (Adaptive Learning Loop)

## Project Structure
* `papdi_engine.py`: The core framework class.
* `test_full_papdi.py`: End-to-end scenario testing for all 5 layers.
* `stress_test_5_layers.py`: Scalability and concurrency benchmarking (Simulates 1000 mixed requests).

## How to Run
1. Clone the repository.
2. Ensure Python 3.8+ is installed.
3. Run the scenario test: `python test_full_papdi.py`
4. Run the stress test: `python stress_test_5_layers.py`

## Benchmark Results
* **Throughput:** >2,400 Req/Sec (Full 5-Layer Pipeline)
* **Average Latency:** ~19 ms
* **Concurrency:** Stable under 1000 concurrent mixed requests with zero deadlocks.