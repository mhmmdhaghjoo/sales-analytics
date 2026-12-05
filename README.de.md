# Sales analytics in Python

[English](README.md) · **Deutsch** · [![tests](https://github.com/mhmmdhaghjoo/sales-analytics/actions/workflows/tests.yml/badge.svg)](https://github.com/mhmmdhaghjoo/sales-analytics/actions/workflows/tests.yml)

> Fallstudie: [mhmmdhaghjoo.github.io/de/sales-analytics](https://mhmmdhaghjoo.github.io/de/sales-analytics/) · Autor: [Mohammad Haghjoo](https://www.linkedin.com/in/mhmmdhaghjoo/) auf LinkedIn

Die jährliche Vertriebsanalyse eines Online-Großhändlers, in Python auf zwei Jahren echter Rechnungsdaten (etwa eine Million Zeilen):

1. **Wie lief das Jahr?** Nettoumsatz, Bestellungen, Bestellwert, Stornierungen und Länder, Vertriebsjahr gegen Vertriebsjahr.
2. **Was hat die Veränderung getrieben?** Eine Preis-Mengen-Mix-Brücke und eine ABC/XYZ-Analyse des Sortiments.
3. **Welche Kunden tragen das Geschäft?** Kohorten-Bindung und RFM-Segmente mit k-Means.
4. **Wer kauft in den nächsten sechs Monaten?** Regression und Klassifikation, verglichen mit einfachen Regeln.
5. **Wie sieht der Plan aus, und wie weit lag er daneben?** Drei Prognosemethoden, getestet auf einem Halbjahr, das sie nicht kannten, danach Plan gegen Ist nach Monat und Land.

**Tools:** pandas · matplotlib · seaborn · statsmodels · scikit-learn · pytest

![Umsatzbrücke](reports/figures/revenue_bridge.png)

## Wichtigste Ergebnisse
| Frage | Ergebnis |
|---|---|
| Sind wir gewachsen? | **Nettoumsatz +1,9 %, aber 7 % weniger Stück und 4 % weniger Bestellungen.** Das Wachstum kam aus größeren Bestellungen (+7 % Bestellwert) und aus dem Export (+14 %). Großbritannien, 84 % des Umsatzes, stagnierte. |
| Was hat es getrieben? | **Das bestehende Sortiment verlor £1,4 Mio. an Menge. Neue Produkte brachten £1,9 Mio.** Preisänderungen spielten fast keine Rolle. |
| Sind die Stornierungen gestiegen? | **Nein.** Die berichtete Quote stieg von 2,6 % auf 3,1 %, aber eine Bestellung über 74.215 Gläser wurde innerhalb von 16 Minuten erfasst und storniert. Ohne Stornierungen am selben Tag sank die Quote von 1,8 % auf 1,6 %. |
| Wohin gehört die Aufmerksamkeit? | **22 % der Produkte machen 80 % des Umsatzes**, und nur ein Drittel davon verkauft sich gleichmäßig. Die Hälfte des Sortiments macht 5 %. |
| Wer trägt das Geschäft? | **Jeder fünfte Kunde bringt 73 % des Umsatzes.** Ein Drittel hat einmal gekauft und kam nie wieder. |
| Welcher Plan funktioniert? | **"Gleicher Monat im Vorjahr" schlug einen Trendplan und eine Regression** (7 % durchschnittliche Monatsabweichung gegenüber 11–12 %). Wer den schwachen Frühling fortgeschrieben hätte, hätte die Weihnachtssaison zu niedrig geplant. |
| Plan gegen Ist? | **Juni bis November lagen 6,6 % über Plan.** Der September allein lag 20 % darüber. Der Export verursachte die Hälfte der Abweichung bei nur 16 % des Umsatzes. |

Die einseitige Zusammenfassung für die Vertriebsleitung steht in [reports/findings.md](reports/findings.md) (Englisch).

| Das Jahr in KPIs | Plan gegen Ist |
|---|---|
| ![KPI-Übersicht](reports/figures/kpi_overview.png) | ![Plan gegen Ist](reports/figures/plan_variance.png) |

| ABC/XYZ des Sortiments | Prognosetest |
|---|---|
| ![ABC XYZ](reports/figures/abc_xyz.png) | ![Prognose-Backtest](reports/figures/forecast_backtest.png) |

## Die Notebooks
Die Notebooks sind auf Englisch.

| Notebook | Was es zeigt |
|---|---|
| [01_sales_performance](notebooks/01_sales_performance.ipynb) | Eine Vertriebssicht auf die Daten mit protokollierten Bereinigungsregeln; KPI-Tabelle und monatliche KPI-Diagramme; Länder; eine Prüfung der Stornoquote, die die Geschichte ändert |
| [02_products_and_prices](notebooks/02_products_and_prices.ipynb) | Preis-Mengen-Mix-Brücke (die Teile ergeben die Summe, mit Test); ABC-Kurve; ABC/XYZ-Matrix mit Handlungsvorschlag je Klasse |
| [03_customer_segments](notebooks/03_customer_segments.ipynb) | Eine strengere Kundensicht auf die Daten, Heatmap der Kohorten-Bindung, RFM + k-Means mit Elbow und Silhouette, eine Maßnahmentabelle je Segment |
| [04_customer_value](notebooks/04_customer_value.ipynb) | Zeitbasierte Aufteilung, Log-Log-OLS mit robusten Fehlern und Residuenprüfung, logistische Regression mit Odds Ratios, Gradient Boosting, ein Vergleich mit einfachen Regeln |
| [05_sales_forecast](notebooks/05_sales_forecast.ipynb) | Backtest von drei Prognosemethoden (saisonal naiv, naiv × Trend, statsmodels-Regression auf Tagesumsätzen), Plan gegen Ist nach Monat und Land, ein Plan für das nächste Jahr mit Bandbreiten aus dem Backtest |

Die Notebooks sind mit ihren Ausgaben gespeichert, GitHub zeigt also jede Tabelle und jedes Diagramm, ohne etwas auszuführen.

## Entscheidungen, die erwähnenswert sind
- **Zwei Sichten auf dieselben Daten.** Das Vertriebsreporting behält Gastbestellungen und Stornierungen (Nettoumsatz = fakturiert − storniert). Die Kundenanalyse braucht eine Kundennummer und entfernt beides. Jede Sicht protokolliert ihre Bereinigungsregeln mit Zeilenzahlen.
- **Ein Vertriebsjahr läuft von Dezember bis November**, damit jede Weihnachtssaison in einem Jahr bleibt.
- **Zahlen werden geprüft, bevor sie berichtet werden.** Die Stornoquote sah schlechter aus; eine einzige Bestellung erklärte es. Der Effekt neuer Produkte hätte aus umcodierten alten Produkten bestehen können; eine Prüfung der Beschreibungen zeigt, dass das nur 1 % davon ist.
- **Prognosen werden an Daten gemessen, die sie nicht kannten.** Der Plan wird "am 31. Mai" erstellt und mit Juni bis November verglichen. Die einfachste Methode hat gewonnen, und das Notebook sagt das.
- **Brücken und Abweichungen müssen aufgehen.** Die Teile der Preis-Mengen-Mix-Brücke und die Länderabweichungen werden im Code gegen die Summen geprüft.

## Ausführen
Mit Anaconda:
```powershell
conda env create -f environment.yml
conda activate sales-analytics
```
Oder mit Python 3.12:
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Danach:
```powershell
python data/get_data.py        # lädt die Daten herunter und prüft ihren SHA-256
pytest -q                      # Tests für Bereinigungs-, KPI- und Prognosefunktionen
jupyter lab notebooks
```
Der erste Lauf liest die 45 MB große Excel-Datei (etwa eine Minute) und speichert sie als Parquet zwischen.

## Aufbau des Repositorys
| Pfad | Inhalt |
|---|---|
| `data/get_data.py` | Download und Prüfsumme des Datensatzes (Rohdateien liegen nicht in Git) |
| `src/sales/` | Bereinigungssichten, Preis-Mengen-Mix, ABC/XYZ, Stornoprüfung, Prognosefunktionen, Diagrammstil |
| `notebooks/` | Die fünf Analysen, mit Ausgaben gespeichert |
| `reports/` | Ergebnisse für die Vertriebsleitung, Diagramme |
| `tests/` | pytest-Tests für die Hilfsfunktionen |

## Daten und Quellen
Der Datensatz stammt aus dem UCI Machine Learning Repository und steht unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
- Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D

Analyse und Code sind von mir. Die Daten werden so verwendet, wie sie veröffentlicht sind; die Bereinigungsschritte stehen in `src/sales/retail.py` und in den Notebooks 1 und 3.

## Lizenz
Code, Notebooks und Diagramme: [MIT](LICENSE). Der Datensatz ist nicht Teil dieses Repositorys und behält seine eigene Lizenz, CC BY 4.0 (siehe oben).
