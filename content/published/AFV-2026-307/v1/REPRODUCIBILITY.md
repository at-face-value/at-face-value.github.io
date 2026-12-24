# Reproduce the Kiribati earnings-timing check

Run from this directory with Python 3.10 or newer. The script uses only the standard library and requires no network access.

~~~console
python rebuild.py
~~~

The input is the numeric transcription of Table A8.3, physical PDF pages 41–42 (printed pages 31–32). The source uses dashes for zero gross benefits and parentheses for negative net benefits. The source page for each row is recorded in [table_a8_3.csv](table_a8_3.csv). Table A8.4 contains the two sensitivity benchmarks and the 18-year assumption. Appendix 8 footnotes 2 and 4 give the graduate salary basis and the 12% hurdle. Table A10.3, physical PDF page 60 (printed page 50), gives the alternative enrollment figure. [ADB completion report, Appendix 8](https://www.adb.org/sites/default/files/project-documents/42291/42291-025-pcr-en.pdf#page=39) · [Table A10.3](https://www.adb.org/sites/default/files/project-documents/42291/42291-025-pcr-en.pdf#page=60)

| Output | Contents |
| --- | --- |
| [annual_cash_flows.csv](annual_cash_flows.csv) | Year 1–48 costs, benefits, net benefits and discounted net benefits for each scenario |
| [cohort_reconstruction.csv](cohort_reconstruction.csv) | Recovered and fitted cohort sizes, benefit amounts, fit residuals and cohort present values |
| [results.json](results.json) | NPV, EIRR, 12% decisions, reconciliation factors and switching values |
| [verification.txt](verification.txt) | Executed comparisons and check status |

The calculation uses year 0 as the valuation date. Payments in the cohort year occur at the end of that project year. The code reports EIRR when the net cash flow changes sign once and the root is bracketed. Scenario decisions use NPV at 12%.

The [technical note source](technical_note.tex) uses the AFV style file beside it. Run pdfLaTeX twice from this directory to compile it.

~~~console
pdflatex -interaction=nonstopmode -halt-on-error technical_note.tex
pdflatex -interaction=nonstopmode -halt-on-error technical_note.tex
~~~

