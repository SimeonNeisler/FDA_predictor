# FDA Decision Prediction Project

## Overview

This project builds a structured dataset of **FDA drug approval outcomes (NDA/BLA)** and uses it to train **machine learning models that predict regulatory decisions**.

---

## Goals

1. **Create a clean, queryable database** of:
   - FDA drug approvals, CRLs (Complete Response Letters), and denials
   - Key drug/company features that may influence outcomes

2. **Develop machine learning models** that:
   - Predict the probability of **approval vs non-approval (CRL)** at the time of the first-cycle PDUFA decision
   - Provide **probabilistic outputs** to guide position sizing and risk management in an options trading framework

---

## Key Features Captured

Each decision event includes:

- **Basic event data:**
  - Drug name
  - Sponsor Name
  - Sponsor Ticker
  - Indications
  - Decision date
  - Decision type (approval / CRL / denial)

- **Regulatory features:**
  - Advisory committee approval vote count
  - Advisory committee rejection vote count
  - Breakthrough therapy designation
  - Priority review designation
  - Orphan drug status
  - Accelerated approval
  - Fast track
  - Supplemental application
  - Resubmission

- **Contextual features:**
  - Sponsor’s **market cap** on the decision date
  - **Political party** of the administration at the time
  - **EMA approval status** (whether the same drug was approved in Europe)
  - **Application type:** NDA, BLA, 505(b)(2)

---

## Data Sources

- **Drugs@FDA** – Historical approvals
- **BioPharmCatalyst** – FDA calendar (approvals, CRLs, denials)
- **Company press releases / SEC filings** – Confirmation of CRLs and denials
- **EMA Medicines Database** – EMA approval history
- **Market data APIs** – Historical market cap (Polygon, Finnhub, Yahoo, etc.)

*(Future version: integrate trial-level features from ClinicalTrials.gov.)*

---

## Database Schema

The project uses **PostgreSQL** with the main table:

### Table: fda_decisions

- `decision_date`
- `drug_name`
- `decision_type` (approval / crl / denial)
- `sponsor_ticker`
- `indications`
- `advisory_committee_pos` / `advisory_committee_neg`
- `administration_party`
- `breakthrough`, `priority_review`, `orphan_drug`, `accelerated_approval`, `fast_track`
- `ema_approval`
- `market_cap`
- `application_type`

**Indexes** are maintained for `decision_date`, `(sponsor_ticker, decision_date)`, and `decision_type`.

---

## Planned Pipeline

### Extract
- Scrape approval and CRL data from FDA and BioPharmCatalyst
- Pull market cap and EMA data

### Transform
- Normalize company names and tickers
- Merge datasets
- Assign decision types (approval / CRL / denial)

### Load
- Insert structured records into PostgreSQL

### Modeling
- Use the database as a feature store for:
  - Binary models (approval vs not approved)
  - Multiclass models (approval / CRL / denial)

---

## Future Directions

- **Clinical trial data integration (Phase 2):**
  - Link trials from ClinicalTrials.gov to decisions
  - Use NLP to extract trial outcomes and endpoints as features

- **Market reaction modeling:**
  - Quantify historical stock price reactions to different outcomes
  - Extend predictive models to forecast **magnitude of price move**

---

## Project Status

- **Schema:** Initial schema created in PostgreSQL
- **ETL:** In progress – focusing first on approvals, then CRLs
- **Modeling:** Planned after v1 dataset population

---

## Requirements

- PostgreSQL 14+
- Python 3.10+
  - `requests`, `beautifulsoup4`, `sqlalchemy`, `pandas`

---

## Disclaimer

This project is for research and educational purposes. It is **not financial advice**.
