<!-- engineering-fieldnotes-v7 -->
<div align="center">

<img src="assets/profile-fieldnotes/cover.png" alt="Charan Sai Amuru — Software engineer. AI, backend, data and reliability." width="100%" />

**I like reliable systems, readable code, and bugs that reproduce before the demo.**

[Portfolio](https://aboutcharanamuru.netlify.app/) · [LinkedIn](https://www.linkedin.com/in/charansaiamuru/) · [Interactive fieldnotes](https://charansaiamuru.github.io/CHARANSAIAMURU/fieldnotes/) · [All repositories](https://github.com/CHARANSAIAMURU?tab=repositories)

</div>

## 01 / Selected work

### How do you make a replay safe?

<a href="https://github.com/CHARANSAIAMURU/distributed-cdc-replication"><img src="assets/profile-fieldnotes/cdc-evidence.png" alt="Captured CDC result: initial 2 changes, resumed 2 changes, duplicate replay 0 changes." width="100%" /></a>

**[CDC & Replication](https://github.com/CHARANSAIAMURU/distributed-cdc-replication)** — A local replication lab that uses SQLite triggers to capture changes and transactional checkpoints to resume without reapplying processed events. The recorded replay applies zero additional changes.

`Python` · `SQLite` · `Idempotency`  
[Implementation](https://github.com/CHARANSAIAMURU/distributed-cdc-replication/blob/main/project.py) · [Captured JSON](https://github.com/CHARANSAIAMURU/distributed-cdc-replication/blob/main/demo/result.json) · [Test log](https://github.com/CHARANSAIAMURU/distributed-cdc-replication/blob/main/demo/tests.log)

### Three different kinds of engineering problems

**[AegisMesh](https://github.com/CHARANSAIAMURU/aegismesh-federated-ai)** · `Python` · `FastAPI`  
Federated learning, robust aggregation and reproducible adversarial simulations. [Dashboard preview](https://github.com/CHARANSAIAMURU/aegismesh-federated-ai/blob/main/docs/dashboard_preview.png)

**[LinkForge](https://github.com/CHARANSAIAMURU/linkforge)** · `Go` · `React` · `TypeScript`  
Layered REST API, Base62 encoding, LRU cache and asynchronous click analytics. [Architecture & setup](https://github.com/CHARANSAIAMURU/linkforge#readme)

**[Enterprise Data Copilot](https://github.com/CHARANSAIAMURU/enterprise-rag-data-copilot)** · `Python` · `FastAPI`  
Local grounded retrieval with citations; Azure integration separated behind adapters. [Implementation notes](https://github.com/CHARANSAIAMURU/enterprise-rag-data-copilot#readme)

### Decisions, not just predictions

<a href="https://github.com/CHARANSAIAMURU/real-time-fraud-detection"><img src="assets/profile-fieldnotes/fraud-evidence.png" alt="Synthetic held-out accuracy 94.5 percent; example review score 0.868 and allow score 0.124." width="100%" /></a>

**[Fraud Detection Lab](https://github.com/CHARANSAIAMURU/real-time-fraud-detection)** — Logistic regression trained from scratch using synthetic transactions. [Evaluation JSON](https://github.com/CHARANSAIAMURU/real-time-fraud-detection/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/real-time-fraud-detection/blob/main/demo/tests.log)

**[Autonomous Cloud Management](https://github.com/CHARANSAIAMURU/autonomous-cloud-management)** — Integrated local telemetry, log replication, anomaly detection, rule-based investigation and approved simulated recovery. [Captured incident](https://github.com/CHARANSAIAMURU/autonomous-cloud-management/blob/main/demo/result.json)

## 02 / Engineering lab

20 runnable reference projects across six domains. Each includes code, captured demo outputs, tests and production design notes. Cloud, GPU and physical hardware targets are not claimed as live deployments.

<details>
<summary><b>AI engineering</b> — 3 projects</summary>

| Project | Inspect |
| :--- | :--- |
| [Incident Investigation Agent](https://github.com/CHARANSAIAMURU/autonomous-incident-investigation-agent) | [Output](https://github.com/CHARANSAIAMURU/autonomous-incident-investigation-agent/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/autonomous-incident-investigation-agent/blob/main/demo/tests.log) |
| [Secure RAG](https://github.com/CHARANSAIAMURU/enterprise-secure-rag) | [Output](https://github.com/CHARANSAIAMURU/enterprise-secure-rag/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/enterprise-secure-rag/blob/main/demo/tests.log) |
| [LLM Inference Gateway](https://github.com/CHARANSAIAMURU/multi-tenant-llm-inference-gateway) | [Output](https://github.com/CHARANSAIAMURU/multi-tenant-llm-inference-gateway/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/multi-tenant-llm-inference-gateway/blob/main/demo/tests.log) |

</details>

<details>
<summary><b>Data engineering</b> — 3 projects</summary>

| Project | Inspect |
| :--- | :--- |
| [Transaction Processing](https://github.com/CHARANSAIAMURU/real-time-transaction-processing) | [Output](https://github.com/CHARANSAIAMURU/real-time-transaction-processing/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/real-time-transaction-processing/blob/main/demo/tests.log) |
| [CDC & Replication](https://github.com/CHARANSAIAMURU/distributed-cdc-replication) | [Output](https://github.com/CHARANSAIAMURU/distributed-cdc-replication/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/distributed-cdc-replication/blob/main/demo/tests.log) |
| [Transactional Lakehouse](https://github.com/CHARANSAIAMURU/transactional-data-lakehouse) | [Output](https://github.com/CHARANSAIAMURU/transactional-data-lakehouse/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/transactional-data-lakehouse/blob/main/demo/tests.log) |

</details>

<details>
<summary><b>ML engineering</b> — 3 projects</summary>

| Project | Inspect |
| :--- | :--- |
| [Fraud Detection Engine](https://github.com/CHARANSAIAMURU/real-time-fraud-detection) | [Output](https://github.com/CHARANSAIAMURU/real-time-fraud-detection/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/real-time-fraud-detection/blob/main/demo/tests.log) |
| [Distributed Training Lab](https://github.com/CHARANSAIAMURU/distributed-ml-training-platform) | [Output](https://github.com/CHARANSAIAMURU/distributed-ml-training-platform/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/distributed-ml-training-platform/blob/main/demo/tests.log) |
| [Recommendation Engine](https://github.com/CHARANSAIAMURU/real-time-recommendation-engine) | [Output](https://github.com/CHARANSAIAMURU/real-time-recommendation-engine/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/real-time-recommendation-engine/blob/main/demo/tests.log) |

</details>

<details>
<summary><b>DevOps &amp; reliability</b> — 3 projects</summary>

| Project | Inspect |
| :--- | :--- |
| [Self-Healing Controller](https://github.com/CHARANSAIAMURU/self-healing-kubernetes-platform) | [Output](https://github.com/CHARANSAIAMURU/self-healing-kubernetes-platform/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/self-healing-kubernetes-platform/blob/main/demo/tests.log) |
| [Internal Developer Platform](https://github.com/CHARANSAIAMURU/internal-developer-platform) | [Output](https://github.com/CHARANSAIAMURU/internal-developer-platform/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/internal-developer-platform/blob/main/demo/tests.log) |
| [Multi-Region Recovery](https://github.com/CHARANSAIAMURU/multi-region-disaster-recovery) | [Output](https://github.com/CHARANSAIAMURU/multi-region-disaster-recovery/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/multi-region-disaster-recovery/blob/main/demo/tests.log) |

</details>

<details>
<summary><b>Embedded &amp; edge systems</b> — 3 projects</summary>

| Project | Inspect |
| :--- | :--- |
| [ECU Diagnostics Test Bench](https://github.com/CHARANSAIAMURU/automotive-ecu-diagnostics) | [Output](https://github.com/CHARANSAIAMURU/automotive-ecu-diagnostics/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/automotive-ecu-diagnostics/blob/main/demo/tests.log) |
| [Secure Firmware Updates](https://github.com/CHARANSAIAMURU/secure-firmware-update-platform) | [Output](https://github.com/CHARANSAIAMURU/secure-firmware-update-platform/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/secure-firmware-update-platform/blob/main/demo/tests.log) |
| [Industrial Maintenance](https://github.com/CHARANSAIAMURU/industrial-predictive-maintenance) | [Output](https://github.com/CHARANSAIAMURU/industrial-predictive-maintenance/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/industrial-predictive-maintenance/blob/main/demo/tests.log) |

</details>

<details>
<summary><b>Integrated engineering systems</b> — 5 projects</summary>

| Project | Inspect |
| :--- | :--- |
| [Intelligent Automotive Fleet](https://github.com/CHARANSAIAMURU/intelligent-automotive-fleet) | [Output](https://github.com/CHARANSAIAMURU/intelligent-automotive-fleet/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/intelligent-automotive-fleet/blob/main/demo/tests.log) |
| [Financial Fraud Prevention](https://github.com/CHARANSAIAMURU/financial-fraud-prevention-platform) | [Output](https://github.com/CHARANSAIAMURU/financial-fraud-prevention-platform/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/financial-fraud-prevention-platform/blob/main/demo/tests.log) |
| [Autonomous Smart Warehouse](https://github.com/CHARANSAIAMURU/autonomous-smart-warehouse) | [Output](https://github.com/CHARANSAIAMURU/autonomous-smart-warehouse/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/autonomous-smart-warehouse/blob/main/demo/tests.log) |
| [Healthcare Equipment Infrastructure](https://github.com/CHARANSAIAMURU/intelligent-healthcare-equipment) | [Output](https://github.com/CHARANSAIAMURU/intelligent-healthcare-equipment/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/intelligent-healthcare-equipment/blob/main/demo/tests.log) |
| [Autonomous Cloud Management](https://github.com/CHARANSAIAMURU/autonomous-cloud-management) | [Output](https://github.com/CHARANSAIAMURU/autonomous-cloud-management/blob/main/demo/result.json) · [Tests](https://github.com/CHARANSAIAMURU/autonomous-cloud-management/blob/main/demo/tests.log) |

</details>

## 03 / Tools & engineering habits

**Build:** Python · Go · C#/.NET · C · TypeScript · SQL · FastAPI · React · Node.js · Git · Docker

**Understand:** APIs · SQL · retrieval · replication · model evaluation · tests · auditability · failure scenarios

**Explore next:** Azure · Kubernetes · Terraform · real distributed workloads · cloud deployment · hardware integration · load testing

I enjoy connecting AI, backend services and reliable data systems. My approach: reproduce the problem, simplify the architecture, test the boundary cases and document what remains unknown.

<details>
<summary><b>Read the incident report nobody asked for</b></summary>

```text
Incident:   Everything worked yesterday.
Root cause: Yesterday was not a controlled test environment.
Action:     Write a reproducible test.
Status:     Coffee is still not a recovery strategy.
```

</details>

---

<div align="center">

**Read the code. Follow the evidence. Break the assumptions.**

[Interactive fieldnotes](https://charansaiamuru.github.io/CHARANSAIAMURU/fieldnotes/) · [Developer console](https://charansaiamuru.github.io/CHARANSAIAMURU/dev-console/) · [Portfolio](https://aboutcharanamuru.netlify.app/)

</div>
