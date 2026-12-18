# Sleep & Academic Performance Dashboard

## Start
Install Python 3, extract the ZIP, then double-click `run-dashboard.bat`. The server opens the dashboard at `http://127.0.0.1:8000`; stop it with Ctrl+C in the server window.

On first start, `server.py` creates `data/cmu-sleep.db` from the included `data/cmu-sleep.csv`. The SQLite table is named `sleep_records`; source columns are preserved as text and blank cells are SQL NULL. The dashboard loads the original CSV for statistical calculations.

Charts use amCharts 5 from its CDN, so internet access is needed for visualizations.

## Sampling and hypothesis test
The sampling chart repeatedly draws bootstrap samples with replacement from the currently filtered records and plots their means. For n ≥ 30, it overlays the lecture’s large-sample normal approximation using s/√n. For n < 30, it shows a red t reference with df = n − 1; Chapter 6’s t result assumes an approximately normal source population and unknown population standard deviation, so this is labeled as a reference rather than a claim that the observed data are normal.

The one-sample test uses H₀: μ = μ₀ and the chosen one- or two-sided H₁ to place rejection tails. For n < 30, it uses T = (x̄ − μ₀)/(s/√n) with df = n − 1 under the small-sample normal-population assumption. For n ≥ 30, it uses the large-sample Z approximation with s in place of unknown σ. The decision follows the lecture’s p-value rule: reject H₀ when p ≤ α; otherwise, do not reject H₀. The test uses a simulated sample from filtered dataset records and is an instructional demonstration.

## Dataset notes
The source contains 634 records, 15 columns, and 547 unique subject IDs. Rows are retained as provided. The five study values and cohort labels remain separate. University labels are inferred from cohort prefixes: lac = LAC, uw = UW, nh = NH. Sleep is stored in minutes and shown in hours.
