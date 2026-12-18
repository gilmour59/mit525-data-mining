# Coverage-Aware Clustering and Temporal Stability of Municipal Rice Production Profiles in Western Visayas

Gilmour B. Almalbis

**Public review copy of the final IEEE manuscript draft.** This Markdown edition preserves the paper structure, methods, and qualitative conclusions. Restricted data, private links, and detailed operational exhibits are held in the authorized coursework workspace.

Abstract—This study explores whether seasonal rice reporting profiles in Western Visayas form stable municipal groups. It compares production quartiles, K-means, and hierarchical clustering using chronological validation. Combined scale and seasonal features supported an exploratory partition during development. Later agreement was weaker, and seasonal contrasts alone did not produce stable groups. Descriptive profiles support source review.

Keywords—rice production, municipality profiles, K-means, reporting coverage, cluster stability

## Introduction

Regional rice totals can hide differences in the timing and scale of reported activity. They can also obscure gaps in local reporting. This study asks which municipalities show similar seasonal profiles and how much that similarity persists across years. It applies the Cross-Industry Standard Process for Data Mining (CRISP-DM) [1] and reports coverage, a baseline comparison, and a temporal check. Philippine Statistics Authority (PSA) survey estimates provide methodological context [2]. The model uses administrative reports.

## Related Work

Sahlan et al. used long-run rice productivity records to study temporal patterns [3]. This project groups municipalities using several activity measures and evaluates later assignments. Farm typologies in Mexico, on-farm research, and mixed agricultural systems illustrate how interpretable groups can support targeted review [4]–[6]. Rice calendar and remote sensing studies illustrate that crop timing varies by place and season [7]–[9]. The present study uses fixed reporting windows for comparability. Their boundaries do not identify crop stages.

K-means and agglomerative methods offer different grouping assumptions and sensitivities [10], [11]. Internal indices assess geometric separation [12]. Resampling tests whether assignments depend on the period sampled [13]. Missing-value treatment shapes the available analytical sample [14]. These considerations motivate reporting coverage together with both internal and temporal results.

## Problem Definition and Project Framework

Regional rice-program analysts and LGU agricultural officers need profiles they can interpret and source records they can verify. The three objectives follow the midterm proposal. Produce coverage-qualified municipality profiles, flag questionable records for review, and describe seasonal activity with explicit denominators. Separation, stability, coverage, and domain interpretation determine whether groups are suitable for recommendation.

Business understanding set the reporting and monitoring questions. Data understanding audited worksheets, values, and missingness. Preparation built comparable municipality features. Modeling compared a baseline with three clustering variants. Evaluation checked separation, resampling, and later assignments. For the reporting phase, the study produced a controlled profile and review queue for possible DA/LGU discussion.

## Data and Data Understanding

Controlled administrative planting and harvest reports supplied the historical municipality-month panel [15]. The study excluded aggregate records and the separate partial-year snapshot.

The core measures are planted area, harvested area, and production. Reported yield and physical area support descriptive checks and source review.

Coverage is calculated separately for each measure. An explicit zero is observed, while a blank remains missing.

The audit checked source keys and yield arithmetic. An area flag prompts custodian review and does not imply a reporting error.

## Methodology and Implementation

The analysis validates the panel key before deriving profiles. For each municipality it computes means over observed months by measure for January–June and July–December. Explicit zeros remain valid entries and blanks remain missing. Observed means avoid treating incomplete totals as annual production. For each of the three main measures, one feature is the log of one plus the mean of the two window means. A second feature is the difference between the log-one-plus values for July–December and January–June. This yields six features. The development-period means and standard deviations scale these features. Province and coverage are used to interpret results. Reported yield appears in descriptive profiles and one sensitivity check.

The baseline applies development production quartiles to the mean of the two windows. Candidate methods are K-means with 30 initializations and agglomerative clustering with Ward or average linkage, each at two through six groups. All methods use the same eligible development municipalities. A Python script implements the workflow and saves metrics, coverage, and controlled review files. It uses scikit-learn 1.7.2 with seed 525 for repeatable model fits.

Each half-year contributes equally to the scale feature. This prevents a window with more reported months from dominating the profile merely because it is more complete. The contrast feature measures whether reported activity tends to be larger in the second half of the year for the same municipality. The two halves are calendar reporting windows with fixed boundaries. Their comparability depends on the months that were observed. A municipality meeting the coverage rule can still have a gap during a local planting or harvest peak.

The baseline uses one measure and produces four easy-to-explain groups. K-means uses both scale and contrast for all three measures. Ward linkage merges clusters to limit increases in within-group variation, while average linkage uses average pairwise distances. This contrast tests whether groups depend on the clustering rule. Because planted area, harvested area, and production can move together, the feature sensitivity check removes harvested area and repeats the evaluation. No experiment assigns numerical values to municipality names or province labels.

## Experimental Design and Evaluation

The development period was 2016–2023. The holdout period was 2024–2025. For each period, eligibility required at least half the scheduled months in each window for each main measure. This rule was specified after examining reporting counts and before fitting. Stricter rules, robust scaling, exclusion of area flags, removal of harvested area features, and addition of yield tested sensitivity.

Silhouette compares separation in the standardized feature space. One hundred whole-year bootstrap runs rebuilt the profiles, fitted scaling and models again, and measured assignment stability on common eligible municipalities using adjusted Rand index (ARI). The proposal set screening gates of 0.25 for silhouette, 0.70 for median bootstrap ARI, and 80% eligibility. Candidates passing the first two were ranked by silhouette. The later-period test retained development scaling and group definitions. Quartiles used frozen cutoffs, K-means used its fitted centroids, and hierarchical assignments used the nearest development group centroid. No numeric temporal acceptance gate was specified in the midterm.

In the development window, the minimum rule corresponds to 24 reported months out of 48 in each half-year, separately for each core field. The later window requires six out of 12 in each half-year. A municipality must meet all of these checks to enter the corresponding period. Counting held-out records by the same rule makes the temporal comparison transparent without using them to choose features, cutoffs, or the development model.

The two stability checks answer different questions. The bootstrap compares refitted groups after changing the mix of whole development years. The temporal check asks whether a municipality with enough later reports would receive a similar assignment using the existing model. A strong bootstrap result can coexist with weaker temporal agreement when a later reporting period differs from development. The later check describes persistence among the matched municipalities. It does not validate assignments for municipalities that failed either period's coverage rule.

A supplementary comparison isolated the three half-year contrast features and repeated K-means, Ward, and average linkage for two through six clusters. It retained the original eligibility rules, time split, 100 whole-year resamples, and development-only scaling. Agreement with the original two-group partition was measured on the development municipalities.

## Results

Reporting coverage varied across months and measures. The analysis retained reporting gaps in its interpretation of seasonal profiles.

Two-group K-means passed development screening. Agreement weakened in the later period. The production quartile baseline showed useful resampling stability.

Coverage sensitivity checks showed that stricter eligibility reduces the set available for later-period comparison.

Coverage also varies across years. Annual reported totals can reflect both reported activity and reporting completeness.

Stricter coverage rules changed the matched sample. The comparison therefore cannot isolate the effect of coverage on stability.

No seasonal-only candidate met the stability criterion. Removing reported activity scale substantially changed assignments.

## Discussion

K-means found differences in reported scale across planting, harvest, and production. The observed groups remain exploratory.

The study achieved the descriptive and source-review objectives and found a candidate that met the three development screening gates. Stable clusters suitable for stakeholder use were not established. Later disagreements could reflect changing activity, reporting coverage, or both. No municipality-level causal inference follows from these comparisons.

A high silhouette can accompany a highly imbalanced partition. The study also considered resampling stability and group sizes.

Raw agreement and chance-adjusted agreement answer different questions. Both inform interpretation of the later-period result.

The contrast-only comparison found little evidence of persistent municipality groups based on these half-year features. Removing scale changed the K-means assignments substantially and reduced their stability. The result is consistent with reported activity scale contributing to the original partition. Finer seasonal patterns may still exist outside the two reporting windows.

## Practical Implications

Analysts can review reporting coverage and descriptive seasonal profiles before following up with the data custodian.

The review workflow has three steps. First, check the number of reports in each calendar window before comparing mean area or production. Second, inspect area, production, and yield together. Higher production alone can reflect greater harvested area rather than higher yield. Third, when a value needs verification, refer to the controlled source pointer and record the custodian's explanation or correction. Keep missingness and the outcome of that review visible in later versions of the report.

A useful monitoring output should give staff a way to ask better questions about a record. For example, an officer can check whether a large planted-area value reflects repeated planting, a different definition of physical area, or a source entry requiring correction. Until the source is checked, the flag remains unresolved. The same rule applies to timing: an abrupt change in the recorded seasonal profile warrants checking the reporting period before proposing an operational response.

## Ethics, Privacy, Security, and Responsible Use

The analytical panel contains municipal reporting measures. Coursework access applies to the authorized LGU–DA data. Keep identified municipality profiles, workbook identifiers, and the source-linked review queue in controlled storage. Public reproducibility materials contain code and aggregate evidence. The eligibility rule affects which municipalities are represented and must be disclosed before comparing profiles. Blank entries must not be used to infer zero production or poor performance. Preprocessing was fit on development years only. Stakeholders should validate source definitions and review any suggested action with local staff.

## Limitations and Future Work

Budget, pest and disease pressure, weather and climate, irrigation, and crop management were outside the measured inputs. The clusters describe reported activity and cannot establish what caused the differences. Fixed half-year windows are calendar summaries and may group different crop cohorts. Reporting gaps can bias observed means and affect eligibility. Physical area and production conventions need custodian confirmation before broader use. The two-year holdout, administrative scope, correlated area and production features, and lack of domain-reviewed outcomes limit generalization. Further work should confirm field definitions, examine crop calendars by location, and repeat temporal evaluation when later verified data are available.

Whole-year resampling preserves the within-year sequence of reports. It also preserves the gaps that occurred in the sampled years. The analysis cannot determine whether a missing entry reflects an unreported activity, a late submission, or another reporting condition. Recovering and verifying missing entries could therefore change both eligibility and the measured seasonal patterns. A future run should log revisions to the underlying panel and report whether coverage and assignment results change after those revisions.

Future work should link 2016–2025 records by municipality and crop period. Match actual program spending and delivery dates to beneficiaries, pest and disease reports to outbreak timing and affected area, and rainfall and temperature to preharvest windows. Distinguish missing surveillance from zero cases. With adequate matched coverage, compare a seasonal baseline for production or yield with models that add each factor, accounting for municipality and year differences. Test on later years and interpret associations without claiming causation.

## Conclusion

A reproducible historical analysis found that two-group K-means improved separation over production quartiles and passed the midterm development gates. Its later agreement was weaker, and stricter coverage rules reduced the comparable sample. The practical contribution is a municipality profile and review workflow that displays gaps and traceable source flags. The evidence supports descriptive planning use while further validation is needed for cluster-based decisions.

## Acknowledgment

The author used OpenAI’s Codex to draft and edit portions of the paper and to develop Python code for the clustering comparisons, stability checks, and figures.

## References

[1] P. Chapman et al., CRISP-DM 1.0 Step-by-Step Data Mining Guide, CRISP-DM Consortium, 2000. [Online]. Available: https://kddlab.com/files/CRISPWP-0800.pdf. Accessed: Oct. 12, 2026.

[2] Philippine Statistics Authority, “Technical Notes on Palay and Corn Production Survey,” 2024. [Online]. Available: https://psa.gov.ph/content/technical-notes-palay-and-corn-production-survey. Accessed: Oct. 12, 2026.

[3] S. Sahlan et al., “Temporal clustering of rice productivity (1986–2023): Implications for integrated soil fertility management and food security,” Frontiers in Sustainable Food Systems, vol. 10, 2026, doi: 10.3389/fsufs.2026.1899969.

[4] M. C. LaFevor, “Characterizing agricultural diversity with policy-relevant farm typologies in Mexico,” Agriculture, vol. 12, no. 9, art. 1315, 2022, doi: 10.3390/agriculture12091315.

[5] K. L. Hassall et al., “Construction of a generalised farm typology to aid selection, targeting and scaling of onfarm research,” Computers and Electronics in Agriculture, vol. 212, art. 108074, 2023, doi: 10.1016/j.compag.2023.108074.

[6] M. Awoke Eshetae, W. Abera, L. Tamene, K. Mulatu, and A. Tesfaye, “Understanding farm typology for targeting agricultural development in mixed crop-livestock farming systems of Ethiopia,” Farming System, vol. 2, no. 3, art. 100088, 2024, doi: 10.1016/j.farsys.2024.100088.

[7] H. Li et al., “ChinaRiceCalendar – seasonal crop calendars for early-, middle-, and late-season rice in China,” Earth System Science Data, vol. 16, pp. 1689–1701, 2024, doi: 10.5194/essd-16-1689-2024.

[8] X. Zhao, K. Nishina, T. K. Akitsu, L. Jiang, Y. Masutomi, and K. N. Nasahara, “Feature-based algorithm for large-scale rice phenology detection based on satellite images,” Agricultural and Forest Meteorology, vol. 329, art. 109283, 2023, doi: 10.1016/j.agrformet.2022.109283.

[9] H. Yang et al., “A systematic method for spatio-temporal phenology estimation of paddy rice using time series Sentinel-1 images,” Remote Sensing of Environment, vol. 259, art. 112394, 2021, doi: 10.1016/j.rse.2021.112394.

[10] A. M. Ikotun, A. E. Ezugwu, L. Abualigah, B. Abuhaija, and J. Heming, “K-means clustering algorithms: A comprehensive review, variants analysis, and advances in the era of big data,” Information Sciences, vol. 622, pp. 178–210, 2023, doi: 10.1016/j.ins.2022.11.139.

[11] A. E. Ezugwu et al., “A comprehensive survey of clustering algorithms: State-of-the-art machine learning applications, taxonomy, challenges, and future research prospects,” Engineering Applications of Artificial Intelligence, vol. 110, art. 104743, 2022, doi: 10.1016/j.engappai.2022.104743.

[12] B. A. Hassan et al., “From A-to-Z review of clustering validation indices,” Neurocomputing, vol. 601, art. 128198, 2024, doi: 10.1016/j.neucom.2024.128198.

[13] T. Liu, H. Yu, and R. H. Blair, “Stability estimation for unsupervised clustering: A review,” WIREs Computational Statistics, vol. 14, no. 6, art. e1575, 2022, doi: 10.1002/wics.1575.

[14] L. Ren, T. Wang, A. S. Seklouli, H. Zhang, and A. Bouras, “A review on missing values for main challenges and methods,” Information Systems, vol. 119, art. 102268, 2023, doi: 10.1016/j.is.2023.102268.

[15] LGU–DA Region VI and participating LGUs, monthly rice planting and harvest reports, 2016–2025. Controlled administrative data, authorized for coursework. Access through the data custodian.
