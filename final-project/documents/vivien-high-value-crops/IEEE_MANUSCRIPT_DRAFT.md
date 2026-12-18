# Evaluating Municipal High-Value Crop Reporting in Western Visayas Using Temporal Validation

Vivien Nimue O. Quimpo-Almalbis

**Public review copy of the final IEEE manuscript draft.** This Markdown edition preserves the paper structure, methods, and qualitative conclusions. Restricted data, private links, and detailed operational exhibits are held in the authorized coursework workspace.

Abstract—This study evaluates whether municipal administrative reports in Western Visayas support comparable high-value crop portfolios. The feasibility screen found insufficient common crop coverage, so the study evaluated reporting with a province baseline, a month-aware rule, and a shallow decision tree. The tree scored slightly better than the baseline, with uncertainty spanning zero. The results support reporting profiles and source verification.

Keywords—high-value crops, decision trees, reporting coverage, temporal evaluation, clustering feasibility

## Introduction

Agricultural planning staff need to see which crops municipalities report and where source coverage limits comparison. This study follows the midterm question of whether crop portfolios can be compared across places and years. CRISP-DM [1] links the course’s knowledge discovery workflow to a feasibility screen and a later-year evaluation of three reporting models.

## Related Work

Agricultural typologies support targeted policy and field research [2], [3]. A Colombian cocoa study used biophysical and cultural information to distinguish farm types [4]. Colombian administrative statistics have also supported production-scale segmentation [5]. Banana and cocoa studies illustrate how the definition of a production system affects comparisons [6], [7]. Research across mixed farming systems shows that a group's meaning depends on its variables and intended decision [8]–[10].

K-means is a candidate when comparable numeric features are available [11]. Crop-specific clustering has been applied to cocoa systems [12], but internal validation indices [13] cannot resolve ambiguity about units. Coffee typologies also illustrate the value of crop-specific definitions [14]. Missing-data practice depends on how values became absent [15]. Further cocoa work emphasizes linking group interpretations to the observed systems [16]. In this dataset, a blank may reflect missing reporting, inapplicability, or an unrecorded crop. Filling blanks with zeros would impose an unsupported production pattern.

## Problem Definition and Project Framework

The intended users are DA high-value crop staff, provincial agriculture offices, and municipal officers. The midterm aimed to compare reliably reported crop mixes, make comparisons traceable, and identify records or definitions requiring custodian review. It proposed K-means and hierarchical clustering subject to sufficient coverage, comparable units, and nonoverlapping categories. A reporting profile was the planned fallback if those conditions failed.

Business understanding established the monitoring decision. Data understanding audited formulas and reporting definitions. Preparation integrated source columns and screened geographic keys. Modeling compared a province baseline, a month-aware rate, and a decision tree. Evaluation held out 2025. The stakeholder brief connects the results to source review and responsible data mining.

## Data and Data Understanding

Authorized administrative snapshots supplied municipality or city reporting rows [17]. The analysis excluded consolidated totals, unnamed crop categories, and the separate later workbook.

The physical key combines time, place, and source crop column. Production status distinguishes numeric values, explicit zeros, blanks, text, and dashes.

Duplicated crop labels, broken references, and mixed units required source review. Numeric presence is evidence of a recorded value.

The two reporting grains answer different questions. Crop-grid counts describe the status of each source cell. A municipality-month coverage count uses a single indicator across the crop columns. The first denominator changes when more varieties are listed. The second stays fixed for the full-calendar summary. Keeping both denominators visible helps readers distinguish a change in the form from a change in the proportion of local reporting slots with a number.

The year-to-year comparison also depends on the unit of observation. Province totals repeat information already present in municipal rows and would bias a municipality analysis if included. Excluding those totals preserves the municipal grain. The normalized place field helps compare spellings, while the source column distinguishes cells whose crop labels repeat. Neither choice resolves a municipality that was renamed, a duplicate column that represents a distinct field, or a different definition used in the next year's workbook.

## Methodology and Implementation

The screen used exact province and normalized place labels and excluded ambiguous fields and unapproved variety sums. Candidate label matches require custodian confirmation.

For each matched place and candidate crop, the script counted months with a numeric or explicit zero entry in each year. Both years had to meet the given minimum. The screen varied the minimum from one to 12 months. It counted how many places qualified for at least one crop, three crops, and every crop. Three crops provide a narrower diagnostic and are not a common fixed feature set across all places. This distinction matters because clustering requires comparable features for every included case.

The portfolio screen evaluates two prerequisites independently. The structural check asks whether each candidate crop can be represented by one comparable field per place and month. The coverage check asks whether that field has numeric entries often enough in both years. A place with six entries for one crop in each year may still lack all observations for another crop. Assigning zero to the missing crop would change the composition of the portfolio and could separate municipalities by reporting practices.

The screen also retains the distinction between a crop seen in both years and a shared portfolio across places. Three places can each qualify for three crops while sharing no set of three. Therefore, the counts for the narrower three-crop screen are upper bounds on how many places could qualify for a fixed portfolio of that size. They are suitable for deciding where to audit next. They do not establish the existence of a usable common feature matrix.

## Experimental Design and Evaluation

The outcome is whether a numeric or explicit zero entry was recorded in shared candidate fields. Both years had to contain the relevant place-month key.

The baseline assigns the 2024 province reporting rate. The month-aware model adds calendar month, shrinking each province-month estimate toward its province rate with 12 equivalent observations. The supervised decision tree uses Gini splits on one-hot encoded province and ordered month. It is limited to depth three and at least 40 observations per leaf. These settings were fixed before the tree was evaluated. Each leaf estimates the probability of recording a numeric entry from its 2024 cases.

The later-year check applies the course topics of time-series representation and seasonality. The models use calendar month rather than a crop-stage label or previous production quantity. They estimate whether a numeric entry will appear in eligible records. The evaluated target therefore concerns administrative reporting.

Brier score is mean squared error for the binary reporting outcome. The study used a paired bootstrap resampling place labels and retaining their reporting months together.

## Results

Reporting coverage differed across months and years. Changes in the crop columns limit interpretation of all-crop coverage differences.

No matched place had numeric entries for every candidate crop group in both years. The overlap narrowed under stricter requirements.

The shallow decision tree scored slightly better than the province baseline and the month-aware rule. The paired interval against the baseline included zero.

Reporting changes varied across provinces. Analysts should check reporting definitions before treating a difference as a trend.

## Discussion

The results establish a feasibility limit for the proposed cross-year portfolio analysis. Sparse coverage alone rules out a complete common portfolio in the inspected extract under the tested rules. The unit and category questions provide additional reasons to defer clustering. These findings apply to this extract and the defined comparison. They do not establish that the region lacks distinct crop production systems.

The fitted decision tree illustrates interpretable supervised learning. Its splits describe recorded reporting behavior and cannot explain why provinces differ.

## Practical Implications

Use the province and month coverage summaries to select reporting questions for LGU follow-up. Where a reporting change appears large, check whether the form, reporting period, or numeric field eligibility changed. The first verification priorities are the duplicate cacao label, broad crop-to-variety mappings, mixed units, and unresolved municipality labels. A follow-up study can first focus on a crop with comparatively stronger cross-year coverage, then document the municipalities omitted by the coverage rule.

## Ethics, Privacy, Security, and Responsible Use

The coursework authorization covers controlled LGU–DA records. Keep source pointers, identifiable municipal profiles, and workbook snapshots in authorized storage. Report results with denominators and avoid judging crop performance from missing entries. A municipality with more numeric entries is more visible in this analysis. The score comparison uses 2024 for estimation and 2025 for evaluation. The candidate schema screen uses both years to define the matched cohort, so this is retrospective validation on that cohort. Human review is required before planning actions.

For source review, maintain a record of the original field, the proposed interpretation, and the custodian decision. Prioritize decisions that affect multiple comparisons, such as whether two variety columns overlap or whether a number describes monthly output or a cumulative amount. After each verified change, rebuild the coverage table and document whether it expands the comparable sample. That gives analysts an auditable reason to revisit the clustering decision.

The reporting indicator can support a conversation about what was collected. A place with irregular numeric entries may have infrequent production, delayed submissions, or a convention for recording only crops that apply. Follow-up with local staff should distinguish these possibilities. Publishing a performance ranking from the indicator would turn uncertainty about reporting into an unsupported judgment about a municipality.

## Limitations and Future Work

Two years provide one later-period check. Exact normalized place matches remain provisional, and crop label matching does not validate units. The two reporting files differ in category detail. A missing numeric entry can include a blank, a dash, or text that could not be interpreted in a common unit. Future work should verify place codes, definitions, and reporting windows, confirm mutually exclusive varieties, then repeat the coverage screen before rebuilding any portfolio features. Later harmonized years would allow validation across more than one reporting transition.

A follow-up audit should confirm the report grain before deriving production features. If a field represents output during the named month, verified values can contribute to period totals with explicit coverage denominators. If it is a running total, the first task is to establish when it resets and how revisions are recorded. For area and tree measures, the audit should determine whether each value is an event, a snapshot, or a cumulative measure. This would prevent repeated counting across months.

A follow-up study could use a narrower crop scope after the custodian verifies units, category identity, and reporting windows.

Improved coverage would make model evaluation possible, but it would still need a decision rule. Select a common set of verified crop fields before inspecting cluster scores. Use the same municipalities for each candidate model and compare the results with a simple descriptive crop profile. Test how assignments change when months are omitted and validate the profiles against a later workbook prepared under the same definitions. Review the resulting groups with agricultural staff before recommending any use. Where the comparable sample stays small, publish crop summaries with their reporting counts and link unresolved cases to the controlled source review.

A later reporting study should freeze the municipality and crop crosswalk before evaluating a new year. A prospective evaluation would then record how many scheduled opportunities were scorable under that crosswalk. Analysts should compare the province baseline and the shallow tree on the same slots and check calibration, which asks whether observed frequencies match predicted probabilities. If a model is used for follow-up, record why a report was selected and whether the review confirmed a reporting gap. A model that detects whether a number is present cannot validate the number itself.

## Conclusion

The audited crop extract supports reporting profiles and targeted source review. Coverage and unresolved definitions limit cross-year portfolio clustering. The shallow tree scored slightly below the province baseline on Brier error, with an interval spanning zero. The province baseline remains a useful reference for later evaluation. Verified definitions and better coverage are prerequisites for modeling production portfolios.

## Acknowledgment

The author used OpenAI’s Codex to help draft and revise the manuscript, develop the Python analysis scripts, and generate the figures from the analysis outputs.

## References

[1] P. Chapman et al., CRISP-DM 1.0 Step-by-Step Data Mining Guide, CRISP-DM Consortium, 2000. [Online]. Available: https://kddlab.com/files/CRISPWP-0800.pdf. Accessed: Oct. 12, 2026.

[2] M. C. LaFevor, “Characterizing agricultural diversity with policy-relevant farm typologies in Mexico,” Agriculture, vol. 12, no. 9, art. 1315, 2022, doi: 10.3390/agriculture12091315.

[3] K. L. Hassall et al., “Construction of a generalised farm typology to aid selection, targeting and scaling of onfarm research,” Computers and Electronics in Agriculture, vol. 212, art. 108074, 2023, doi: 10.1016/j.compag.2023.108074.

[4] W. F. Melo-Zipacon, D. S. Taborda Lozada, and I. Blanco-Gutiérrez, “A typological characterization of cocoa farmers in the Amazon region of Colombia based on biophysical and cultural variables,” Agroforestry Systems, vol. 99, art. 183, 2025, doi: 10.1007/s10457-025-01278-6.

[5] N. D. Muñoz, J. Barón-Velandia, and S.-C. Vanegas-Ayala, “Descriptive analysis and clustering-based productive scale segmentation of Colombian transitory crop production: A departmental-level approach,” Agriculture, vol. 16, no. 9, art. 980, 2026, doi: 10.3390/agriculture16090980.

[6] C. A. Quiloango-Chimarro, H. R. Gioia, and J. de Oliveira Costa, “Typology of production units for improving banana agronomic management in Ecuador,” AgriEngineering, vol. 6, no. 3, pp. 2811–2823, 2024, doi: 10.3390/agriengineering6030163.

[7] J. W. Hawkins et al., “Low-emissions and profitable cocoa through moderate-shade agroforestry: Insights from Ghana,” Agriculture, Ecosystems & Environment, vol. 367, art. 108961, 2024, doi: 10.1016/j.agee.2024.108961.

[8] A. Innazent et al., “Farm typology of smallholders integrated farming systems in Southern Coastal Plains of Kerala, India,” Scientific Reports, vol. 12, 2022, doi: 10.1038/s41598-021-04148-0.

[9] J. Kaur et al., “Farm typology for planning targeted farming systems interventions for smallholders in Indo-Gangetic Plains of India,” Scientific Reports, vol. 11, art. 20978, 2021, doi: 10.1038/s41598-021-00372-w.

[10] H. H. Hamidou et al., “Inferring multilocal typologies of agrosystems and farmers’ practices: A methodological basis for the setting of participatory breeding designs,” Heliyon, vol. 9, no. 3, art. e13992, 2023, doi: 10.1016/j.heliyon.2023.e13992.

[11] A. M. Ikotun, A. E. Ezugwu, L. Abualigah, B. Abuhaija, and J. Heming, “K-means clustering algorithms: A comprehensive review, variants analysis, and advances in the era of big data,” Information Sciences, vol. 622, pp. 178–210, 2023, doi: 10.1016/j.ins.2022.11.139.

[12] S. Guillén Mendoza, F. Urdaneta, and E. Portillo, “Tipificación socioproductiva de los agroecosistemas de producción de cacao de Manabí, Ecuador,” Agroalimentaria, vol. 29, no. 56, pp. 65–81, 2023, doi: 10.22004/ag.econ.338856.

[13] B. A. Hassan et al., “From A-to-Z review of clustering validation indices,” Neurocomputing, vol. 601, art. 128198, 2024, doi: 10.1016/j.neucom.2024.128198.

[14] T. Getahun, G. Mamo, D. Markos, G. Haile, and G. Tesfaye, “Principal component and cluster analysis of coffee production environments in the Gedeo Zone of southern Ethiopia,” Beverage Plant Research, vol. 5, art. e028, 2025, doi: 10.48130/bpr-0025-0015.

[15] L. Ren, T. Wang, A. S. Seklouli, H. Zhang, and A. Bouras, “A review on missing values for main challenges and methods,” Information Systems, vol. 119, art. 102268, 2023, doi: 10.1016/j.is.2023.102268.

[16] G. D. Konan, K. B. Kpangui, K. A. Kouakou, and Y. S. S. Barima, “Typologie des systèmes agroforestiers à base de cacaoyers selon le gradient de production cacaoyère en Côte d’Ivoire,” International Journal of Biological and Chemical Sciences, vol. 17, no. 2, pp. 378–391, 2023, doi: 10.4314/ijbcs.v17i2.7.

[17] LGU–DA Region VI and participating LGUs, High Value Crops administrative reporting workbooks, 2024–2026. Controlled coursework records.
