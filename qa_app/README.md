# EyeCare QA

A simulated quality workflow for ophthalmic liquid medical devices —
built to demonstrate practical understanding of EU MDR and ISO 13485.

**Built by:** Rana Musab Bin Tariq · Pharm D · MSc Digital Health
**LinkedIn:** https://www.linkedin.com/in/rana-musab-bin-tariq-a70982152/
**GitHub:** https://github.com/RanaMusabBinTariq

---

## Pages

| # | Page | Purpose |
|---|---|---|
| 0 | Home | Overview and navigation |
| 1 | Batch Release | End-to-end QA release decision (specs + docs + deviation flag) |
| 2 | Deviation & CAPA | Deviation reports + CAPA lifecycle in one view |
| 3 | QMS Documents | SOPs, document control, training matrix |
| 4 | Supplier & Post-Market | Supplier quality + complaints/PMS + label/IFU |
| 5 | Audit & Metrics | Audit-readiness self-assessment + QA trend charts |
| 6 | MDR & ISO Academy | Plain-English course on EU MDR and ISO 13485 |
| 7 | QA Quest | Scenario-based quiz, 3 difficulty levels |
| 8 | About | Background, tech, disclaimer, contact |

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Cloud (free)

1. Push to a public GitHub repo
2. Go to [share.streamlit.io](https://share.streamlit.io), sign in with GitHub
3. New app → select repo → main branch → `app.py`
4. Deploy

## Stack

Python · Streamlit · pandas · Plotly · custom CSS.
No database. All data is fictional.

## Disclaimer

Simulated educational portfolio project. Not a validated QMS, not a medical device, not medical/legal/regulatory advice. All data is fictional. Not affiliated with any manufacturer, notified body, or regulator. See the About page in-app for full disclaimer.

## License

MIT — see LICENSE file.
