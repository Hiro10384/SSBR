---
schema_version: 1
visible_id: Journal-052
internal_id: 2823ff83-56eb-57f5-9673-6c3469c164b4
library: journal
document_type: journal_article
interpretation_type: dsc
locale: en
availability: available
evidence_status: direct_text
source_sha256: b09a7f7e3a54ef6b9d81148796262c22e836cd0de5b15fa19af7287133a68fa8
full_text_sha256: 65f60e724a830982fc3aaaa4c77e423a89bf4a3041081a36482c9565c0332953
skill_name: ssbr-canonical-dsc
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-052 DSC Thermal Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-052
- **Library:** journal
- **Scope:** DSC methods, glass transition, and other explicitly reported calorimetric transitions
- **Evidence status:** available

## Professional Summary

This study focuses on predicting the glass transition temperature (Tg) of SSBR by combining molecular dynamics simulations with machine learning. While traditional experimental methods like DSC and DMA are noted for their method-dependent variability and lack of predictive capacity, the work employs all-atom molecular dynamics (AAMD) simulations to calculate Tg via linear fitting of the specific volume-temperature relationship. An initial dataset of 40 simulation sets was augmented to 800 using the NNI algorithm to train XGBoost, Ridge, LASSO, and SVR models. Results demonstrate high consistency between ML predictions and AAMD simulations, alongside a significant computational speed advantage.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| - | - | - |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| XGBoost model performance (R-squared Train/Test/RMSE) | - | 0.9857/0.9710/0.736 | - | Outperforms Ridge, LASSO, and SVR models | D03@PDF_PAGE:8 |
| Ridge model performance (R-squared Train/Test/RMSE) | - | 0.8610/0.8449/2.542 | - | Lower than XGBoost and SVR | D03@PDF_PAGE:8 |
| LASSO model performance (R-squared Train/Test/RMSE) | - | 0.8588/0.8448/2.548 | - | Lower than XGBoost and SVR | D03@PDF_PAGE:8 |
| SVR model performance (R-squared Train/Test/RMSE) | - | 0.9756/0.9651/1.057 | - | Second to XGBoost but better than Ridge and LASSO | D03@PDF_PAGE:8 |
| Number of valid datasets after augmentation | - | 800 | - | Expanded from initial 40 AAMD simulation sets using the NNI algorithm | D11@PDF_PAGE:5, D12@PDF_PAGE:8 |

## Evidence-Bounded Professional Interpretation

- Traditional DSC and DMA methods are limited by method-dependent variability and lack of predictive capacity; the AAMD simulation combined with ML approach demonstrates high consistency and significant computational speed advantages in predicting Tg for SSBR across varying composition ratios, accelerating experimental research. (D03@PDF_PAGE:8, D07@PDF_PAGE:2, D10@PDF_PAGE:2)

## Professional Boundaries and Limitations

- DSC Tg is kept separate from DMA peak Tg. No onset, midpoint, delta-Cp, or enthalpy was estimated from a curve.
- Traditional experimental methods (DSC/DMA) exhibit method-dependent variability and lack predictive capacity
- High computational cost of AAMD simulations limits the initial obtainable sample size (only 40 sets)
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | The glass transition temperature (Tg) plays a crucial role as a primary processing parameter for amorphous polymers, signifying the temper­ ature at which a polymer shifts from a highly elastic, rubbery state to a brittle, glassy state. Tg significantly impacts the physical, damping, and thermal properties of rubber materials, underscoring the necessity for a comprehensive study and characterization of Tg in rubber materials [12, 13]. Traditionally, determining Tg in synthetic rubbers, such as SSBR, has relied on experimental methods like differential scanning calorim­ etry (DSC) and dynamic mechanical analysis (DMA). | 4bdc1c6fa0fceb5d7cf4e2495986131f03b35e2826df3a402a316946da54c2bb |
| PDF_PAGE:5 | Each dataset contains four features corresponding to the mole percent­ ages of the four structural units of SSBR: styrene, 1,2-butadiene, cis-1,4- butadiene, and trans-1,4-butadiene. Additionally, each dataset includes the glass transition temperature as the target variable. Given the computational cost associated with AAMD simulations to calculate the glass transition temperature of SSBR under varying component contents, the number of obtainable samples is limited. | 0c3e95e69a38702d50e2ff53b4ef980663ce92666a01d07945ce5993860604d7 |
| PDF_PAGE:8 | Table 1 Comparison of model performance. XGBoost Ridge LASSO SVR R-squared (Train) 0.9857 0.8610 0.8588 0.9756 R-squared (Test) 0.9710 0.8449 0.8448 0.9651 RMSE 0.736 2.542 2.548 1.057 3.5. Evaluating model robustness for novel structural unit combinations Four new combinations of structural unit content were selected for analysis to evaluate the performance and efficiency of the ML approach in predicting the glass transition temperature across varying composi­ tion ratios of SSBR. Predictions for each combination were made using the ML model, and these were subsequently compared with results ob­ tained from AAMD simulations, which were conducted concurrently. The comparative analysis, presented in Fig. 11, demonstrates a high level of consistency between the two methodologies. Notably, the ML model exhibits a significant computational speed advantage over AAMD simulations. This underscores the effectiveness of the ML approach, demonstrating its capability to rapidly and accurately forecast the glass transition temperature of SSBR across various content combinations within a specified composition space. Consequently, this will accelerate the pace of experimental research. 4. Conclusions | 1c901d7bd98121f78eea962ac0fcaceb98481e717b809f34a92c1db43d9f82f3 |
| PDF_PAGE:10 | informatics: an example of glass transition temperature, J. 61 (11) (2021) 5395–5413, https://doi.org/10.1021/acs.jcim.1c01031. | e8061ab8aca3f9e1d86c81962cd6215c21c6b3ea07e2bbe440d0cca4dea81fe1 |
| PDF_PAGE:10 | Prediction of the glass transition temperature in polyethylene terephthalate/ polyethylene vanillate (PET/PEV) blends: a molecular dynamics study, Polymers 14 (14) (2022) 2858, https://doi.org/10.3390/polym14142858. Gao, Application of gaussian processes and transfer | d490e7cd8058baa44f6558a5ce2068daedcf07df9408bcd1f9de7e9937787f90 |
| PDF_PAGE:10 | prediction of glass transition temperature of conjugated polymers from chemical structure, Cell Rep. 3 (6) (2022) 100911, https://doi.org/10.1016/j. xcrp.2022.100911. | d885d4b677295d4614b2ea0e78f8bc6aec1c6a6aa26afaf94227765d64bcc026 |
| PDF_PAGE:2 | Tg significantly impacts the physical, damping, and thermal properties of rubber materials, underscoring the necessity for a comprehensive study and characterization of Tg in rubber materials [12, 13]. Traditionally, determining Tg in synthetic rubbers, such as SSBR, has relied on experimental methods like differential scanning calorim­ etry (DSC) and dynamic mechanical analysis (DMA). While these experimental approaches come with their limitations, including method-dependent variability and a lack of predictive capacity. | abc63ca3dc2f53c878dbef98d08f6b64224df4051f85912b66c4a96dc3b060e1 |
| PDF_PAGE:4 | Following this, the system was maintained at 298 K and 0.1 MPa in the NPT ensemble for 20 ns to stabilize parameters such as density and non-bonded interactions. Finally, the temperature-volume method was applied to the obtained structures to calculate the Tg for analysis [32,33]. | 6b6ec218bc2b134896f7ed183391503f277af1a6831d8ffb9decadb2e8e9e060 |
| PDF_PAGE:4 | At each temperature gradient, equilibration was carried out for 20 ns, with staged cooling at intervals of 15 K [38]. According to the free volume theory, the motion of butadiene segments in the SSBR chain significantly alters the free volume during the glass transition. The glass transition temperature was determined through linear fitting of the specific volume-temperature relationship before and after the glass transition. | ea0634f8309a05f49c7b62991b0a14bb27b0926ccb86a1e942726a114ef54d43 |
| PDF_PAGE:2 | Traditionally, determining Tg in synthetic rubbers, such as SSBR, has relied on experimental methods like differential scanning calorim­ etry (DSC) and dynamic mechanical analysis (DMA). While these experimental approaches come with their limitations, including method-dependent variability and a lack of predictive capacity. More­ over, the Tg of SSBR can exhibit notable variations based on the content of its constituent monomers, especially styrene and butadiene. | fdc7e119844541f4a859d93c1a162f73bd15ce0f7b22631f8bca9434fcba5300 |
| PDF_PAGE:5 | OK allowed for a more nuanced reas­ signment of label values at interpolation points by computing the glass transition temperature for new points through a weighted average of label values from all known points in their vicinity. This method ac­ knowledges the spatial autocorrelation among data points, thus leveraging more information than NNI alone. Through careful experi­ mentation, it was found that adding approximately 20 new points near each original data point optimally expanded the dataset, generating a robust set of 800 valid datasets crucial for effectively training the ML models. | 5b5f3fb6e922172c93e0270b28d497979820b6c86007abf7c425bbd2a708ae98 |
| PDF_PAGE:8 | In this work, the effects of varying composition ratios on the glass transition temperature of SSBR were explored. A dataset comprising 40 sets of data was initially generated using AAMD simulations. To augment this dataset, the NNI algorithm was applied, introducing 20 new points proximate to each original data point. | 5e320baa11156343c0cc44636df0343bb9be9785ea557a499b142150e6a7cc87 |
