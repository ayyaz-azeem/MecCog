# Team Maan — MecCog Step 1

## Python script index

Each script has a permanent number and a descriptive name. The format is
`algoNN_approach_name_YYYYMMDD_HHMMSS.py`. Times use the 24-hour clock in Asia/Karachi (UTC+5).
The first 34 numbers follow the first GitHub publication time of each file, with ties ordered by original filename.
New scripts use their creation time and the next available number. Revisions keep their filename.
One script can run several trials. File numbers are independent of submission counts.

[Earlier filenames and commands](https://github.com/ayyaz-azeem/MecCog/tree/b73b9f95d6cc2acbd1cfc2e498b564db13605787) remain available for reproducing previous releases. For a specific workbook, use the commit recorded on its Method sheet.

| Script | Purpose |
| --- | --- |
| [algo01_medcpt_reranking_20261216_134557.py](algo01_medcpt_reranking_20261216_134557.py) | Compare search rankings with MedCPT. |
| [algo02_bm25_xquad_reranking_20261217_162809.py](algo02_bm25_xquad_reranking_20261217_162809.py) | Compare lexical ranking, score fusion and result diversity. |
| [algo03_rank_fusion_20261218_112222.py](algo03_rank_fusion_20261218_112222.py) | Combine ranked lists with voting and weighting methods. |
| [algo04_h5_evidence_ranking_20261220_032818.py](algo04_h5_evidence_ranking_20261220_032818.py) | Rank H5 papers by text, coverage, diversity and graph scores. |
| [algo05_h3_protein_accession_match_20261224_112131.py](algo05_h3_protein_accession_match_20261224_112131.py) | Match protein accessions across supplementary tables. |
| [algo06_h3_pellet_marker_detection_20261224_112131.py](algo06_h3_pellet_marker_detection_20261224_112131.py) | Locate pellet measurements in Guo Figure 5P. |
| [algo07_h1_bracket_detection_20261224_122810.py](algo07_h1_bracket_detection_20261224_122810.py) | Detect comparison brackets without label coordinates. |
| [algo08_h1_isoform_cycle_check_20261224_122810.py](algo08_h1_isoform_cycle_check_20261224_122810.py) | Check consistency across reported isoform ratios. |
| [algo09_h2_bar_edge_detection_20261224_122810.py](algo09_h2_bar_edge_detection_20261224_122810.py) | Estimate bar heights against reported means. |
| [algo10_h2_subpixel_calibration_20261224_122810.py](algo10_h2_subpixel_calibration_20261224_122810.py) | Calibrate figure readings at subpixel resolution. |
| [algo11_h2_tick_calibration_20261224_122810.py](algo11_h2_tick_calibration_20261224_122810.py) | Use axis tick marks to calibrate Xian Figure 6. |
| [algo12_h4_edge_consensus_20261224_122810.py](algo12_h4_edge_consensus_20261224_122810.py) | Combine bar edge estimates across receptor panels. |
| [algo13_h4_ratio_intervals_20261224_122810.py](algo13_h4_ratio_intervals_20261224_122810.py) | Match rounded fold changes to possible ratios. |
| [algo14_h5_bracket_tracing_20261224_122810.py](algo14_h5_bracket_tracing_20261224_122810.py) | Trace the pairs connected by significance brackets. |
| [algo15_h5_adaptive_bar_contrast_20261224_122810.py](algo15_h5_adaptive_bar_contrast_20261224_122810.py) | Read bar heights with local contrast thresholds. |
| [algo16_h5_legend_contrasts_20261224_122810.py](algo16_h5_legend_contrasts_20261224_122810.py) | Separate pairwise tests from omnibus tests in legends. |
| [algo17_europe_pmc_reranking_20261224_132932.py](algo17_europe_pmc_reranking_20261224_132932.py) | Search Europe PMC and rerank papers for H1 to H5. |
| [algo18_pmc_full_text_fetch_20261224_132932.py](algo18_pmc_full_text_fetch_20261224_132932.py) | Retrieve article text by PubMed ID. |
| [algo19_quotation_alignment_20261224_132932.py](algo19_quotation_alignment_20261224_132932.py) | Find and check quoted passages against article text. |
| [algo20_endpoint_digitization_20261224_132932.py](algo20_endpoint_digitization_20261224_132932.py) | Read the wild-type endpoints in Nemergut Figure S6. |
| [algo21_release_verification_20261224_132932.py](algo21_release_verification_20261224_132932.py) | Check workbook contents and quotation offsets against the release manifest. |
| [algo22_human_panel_measurements_20261226_234904.py](algo22_human_panel_measurements_20261226_234904.py) | Recalculate reported means and read human-cell figure panels. |
| [algo23_human_cell_retrieval_20261226_234904.py](algo23_human_cell_retrieval_20261226_234904.py) | Rank papers describing human brain-cell experiments. |
| [algo24_panel_quote_retrieval_20261226_234904.py](algo24_panel_quote_retrieval_20261226_234904.py) | Test retrieval of quotations using figure and table references. |
| [algo25_medcpt_isoform_contrasts_20261227_033621.py](algo25_medcpt_isoform_contrasts_20261227_033621.py) | Retrieve APOE isoform comparisons within articles. |
| [algo26_figure_ratio_sensitivity_20261227_033621.py](algo26_figure_ratio_sensitivity_20261227_033621.py) | Measure how reading uncertainty affects figure ratios. |
| [algo27_table_span_extraction_20261227_033621.py](algo27_table_span_extraction_20261227_033621.py) | Extract passages and values from original tables and documents. |
| [algo28_dual_query_causal_screen_20261227_042135.py](algo28_dual_query_causal_screen_20261227_042135.py) | Retrieve experiments using two queries and check their design. |
| [algo29_finding_provenance_audit_20261227_042135.py](algo29_finding_provenance_audit_20261227_042135.py) | Check source coverage and statistical provenance for each finding. |
| [algo30_assay_panel_verification_20261227_042135.py](algo30_assay_panel_verification_20261227_042135.py) | Compare assay panel readings with source values. |
| [algo31_lee_assay_digitization_20261227_200735.py](algo31_lee_assay_digitization_20261227_200735.py) | Measure Lee assay graphics and quantify reading uncertainty. |
| [algo32_organoid_elisa_contrasts_20261227_203245.py](algo32_organoid_elisa_contrasts_20261227_203245.py) | Check organoid ELISA contrasts against source data. |
| [algo33_astrocyte_lipophagy_comparison_20261227_231038.py](algo33_astrocyte_lipophagy_comparison_20261227_231038.py) | Compare astrocyte lipophagy across backgrounds and units. |
| [algo34_lipophagy_panel_extraction_20261227_231038.py](algo34_lipophagy_panel_extraction_20261227_231038.py) | Extract the supplementary chart and captions for the lipophagy analysis. |
| [algo35_organoid_ancova_20261228_140625.py](algo35_organoid_ancova_20261228_140625.py) | Reconstruct adjusted organoid ApoE contrasts and check published correlations. |
| [algo36_receptor_figure_audit_20261228_170656.py](algo36_receptor_figure_audit_20261228_170656.py) | Check ApoER2 binding, surface return, error bars and comparison brackets. |
| [algo37_matched_recovery_20261228_203734.py](algo37_matched_recovery_20261228_203734.py) | Compare matched controls and test receptor recovery estimates on withheld data. |
| [algo38_contrast_rounding_20261229_064217.py](algo38_contrast_rounding_20261229_064217.py) | Check percentage denominators and group assignments using rounding intervals. |
| [algo39_endosome_quantiles_20261229_064344.py](algo39_endosome_quantiles_20261229_064344.py) | Compare endosomal ratio quantiles in two renderings of Figure 5F. |
| [algo40_omnibus_rounding_audit_20261229_140831.py](algo40_omnibus_rounding_audit_20261229_140831.py) | Test whether rounded group statistics and sample counts can reproduce published ANOVA results. |
| [algo41_replicate_pairing_audit_20261229_170834.py](algo41_replicate_pairing_audit_20261229_170834.py) | Check which test, scale and replicate order reproduce published proteomics P values. |
| [algo42_chromatic_marker_audit_20261229_200226.py](algo42_chromatic_marker_audit_20261229_200226.py) | Measure colour-coded receptor plots and check their significance labels against the reported t statistics. |
| [algo43_sortilin_interval_audit_20261230_111834.py](algo43_sortilin_interval_audit_20261230_111834.py) | Read receptor uptake and recycling means from crowded plots and check the SEM bars. |
| [algo44_lrp4_cap_symmetry_20261230_140213.py](algo44_lrp4_cap_symmetry_20261230_140213.py) | Check LRP4 binding and recover plotted means and SEMs from both error-bar caps. |
| [algo45_astrocyte_radial_contrast_20261230_170649.py](algo45_astrocyte_radial_contrast_20261230_170649.py) | Check overlapping markers and measure astrocyte cholesterol, uptake and inhibitor responses. |
| [algo46_organoid_ring_matching_20261230_201030.py](algo46_organoid_ring_matching_20261230_201030.py) | Check human organoid measurements, rank sensitivity and cell lines shared between studies. |
| [algo47_neuronal_ph_controls_20261230_234203.py](algo47_neuronal_ph_controls_20261230_234203.py) | Verify neuronal acidity, cathepsin D comparisons and uncertainty from plotted points. |
| [algo48_astrocyte_auc_reconciliation_20261231_140425.py](algo48_astrocyte_auc_reconciliation_20261231_140425.py) | Compare DQ-BSA areas across article versions and check the plotted time courses. |
| [algo49_arf6_normalization_audit_20261231_170319.py](algo49_arf6_normalization_audit_20261231_170319.py) | Verify ARF6 measurements by normalization, accession and differentiation block. |
| [algo50_trem2_control_matching_20270101_035626.py](algo50_trem2_control_matching_20270101_035626.py) | Match TREM2 uptake plots to well means and check ApoE binding controls. |
| [algo51_neuronal_batch_contrasts_20270101_140839.py](algo51_neuronal_batch_contrasts_20270101_140839.py) | Reconstruct neuronal protein contrasts with unequal coverage across differentiations. |
| [algo52_microglia_ph_dispersion_20270101_173737.py](algo52_microglia_ph_dispersion_20270101_173737.py) | Check microglial pH estimates, error bars and sensitivity to individual wells. |
| [algo53_proteomic_rank_consistency_20270101_235326.py](algo53_proteomic_rank_consistency_20270101_235326.py) | Detect isolated P and q transcription errors using neighboring protein ranks. |
| [algo54_proteomic_qvalue_calibration_20270102_000050.py](algo54_proteomic_qvalue_calibration_20270102_000050.py) | Test whether a protein table can reproduce adjusted probabilities with held-out values. |
| [algo55_astrocyte_control_tracking_20270102_150534.py](algo55_astrocyte_control_tracking_20270102_150534.py) | Trace dextran-normalized astrocyte proteolysis curves and compare with the plotted inhibition controls. |
| [algo56_aggregation_subject_reranking_20270102_222147.py](algo56_aggregation_subject_reranking_20270102_222147.py) | Test whether identifying the aggregating protein improves retrieval of ApoE measurements and trace citations. |
| [algo57_citation_neighborhood_search_20270102_223313.py](algo57_citation_neighborhood_search_20270102_223313.py) | Combine title retrieval with references and citing papers, then group matching preprints and publications. |
| [algo58_ldlr_marker_reconstruction_20270102_230105.py](algo58_ldlr_marker_reconstruction_20270102_230105.py) | Check human astrocyte LDLR and ApoE plots against printed overlap coefficients and transcript controls. |

## H1 evidence review

This workbook records findings on whether human APOE4 is associated with lower endosomal pH than APOE3 in brain-cell models. The exact hypothesis is in `Submission!A2`.

## 1. Who did the work

The team lead selected H1, started the official workbook, and entered the first paper and its initial finding description. OpenAI Codex coordinated the literature search, checked primary sources, and completed the workbook. Separate Codex agents checked the starter paper, searched for independent results, and tested the official validator.

For H3, one Codex agent extracted the original findings. For the fifth version, a second agent checked the Guo paper and a third searched for independent isoform comparisons. The coordinator read the primary graph, checked the comparison against the caption and statistical key, selected the evidence, and updated the workbook. The team lead directed the work. No independent human review of the new H3 finding has been recorded.

For H2, the coordinator worked with the original extraction agent and, for the fifth version, three further Codex agents. They checked the Rawat figures, searched for independent receptor studies, and recovered the Narayan supplement, respectively. The coordinator checked the figures and captions, selected the comparisons, and assembled the workbook. The team lead directed the work. Human review of these extracted values remains pending.

For H4, the coordinator extracted the original evidence and assembled version six. Three additional Codex agents searched for independent receptor binding studies, checked human cell data and reviewed the Zhao supplement, respectively. The team lead directed the work. No independent human review of the new results has been recorded.

For H2 version six, three additional Codex agents checked endothelial pulse–chase data, searched for receptor-specific controls and examined human-cell studies including the new ARF6 proteomics comparison. The coordinator verified source values, tested two methods for reading bar charts and assembled the workbook. The team lead directed the work. Independent human review remains pending.

For H1 version five, three additional Codex agents reviewed microglial pH panels, searched for human studies and checked astrocyte rescue experiments. The coordinator cross-checked the measurements, tested numerical consistency in a proteomics table and assembled the workbook. Independent human review of the new findings is pending (0% recorded).

For H5 version six, the Codex coordinator reviewed the source figures, verified comparisons and prepared the workbook. One agent extracted microglial data. Two additional agents independently read the microglial panels and searched for human intervention studies, respectively. All used the GPT-6 family. The exact build identifiers were unavailable. No independent human review of this update has been recorded (0%).

For H3 version six, three additional Codex agents read the organoid and fractionation panels and searched for further primary studies. The coordinator reviewed the figures, recovered the Guo supplement, tested protein matching and assembled the workbook. All used the GPT-6 family. Exact model builds were unavailable. No independent human review of this update is recorded (0%).

## 2. Model and version

The coordinator and the source-checking, literature-search, and validation agents used the GPT-6 model family in Codex. The exact model builds are unavailable in this session.

## 3. How papers were found

We started with the official H1 citation and searched the web and PubMed for `APOE4 APOE3 endosomal pH`, `APOE4 APOE3 endosomal acidification`, and combinations with `astrocytes`, `isogenic`, `microglia`, and `NHE6`. For v2, we broadened the search to `APOE4 APOE3 endosomal pH endothelial human iPSC` and screened for studies that compared the two isoforms and measured endosomal pH or reported a clearly identified endolysosomal readout. We logged the cell model, assay and exact comparison before assigning relevance and directness.

## 4. How full text was obtained

We matched DOI and PMID in PubMed and checked the primary text, figure legends, and methods via PubMed Central and the published PDFs. [Prasad and Rao, Figure 3B and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/#fig03) · [Bell et al., Figure 5F](https://pmc.ncbi.nlm.nih.gov/articles/PMC12447338/pdf/#page=11) · [Revanna et al., Figure 3G](https://pmc.ncbi.nlm.nih.gov/articles/PMC13192593/#F3) · [Revanna et al., Figure 7M](https://pmc.ncbi.nlm.nih.gov/articles/PMC13192593/#F7)

## 5. What a human checked

The team lead entered the initial paper and first finding description. Codex checked all extracted rows against the cited findings and figure legends. Independent human review of the AI-entered fields is pending.

## 6. Other decisions and limitations

`dpH=-0.84` records an approximate absolute difference in pH units. The negative sign gives the direction as APOE4 minus APOE3. The magnitude came from the Figure 3B legend. The microglia preprint measures pH across late endosomes and lysosomes, so the workbook classifies its genotype comparisons as indirect output. The separate UCI5 finding describes the response within APOE4/4 after debris challenge. Precise effect estimates and exact pairwise P values were unavailable in the text and legends checked. Sample sizes in the preprint rows count wells per group.

Bell et al. reported a lower transferrin fluorescence ratio in APOE4/4 human iPSC-derived brain endothelial cells, consistent with higher endosomal pH in that model. Figure 5F gives the genotype main-effect threshold and counts independent differentiations. The pH change was measured on a relative scale, so the workbook does not give an absolute pH-unit difference. The direction differs from the mouse astrocyte result and bears on how H1 varies across cell models. [Bell et al., Figure 5F](https://pmc.ncbi.nlm.nih.gov/articles/PMC12447338/pdf/#page=11)

Prasad and Rao's main Results report lower endosomal pH in patient fibroblasts and cite Supplementary Figure S2E. For H1 v3, we matched the appendix listed in the BioStudies record to the archived publisher PDF and checked the donor-line identifiers on page 2 and the Figure S2E legend on page 9. The legend gives about 0.89 pH units lower for APOE4/4, P = 7.3 × 10⁻⁶, and n = 3. The workbook records `dpH=-0.89` with APOE4/4 minus APOE3/3 as the direction and marks all three numerical fields as supplementary. The comparison uses one age-matched control donor line and one Alzheimer's disease donor line in a peripheral cell model. Studies measuring only lysosomal pH or mixed-compartment LysoTracker intensity were reviewed for scope. [Prasad and Rao, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/) · [Published SI Appendix, Figure S2E](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/470/S-EPMC6048470/Files/pnas.1801612115.sapp.pdf#page=9) · [LysoTracker study](https://pubmed.ncbi.nlm.nih.gov/40675218/) · [Lysosomal pH study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10112969/)

## Code and prompts

The procedure was to locate a primary panel, trace its numerical values to text or legend, record the exact comparison and experimental system, and apply the organizers’ directness classes. The official MecCog validator was used to check the resulting workbook. [Challenge format and directness rules](https://meccog-meccog-challenge.static.hf.space/rules.html)

## H2–H5 evidence review

Codex assigned one evidence extraction agent each to H2, H3, and H5. The coordinator extracted H4, reviewed the tables, and ran the organizers’ workbook validator. All four entries used the GPT-6 model family. The exact model builds are unavailable. Human review of the AI-entered rows is pending.

We searched PubMed and the web using each hypothesis’s APOE4/APOE3 comparison and the assays below. We used starter citations and their references to locate primary studies, matched bibliographic identifiers in PubMed, and checked accessible publisher, PubMed Central, or institutional copies for the cited panels and legends. We recorded the genotype or isoform exposure, model, assay, and direction for each finding. Where available we recorded the reported numerical values and their source. We retained relevant null findings. The directness and strength ratings account for both the readout and its applicability to the specified human brain-cell context.

### H2 — ARF6-related receptor recycling

Searches combined `APOE4 APOE3` with `ARF6`, `ABCA1`, `endosomal recycling`, `receptor recycling`, `iPSC astrocyte`, and `transferrin`. We recorded surface abundance, ARF6 protein, colocalization, cholesterol efflux, and transferrin recycling as separate readouts. ARF6 protein abundance leaves GTPase activity unresolved. Human endothelial cells showed similar transferrin recycling kinetics between genotypes despite differences in sorting tubules. The selected human studies do not resolve whether ARF6 mediates receptor recycling differences in astrocytes. [Rawat et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6880458/) · [Bell et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12447338/pdf/#page=12) · [Xian et al.](https://elifesciences.org/articles/40048/figures#fig2) · [Narayan et al.](https://pubmed.ncbi.nlm.nih.gov/33027662/)

### H3 — APOE aggregation in endolysosomes

Searches paired `APOE4 APOE3` with `aggregation`, `lysosome`, `insolubility`, and `human cerebral organoids`. The day-90 human organoids show an isoform difference in detergent-insoluble ApoE. Fractionation measures insolubility and leaves its location unresolved. Cellular localization in the amyloidosis mouse study is complementary and lacks the human isoform comparison. We retained soluble-fraction and cell-free findings that delimit the positive measurements. [Zhao et al.](https://link.springer.com/article/10.1007/s00401-021-02361-9#Fig5) · [Rawat et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6880458/) · [Kaji et al.](https://epub.ub.uni-muenchen.de/123269/1/PIIS1074761324004588.pdf)

### H4 — Receptor binding and recycling

Searches paired `APOE4 APOE3` with `ApoER2`, `insulin receptor`, `LRP1`, `binding affinity`, and `recycling`. We distinguished initial binding in cell-free assays, persistence of intracellular receptor-associated ApoE, and recovery of surface receptor. One ApoER2 assay showed similar initial isoform binding despite prolonged APOE4 retention in neurons. The insulin receptor study measured binding and recycling in separate assays. For LRP1 the numeric field gives the reported APOE4 kinetic dissociation constant in nM, and the description supplies both isoform values. The selected studies leave the causal link between affinity and recycling in human brain cells unresolved. [Xian et al.](https://elifesciences.org/articles/40048/figures) · [Zhao et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/) · [Cooper et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8164048/)

### H5 — Lipid metabolism and lysosomal function

Searches paired `APOE4 APOE3` with `lysosomal cholesterol`, `acidification`, `proteolysis`, `DQ-BSA`, `cyclodextrin`, and `human astrocytes`. We distinguished genotype effects from cholesterol manipulation and recorded proteolysis, enzyme activity, and mixed-compartment pH as separate outcomes. A human astrocyte study reported that cholesterol manipulation restored APOE4 lysosomal proteolysis. Separate experiments reported similar APOE3 and APOE4 astrocyte lysosomal activity or greater cathepsin B activity with APOE4 under specific conditions. We identified the microglia study as a preprint. [Lee et al.](https://pubmed.ncbi.nlm.nih.gov/37777962/) · [Mesentier-Louro et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13528747/) · [Revanna et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13192593/) · [de Leeuw et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8758949/)

## H2, H4 and H5 second versions — December 16, 2026

We ran separate searches for the hypothesis wording, for assays and cell models, and for complementary receptors or cell types. We traced references from relevant reviews to primary papers and deduplicated search results by title and paper identity. In H2 the query variants targeted ARF6, ABCA1, transferrin, ApoER2, insulin receptor, and biotin pulse-chase. In H5 they targeted lysosomal cholesterol, cyclodextrin rescue, DQ-BSA, and microglial degradation. We used reciprocal rank fusion to combine the H2 search and citation results. It ranked the two added H2 papers third and seventh. For H5 we screened the microglia query results and also inspected the reranked results. Code for the ranking pilot is in `algo01_medcpt_reranking_20261216_134557.py`.

The pilot compared one query, reciprocal rank fusion (rank constant 60), and the public NCBI MedCPT cross-encoder at revision `71caf65d4927987813984f54c284405a13fcca49`. We scored query and title-plus-search-excerpt pairs and recorded hits against a small list of already identified relevant papers. In H2, with 21 candidates, the top 10 recovered two known papers from the single query, four from fusion, and three from MedCPT. In H5, with 29 candidates, the top five recovered two known papers from the single query, one from fusion, and three from MedCPT. The three H5 rankings each recovered three known papers in the top 10. These retrospective checks measure search prioritization. The evidence tables use primary figure findings checked against paper text and figure legends. [MedCPT model](https://huggingface.co/ncbi/MedCPT-Cross-Encoder)

- H2 adds a quantitative sortilin recycling assay and an insulin receptor recycling assay. The studies measure return of internalized receptors to the cell surface and leave ARF6 dependence unresolved. [Asaro et al., Figure 6](https://pure.au.dk/ws/files/220345606/alz.12121.pdf#page=9) · [Zhao et al., Figure S8B and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/)
- H4 adds sortilin as a further receptor with a quantitative recycling result. The study measured lower recycling with ApoE4 in CHO cells. The reported 49.56% is relative to the ApoE3 mean set to 100%. The experiment leaves the difference in binding affinity unresolved. [Asaro et al., Figure 6](https://pure.au.dk/ws/files/220345606/alz.12121.pdf#page=9)
- H5 adds an independently published human microglia finding. The degradation-substrate signal was lower in APOE4/4 cells. Substrate uptake may contribute to the signal, and measurements of whole-cell cholesterol and lipid droplets leave lysosomal cholesterol unresolved. [Hellén et al., Figure 1](https://link.springer.com/article/10.1186/s12974-025-03470-y/figures/1)

To reproduce the ranking comparison with a new search snapshot, create a JSON object keyed by hypothesis. Each hypothesis has a `query` string, a count of `knownLabels`, and `documents` containing `title`, `url`, `snippet`, a Boolean `relevant` label, and a `ranks` mapping of retrieval channels to their one-based ranks. The original single-query channels end in `b` and begin with the hypothesis ID. The script accepts that file with `--input` and a local MedCPT model directory with `--model-dir`. Use `--fusion-only` to run the two lexical comparisons without loading MedCPT.

## H3 second version — December 16, 2026

We searched for `APOE4 APOE3` with `lysosomal ApoE`, `lysosomal proteomics`, and `lysosomal immunoprecipitation`. One route started with the H3 mechanism and looked for studies that measured ApoE itself inside an identified compartment. A second route followed leads from neuronal lysosome studies and screened for genotype, compartment and readout. We matched the published DOI and PMID and independently read the Results and Figure 3 legend. The search pilot did not establish a labeled H3 retrieval comparison, so we used primary-panel review to select this addition.

Krogsaeter et al. add a biochemical lysosomal measurement in a neuronal cell system. They recovered more human APOE from the immunopurified lysosomes of APOE4-expressing mouse Neuro-2a cells than from APOE3-expressing cells. The assay measured total APOE in the lysosomal fraction. It leaves molecular aggregation, altered trafficking, and slower turnover unresolved as explanations. We retained the human organoid insolubility result and the relevant null findings. The added row uses the significance threshold verified in the legend. The protein-specific effect estimate and the number of independent samples used for that comparison could not be verified. [Krogsaeter et al., Figure 3](https://doi.org/10.1080/15548627.2025.2576613)

## H4 third version — December 17, 2026

We searched for `ApoE3 ApoE4 LDLR`, `VLDLR`, `lipidated ApoE`, `surface plasmon resonance`, and `LRP1 emulsion binding`. We followed binding references from recent articles to the original receptor assays and matched the DOI and PMID before checking each panel. The previous reranking pilot had labeled comparisons for H2 and H5. For H4 we selected findings by panel-level checks of ligand state, receptor identity, assay, and comparison.

- Guo et al. compared lipidated ApoE isoforms using two cell-free LDLR assays. The HTRF EC50 was about 13 nM for each, and SPR Kd estimates were 9 nM for ApoE4 and 16 nM for ApoE3. The authors described both as high-affinity binding. The workbook records the point estimates and leaves the pairwise statistical significance unresolved. [Guo et al., Figure 1C–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/)
- Matsuura et al. found a nonsignificant 1.3-fold higher association of ApoE3-bearing particles than ApoE4-bearing particles with LDLR-deficient human fibroblasts. An LRP1-blocking experiment separately verified a contribution to ApoE3 particle binding. The measurement is whole-cell association. The legend states at least three independent experiments per particle condition, with duplicate measurements. The workbook gives that lower bound in the experimental-system field. [Matsuura et al., Figures 2A and 3A](https://doi.org/10.1002/1873-3468.14803)
- Ruiz et al. compared lipid-free ApoE binding to VLDLR with the ligand immobilized on a plate or the receptor immobilized for SPR. The apparent Kd estimates reversed ordering across the two formats, and the authors interpreted the affinities as comparable. [Ruiz et al., Figures 1–2 and Table 1](https://www.jlr.org/article/S0022-2275%2820%2932971-0/pdf#page=4)

In the Guo and Ruiz rows the effect field gives the ApoE4 SPR Kd in nM and the descriptions supply the matched ApoE3 estimates. The Matsuura fold value gives ApoE3 relative to ApoE4. These additions characterize binding and association. The previous H4 recycling findings remain in the workbook, and the link from binding differences to recycling in human brain cells remains unresolved.

## H3 third version — December 17, 2026

We retrieved Krogsaeter et al.’s official supplement from the NCBI archive and matched the human ApoE accession P02649 in Table S1D to the human comparison in Table S1E. The supplement also has a mouse ApoE entry. For human ApoE, exponentiating the reported lysosomal log2 fold change of 2.394582 gives 5.258-fold, and converting the reported −log10(P) of 1.639219 gives P = 0.02295. Table S1D lists three untreated, tagged lysosomal immunoprecipitation samples per isoform. The workbook marks the three values as supplementary. The whole-cell comparison is about 2.21-fold at P = 0.06452. Lysosomal protein abundance leaves the aggregation state and the role of whole-cell abundance unresolved. [Krogsaeter et al., Figure 3](https://doi.org/10.1080/15548627.2025.2576613) · [Supplementary Tables S1D–E](https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/KAUP_A_2576613_SM9712.xlsx)

## H2 third version — December 17, 2026

We looked for `ABCA1 Rab11 APOE3 APOE4 isogenic astrocytes` and `LRP6 APOE3 APOE4 surface human astrocytes`, and followed astrocyte-receptor references to the original studies. We retained two human astrocyte results for distinct receptors. Kerman et al.’s conference abstract reports less ABCA1 in Rab11-positive endosomes and at the membrane in isogenic APOE4/4 astrocytes. Total ABCA1 was also lower, and the abstract gives no numerical estimates. Chow et al. reported lower surface LRP6 after ectopic ApoE4 expression in human cortical progenitor-derived astrocytes. The Figure 7E caption reports six observations. These rows improve coverage of relevant human cells and use indirect readouts. The new experiments leave receptor recycling kinetics and ARF6 dependence unresolved. The workbook retains the earlier kinetic comparisons. [Kerman et al., Results](https://doi.org/10.1002/alz.080274) · [Chow et al., Figure 7E](https://doi.org/10.1002/advs.202004993)

## H4 fourth version — December 17, 2026

The LRP6 search also recovered an isoform-specific receptor association assay. Figure 7D shows greater ApoE4–LRP6 co-immunoprecipitation in HEK293T cells, and Figure 7E shows lower surface LRP6 with ApoE4 in human cortical progenitor-derived astrocytes. We recorded the two comparisons separately, with the reported N=6 for each. The association result leaves binding kinetics unresolved, and the astrocyte experiment measures receptor abundance. Together they add evidence about a distinct receptor in the two experimental systems. [Chow et al., Figure 7D–E](https://doi.org/10.1002/advs.202004993)

## Retrieval comparison — December 17, 2026

We compared four new configurations on 50 deduplicated title-and-excerpt candidates from the existing pilot, split into 21 H2 and 29 H5 documents. The table counts known relevant papers recovered at five and ten ranks. H2 contained four of five known positive papers and H5 contained five of five. Unlabeled papers were unjudged. This is a retrospective test in a fixed candidate pool. The script records the input digest, scoring configurations, and per-hypothesis rankings. [Trial code](algo02_bm25_xquad_reranking_20261217_162809.py) · [NCBI MedCPT](https://huggingface.co/ncbi/MedCPT-Cross-Encoder)

| Configuration | H2 at 5 / 10 | H5 at 5 / 10 |
| --- | --- | --- |
| Search-list, BM25, and MedCPT reciprocal rank fusion | 2 / 3 | 3 / 3 |
| Three-query MedCPT reciprocal rank fusion | 1 / 3 | 1 / 4 |
| Aspect-diversified MedCPT reranking | 1 / 3 | 3 / 3 |
| Normalized 50/50 BM25 and multi-query MedCPT score fusion | 1 / 3 | 2 / 3 |
| Existing search-list reciprocal rank fusion | 3 / 4 | 1 / 3 |
| Existing single-query MedCPT | 1 / 3 | 3 / 3 |

Search-list fusion remains the most effective measured H2 setting on this pool. Single-query MedCPT remains the H5 setting for five papers, while three-query MedCPT improved H5 coverage at ten. That deeper ranking recovered a paper already in the workbook. The additions above came from targeted searches and inspection of the primary source. This comparison measures candidate prioritization and did not use a held-out test set or official competition scores.

## H5 third version — December 17, 2026

We ran three-query MedCPT reciprocal rank fusion on a fresh pool of 26 papers drawn from searches about APOE4, lysosomal proteolysis, cholesterol traffic, and lipid-mobilization rescue, along with citation neighbors. The run used the same NCBI model revision `71caf65d4927987813984f54c284405a13fcca49`, three ranked query lists, and a rank constant of 60. The input SHA-256 was `476ca9cf69b279b4066e34e8b6dc1957530cbd365682742c5e20ba9830b4eccc`. Three-query MedCPT recovered four of five already-known H5 papers in its top ten, compared with three for single-query MedCPT and five for search-list fusion on this pool. The lists prioritized source review and were evaluated against already-known papers with incomplete labels. [Ranking code](algo02_bm25_xquad_reranking_20261217_162809.py)

Mesentier-Louro et al. ranked sixth and supplied a new finding from the published supplemental analysis. APOE4/4 astrocytes showed lower DQ-BSA cleavage than isogenic APOE3/3 controls after normalization to co-internalized, protease-resistant dextran (P = 0.0098). The adjustment helps account for cargo delivery and lysosomal abundance, and bafilomycin suppressed cleavage in both genotypes. We recorded the result separately from Figure 5B’s cyclodextrin intervention, which reports DQ-BSA cleavage without a verified dextran adjustment in that panel. The published Results give the genotype comparison and direction, and a panel-specific sample count or effect estimate could not be independently verified. [Mesentier-Louro et al., Figure S4E and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC13528747/) · [Authors’ source data](https://zenodo.org/records/21177115)

Lin et al. ranked second and supplied independent human astrocyte evidence using Aβ42 as the substrate. Lysosomal inhibition increased intracellular Aβ42 accumulation more with APOE3 than APOE4. We separately identified the study’s cholesterol assay and lower APOE4 substrate uptake. The inhibition experiment leaves the contribution of uptake and lipid mediation unresolved. [Lin et al., Figure S3D and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6023751/)

## H5 fourth version — December 17, 2026

We followed the cholesterol-intervention result in the published Mesentier-Louro study to its separate cargo-localization and washout experiments. We checked the assigned comparisons against the paper’s Results and the Figure 4 caption. We also screened independent studies of phagocytic cargo in human and mouse microglia. Their pH-sensitive uptake or retention signals could not isolate late endosomal and lysosomal activity or show that lipid changes drove the phenotype. [Human microglia study, Figure 2](https://www.nature.com/articles/s41467-026-80651-0) · [Mouse microglia study, Figure S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8934202/)

In Figure S5F, less labeled α-synuclein overlapped with LysoTracker in human APOE4/4 than APOE3/3 astrocytes (P = 0.0395). Methyl-β-cyclodextrin increased overlap in APOE4/4 cells compared with vehicle (P = 0.0343). The treated APOE4/4 and vehicle APOE3/3 comparison gave P = 0.946. We retained this as a localization result because LysoTracker signal can vary with the abundance and acidity of the compartments. [Mesentier-Louro et al., Figure S5F and Results](https://doi.org/10.1016/j.stem.2026.08.001)

In Figure 4C, intracellular α-synuclein fluorescence decreased after washout in APOE3/3 (P < 0.0001), while APOE4/4 showed no significant decrease (P = 0.694). The legend reports four biological replicates. These are within-genotype tests. A separate bafilomycin experiment supported lysosomal involvement (Figure S4C, P = 0.0241). The washout comparison leaves cholesterol mediation unresolved. [Mesentier-Louro et al., Figure 4C and Results](https://doi.org/10.1016/j.stem.2026.08.001)

## H3 fourth version — December 18, 2026

We searched the human aggregation literature and revisited Kaji et al. to compare which studies measured the structure, amount, or location of ApoE. In the primary paper, Figures 2B–C and S2G identify ApoE-immunogold-positive fibrils recovered from the cortex of people with sporadic Alzheimer’s disease in both APOE3/3 and APOE4/4 groups. Figure 2C documents Aβ immunodepletion in the APOE4/4 preparation. These representative human images establish fibrillar ApoE in both groups. The extraction does not establish the source compartment, and the panels give no quantitative genotype comparison. [Kaji et al., Figure 2](https://epub.ub.uni-muenchen.de/123269/1/PIIS1074761324004588.pdf#page=6)

We also added the lipidated-particle control from the same paper. Neither recombinant ApoE3 nor ApoE4 showed detectable aggregation in the reported cell-free lipidated condition. The main text reports the result and describes equal-molar, phosphatidylcholine/cholesterol particles and the RT-QuIC assay. The supplemental panels’ sample sizes and P values remain unverified. We kept the unlipidated experiment as a separate comparison, and the human-cell endolysosomal hypothesis remains unresolved. [Kaji et al., Results and Figures S4G–H](https://epub.ub.uni-muenchen.de/123269/1/PIIS1074761324004588.pdf#page=8)

## Retrieval comparison — December 18, 2026

We compared four ways to combine the saved top-ten lists from public search, single-query MedCPT, and three-query MedCPT. We used the December 17 results for the 21-paper H2 pool, the 29-paper H5 pilot, and the newer 26-paper H5 pool. The fixed model revision was `71caf65d4927987813984f54c284405a13fcca49`. Weighted reciprocal rank fusion used weights 2:1:1 and rank constant 10. Borda awarded ten points for rank one down to one point for rank ten. Median rank assigned 11 to an absent paper. Pairwise Copeland scored majority wins minus losses across the three lists. All trials used the same saved rankings without tuning on the known-paper labels. [Code](algo03_rank_fusion_20261218_112222.py) · [Reciprocal Rank Fusion reference](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)

| Configuration | H2 pilot at 5 / 10 | H5 pilot at 5 / 10 | Newer H5 at 5 / 10 |
| --- | ---: | ---: | ---: |
| Weighted RRF | 2 / 4 | 3 / 4 | 3 / 5 |
| Truncated Borda | 2 / 4 | 3 / 3 | 2 / 4 |
| Median rank | 1 / 3 | 2 / 4 | 1 / 4 |
| Copeland pairwise | 1 / 3 | 3 / 4 | 1 / 4 |
| Public-search RRF | 3 / 4 | 1 / 3 | 4 / 5 |
| Single-query MedCPT | 1 / 3 | 3 / 3 | 1 / 3 |
| Three-query MedCPT | 1 / 3 | 1 / 4 | 1 / 4 |

Weighted RRF matched the strongest top-ten result across these inputs. Public-search RRF recovered more known papers in the first five on H2 and the newer H5 pool. Other papers were unjudged, and all three tests were retrospective. These trials did not determine the H3 inclusions. The saved trial report has SHA-256 `05950182459e788fb599c87ba3eff75cd76f27d8e6532c50bd0ad747fe065ac7`.

## H1 fourth version — December 18, 2026

We revisited Bell et al.’s Figure 5F because it tests endosomal acidity in two human isogenic brain endothelial cell pairs. We read the median lines against the five labeled axis ticks of the publisher’s figure. The dimensionless transferrin pHrodo Red/Alexa Fluor 647 medians were approximately 0.90 with APOE3/3 and 0.80 with APOE4/4 in the first pair, and 0.91 and 0.73 in the second. We used the relative decrease in the first pair (about 11%) in the effect-size field and recorded both pairs in the finding description. The figure caption reports a genotype main effect of P < 0.01 by two-way ANOVA and three independent differentiations. The authors interpreted the lower ratio as higher endosomal pH. The figure gives no calibration to absolute pH units. This brain endothelial cell result differs in direction from the mouse astrocyte measurement. [Bell et al., published Figure 5](https://ars.els-cdn.com/content/image/1-s2.0-S2213671125002115-gr5_lrg.jpg) · [Figure caption](https://pubmed.ncbi.nlm.nih.gov/40845853/#figures)

## H4 fifth version — December 18, 2026

We traced the original LRP1 and sortilin affinity studies through references on ApoE receptors, and searched for binding measured at acidic pH. Cooper et al.’s full-length LRP1 binding model estimates a slower first-step dissociation rate for ApoE4 and similar second-step rates. We added both rates and the six independent experiments reported in the figure caption. Sagare et al.’s separate recombinant cluster IV assay gave a lower Kd for ApoE3 (22.3 nM) than ApoE4 (29.9 nM). The receptor preparations differ, and the effect-size field in the new row gives the ApoE4 Kd in nM. [Cooper et al., Table 1 and Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC8164048/) · [Sagare et al., main text and Supplementary Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2936449/)

Carlo et al. reported a sortilin Kd of 44 nM with ApoE3 proteoliposomes and 114 nM with ApoE4 proteoliposomes at pH 7.4. The workbook distinguishes this surface plasmon resonance result from Asaro et al.’s cellular sortilin recycling result. [Carlo et al., Figure 8 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3744345/#F8)

Wheeler et al.’s conference poster reports lower ApoE4 ELISA EC50 values at pH 6.0 for LDLR, VLDLR, and sortilin, with and without bicarbonate. At pH 7.4 with bicarbonate, the LDLR point estimates reversed ordering. The effect-size fields give the ratio of the printed ApoE3 EC50 to the printed ApoE4 EC50 at pH 6.0 without added bicarbonate. The poster averages two representative experiments and gives no pairwise P values. These cell-free ELISAs measure binding response. The studies leave open how these binding differences affect recycling in human brain cells. [Wheeler et al., AAIC poster Table 1](https://www.bioatla.com/wp-content/uploads/2023/02/AAIC-ApoE-Poster-Final-070821.pdf) · [Conference abstract DOI](https://doi.org/10.1002/alz.057793)

## H2 fourth version — December 18, 2026

We followed the human astrocyte endocytosis literature from Narayan et al. to the Gevorgyan and Gordon et al. preprint. Figure 2G shows lower area-normalized RAB11 staining in serum-free APOE4/4 astrocytes than in isogenic APOE3/3 controls (P = 0.0496, unpaired t test, 18 wells per genotype across two isogenic pairs). The exact P value is printed on the figure. We retained the earlier Narayan RAB11 null. The culture conditions and protocols differ across the studies, which leaves the reasons for the differing results unresolved. [Preprint Figure 2 and caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC13228211/pdf/#page=25) · [Narayan et al., Figure S2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8190562/)

In Figure 5F, the preprint reports no detectable change in RAB11 staining after increasing PICALM or INPP5D expression relative to control APOE4/4 astrocytes. The separate Figure 5B assay found more inward transferrin uptake with either intervention (P = 0.0312 each). The uptake panel reports its own replicate range. The text and caption we checked provide no count specific to Figure 5F. These findings distinguish marker abundance from inward uptake and leave receptor return rates and ARF6 involvement unresolved. [Preprint Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13228211/pdf/#page=31)

## H5 fifth version — December 20, 2026

We searched for ApoE isoforms, lysosomal proteolysis, cholesterol esters, lipid peroxidation, and cathepsin activity. We also traced primary sources on cholesterol retention and neuronal cargo handling. We tested four ranking methods on overlapping public-paper snapshots of 29 and 26 candidates. Each snapshot contained five known relevant papers. Other papers were unjudged. The table reports known papers recovered in the first five and ten results. These retrospective counts measure screening performance. The earlier MedCPT comparisons used NCBI revision `71caf65d4927987813984f54c284405a13fcca49`. The four new methods are deterministic and use no model weights. [Trial code](algo04_h5_evidence_ranking_20261220_032818.py)

| Method | 29-paper pool at 5 / 10 | 26-paper pool at 5 / 10 |
| --- | --- | --- |
| BM25F | 2 / 3 | 0 / 2 |
| Evidence-facet coverage | 2 / 4 | 3 / 5 |
| Lexical maximal marginal relevance | 2 / 4 | 3 / 4 |
| Query-seeded lexical PageRank | 1 / 3 | 3 / 4 |
| Prior weighted rank fusion | 3 / 4 | 3 / 5 |
| Prior public-search rank fusion | 1 / 3 | 4 / 5 |

Evidence-facet coverage was the strongest new method at ten results across these pools. It combines a public-search reciprocal rank prior (0.30), coverage of five evidence facets (0.55), and joint coverage of human brain-cell, lipid, and functional terms (0.15). Applied to a separate 12-paper shortlist of manually summarized titles and excerpts, it ranked Guo and Tcw third and fourth, the highest-ranked papers absent from H5 v4. The shortlist was assembled from assay searches and citation tracing before reranking. No relevance labels were supplied for this run. To reproduce the screening method, pass an H5 JSON record containing `query` and `documents` to `python algo04_h5_evidence_ranking_20261220_032818.py --fresh-input h5-pool.json --output h5-rankings.json`. Each document contains `title`, `snippet`, `url`, and per-channel one-based `ranks`. The shortlist input SHA-256 was `2bb4b6b3d5612a7fdafabc020a16c4d9e904659bae831d08870f22abb698d01a`.

Guo et al. compared two cholesteryl ester cargoes while holding ApoE4 fixed in human induced neurons. Cholesteryl arachidonate produced about 1.3 times the normalized pHrodo-tau signal of cholesteryl oleate, estimated from the Figure 6M group means (P < 0.05 from the plotted bracket). In the separate Figure 6I lipofuscin-positive subgroup, ApoE4 particles produced about 1.3 times the signal of ApoE3 carrying the same cholesteryl arachidonate (P < 0.01, three independent experiments). Signal can vary with uptake, acidification, and clearance. Figure S6H separately reports reduced cathepsin-probe activity in a human neuroglioma line treated with cholesteryl arachidonate carried by either ApoE isoform, compared with low-lipofuscin treatments. That comparison supports a lipid cargo effect in this cell line. [Guo et al., Figure 6 and Supplementary Figure S6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F6)

Tcw et al. independently found about threefold greater colocalization of free cholesterol with a lysosomal dextran tracer in isogenic human APOE4 versus APOE3 astrocytes (P < 0.001). The legend lists N = 4 and three independent experiments. This measures cholesterol localization. The functional and lipid-intervention results from the prior version remain part of the evidence record. [Tcw et al., Figure 6H and Results](https://escholarship.org/content/qt3hm0v2gr/qt3hm0v2gr.pdf#page=12) · [Figure 6 legend](https://escholarship.org/content/qt3hm0v2gr/qt3hm0v2gr.pdf#page=49)

## H3 fifth version — December 20, 2026

We followed the Guo paper from the H5 screen to its separate aggregation experiment. We searched for ApoE4 and ApoE3 self-association at acidic pH and checked whether the study measured ApoE itself, which lipids the particles carried, and whether the comparison took place in a cell. The H5 ranking identified a paper to inspect. It was never evaluated as an H3 classifier.

In [Guo et al., Figure 5Q](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F5), we read the mean bar heights against the normalized pellet axis. At pH 4.5 the ApoE4 mean was about 1.05 and the ApoE3 mean about 0.75, giving an estimated ratio of 1.4. Both carried cholesteryl arachidonate in POPC particles. The right-hand bracket has two stars, defined as P < 0.01 in the paper’s statistical key. The caption specifies one-way ANOVA with Holm–Sidak comparisons and three independent experiments across two preparations. We used the stated experiment count. [Primary figure](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ba5d/11724755/1a49454a93d4/nihms-2034721-f0006.jpg)

The raw percentages in Figure 5P varied by batch. Most protein remained soluble at pH 7.4. The Results describe minimal aggregation with POPC alone or cholesteryl oleate on ApoE4 at acidic pH. We used that text for context without deriving numerical comparisons from the supplementary graphs. We kept Kaji’s lipidated-particle null because the lipids and assays differ. Sedimentation is an indirect measure of aggregation, and acidic buffer leaves formation inside living human brain cells untested.

## H2 fifth version — December 20, 2026

We followed the ARF6 and ABCA1 experiments from Rawat et al. and looked for isoform comparisons involving Rab11, insulin receptor, LRP1, ApoER2 and LDLR. For each experiment we checked what changed, which groups were compared, and whether the measurement tracked receptor return to the surface. We kept null results and used the study’s own statistical key for significance brackets. The estimates use plotted means relative to the stated control unless a row specifies a fraction or percentage. No additional retrieval benchmark was used for this update.

**Rawat et al.** We quantified the previously qualitative membrane ABCA1, ARF6, localization and efflux findings. The four-hour and 24-hour ARF6 knockdown comparisons each show P = 0.03. Under CS-6253 treatment, ARF6 knockdown increased normalized efflux by a factor of about 1.13 relative to scrambled siRNA (P < 0.01). Both groups received the peptide. In a separate comparison, peptide treatment lowered ARF6 protein while the increase in membrane-to-total ABCA1 remained inconclusive (P = 0.07). These interventions varied treatment within APOE4 astrocytes. They leave the contribution of ARF6 to the isoform difference unresolved. [Figures 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6880458/) · [Figure 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/793d/6880458/da93b3fe76f1/zns9991921010005.jpg) · [Figure 7](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/793d/6880458/4bb947afd963/zns9991921010007.jpg)

**Narayan et al.** In the [publisher’s supplement, Figure S2A–B](https://ars.els-cdn.com/content/image/1-s2.0-S2211124720312134-mmc1.pdf#page=4), we used the two bar heights above their common baseline to estimate the APOE4 to APOE3 ratio of Rab11 staining per cell at about 0.97. The legend identifies one isogenic pair, seven samples and 30–50 cells per sample. The authors report no difference. S2A gives no numerical P value. The P value in S2I belongs to transferrin internalization.

**Prasad and Rao.** ApoE4 mouse astrocytes had roughly half as much surface LRP1 as ApoE3 astrocytes. Total receptor abundance and ten-minute internalization showed no significant differences. The inward transport control in S4E compares genotypes. The adjacent S4D tests temperature. Restoring NHE6 within ApoE4 cells increased surface LRP1 by about 5.7-fold by biotinylation, a separate assay from the 2.5-fold immunofluorescence result. These data allow several explanations for altered surface delivery. [Figure 2 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/) · [Supplementary Figures S3–S7](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/470/S-EPMC6048470/Files/pnas.1801612115.sapp.pdf#page=11)

**Safieh et al.** We compared all four receptors in [Figure 8](https://journals.sagepub.com/doi/10.3233/JAD-230514). In mouse neurons, insulin receptor and VEGFR2 showed less overlap with Rab11 in the APOE4 group. The ApoER2 comparison was nonsignificant, and LRP1 overlap was similar. The reported percentage changes come from the Results. The LRP1 row gives the 12% overlap for both groups. The sample range counts cells from two to three preparations. Static overlap leaves the direction and rate of receptor movement unresolved.

**Guo et al.** We checked the human astrocyte panels in [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F2). Surface LDLR had similar plotted means with either lipidated ApoE3 or ApoE4. The Figure 2D brackets compare treatments with ApoE2. In the separate internalized ApoE comparison in Figure 2I, the ApoE4 mean was about 1.8 times the ApoE3 mean (P < 0.05). We counted three dots per group in each panel using the paper’s definition of one dot per independent experiment. Neither assay isolates ARF6-mediated receptor recycling.

## H4 sixth version — December 20, 2026

We checked each comparison against the exact receptor, ApoE preparation, assay and time point. We searched for ApoE3 and ApoE4 alongside ApoER2, insulin receptor, LDLR and TREM2, followed the citations to the original studies, and retrieved figure data and supplements. We kept results in either direction and sorted papers by the highest relevance assigned to a finding in each paper, preserving order for ties. Paper numbers can therefore differ from the previous version. DOI and PMID identify the papers across versions.

**How we read the data.** We separated equilibrium binding, co-precipitation, uptake, surface abundance and return to the cell surface. A lower Kd indicates tighter binding in the same assay. It does not establish a slower off-rate or explain why a receptor is retained. For Kd entries the effect column gives the ApoE4 value in nM. For normalized plots we specify the reference group. We prefixed values read from plots with `~` and transcribed significance thresholds from the bracket and legend. We left the pairwise P value unavailable when the authors tested a control or a receptor variant instead. We treated these results as indirect evidence for the combined human-cell mechanism.

**ApoER2.** In [Xian et al.](https://elifesciences.org/articles/40048/figures), the [Figure 1 source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig1-data1.xlsx) show nearly equal binding signals. We divided Fig1B D7 by C7 for the 10 µg/mL comparison. From the [Figure 2 source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig2-data1.xlsx), we averaged Fig2C E4:G4 and H4:J4 separately. Surface ApoER2 averaged 77.33% with ApoE3 and 26.77% with ApoE4 relative to Reelin alone. The control comparisons do not give a pairwise P value. Fig2E A2:A4 and B2:B4 gave means of 100% and 155.1% for co-precipitated ApoE. [Chen et al., Figure 1C](https://pmc.ncbi.nlm.nih.gov/articles/PMC2900641/) provided a separate mouse neuron comparison. We read the right-hand bracket for ApoE3 versus ApoE4 and did not transfer the sample count from panel B.

**Insulin receptor.** In [Zhao et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/#F5) we checked the binding results for recombinant and lipidated ApoE separately in Figure 5A–B. Figure 5C measured association in solution. Figure 5H compared surface with total receptor. Figure 6D measured overlap with transferrin in human neuroblastoma cells with and without insulin. The [supplement, Figure S8B](https://ars.els-cdn.com/content/image/1-s2.0-S0896627317307912-mmc1.pdf#page=9) tracked receptor return after washout in mouse neurons. We recorded the fraction still inside at 60 minutes. A larger residual fraction indicates slower recycling in this assay. Neither localization nor a surface measurement alone gives the rate.

**Human cells.** We paired the existing LDLR binding result with [Guo et al., Figure 2D and 2H–I](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F2). The human astrocytes accumulated more ApoE4 despite similar surface LDLR means. We checked which brackets involved ApoE2 and counted plotted replicates as in H2. For [McQuade et al., Figure 3a](https://www.nature.com/articles/s41467-020-19227-5#Fig3) we divided the mean of M3:O3 by the mean of A3:C3 on the Figure 3 sheet of the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7584603.1/41467_2020_19227_MOESM12_ESM.xlsx). This gives 1.365 times as much uptake signal for ApoE4 as for ApoE3 in wild-type human microglia. Both this ratio and the Xian summary values are our calculations from the authors’ data. The knockout and vehicle tests do not supply a numerical P value for this isoform contrast.

**TREM2.** We included TREM2 because [Yin et al.](https://pubmed.ncbi.nlm.nih.gov/27717139/) demonstrated its recycling in microglia. That background paper supplies no isoform comparison. [Jendresen et al., Figure 5](https://link.springer.com/article/10.1186/s12974-017-0835-4#Fig5) and [Kober et al., Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8026773/#F1) reported lower apparent Kd for nonlipidated ApoE4 in the cited preparations. [Lessard et al., Figure 2C](https://pmc.ncbi.nlm.nih.gov/articles/PMC6220267/#emmm201809027-fig-0002) reported a higher Kd and faster release of lipidated ApoE4 from wild-type soluble TREM2-Fc. We checked the receptor-variant comparisons in [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6220267.1/EMMM-10-e9027-s001.pdf#page=2). The constructs and assay formats also differ across studies, so we cannot attribute the disagreement to lipidation alone. None of these experiments establishes that tighter binding causes slower recycling in non-aged human brain cells.

## H2 sixth version — December 21, 2026

**Search and selection.** We searched for APOE4 versus APOE3 with ARF6, receptor recycling, transferrin, ApoER2, NHE6 and sorting endosomes. Starting with the papers already in H2 and H4, we followed references and checked later studies, high-resolution graphs, source workbooks and the comparison labels in proteomics tables. We kept the 12 earlier sources and added McHugh, Pohlkamp and Chen. We ordered papers by the highest finding relevance within each paper, preserving order for ties. The DOI identifies a paper across versions. An ARF6 protein measurement does not establish ARF6 activation. A surface fraction or a snapshot of a receptor in an endosome cannot establish the return rate.

**Human ARF6.** [McHugh et al.](https://www.nature.com/articles/s41467-026-80275-4) published their accepted article on December 20. An exact DOI search found no corresponding PMID on December 21, so we recorded the paper under Other with PMID N/A. We searched the full [Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80275-4/MediaObjects/41467_2026_80275_MOESM4_ESM.xlsx) because a list restricted to significant results would omit this comparison. In All_Quantifiable row 4854, we checked ARF6 accession P62330 and the APOE4 / APOE3 orientation before reading columns Q, S and T. The 1.5243-fold estimate was nonsignificant (P = 0.155526, q = 0.161436). The six cultures per group in Figure 3 and the proteomics methods correspond to three samples from each of two clone IDs in Metadata rows 11–22. The ratio count in column J is not the culture count.

**Human trafficking comparisons.** In [Bell et al., Figures 5H and 6A–D](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/PMC12447338.1.pdf#page=10), we measured the tubule medians and read the 60-minute points separately for each isogenic pair. The residual fraction is the signal remaining relative to each condition’s starting value. No rate constant was estimated. The authors reported similar recycling rates despite fewer sorting tubules and a larger amount of internalized transferrin. For [Gevorgyan et al., Figures 2 and 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13228211.1/PMC13228211.1.pdf#page=25), the graph estimates use box medians. We kept the published tests, counted visible markers when necessary and separated uptake from RAB11 staining. [Chow et al., Figure 7F](https://pmc.ncbi.nlm.nih.gov/articles/PMC8373092/) shows extracellular protein addition, distinct from the expression experiment in 7E.

**Return assays and controls.** We traced the time course to [Zhao et al., Figure S8B](https://ars.els-cdn.com/content/image/1-s2.0-S0896627317307912-mmc1.pdf#page=9). More intracellular labeled receptor remained at 60 minutes after ApoE4 washout. The separate [Figures 5H and 6D](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/#F5) measure surface abundance and endosomal localization. [Asaro et al., Figures 5 and 6](https://pure.au.dk/ws/files/220345606/alz.12121.pdf#page=8) distinguish colocalization, antibody tracking and a biotin recycling assay. The main text on page 7 reports the internalization control in S5B. We could not inspect that supplement and left the P value and sample size unavailable for this control.

**Neuronal surface measurements.** For [Xian et al.](https://elifesciences.org/articles/40048/figures), we calculated separate means in [Fig2C](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig2-data1.xlsx) columns E–G and H–J for each of five receptors. ApoER2 showed a large decrease while four other receptors had similar means. We checked [Fig6C](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig6-data1.xlsx) columns E–H for the scrambled control and three NHE6 knockdowns. We also checked [Chen et al., Figure 1C](https://pmc.ncbi.nlm.nih.gov/articles/PMC2900641/) and [Pohlkamp et al., Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8547963/#fig4). Brackets comparing each isoform to a control were never used as pairwise isoform tests. For [Safieh et al., Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10894586/#jad-97-jad230514-g004), the Results and plotted stars resolve inconsistent significance notation in the caption. We used P = 0.07 for insulin receptor and P = 0.15 for VEGFR2. We used the stated VEGFR2 mean of 91.10% because the reported percentage reduction is arithmetically inconsistent with it.

**Chart verification trials.** We manually specified axes and bar centers and compared graph readings with the means of three measurements per bar in Xian’s source tables. We made visual estimates before retrieving the numerical labels for scoring. The baseline was a visual reading by Codex GPT-6. The comparison uses percentage points of mean absolute error. Python 3.14.0, Pillow 11.3.0 and openpyxl 3.1.5 were used for the local checks. Neither algorithm has trained weights.

1. For 45 bars in Figures 4C, 4G and 6C–F, a bottom-up search required seven of ten off-center pixels to cross an intensity threshold of 190 for outlines or 235 for fills. Its error was 2.172 points versus 1.301 visually. Both methods found discrepancies in [Figure 4C](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig4-data1.xlsx), including about 128% plotted versus a source mean of 107.8% at 3 µM. We excluded that panel from the findings.
2. On 22 separate bars in [Figures 5B and 5D](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig5-data1.xlsx), the revised reader trimmed the brightest and darkest of eight samples. It located an outline centroid or interpolated a half-intensity crossing with a 0.75-pixel border correction. Error was 0.203 points versus 0.385 visually and 0.656 with the first method. This was a small test in one paper. On Pohlkamp’s gray bars the fixed threshold failed, so we checked a fill-relative threshold against independent visual readings. We used the visible outline for Figure 4C where the error cap interfered. All graph estimates carry a leading tilde. We never estimated a P value from a bar height.

The measurements support comparisons of individual steps. They leave open whether ARF6 mediates a recycling defect in human brain cells.

## H1 fifth version — December 21, 2026

We searched primary papers and preprints for APOE3 and APOE4 comparisons involving endosomal pH, acidification, NHE6 or SLC9A6. We followed references to the exchanger experiments and checked the original figures, legends and supporting files. The review distinguishes a direct genotype comparison from a treatment within a fixed genotype. It also distinguishes a measurement specific to endosomes from a pooled measurement across late endosomes and lysosomes. The public records below provide the data used in this update.

- [Prasad and Rao, Figures 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/#fig03) report mouse astrocyte endosomal pH of 6.21 with ApoE3 and 5.37 with ApoE4. The lysosomal shift ran in the opposite direction. NHE6 protein was approximately 45% lower with ApoE4. We checked [Supplementary Figure S6H](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/470/S-EPMC6048470/Files/pnas.1801612115.sapp.pdf#page=16) against S6F–G and the pH methods. Wild-type NHE6 raised endosomal pH by about 0.14 in ApoE4 cells. Neither variant gave a significant change from control. We used the three printed control comparisons separately. No direct wild-type versus variant P value was reported. The monensin result shows reversibility without establishing the mechanism. Each comparison uses its own panel’s control.
- We retained [Bell et al.](https://pubmed.ncbi.nlm.nih.gov/40845853/) because their human brain endothelial cell results point toward higher endosomal pH with APOE4. We kept the fluorescence ratio in its original units.
- In [Revanna et al., preprint, Figures 3G and 7M](https://pmc-oa-opendata.s3.amazonaws.com/PMC13192593.1/PMC13192593.1.pdf#page=19), we read the horizontal mean marks against the linear axes and subtracted before rounding. Three wells per group contributed multiple image frames. The between-genotype differences after organoid debris were approximately +0.08 pH units in KOLF2.1J and +0.17 in UCI5, APOE4/4 minus APOE3/3. Separate rows report baseline values and within-genotype changes. We used only the P thresholds assigned to the relevant brackets. An ns label supplies no numerical P. Neither panel establishes a genotype-by-treatment interaction. The probe pools late endosomes with lysosomes, limiting its relevance to endosomes alone.
- [McHugh et al.](https://www.nature.com/articles/s41467-026-80275-4) report human neuronal protein abundance in [Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80275-4/MediaObjects/41467_2026_80275_MOESM4_ESM.xlsx). Row 8718 of All_Quantifiable gives a small, nonsignificant E4/E3 difference for NHE6 (Q92581). Figure 3, the proteomics methods and the metadata identify six cultures per group across two clones. The larger count of peptide ratios does not represent sample size. NHE6 is a regulator of pH. Its total abundance alone cannot establish transport activity or the direction of a pH change. We placed these upstream measurements and fixed-genotype interventions in class 5. We omitted an exploratory transcript comparison calculated from [GSE206314](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE206314) because it was not a published SLC9A6 contrast.

**Verification test.** Using Python 3.14.0 and openpyxl 3.1.5, we checked all 4,270 protein groups in McHugh’s table. Baseline checks covered the validity flag, comparison labels, P and q ranges and agreement of the ratio with the two abundances, log₂ ratio and percent change. The added check (version 1, no trained weights) compared E4/E3 with (E2/E3) divided by (E2/E4) within each protein group at a relative tolerance of 0.00001. This reproduced the NHE6 ratio of 1.01875074. Applying q < 0.05 and absolute log₂ ratio > 0.58 also recovered the same 44 protein groups as the authors’ significance sheet.

Both checks accepted the 4,270 original rows. We then replaced columns L through V with either the next protein’s values, wrapping around at the end, or that protein’s E2/E3 values. The baseline missed both sets of simulated errors. The added check detected 4,270 of 4,270 row shifts and 4,269 of 4,270 swapped comparisons. It missed Q15024 and cannot detect an isolated P value error within range. These are synthetic tests of transcription consistency within one dataset. They provide no independent biological validation or competition score.

## H5 sixth version — December 22, 2026

We retained the prior eight sources and their contrary or null observations. We searched for human APOE3 and APOE4 brain-cell comparisons of lipid handling, lysosomal proteolysis and acidification. We checked references in the primary studies and inspected the article PDFs, including legends and significance keys. We prioritized experiments that changed lipid availability and measured lysosomal function. We separated treatment effects, genotype contrasts and parallel lipid measurements. The first paper contains the closest intervention test. We then ordered the papers by their highest finding relevance, preserving prior order for ties.

### Measurements and interpretation

- [Mesentier-Louro et al., Figures 4 and 5](https://doi.org/10.1016/j.stem.2026.08.001) report less lysosomal substrate cleavage in two isogenic human astrocyte pairs. Figure 4D labels the second comparison donor 3, while the Results identify donor 2. We refer to this pair by position. Figure 5A measures fluorescent cholesterol uptake or retention, while 5C measures neutral lipid puncta. Neither localizes the measured lipids specifically to lysosomes.
- In [Figure 5B, lower graph](https://img1.wsimg.com/blobby/go/e4f706db-f60f-4fdd-82ed-dad4cb163255/downloads/9d28d40c-16fa-4fd0-b7b4-1fbb4258fee7/Mesentier-Louro_2025.pdf?ver=1790698893141#page=12), we read the 24-hour area under the fluorescence curve. Approximate areas in millions were 12.5 for APOE3/3 vehicle, 4.9 for APOE4/4 vehicle, 9.2 for the hydroxypropyl compound and 7.7 for the methyl compound. We divided each treated APOE4/4 value by the corresponding APOE4/4 vehicle value. Both interventions partially restored proteolysis. We kept the neutral or negative results for the other four compounds in the screen. The Results supply the treatment P values. The values for the replication and filipin control are from the main text and have no sample count attributed to them from the primary panel. We treated the LysoTracker result in 5D as a proxy influenced by acidity and organelle abundance.
- [Revanna et al., preprint, Figures 3 and 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC13192593.1/PMC13192593.1.pdf#page=19) report microglial lipid staining, substrate degradation and pooled late-endosomal and lysosomal pH. We separated 3E from 3H and used the untreated bars in 3H. These bars are only about 51 and 29 pixels high in our crop, so the estimated ratio is coarse. Delivery also affects substrate fluorescence. Figure 7K measures whole-cell lipid puncta in a second background. Parallel changes cannot establish that lipid accumulation caused reduced degradation.
- In 3G and 7M we used the same axis calibration as H1 version five. Subtract means before rounding. Compare genotypes within a condition and debris exposure against untreated cells within each genotype. A bracket applies only to its two groups. An unreported contrast and a comparison marked ns both lack numerical P values but carry different interpretations. The two pairs showed a higher pooled pH with APOE4/4 after debris exposure. Neither panel reports a genotype-by-exposure interaction. We counted wells, with frames and puncta treated as subsamples.

### Figure verification

All figure estimates have a leading tilde. We used numerical P values printed in the Results where available and the authors’ significance key elsewhere. We never derived a P value from the height of a bar. We tested two deterministic algorithms with Python 3.14.0 and Pillow 11.3.0. The operator supplied plot geometry. These small retrospective tests measure extraction quality and have no independent competition score.

1. **Matching brackets to groups.** We entered group centers and the midpoint of each printed star or ns label on Revanna 3E, 3G, 3H, 7K and 7M and Mesentier-Louro 5A–F. A nearest-midpoint baseline broke ties by shorter span. The alternative traced horizontal grayscale runs at intensity 182 or darker from 0.12 to 0.49 times the minimum group spacing below the label, starting at least three pixels below it. We required a span of at least 0.58 spacings and minimized the combined horizontal error at both ends and the midpoint, rejecting errors above 0.75 spacings. It matched 17/17 visual references in each study, versus 13/17 and 17/17 for the baseline. This checks group assignment only. The visual reference labels came from the same figures and were visible during development.
2. **Reading bar heights.** We compared the December 21 subpixel reader with a width-adjusted version. Sample 18–40.5% of the bar width to either side of center. Take median darkness and use half the median near the base as the threshold, with a floor of 0.055 on a 0–1 scale. Require two consecutive rows below threshold, interpolate the crossing and correct for half the border width. For hollow bars retain the previous outline centroid. On six printed [Prasad and Rao Figure 3B–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/#fig03) values, mean absolute error fell from 0.0116 to 0.0066 pH units. On 22 [Xian Figure 5B and 5D source means](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig5-data1.xlsx), it rose from 0.203 to 0.208 percentage points. Both readers can mistake overlaid dots or error bars for the top of a bar. We used the visible outlines and separate visual readings for H5, whose new panels lack an independent numerical test set.

## H3 sixth version — December 22, 2026

We searched for isoform-specific ApoE self-association, aggregation and insolubility in human brain cells, animal models and acidic environments. We checked references from the primary papers and followed the new preprint’s citations. We screened out studies that measured only aggregation of another protein. We retained comparisons showing weak or absent effects, reported the assay location and ranked papers by their highest relevance rating. The prior H3 sources remain in the submission.

### Source checks

- [Zhao et al., Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC8500881.1/PMC8500881.1.pdf#page=14) show two fractions of the same day-90 human organoids. Read panel h on a 0–2 scale and panel d on a 0–1.5 scale with APOE3/3 set to one. Relative ApoE was approximately 1.22 in the RIPA-insoluble fraction and 0.80 in the soluble fraction. Only the former difference was significant. The five independent lines per genotype came from different donors. Combining three organoids per line does not increase the donor count.
- In [Rawat et al., Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/793d/6880458/d8ef3fa90c8f/zns9991921010004.jpg), use the right-hand ApoE bars in E and G. The respective axes extend to 5 and 4. The P value of 0.01 is printed above the hippocampal comparison. In I, the recombinant estimate of about 1.6 times the ApoE3 reference had P = 0.2. We used the reported 2.5-fold change for CSF. All graph estimates have a tilde. We mapped stars to the paper’s key and used no bar heights to infer significance.
- [Guo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F5) report the acidic condition in Figure 5Q. We recovered the complete [supplement, page 5](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/755/S-EPMC11724755/Files/NIHMS2034721-supplement-1.pdf#page=5) to check the controls. At pH 7.4, S5K gives normalized values of approximately 0.53 for ApoE3 and 0.94 for ApoE4 on the same lipid cargo. These are normalized separately from the acidic experiment. They cannot quantify an interaction with pH. S5M instead reports the percentage of total ApoE recovered in the pellet. With POPC alone at pH 4.5, the bars indicate low recovery for both isoforms. No pairwise test was shown there.
- We added [Andrieieva et al., PubMed preprint 42180376](https://pubmed.ncbi.nlm.nih.gov/42180376/). [Figures 2 and 3](https://www.medrxiv.org/content/10.64898/2026.05.09.26352797v1.full) distinguish an endpoint self-association signal from the distribution of signal across chromatography fractions. The pairwise and omnibus tests answer different questions. We used the reported directions and statistics. The methods give a minimum replicate count for the study, without an exact Figure 2 group count in the text we could verify. Secreted reporter proteins in conditioned medium are a weak proxy for endolysosomal aggregation.

### Verifying the human ApoE entry

The [Krogsaeter supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/KAUP_A_2576613_SM9712.xlsx) contains two rows called APOE in S1E. We matched S1A and S1D by accession, selecting tagged untreated triplicates from the headers. Convert S1A log₂ intensities back to linear units and take S1D normalized intensities as supplied. For each fraction calculate log₂ of the ratio of the APOE4 and APOE3 arithmetic means. Human P02649 reproduces 1.144185 for whole cells and 2.394582 for isolated lysosomes, matching S1E row 1242. Mouse P08226 reproduces the lysosomal value at row 109. We converted the published negative log₁₀ P values to ordinary probabilities. The greater lysosomal abundance leaves the physical state of the protein unresolved.

We tested this matching procedure in Python 3.14.0 and openpyxl 3.1.5. Version 1 uses no trained parameters. Match unique gene symbols directly. For a repeated symbol, require a unique match within 0.000001 log₂ units across all comparable ratios, with at least one complete comparison. Of 1,742 rows, 72 lacked a usable symbol in S1D. We used the original aligned order of the other 1,670 rows as a retrospective reference. With the original ordering, the previous position-and-symbol check and the new method both agreed on 1,670. Symbol matching alone left four unresolved. After we sorted S1E by symbol and reversed the row order within ties, the position check matched three rows and abstained on 1,667. The combined check recovered the original matches for all 1,670. The numerical check alone resolved 1,419. This simulated rearrangement tests spreadsheet consistency within one study and provides no independent biological validation.

## H4 seventh version — December 23, 2026

We looked for comparisons of ApoE4 and ApoE3 that measured receptor binding, receptor return to the cell surface or a control for either measurement. We searched independently for LDLR, ApoER2, LRP1, insulin receptor and sortilin studies using terms including binding, dissociation, receptor recycling, endosomal pH and surface return. We followed references from the primary articles, checked later papers and compared our earlier trafficking extractions with the original panels. We kept assays with similar or opposite effects. We excluded downstream lipid accumulation and tau uptake as stand-alone tests of receptor adhesion. The 16 earlier papers remain, with Pohlkamp, Prasad and Rao, and Safieh added. We sorted papers by their highest relevance rating and kept prior order for ties. Match papers across versions by DOI.

### Receptor binding and entry

- For [Guo et al., Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F1), we separated the HTRF EC50 from the SPR dissociation constant. The three experiments in panel C apply to HTRF. The three concentrations in D do not give the number of independent SPR fits. In [Figure 1B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ba5d/11724755/62e83b5aeb8f/nihms-2034721-f0002.jpg), we estimated the single-dose ratio from surface fluorescence and counted plotted points. In [Figure 7A](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ba5d/11724755/ab97c1141159/nihms-2034721-f0008.jpg), we used the untagged wild-type competitors at 125 and 250 nM. The brackets concern different comparisons.
- In [Guo, Figure S1I–J](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/755/S-EPMC11724755/Files/NIHMS2034721-supplement-1.pdf#page=1), we read both sets of bars from the zero to two scale and divided the ApoE4 mean with soluble LDLR by the mean without it. The Results, images and plot identify human astrocytes even though the caption for J refers to H. We used the two-star comparisons within each isoform. The signal depends on delivery to acidic compartments. It cannot establish surface return or tighter binding.
- In [Wheeler et al., Table 1](https://www.bioatla.com/wp-content/uploads/2023/02/AAIC-ApoE-Poster-Final-070821.pdf), we recorded both pH conditions for each receptor in both buffers. The workbook reports the ratio of ApoE3 to ApoE4 EC50 in PBS at pH 6.0. We calculated it from the printed concentrations. The poster’s fold columns instead compare pH values. The headers and caption disagree on direction, so we checked the arithmetic as described below. An ELISA EC50 and an SPR Kd measure different properties.

### Receptor trafficking and controls

- In [Xian et al.](https://elifesciences.org/articles/40048/figures), we averaged each triplicate in the [Fig2C sheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig2-data1.xlsx) by receptor name. Columns E–G are ApoE3 and H–J are ApoE4. The plot puts ApoER2 first while the sheet puts it third. We retained separate comparisons for LRP1, LDLR, insulin receptor and transferrin receptor. In the [Fig4E sheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig4-data1.xlsx), we used rows 3 and 4, columns B–D without inhibitor and E–G at 1 µM. A smaller difference after inhibition does not establish an interaction. We assigned no P value to untested isoform pairs.
- For [Asaro et al., Figures 5–6](https://pure.au.dk/ws/files/220345606/alz.12121.pdf#page=8), we distinguished proximity signal in transferrin-positive compartments, antibody tracking after blocking re-entry and biotin-based recycling. The 15–18 cells in Figure 5 and nine biological replicates in Figure 6E apply to separate comparisons. The main text on page 7 reports the internalization control. The underlying S5B graph was unavailable, so its sample size and P value remain unavailable.
- We checked the genetic comparison in [Pohlkamp et al., Figure 4C](https://pmc.ncbi.nlm.nih.gov/articles/PMC8547963/#fig4) separately from the pharmacological experiment in Xian. [Prasad and Rao, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/) and [supplementary Figures S3 and S4](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/470/S-EPMC6048470/Files/pnas.1801612115.sapp.pdf#page=12) distinguish surface LRP1 from total protein and inward transport. In [Safieh et al., Figures 4 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC10894586/), we paired surface fractions with Rab11 overlap for three receptors. The Results resolve the inconsistent insulin receptor caption at P = 0.07. We kept the numbers of cells and preparations separate. None of these comparisons directly links stronger binding to slower recycling in non-aged human brain cells.

### Verification experiments

1. We compared three deterministic chart readers using Python 3.14.0, Pillow 11.3.0 and openpyxl 3.1.5. For each of 52 bars in Xian Figures 2C, 2E, 4C, 4G, 5B and 5D, we marked bar center, width, fill and vertical scale. The new method scanned vertical lines at 13–39% of bar width on either side of center, integrated ink at the transition for filled bars and located the outline centroid for hollow bars. We averaged the densest cluster within one pixel of a scan estimate if it included at least half of the votes. Against author triplicate means, mean absolute error was 1.241 percentage points versus 1.108 for the previous width-scaled median and 16.977 for the fixed-threshold reader. In Figure 2C the new and median errors were 0.292 and 0.399 points. In panel 4C the highest-dose bar appears near 128% while the source mean is 107.8%. We omitted that dose series. We used the source measurements for the submitted Xian findings.
2. For Wheeler, we checked all 18 receptor, isoform and buffer combinations. For each concentration and fold estimate we allowed half a unit in the last displayed decimal place. We divided the lowest possible numerator by the highest denominator and vice versa, tested both orientations, and accepted only a unique overlap with the printed fold interval. Both the nearest-ratio method and this interval method matched the caption’s pH 7.4 divided by pH 6.0 for all 18 entries. When we increased each fold by 20% and rounded to two decimals as a synthetic error test, the interval check rejected all 18 inconsistent values. Nearest ratio always selected a direction. Both methods recognized all 18 synthetic reciprocal ratios.

These are retrospective checks of published figures and tables. Neither algorithm used trained weights or estimated significance from effect size. Neither test measures literature retrieval accuracy or the competition score.

## H5 seventh version — December 23, 2026

We retained all eight prior papers. We searched separately for human astrocyte and neuronal studies combining APOE3 or APOE4 with lipid loading, cholesterol removal, cathepsins, DQ-BSA, lipofuscin or lysosomal activity. We followed references and revisited the mouse neuron study from our H1 search to check a cholesterol challenge against the human evidence. OpenAI Codex GPT-6 agents reviewed the Guo and Lee studies and searched for additional neuronal evidence. Precise builds were unavailable. We checked each included panel against its methods and legend. We ordered sources by maximum finding relevance and preserved the earlier order for ties. Match papers by DOI across versions.

### Lipid exposure and readouts

- In [de Leeuw et al., Figures 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8758949/) and the [supplementary methods](https://pmc-oa-opendata.s3.amazonaws.com/PMC8758949.1/mmc1.pdf), we distinguished cellular filipin intensity from overlap with internalized dextran. The bracket in 3G compares E2 with E4. We compared the LAMP2 blot with stained area and the fraction of cells positive for lysosomal activity. The latter is a thresholded flow measurement. Each assay used three experiments. In [Lee et al.](https://doi.org/10.1016/j.celrep.2023.113183), we clarified that cathepsin B activity was measured in lysate and separated the imaging sample counts for cholesterol and the tandem LC3 reporter. We left unavailable graph estimates out.
- In [Guo et al., Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/) and [supplementary Figures S5 and S6](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/755/S-EPMC11724755/Files/NIHMS2034721-supplement-1.pdf#page=5), we compared cholesteryl esters at fixed ApoE4 and isoforms at fixed cargo. We read normalized means using the labeled axes and divided by the matched comparator. Approximate effects and point counts carry a tilde. We used only the brackets that connect the groups in question and the thresholds defined in the corresponding legend. The 6QC cathepsin signal, LAMP1 clustering and total LAMP1 area measure distinct properties of H4 cells. In neurons we separated seven and 14 days of exposure, and all neurons from the lipofuscin-positive subset. Acidity and uptake also influence the tau signal.
- In [Nyberg et al., Figures 2, 4 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12357307/#fig6), we used the authors’ mean differences when given and otherwise divided the printed E4 mean by the E3 mean within the same panel. Figures 2 and 4 use the sum across genotypes. Figure 6M uses untreated E3. We kept the full sample in 6I separate from the subset selected on the outcome in 6J. The significant comparison in that subset cannot be generalized to the full cohort. Embryos are the sampling units. The cultures are mouse cells, and the older cultures fall outside the age target. We used them to qualify the proposed link. These comparisons cannot establish that the effect of cholesterol differs by genotype in human neurons.

### Checking statistical comparisons

We used Python 3.14.0 with no trained weights to compare three rules on 34 three-group panel tests from Nyberg Figures 1–4 and 6. We located the nearest preceding panel label and restricted the test label to the text after the last comma, semicolon, sentence boundary or preceding P value. We classified ANOVA and Kruskal–Wallis as tests across groups. We required the two isoforms to be named explicitly in either order, separated by “versus”, allowing an Apo prefix. We left the unnamed comparison in 4K unassigned.

All rules recovered 34 of 34 overall tests. Assigning the first P value to E3 versus E4 gave 34 incorrect assignments. Searching the preceding 60 characters for the exact string “E3 versus E4” recovered three of five named comparisons. The new rule recovered five of five. Neither of the latter two rules assigned any incorrect pair. We retained overall tests in the location notes where the E4 versus E3 comparison was unavailable. The reference labels were transcribed by Codex GPT-6 from the same captions. This retrospective check on one article has no independent test set.

## H1 sixth version — December 23, 2026

We searched PubMed, PMC, preprints and primary article references using combinations of APOE4, APOE3, endosomal pH, transferrin, NHE6, NHE9, acidification, LysoTracker, microglia, astrocytes and neurons. We revisited the cited exchanger studies and the papers underlying our H3 and H5 extractions. We required a genotype comparison or a control that helps interpret one. We excluded exchanger mutations studied without an APOE comparison and cargo uptake without an acidity control. OpenAI Codex GPT-6 agents searched independently, checked the endothelial and mouse astrocyte studies, and read significance brackets separately. Exact builds were unavailable. No new human review was recorded. The four earlier papers remain. We ranked papers by their highest relevance and preserved order for ties. Match sources by DOI.

### Which compartment and which comparison

- In [Prasad and Rao, Figures 3–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/) and the [supplement, pp. 4 and 14–21](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/470/S-EPMC6048470/Files/pnas.1801612115.sapp.pdf), we separated transferrin, dextran and cytoplasmic measurements. We subtracted control from treated or E3 from E4 within each panel. In Figure 5D we used the linear ticks above the broken axis. We paired this endosomal measurement with the lysosomal control in S8F. S6I compares NHE6 with both an empty vector and untransfected cells. We used the vector comparison. The transcript measurements in S5E–F distinguish endosomal exchangers, a lysosomal pump subunit and a cell-surface control. They cannot determine pH on their own.
- For [Bell et al., Figure 5F](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/PMC12447338.1.pdf#page=10), the overall genotype test and the two pair estimates describe one experiment. Only the overall result carries the genotype P value. The [supplement, pp. 4 and 19](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/mmc1.pdf#page=4) identifies reciprocal editing directions and both transferrin probes. We checked the medians and box edges in the embedded figure using PyMuPDF 1.28.0, Pillow 11.3.0 and NumPy 2.3.4. We located horizontal runs with all color channels below 95 and fit a line to the five labeled ticks. The estimated ratios agree with the earlier figure reading. We report relative decreases in medians without converting them to pH units.
- For [Revanna et al., Figures 3G and 7M](https://pubmed.ncbi.nlm.nih.gov/42182449/), we checked which comparisons were drawn. The two additional 3G comparisons use 0.1 nM bafilomycin versus untreated within genotype. The authors used a different dose for degradation in 3H. Both pH probes sample the combined late-endosomal and lysosomal compartment.

### How we treated indirect evidence

We included three genotype comparisons of acid-sensitive staining at low directness strength. Dye accumulation depends on both acidity and the number of stained compartments. These results cannot establish the direction of an endosomal pH change.

- [Mesentier-Louro et al., Figure 5D](https://img1.wsimg.com/blobby/go/e4f706db-f60f-4fdd-82ed-dad4cb163255/downloads/9d28d40c-16fa-4fd0-b7b4-1fbb4258fee7/Mesentier-Louro_2025.pdf?ver=1790698893141#page=12) compares vehicle groups on the left. We rounded the APOE4/4 estimate to one decimal because symbols obscure the bar. The exact treatment P value in the Results belongs to the right bracket.
- [Krogsaeter et al., Figure 1A–E](https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/PMC12758178.1.pdf#page=3) pairs a broad dye measurement with a calibrated lysosome-specific result after tracer chase. We used the four-star bound printed in this caption. The key repeats a one-star label with different thresholds and leaves two stars undefined, so the numerical P for panel E remains unavailable. We also noted the discrepancy between the dye names in the caption and Methods.
- [Nyberg et al., Figure 4I–K](https://pmc.ncbi.nlm.nih.gov/articles/PMC12357307/#fig4) measures total signal alongside labeled compartment counts. We used the authors’ reported mean differences. The Results identify the E4 versus E3 comparison for panel K that was unnamed in the caption. We counted embryos as replicates.

### Checking which groups a bracket connects

We compared the December 22 reader that requires each significance label’s position with a scan using only manually specified group centers and vertical plot limits. In Python 3.14.0 and Pillow 11.3.0 we scanned rows for grayscale values at most 182. Let g be the smallest distance between adjacent group centers in pixels. We required a horizontal span of at least 0.58g and ends within 0.31g of their respective groups. We merged adjacent rows, rejected strokes thicker than the larger of three pixels and 0.16g, and required perpendicular ink at both ends within the larger of two pixels and 0.055g. We used no fitted weights.

We compared detected group pairs against visual readings in 17 panels from Prasad and Rao, Revanna and Mesentier-Louro. After correcting two misplaced input labels for the earlier reader in S6I, it matched 41 of 44 pairs without an extra detection. The new scan found all 44 but also counted two clusters of stars as extra brackets in 7M. We discarded those two detections by visual inspection. A separate agent read 18 of the 44 brackets, drawn from S6H, S6I, S8F, 3G and 7M. The scan found all 18 plus the two extras, versus 17 for the earlier reader. This is a retrospective test of group pairs on previously viewed plots. We read the P values and star definitions from the papers separately.

## H2 seventh version — December 23, 2026

The coordinator and three additional OpenAI Codex GPT-6 agents worked on this update. The agents checked LRP6 in human cells, traced the ARF6 and receptor sorting literature, and reread Rawat’s experiments, respectively. The coordinator checked the original panels, selected comparisons, tested figure reading and assembled the workbook. Exact builds were unavailable. No independent human review of the additions has been recorded (0%).

We searched for APOE4 and APOE3 alongside ARF6, Rab11, Rab7, LRP6, sortilin, FABP7, ABCA1 and receptor recycling. We followed citations from the earlier studies and checked publisher pages, PubMed Central, institutional copies, supplements and author data. We retained the earlier sources and ranked papers by their highest finding relevance, preserving ties in their earlier order. We screened the [macrophage ARF6 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5123748/) as background because it manipulated ARF6 outside the brain without comparing ApoE isoforms.

### How we separated the measurements

- [Bell, Figure 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/PMC12447338.1.pdf#page=11) and [supplementary methods](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/mmc1.pdf). We read open and filled symbols separately in 6D, using the signal immediately after the pulse as each curve’s denominator. At 60 minutes about 8% versus 14% remained in pair 1 and 37% versus 42% in pair 2, in APOE4 versus APOE3 order. The authors reported similar rates. We kept the genotype tests separate from individual pair estimates. The immunoblot in 6H shows no significant genotype effect even though the text describes increased expression.
- [Kerman, conference abstract](https://doi.org/10.1002/alz.080274) and [Chow, Figure 7E–F](https://pmc-oa-opendata.s3.amazonaws.com/PMC8373092.1/PMC8373092.1.pdf#page=12). We distinguished ABCA1 abundance from its localization and kept the LRP6 transfection and extracellular protein experiments separate. The LRP6 panels give sample counts without specifying their units. We recorded the qualitative directions without inferring effect sizes or P values.
- [Xian, Figure 4 data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig4-data1.xlsx) and [Figure 6 data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig6-data1.xlsx). We used Fig4E B3:G4 for ApoER2. We averaged rows 2–4 separately in columns E through H of Fig6C–F to compare the scrambled control with three NHE6 knockdowns at fixed ApoE4. The brackets against Reelin alone cannot supply P values for the knockdown comparisons.
- [Rawat, Figures 1–3, 5 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6880458/). We separated Rab11 from LAMP2 and checked the two ARF6 knockdown time points separately. The 11% and 12% increases in Rab11 overlap are the authors’ relative changes from the ApoE4 group. The stability assay tests another reason why more ABCA1 might be present. We distinguished primary astrocytes, immortalized astrocytes and HeLa cells. We did not assign a knockdown duration where the caption and Methods disagreed.
- [Asaro, Figure 7](https://pure.au.dk/ws/files/273913024/jcs258894.pdf#page=8). We read the mean lines against the linear scales for thresholded Manders overlap in H and I. The images show sortilin–FABP7 proximity signal in early and recycling endosomes. We recorded three repetitions and gave cell counts separately. Greater overlap can arise from faster entry or slower exit.
- [Wang, Figure 4](https://link.springer.com/article/10.1186/s13024-025-00802-7/figures/4) and [Figure 5](https://link.springer.com/article/10.1186/s13024-025-00802-7/figures/5). We read bar heights from the plotted axes and divided within each panel. Imaging and fractionation provide separate tests. The isolated lysosome comparison in 4J was inconclusive (P = 0.07). We counted mice separately from image regions. The treatment experiment in 5F–G holds APOE4 fixed.

The human cell assays leave ARF6 dependence unresolved. We assigned class 3 to isoform comparisons with indirect readouts and class 5 to interventions within a genotype or controls that test alternative explanations. We kept weak evidence and null results explicit.

### Figure measurement check

We tested a second reader on 32 bars in [Xian Figure 6C–F](https://elifesciences.org/articles/40048/figures#fig6) using Python 3.14.0, Pillow 11.3.0 and openpyxl 3.1.5 without trained weights. We specified approximate axis endpoints and group centers manually. The December 22 baseline used a width-scaled median with 20-pixel bars and a 1.5-pixel stroke. The new reader estimated the centers of four tick marks at 0, 50, 100 and 150 from ink in seven-row windows at x = 467–469. It fitted a linear scale by least squares and used median tick mass to estimate line thickness. At each bar it took the median ink density at offsets of 5–8 pixels on both sides, integrated four rows at the edge and corrected solid bars by half a stroke. It used the ink centroid for hollow bars.

Against means of three author measurements per bar, mean absolute error fell from 0.137 to 0.060 percentage points. Maximum error fell from 0.318 to 0.137 points. Both readers were within one point for all 32 bars. This was a retrospective check on one previously examined figure. The author data supplied independent numerical references and all workbook values for these bars. The experiment measures chart reading only.

## H3 seventh version — December 24, 2026

The coordinator and three additional OpenAI Codex GPT-6 agents checked live-cell aggregation, searched for independent cellular comparisons and read the two sedimentation batches separately. The coordinator reviewed sources, tested chart measurements and assembled the workbook. Exact model builds were unavailable. No independent human review of these additions has been recorded (0%).

We searched for ApoE3 and ApoE4 with aggregation, oligomerization, self-association, low pH, LAMP1, Rab7, intermolecular FRET and FLIM–FRET. We followed references from the earlier studies and checked later work by the same authors. We used open full text from PubMed Central, author manuscripts, the Kent repository and a conference abstract with a separate PDF figure page. We excluded amyloid-β aggregation results that did not measure ApoE. We retained the six earlier papers, using maximum finding relevance to sort the ten papers and maintaining prior order for ties.

### Interpreting the additional measurements

- [Guo et al., Figure 5O–Q](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/#F5). We read the raw percentages of total 34 kDa band intensity in the pellet in 5P. At pH 4.5 the ApoE3 and ApoE4 estimates were about 37% and 48% for batch one, and 40% and 63% for batch two. The three points per group feed the pooled analyses in 5Q and [S5K](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/755/S-EPMC11724755/Files/NIHMS2034721-supplement-1.pdf#page=5). We counted the batch views and the pooled views as measurements of the same experiments. The caption excludes 5P from the ANOVA. We also compared POPC alone and cholesteryl oleate at fixed ApoE4 in S5M.
- [Kerman et al., PDF page 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11709667.1/PMC11709667.1.pdf#page=2). The conference abstract has a PMCID and no PMID in the metadata we could verify. Figure 1A divides tagged protein populations using a fluorescence lifetime boundary in hamster kidney cells. Figure 1B compares scattering in extracts from the same study. The text describes reduced assembly with ABCA1-induced lipidation. Figure 2 shows uptake of ApoE4 by human neurons. It supplies neither an ApoE3 control nor an aggregation measurement in those neurons.
- [Kara et al., Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5592654/#F3). We read the horizontal mean lines for the three tag pairs separately, dividing ApoE4 height above zero by ApoE3 height. Baselines were near y = 313 for C and y = 552 for E in the [published image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/606c/5592654/5e00362096da/zbc0371772240003.jpg). We preserved the inclusive three-star threshold for the two significant pairs in each panel. The N+N pairs had no labeled P value. Intracellular and secreted protein may differ in tag orientation and particle structure. FRET alone cannot identify aggregates in a given organelle.
- [Konings et al., Figures 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10250689/#fig1). We compared the number and area of puncta with LAMP1 and Rab7 overlap in N2a cells. We counted cultures separately from fields and cells. The primary neuron soma images and neurite size measurements use astrocyte-conditioned medium. The four-group test in 2M cannot establish a pairwise isoform effect. The [correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC11192963/) concerns S3K.
- [Raulin et al., Figure 4](https://kar.kent.ac.uk/74338/1/Raulin%20et%20al%202019%20Jounal%20of%20Molecular%20Biology%20431%202248-2265.pdf#page=9). We compared native gel mobility, adjusted thioflavin T traces and electron micrographs. We estimated the 24-hour fluorescence ratio from the center lines in the lower plot, roughly 1.4 million versus 0.3 million units. The authors give a minimum batch count. We left the exact count unavailable. These purified proteins assembled in neutral buffer.

None of the additional assays establishes the full combination of human brain cell type, endolysosomal localization and isoform-specific aggregation. We used indirect classifications and kept negative or inconclusive comparisons.

### Reproducing the H3 verification checks

The [marker measurement script](algo06_h3_pellet_marker_detection_20261224_112131.py) uses Python 3.14.0 and Pillow 11.3.0. Save the [original Figure 5 JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ba5d/11724755/d0d5713eac07/nihms-2034721-f0005.jpg) as `Guo-Fig5.jpg` and run `python algo06_h3_pellet_marker_detection_20261224_112131.py Guo-Fig5.jpg`. The script checks the input digest and prints group estimates, references and errors. It uses no trained weights. For each group it measures the vertical center of the colored points over a 25-pixel strip. Each pixel contributes the positive part of its largest minus smallest RGB channel minus 45. A second version shifts the six triangle groups up by 1.5 pixels.

A separate agent recorded initial visual estimates and then checked the plotted positions against the axes before seeing the algorithm outputs. On the 12 groups, mean absolute deviations from those checked readings were 0.519 percentage points for the initial estimates, 0.448 for the color method and 0.699 with the shift. We discarded the shift. Both automated readings were within one point for every group. The worksheet uses rounded, visually checked bar estimates. The same-image references are approximate and the plot had already been viewed. This comparison tests agreement on one panel and cannot measure performance on unseen papers.

For the earlier [protein accession check](algo05_h3_protein_accession_match_20261224_112131.py), save [Supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/KAUP_A_2576613_SM9712.xlsx) as `krogsaeter-KAUP_A_2576613_SM9712.xlsx` beside the script. Run `python algo05_h3_protein_accession_match_20261224_112131.py` with openpyxl 3.1.5 in a fresh directory. It writes the comparison audit there. The H3 sixth version section explains the reference assumptions.


## December 24, 2026 — H1 version 7 and H2–H5 version 8

### 1. Who did the work

The team lead requested a broader literature search and more precise quotations. OpenAI Codex screened candidates, reviewed panels and text, coded the findings and prepared the files. Earlier work is described above.

### 2. Model and version

OpenAI Codex GPT-6 performed the review. The exact serving build was unavailable. We ran [ncbi/MedCPT-Cross-Encoder](https://huggingface.co/ncbi/MedCPT-Cross-Encoder/tree/71caf65d4927987813984f54c284405a13fcca49) locally on CPU at the linked revision with Python 3.14, PyTorch 2.9.0 and Transformers 4.57.1.

### 3. How papers were found

[Search and ranking](algo17_europe_pmc_reranking_20261224_132932.py) contains the exact Europe PMC queries and calls [the pair scorer](algo01_medcpt_reranking_20261216_134557.py). Run `python algo17_europe_pmc_reranking_20261224_132932.py fetch` then `python algo17_europe_pmc_reranking_20261224_132932.py rank` with the model in the directory specified in the script. Ten queries through December 24 returned 916 records, 625 distinct by DOI or fallback identifier. We combined search ranks by reciprocal rank fusion with constant 60. We scored mentions and co-occurrence of experimental features including cell type, comparator and hypothesis-specific endpoints. We ran MedCPT on 64 candidates per hypothesis. A second ranking combined MedCPT, experimental features and search ranks with weights 2, 1 and 1 and reciprocal rank constant 20.

Across the five top-ten lists the search and feature rankings each recovered 14 previously included hypothesis–paper pairs. MedCPT and the combined ranking each recovered 18. This retrospective overlap cannot establish which method finds more relevant papers. We read across rankings and retained studies according to the actual experiments.

### 4. How full text was obtained

We used NIH PMC text, article HTML, figures, supplements and the preprint PDF. Use [algo18_pmc_full_text_fetch_20261224_132932.py](algo18_pmc_full_text_fetch_20261224_132932.py) with PubMed IDs after fetching the search results. [algo19_quotation_alignment_20261224_132932.py](algo19_quotation_alignment_20261224_132932.py) finds passages and checks case and punctuation after whitespace normalization. We checked 151 new or revised excerpts, including the Results heading for [Cooper et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8164048/). The location field distinguishes the heading from the kinetic values in Table 1. A passage can describe several panels. We left the quote unavailable where a figure or table lacked suitable prose.

### 5. What a human checked

The team lead directed the work. We have no record of an independent human check of these new extractions. A text match verifies wording only. Panel attribution, biological interpretation and estimated values remain subject to review.

### 6. Other decisions and limitations

- H1 and H5 use [Larramona-Arcas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7285605/) for acidic organelles and lysosomal lipid measurements in mouse astrocytes. The pH result goes in the opposite direction to early endosome acidification. The compartments differ.
- H2 uses [Saroja et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9407658/) as a control for neuronal LRP1 surface delivery. The experiment lacks an APOE3 arm and cannot establish ARF6 dependence.
- H3 distinguishes [intracellular localization](https://pmc.ncbi.nlm.nih.gov/articles/PMC8917355/) from [particle size](https://pmc.ncbi.nlm.nih.gov/articles/PMC6617784/) and [light scattering](https://pmc.ncbi.nlm.nih.gov/articles/PMC10245438/). With Pillow 11.3.0, [algo20_endpoint_digitization_20261224_132932.py](algo20_endpoint_digitization_20261224_132932.py) reads the original supplement linked in the script. A single column and nine-column medians at thresholds 150, 175 and 200 gave an estimated wild-type E4/E3 ratio of 1.79 near 14 hours. Stability to these settings does not quantify experimental uncertainty.
- H4 keeps [LRP1 cluster IV binding](https://pmc.ncbi.nlm.nih.gov/articles/PMC3663536/) and [LDLR fragment displacement](https://pmc.ncbi.nlm.nih.gov/articles/PMC2174959/) separate from full receptor assays, including results in the opposite direction.
- H5 also includes [Ralhan et al.](https://www.biorxiv.org/content/10.64898/2026.09.01.748585v1), [Lu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11520887/) and [Cuní-López et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13582944/). The preprint tests the reverse causal direction. The intervention has other effects and the droplet turnover comparison uses APOE2. Each limitation is attached to the corresponding finding.

### Building and checking workbooks

[rebuild.mjs](rebuild.mjs) uses the Codex spreadsheet runtime with `@oai/artifact-tool` 2.8.268. [algo21_release_verification_20261224_132932.py](algo21_release_verification_20261224_132932.py) independently compares saved cells and checks changed excerpts using openpyxl 3.1.5. Both take a local JSON manifest, a 40-character method commit and an output directory. The manifest maps hypothesis numbers to source and target filenames, model text, quotes keyed by prior finding ID as source-key and excerpt pairs, optional locations, new papers and the ordered paper IDs. Each new paper supplies id, doi, source, pmid, key and findings in columns F through S. Paper IDs are renumbered after insertion. Workbooks, local article copies and the working manifest remain private. We run the challenge validator in strict mode before transfer.

## December 26, 2026 · H1 version 8 and H2–H5 version 9

### 1. Who did the work

The team lead requested closer human-cell comparisons and source checks. OpenAI Codex reviewed the studies, generated candidates, checked the source data, prepared the workbooks and ran validation. The earlier entries above describe the retained findings.

### 2. Model and version

OpenAI Codex GPT-6 reviewed the evidence. The serving build is unavailable. We used [MedCPT-Cross-Encoder](https://huggingface.co/ncbi/MedCPT-Cross-Encoder/tree/71caf65d4927987813984f54c284405a13fcca49) with the local snapshot and Python environment from December 24. The scripts also use openpyxl 3.1.5 for reading source data and Pillow 11.3.0 for plot measurements.

### 3. How papers were found

Run `python algo23_human_cell_retrieval_20261226_234904.py fetch` and `python algo23_human_cell_retrieval_20261226_234904.py rank` with [algo23_human_cell_retrieval_20261226_234904.py](algo23_human_cell_retrieval_20261226_234904.py), [algo17_europe_pmc_reranking_20261224_132932.py](algo17_europe_pmc_reranking_20261224_132932.py) and [algo01_medcpt_reranking_20261216_134557.py](algo01_medcpt_reranking_20261216_134557.py). Five searches through December 26 returned 500 records and 239 distinct DOI or fallback identifiers. Preprints and journal versions can have separate identifiers. The search includes experiments in astrocytes, microglia, brain endothelium, neurons and organoids. We checked for direct comparator and assay matches in the primary text.

We selected 48 candidates per hypothesis using experimental features, human-cell terms and search rank. Two MedCPT queries per hypothesis used the original question and a human isogenic comparison. Combining the two neural rankings with features and reciprocal search rank used weights 2, 2, 1 and 1 and constant 20. Across five top-ten lists the original query recovered 15 earlier hypothesis–paper pairs, the second query 9, features 14 and fusion 17. Within H2 the original query found one more than fusion. This check uses earlier workbook DOIs in optional local `.mec-work/human24/entries.json`. It measures overlap with an incomplete set.

### 4. How full text was obtained

We used NIH PMC text, author data, university copies, and publication metadata including the [Kerman conference abstract](https://doi.org/10.1002/alz.080274). The [Asaro PDF](https://pure.au.dk/ws/files/220345606/alz.12121.pdf) and [Lee PDF](https://biomed.au.dk/fileadmin/dandrite/Others/202408-YoungNeuroscienceNetwork_JCAugust.pdf) were read with line breaks removed, split words joined where verified and typographic fi and fl ligatures expanded. Locations specify when the excerpt summarizes a group of experiments and estimates come from the figure.

[algo24_panel_quote_retrieval_20261226_234904.py](algo24_panel_quote_retrieval_20261226_234904.py) compares BM25 with a figure and table number bonus on 82-word windows at a 41-word stride. Give it the prior rows, a DOI-to-local-text map and a result filename. The prior rows are arrays in official column order keyed by hypothesis number. The query uses columns F, H and J. The bonus uses K. Column G is reserved for evaluation. Across 24 mapped sources, 114 earlier quotations could be found literally in the available text. The five highest-ranked windows contained the quotation in 41 cases with BM25 and 83 with the bonus. These are retrospective results on overlapping passages with known locations. We reviewed each candidate in context and left quotations missing where we could not substantiate a passage.

### 5. What a human checked

The team lead set the objective. No independent human verification of the new findings is claimed. Automated checks cover wording, numerical extraction, saved rows and workbook structure. Biological interpretation remains a separate judgment.

### 6. Other decisions and limitations

- [Somogyi et al., Figure 3C](https://pmc.ncbi.nlm.nih.gov/articles/PMC10112969/) measured endolysosomal pH in isogenic human cortical neurons. The authors report a null result. The plotted fluorescence ratio does not give absolute pH or isolate early endosomes.
- [Kulkarni et al., Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13855368/) measures receptor competition in human microglia. Figures 6 and 7 separate monomer uptake from fibril adhesion. The experiment leaves ApoE binding constants and recycling rates unresolved.
- [Lee et al., Figure 4](https://doi.org/10.1016/j.celrep.2023.113183) pairs cholesterol localization with dye measurements under two interventions in human astrocytes. LysoTracker depends on compartment acidity and abundance. Stars lacking treatment brackets were left unassigned.

Run `python algo22_human_panel_measurements_20261226_234904.py DIRECTORY` using the two NIH files linked in [the script](algo22_human_panel_measurements_20261226_234904.py). For Figure 3C, the mean-line estimates were 1.02 and 1.05 at three grayscale thresholds. The width of a pixel limits precision. For Figures 4b and 4d the plotted estimates of 0.57 and 0.65 for E4 relative to E3 were checked against arithmetic field means from the source workbook, yielding 0.570 and 0.658. Each condition used three cultures. The authors’ significance markers are retained without recalculating tests from pooled fields.

The [builder](rebuild.mjs) and [verifier](algo21_release_verification_20261224_132932.py) use the December 24 manifest format. An optional append mapping uses existing paper IDs with DOI, source key and additional findings. It checks the DOI before adding panels. Raw articles, working manifests and participant workbooks remain local.

## December 27, 2026 · H1 version 9 and H2–H5 version 10

### 1. Who did the work

OpenAI Codex searched papers, read figures and supplements, selected the excerpts, checked the exposure and comparison groups, and built the workbooks. The team leader authorized the work and delivery.

### 2. Model and version

OpenAI Codex GPT-6 handled the source review and implementation. A more specific build identifier was unavailable. The local reranker was ncbi/MedCPT-Cross-Encoder, revision 71caf65d4927987813984f54c284405a13fcca49.

### 3. How papers were found

[algo25_medcpt_isoform_contrasts_20261227_033621.py](algo25_medcpt_isoform_contrasts_20261227_033621.py) searches full text for a cell type, APOE4, an endpoint and a nearby mechanistic term. It prioritizes explicit APOE3 contrasts, human or isogenic models, results language and panel references. We used 108-word windows starting every 48 words. We limited each article to three windows per hypothesis, excluded nearby starts and passed up to 36 windows per hypothesis to MedCPT. The alternative ranking combines lexical and neural ranks by reciprocal rank fusion with a constant of 15.

The local collection produced 80 source records, including some preprint and published versions of the same work. There were 2,139 eligible window–hypothesis pairs and 180 neural comparisons. Across five lists of the first ten distinct identifiers, 30 paper–hypothesis pairs matched the prior entries under neural ranking, 26 under lexical ranking and 27 under fusion. We reviewed results in both neural and combined order. This retrospective check depends on the existing collection and is not a test of scientific correctness. We screened for duplicate publications and excluded hits that measured aggregation of another protein in place of APOE.

Run `python algo25_medcpt_isoform_contrasts_20261227_033621.py` after populating the public article caches described above. The optional review27/articles.json added copies of PMC13003211, PMC13722068 and PMC5592654. Run `python algo25_medcpt_isoform_contrasts_20261227_033621.py overlap` followed by the paths to five previous workbooks in order, H1 through H5, to calculate overlap locally. The retrieval step has no access to prior labels. The astrocyte follow-up also used the paper previously listed for H2 and matched its late endosome, lysosome and membrane lipid panels.

### 4. How full text was obtained

We used NIH article text, publisher supplements, public archive copies and a short transcript of the indexed [Andrieieva et al. Figure 3E legend](https://www.medrxiv.org/content/10.64898/2026.05.09.26352797v1.full). The direct preprint download was unavailable. The omnibus statistic covers all three isoforms. We also checked the [Kaji et al. Results on PDF page 8](https://pub.dzne.de/record/275846/files/DZNE-2025-00081.pdf#page=8) in column reading order.

[algo27_table_span_extraction_20261227_033621.py](algo27_table_span_extraction_20261227_033621.py) reads the [McHugh supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80275-4/MediaObjects/41467_2026_80275_MOESM4_ESM.xlsx) as h2v6-new-2026-S2.xlsx and the [Krogsaeter supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/KAUP_A_2576613_SM9712.xlsx) as krogsaeter-KAUP_A_2576613_SM9712.xlsx under .mec-work. Save the [Wheeler poster](https://www.bioatla.com/wp-content/uploads/2023/02/AAIC-ApoE-Poster-Final-070821.pdf) and Kaji PDF under review27 as wheeler.pdf and dzne.pdf. Run `python algo27_table_span_extraction_20261227_033621.py`. It checks file identity, preserves the original numeric tokens and uses tabs between spreadsheet cells. The bibliographic headers identify the documents and are excluded from quotes. Spaces replace tabs and line breaks during comparison. The recorded cells and columns make the raw precision and footnote markers traceable.

### 5. What a human checked

No participant review was recorded for this revision (0%). Codex compared each changed excerpt to the retrieved source or the manually transcribed preprint legend. The source check against that transcript does not independently verify the original PDF. The full workbook also retains earlier rows that were outside this review.

### 6. Other decisions and limitations

Of the 21 previously unquoted rows, ten now cite panel legends that specify the measurement or groups, eight cite table or supplementary cell text, and three cite a reported result or test. Where a caption only identifies a comparison, the location field explains which values came from the plot. A caption does not independently establish an effect. Shared comparisons may cite the same passage.

- [TCW et al., Figure 6E](https://pmc.ncbi.nlm.nih.gov/articles/PMC9340815/) report increased LDL surface binding in human astrocytes. Receptor abundance and ligand binding could explain the signal. The experiment did not measure ARF6 activity or a receptor recycling rate. We could not verify the exact significance bracket and kept the numerical P value unavailable.
- [Gevorgyan et al., Figures 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13228211/) report lower RAB7 and LAMP1 staining and a lower membrane unsaturation ratio in isogenic APOE4 astrocytes. Raman measurements were from one pair, while immunostaining covered two pairs. These are separate comparisons. Marker abundance cannot establish degradative flux or lipid mediation.
- [Hellén et al., Figures 1 and 4 and supplementary Figures 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12131611/) separate basal substrate cleavage from uptake and lysosomal leakage under amyloid challenge. The study includes lines from different donor backgrounds and health histories. Counted points represent line means. The reported absence of a genotype effect on overall cholesterol and lipid droplets limits the causal interpretation. Neither assay establishes lysosomal lipid content.

Run `python algo26_figure_ratio_sensitivity_20261227_033621.py` to check the eight plotted comparisons using recorded coordinates. Varying the line positions by one or two pixels checks sensitivity to image resolution. Significance and sample counts were read separately. The [builder](rebuild.mjs) and [verifier](algo21_release_verification_20261224_132932.py) accept a corrections map keyed by finding ID, then column letter, with the prior and replacement values in that order. Both check the original value before applying a correction. We used this to record the previously qualitative microglial substrate measurement and the visible line counts.

## December 27, 2026 · H1 version 10 and H2–H5 version 11

### 1. Who did the work

OpenAI Codex searched the literature, checked the original figures and tables, calculated descriptive measurements, classified evidence and prepared the submissions. The team leader authorized the release.

### 2. Model and version

OpenAI Codex GPT-6 reviewed the studies and wrote the code. The exact build was unavailable. Ranking used the local ncbi/MedCPT-Cross-Encoder at revision 71caf65d4927987813984f54c284405a13fcca49 with four CPU threads.

### 3. How papers were found

Run `python algo28_dual_query_causal_screen_20261227_042135.py fetch` and then `python algo28_dual_query_causal_screen_20261227_042135.py rank` in the environment described for [algo17_europe_pmc_reranking_20261224_132932.py](algo17_europe_pmc_reranking_20261224_132932.py). Five Europe PMC searches returned 80, 34, 31, 100 and 100 records, respectively, before deduplication. The last two queries reached the request limit. The input also included 80 locally available full texts from [algo25_medcpt_isoform_contrasts_20261227_033621.py](algo25_medcpt_isoform_contrasts_20261227_033621.py).

[algo28_dual_query_causal_screen_20261227_042135.py](algo28_dual_query_causal_screen_20261227_042135.py) looks near assay terms for a mechanistic link, a brain cell term and APOE4. It gives extra weight to an APOE3 comparison, a human system and an intervention or matched design. One passage per source enters a shortlist. Separate queries ask about the biological claim and the measurement method. The lower of the two neural rankings has twice as much weight as the higher one in the reciprocal-rank sum. The code scored 19, 5, 29, 27 and 25 passages. Some are preprints of the same experiment. These counts describe retrieval. They do not measure accuracy or count independent findings.

### 4. How full text was obtained

The primary sources include the [endothelial cell study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12447338/), [astrocyte study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13528747/), [publisher supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1934590926003024-mmc1.pdf), [Kaji et al.](https://doi.org/10.1016/j.immuni.2024.09.014), [lysosomal proteomics](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758178/) and [microglia source data](https://www.nature.com/articles/s41556-026-02118-0). Direct downloads failed for [Ruiz et al.](https://www.jlr.org/article/S0022-2275%2820%2932971-0/fulltext) and the [emulsion study](https://doi.org/10.1002/1873-3468.14803). For these papers we used indexed passages covering the relevant assay, table or result.

### 5. What a human checked

The team leader directed the review. No independent human verification of these individual measurements is claimed. The review distinguished the tested exposure, endpoint and model from the interpretation, checked figure brackets against the text, and retained negative and inconclusive results.

### 6. Other decisions and limitations

- H1 gives the endosome-specific comparison priority. The lower transferrin ratio in the two human endothelial cell pairs indicates higher endosomal pH. The overall genotype test and pair descriptions cover one experiment. The fluorescence scale cannot give a change in pH units. The neuronal dextran assay covers mixed compartments.
- H2 integrates observed pulse-chase markers by trapezoids in minutes. Crowded symbols limit precision. The study reports similar recycling rates. Cargo retention alone cannot isolate ARF6-dependent receptor recycling.
- H3 compares the published lysosomal and whole-cell APOE coefficients with ratios reconstructed from the untreated samples. The 2.38 ratio of fold changes is descriptive. No interaction test was reported. Neither abundance nor a cell-free dye trace establishes aggregation inside human brain endosomes.
- H4 keeps immobilized and soluble ligand experiments separate. For tau, the unit of the descriptive analysis is an imaging field. We checked medians and removed the lowest and highest tenth of fields in each group, rounding the count down. Three cultures contributed to each condition. Only the paper's P values are recorded.
- H5 treats cyclodextrin extraction as a direct lipid intervention and substrate cleavage as a direct measure of degradative function. The second donor shares one vehicle group across two treatments. Only the methyl compound has a reported within-genotype P value in that panel. Lipid measurements were separate. Alternative drug effects and donor differences limit attribution to cholesterol alone. Overlap with an acidic compartment is an indirect output. The dextran control uses the plotted area because the caption and displayed time range differ.

Run `python algo30_assay_panel_verification_20261227_042135.py` for the underlying measurements. Input names under `.mec-work` are listed in the script. Store the Kaji PDF as `review27/dzne.pdf` and the astrocyte supplement as `review27/mes-supp1.pdf`. Coordinate sensitivity ranges describe pixel choices only. They are not confidence intervals. When two curves overlap, an unavailable trace value remains missing.

Run `python algo29_finding_provenance_audit_20261227_042135.py WORKBOOK ...` to check exact source strings after text normalization and flag inconsistent estimate codes. The local source set includes indexed excerpts with their DOIs and article text extracted from PDFs. A text match can also come from a caption or a reference in another article. Treat matches as leads for checking the actual experiment. The public repository excludes workbooks, private manifests and article copies.

## December 27, 2026 · H5 version 12

### 1. Who did the work

Team Maan set the question and submission goal. OpenAI Codex searched for studies, read the papers and legends, wrote and ran the figure checks, and curated the findings.

### 2. Model and version

OpenAI Codex (GPT-6) performed the review. `algo31_lee_assay_digitization_20261227_200735.py` uses deterministic PDF geometry and raster analysis. The recorded run used Python 3.14.0 and PyMuPDF 1.28.0. No model was trained on the figures.

### 3. How papers were found

Searches combined human iPSC astrocytes and neurons with APOE4, cholesterol, depletion, rescue, proteolysis, lysosomal function and autophagic flux. We also looked for receptor recycling and aggregation studies. For [Lee et al.](https://doi.org/10.1016/j.celrep.2023.113183), the Europe PMC [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/37777962/citations?format=json&pageSize=1000) and [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/37777962/references?format=json&pageSize=1000) returned 92 and 44 records respectively. Counts can change. We screened for experiments connecting a lipid intervention and degradation in human brain cells. The most useful additional comparison came from the supplement of an included study. The search was incomplete and identified no additional qualifying direct proteolysis experiment.

### 4. How full text was obtained

Download the [article PDF hosted by Aarhus University](https://biomed.au.dk/fileadmin/dandrite/Others/202408-YoungNeuroscienceNetwork_JCAugust.pdf) as `ARTICLE.pdf` and the [publisher supplement](https://ars.els-cdn.com/content/image/1-s2.0-S2211124723011956-mmc1.pdf) as `SUPPLEMENT.pdf`. Keep both title pages. The expected SHA-256 digests, in order, are `e61e085649d28341cdd22362e1b35ee6af9f9df0f984481a7a64b78c81641f40` and `f8c0826285e6dac39c1e63260d5390f473df0acf9c1b0f19a009b38bae8d5742`. Use these versions because page coordinates and drawing indices can change between exports.

```sh
python -m pip install PyMuPDF==1.28.0
python algo31_lee_assay_digitization_20261227_200735.py ARTICLE.pdf SUPPLEMENT.pdf RESULTS
```

The program writes `RESULTS/trials.json` with file digests, settings, per-bar readings and aggregate errors. Extracted supplemental text remains local. For S6I take the median of the third reading at 270, 340 and 410 dpi for each bar, then divide the second by the first and the third by the second before rounding.

### 5. What a human checked

No independent human review was recorded for this revision. Codex compared the plotted groups, axes, legends, Methods and Results. The verification trials are retrospective. The raster and vector views come from the same PDF, and the regions were selected manually. No independent biological measurements or held-out benchmark were available.

### 6. Other decisions and limitations

For 35 bar tops across 15 panels, the reference was the position of each PDF fill edge. Error is the mean absolute distance as a percentage of the plotted axis span. The baseline adapts the earlier Xian hollow-bar reader to sample both sides of the error bar at 288 dpi. A missing reading costs a full axis span.

| Reading method | Mean error (% of axis) | Within 1% |
| --- | ---: | ---: |
| First median ink above 0.25 | 4.303 | 18/35 |
| 1. Maximize the weaker side’s ink | 1.569 | 33/35 |
| 2. Add evidence for two walls below the top | 0.025 | 35/35 |
| 3. Median of the wall detector at 144, 216 and 288 dpi | 0.023 | 35/35 |

The weaker-side detector still missed a bar by nearly half the axis. The wall detector reduced confusion with error caps. Trial 4 compared marker counts with caption counts in 14 arms. Color-connected components matched 1/14 (mean absolute count error 5.86). Circular PDF paths matched 12/14 (error 0.43). The two mismatches in 3O are a reason to retain the authors’ sample counts. These tests assess extraction only.

Figure 3H has a nonzero origin. Its plotted means imply an increase around 33%, while the Results report about 50%. We retained the published estimate and flagged the discrepancy. In Fig. 4C the two groups and the continued caption identify the three-star threshold. Unbracketed symbols over one of three or more groups do not establish a treatment-specific P value.

The Methods include a donor with sporadic Alzheimer’s disease. The main figures lack unique line identifiers. Supplementary Fig. S6F–I explicitly identifies a healthy donor and an edit from APOE3 to APOE4. We treated the genotype comparison and the treatment comparison as sharing the untreated APOE4 group. The sample count comes from the imaging series in S6F. S6I was read from its own axis because G and H appear reversed between labels and caption. The tandem reporter measures autophagic flux indirectly. Class 1 remains reserved here for a direct intervention with a direct functional endpoint.

## December 27, 2026 · H3 version 12

### 1. Who did the work

Team Maan set the research goal. OpenAI Codex identified the paper, checked its design, ran the source data analysis and prepared the four comparisons.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the evidence. The public verification script `algo32_organoid_elisa_contrasts_20261227_203245.py` uses Python 3.14, openpyxl 3.1.5 and SciPy 1.17.1. No model training was involved.

### 3. How papers were found

Targeted searches for insoluble ApoE, cerebral organoids and APOE genotype were cross-checked against [the references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34453582/references?format=json&pageSize=1000) and [citing records](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34453582/citations?format=json&pageSize=1000) of the 2021 organoid study. Europe PMC returned 72 references and 50 citations at review. The Europe PMC record with citedOrder 4 linked to PMID 33139712. We required an ApoE measurement in a defined fraction and checked the separate soluble fraction to interpret differences in available protein. The search is incomplete.

### 4. How full text was obtained

Review [Zhao et al., 2020](https://doi.org/10.1038/s41467-020-19264-0), in particular Figures 5 and 7, the [PMC text](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/PMC7608683.1.txt) and [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/41467_2020_19264_MOESM1_ESM.pdf). Download the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/41467_2020_19264_MOESM6_ESM.xlsx) without editing it. The script verifies its SHA-256 digest.

```sh
python -m pip install openpyxl==3.1.5 scipy==1.17.1
python algo32_organoid_elisa_contrasts_20261227_203245.py 41467_2020_19264_MOESM6_ESM.xlsx results.json
```

The report lists APOE4 first. The script checks the 20 line identifiers and measurements from each fraction against the corresponding correlation sheet, separates the clinical groups and deletes one observation at a time to assess stability. The duplicated views agreed in 40/40 comparisons. These are repeated views of the same observations.

### 5. What a human checked

No independent human review was recorded. Codex reviewed the article, figure legends and data tables. This retrospective trial compares the results with published, rounded P values from the same study. No P values were used to choose observations or tune the calculations.

### 6. Other decisions and limitations

For each of nine reported two-sided Mann–Whitney comparisons in Fig. 7, we enumerated all 924 allocations of six of the twelve samples to one group. This matched all nine printed values to four decimals, tying SciPy's automatic method (9/9). The continuity-corrected normal approximation matched 0/9. Mean absolute errors versus the rounded caption were 0.0000362 for both exact methods and 0.00413 for the approximation. This verifies the calculations only. A calculated value for panel 7g was kept out of the reported P field because the paper gives no number for it.

The adjusted genotype P values in Fig. 5 cover both clinical groups. The control ratios are descriptive. Among cognitively unimpaired donors the insoluble APOE4 minus APOE3 difference was −0.32 pg/mg, ranging from −14.20 to +17.02 when one line was omitted. A simple pooled comparison across diagnoses would have given +20.55 pg/mg. The edited line in Fig. 7 came from one donor with Alzheimer’s disease. Each sample pooled four to five organoids. The higher insoluble signal in the parental line survived deletion of any one pool. Whole-organoid insolubility is indirect evidence for the specific hypothesis about endolysosomal aggregation. Both papers came from the same research group. The two organoid series are treated as potentially overlapping.

## December 27, 2026 · H5 version 13

### 1. Who did the work

Team Maan set the question. OpenAI Codex traced citations, reviewed the primary material, implemented the analysis and revised the interpretations.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the evidence. The deterministic scripts use Python 3.14.0, openpyxl 3.1.5, SciPy 1.17.1 and PyMuPDF 1.28.0. No model was trained.

### 3. How papers were found

Searches combined human astrocytes, APOE isoforms, lysosomal proteolysis, lipophagy, cholesterol and lipid droplet turnover. We reviewed potential leads from the [90 references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42749735/references?format=json&pageSize=1000) of [Cuni-López et al.](https://doi.org/10.1038/s41467-026-76565-6). A paper with an APOE comparison for glutamate uptake and a separate NPC1 manipulation for autophagy did not establish an isoform-specific rescue of lysosomal function. This was a targeted search. The current revision focuses on the second astrocyte background from the existing study.

### 4. How full text was obtained

Save the archived [PMC text](https://pmc-oa-opendata.s3.amazonaws.com/PMC13582944.1/PMC13582944.1.txt), [supplement PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC13582944.1/41467_2026_76565_MOESM1_ESM.pdf) and [source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC13582944.1/41467_2026_76565_MOESM6_ESM.xlsx) as `article.txt`, `supplement.pdf` and `source.xlsx`. Keep the original bytes. Run locally from the repository root.

```sh
python -m pip install openpyxl==3.1.5 scipy==1.17.1 PyMuPDF==1.28.0
python algo34_lipophagy_panel_extraction_20261227_231038.py supplement.pdf article.txt audit
python algo33_astrocyte_lipophagy_comparison_20261227_231038.py source.xlsx audit/results.json
```

The source workbook digest is checked by the script. The large PDF was read by HTTP byte range. The same helper accepts the full PDF or a directory of inclusive ranges listed in `SEGMENTS`, named `lp-START-END.bin`. It reads the original S7 image on page 14 and captions on pages 15 and 17. The selected bytes in order have SHA-256 `c9d0b06a4787bb1d7080ea2a6cb193f1f1cb32ad371092938c29ee56e00e5d48`. Compare the S7B and S7H brackets with those captions. Keep the extracted article content local.

### 5. What a human checked

There was no independent human review. Codex checked the axis units, genotype labels, sample definitions, source columns, images and captions. Published values are external checks of the calculations, drawn from the same study. The trial is retrospective.

### 6. Other decisions and limitations

The verification trial read the genotype headers and counted numeric entries within each arm. It reconstructed the three-group Tukey comparisons for 5C and the two-sided unpaired t tests for 5F, 5L, 5N, 5P and 5R. We compared seven published P values against their rounding intervals. The caption-specific analysis matched 7/7 (mean absolute error 0.000132). Applying the ordinary pooled t test throughout matched 5/7 (0.000188) and Welch throughout matched 0/7 (0.00474). The methods differ in assumptions and multiplicity. This comparison tests reproduction of the authors’ analysis only.

Five matched contrasts were checked across KOLF2.1J and BIONi037A. Direction agreed in four for both means and medians. All four used APOE2 as the comparator. The key APOE4 versus APOE3 contrast reversed. At baseline p62 overlap with lipid droplets was higher with APOE4 in 5C and lower in S7B. This marker can reflect either recruitment or clearance. We drew no formal interaction conclusion. S8P has six numeric observations per arm while the S8O–P legend gives five. It contributes only to the descriptive check, with no submission row based on it.

In 5F the 42 h values relative to 24 h are fractions. S7H gives percentages. We converted 5F to percent, retained observations above 100% in S7H and recomputed the means with equal weights for each experiment. Omitting any one experiment from either group separately left a positive APOE4 minus APOE2 gap in both backgrounds. The exposures do not settle the APOE4 versus APOE3 turnover comparison. Only printed values or the legend’s own thresholds were entered for significance.

## December 28, 2026 · H3 version 13

### 1. Who did the work

Team Maan requested a check of the indirect findings. OpenAI Codex reviewed the correction, matched the samples across the source files, reconstructed the statistics and revised three findings from the same study.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the study. [algo35_organoid_ancova_20261228_140625.py](algo35_organoid_ancova_20261228_140625.py) uses Python 3.14.0, PyMuPDF 1.28.0, openpyxl 3.1.5, NumPy 2.3.4 and SciPy 1.17.1.

### 3. How papers were found

The starting point was [Zhao et al.](https://doi.org/10.1038/s41467-020-19264-0). A search by DOI and figure led to the [author correction](https://doi.org/10.1038/s41467-021-23081-4). It corrects the y-axis in Fig. 5b to formic acid (FA). It makes no change to the genotype P value. We screened [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33139712/references?format=json&pageSize=1000) and [citing titles](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33139712/citations?format=json&pageSize=1000) and searched for human organoid studies of APOE isoforms and endolysosomal aggregation. This limited search yielded no additional verified direct comparison for H3.

### 4. How to reproduce the checks

Download the original [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/41467_2020_19264_MOESM6_ESM.xlsx) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/41467_2020_19264_MOESM1_ESM.pdf). The script checks both file digests. Compare with [Fig. 5 on page 7](https://www.nature.com/articles/s41467-020-19264-0.pdf#page=7) and Supplementary Fig. 4D on page 5 of the supplement.

```sh
python algo35_organoid_ancova_20261228_140625.py 41467_2020_19264_MOESM6_ESM.xlsx 41467_2020_19264_MOESM1_ESM.pdf checks.json
```

Join Supplementary Table 1 to Fig.S4D and Fig.5A–B by cell line, normalizing leading zeros in the mc identifiers. Check all four group labels and require one observation per line in each assay. Fit genotype, diagnosis and their interaction with either no covariates or the three specified in the legend (sex, sampling age and iPSC source). Coding each factor as −0.5 or +0.5 gives equal weight to both diagnoses in the genotype contrast. Verify each coefficient test with a separate nested-model F test. Report classical two-sided 95% intervals with 13 residual degrees of freedom in the adjusted model. For Fig. 7g, the leave-one-pool-out calculation comes from [algo32](algo32_organoid_elisa_contrasts_20261227_203245.py), under the H3 version 12 instructions.

### 5. What a human checked

No independent human reviewed these changes. Codex checked the two revised excerpts against the published caption and checked the plotted values against the source workbook. The two retrospective trials use published values from the same study. Neither estimates competition performance.

### 6. Other decisions and limitations

**Trial 1.** Across the four assays, adjusted ANCOVA reproduced 11 of 12 printed P values at their stated precision. The unadjusted factorial model reproduced 0 of 12. Mean absolute errors were 0.01477 and 0.16412. The unmatched value is the Fig. 5b genotype test. The caption gives 0.641 and the reconstruction gives 0.4641. Both are nonsignificant. The reason for the difference is unresolved. The workbook keeps 0.641 in the reported P field. Both adjusted estimates below are our calculations across diagnoses. The workbook’s effect ratios describe unadjusted control means.

| Week 12 ApoE fraction | Adjusted E4 minus E3, pg/mg | 95% interval, pg/mg | Range after omitting one line, pg/mg |
| --- | ---: | ---: | ---: |
| RIPA soluble | +294.6 | +29.2 to +560.1 | +222.3 to +356.8 |
| FA insoluble | +11.0 | −20.6 to +42.6 | +2.3 to +19.8 |

**Trial 2.** The script verifies that each of the 80 ApoE values reused in Fig. 5c–f matches its line and fraction in Fig. 5a–b. It then compares Spearman and Pearson correlations with all six coefficient and P pairs in Fig. 5c–h. After checking transcriptions against the publisher PDF, Spearman reproduced 4/6 complete pairs and Pearson 0/6. The two residual differences were the 5d coefficient (0.4737 versus 0.4730) and 5e P (0.6001 versus 0.6010). The correlations do not locate ApoE within endolysosomes. Fractionation cannot establish aggregate structure, and no directness class was upgraded.

## December 28, 2026 · H4 version 12

### 1. Who did the work

Team Maan set the research objective. OpenAI Codex checked the illustrations, captions and source files and revised the interpretation of ApoER2 binding and trafficking.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the sources. [algo36_receptor_figure_audit_20261228_170656.py](algo36_receptor_figure_audit_20261228_170656.py) uses Python 3.14.0, Pillow 11.3.0, openpyxl 3.1.5, NumPy 2.3.4 and SciPy 1.17.1. It reads two previously published functions from [algo07](algo07_h1_bracket_detection_20261224_122810.py) and [algo12](algo12_h4_edge_consensus_20261224_122810.py) in this directory. Keep the three scripts together.

### 3. How papers were found

We searched for APOE isoform effects on receptor dissociation, surface return and uptake, and screened [98 citing titles](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/30375977/citations?pageSize=1000&format=json) and [81 references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/30375977/references?pageSize=1000&format=json) for [Xian et al.](https://elifesciences.org/articles/40048). The [sortilin study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12638250/) cites earlier work for the recycling mechanism. The [endothelial study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12915945/) addresses insulin transport. Neither established an additional direct test of tighter receptor binding causing impaired recycling in human brain cells. This was a limited screen.

### 4. How to reproduce the checks

Save these five original PMC files under their original names in a directory called `inputs`. Use the [article text](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/PMC6261251.1.txt) for the excerpts and assay descriptions.

- [Figure 1 data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig1-data1.xlsx)
- [Figure 2 data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig2-data1.xlsx) and [Figure 2 image](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig2.jpg)
- [Figure 4 data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig4-data1.xlsx) and [Figure 4 image](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig4.jpg)

```sh
python algo36_receptor_figure_audit_20261228_170656.py inputs receptor_checks.json
```

The script verifies all five digests. It matches Fig. 2C by receptor name because the plot and source rows differ in order. For each triplicate, it compares the sample standard deviation and standard error with the distance from the bar top to the upper cap. It also checks which groups the comparison marks connect. The group numbers run from left to right within each panel. Star counts are read from the figure.

### 5. What a human checked

There was no independent human review. Codex checked the figures and the source tables. The graphics were visible during development. The comparisons below are retrospective checks on one paper. They give no estimate of competition performance.

### 6. Other decisions and limitations

**Error bars.** Using the same bar tops from algo12, we compared following a single central pixel column against measuring both sides of the horizontal cap. The latter subtracts ink outside the cap to reject longer lines. For the 15 bars in Fig. 2C, mean absolute error against the source SEM fell from 0.229 to 0.078 percentage points. For the two bars in Fig. 2E the respective errors were 4.66 and 4.48 points. The cap estimates there were closer to SD (1.13 points mean absolute error) although the legend specifies SEM. This small raster comparison cannot identify the cause. We used the triplicates to calculate SEM and kept the published significance threshold.

**Comparison marks.** The baseline required vertical strokes at both ends. A second scan also accepts thin flat lines with an annotation above the midpoint and whitespace below. Across panels 2C, 2E, 2G, 4C and 4G the baseline found 11 of 12 reference pairs with one false positive. The combined scan found all 12 with one false positive. Exactly matched panels rose from three to four of five. Both detected a spurious 3–4 pair in 4C. The 2E line connects E3 with E4, whereas the two 2C brackets compare each isoform against control. The latter cannot supply an E4 versus E3 P value.

**Interpretation.** The five positive concentrations in 1B give E4/E3 signal ratios from 0.86 to 1.16. They do not establish a dissociation constant. The 2E co-precipitation gap was positive after removing any one value from each arm, with all nine differences between 42.35 and 63.65 percentage points. The pooled two-sided t test gave 0.00427. Assuming row pairing gave 0.00661 as a sensitivity check only. The reported two-star threshold is retained. Figure 2A and the Results differ on the time before Reelin. Both give 30 minutes after Reelin.

At 0, 1, 3 and 10 µM inhibitor, the E4 minus E3 surface differences in 4E were −49.93, −12.50, +7.93 and −2.43 percentage points. These are descriptive means. No interaction P was imputed. Initial binding, co-recovery and surface abundance answer different questions. The rat neuron measurements remain indirect. Strength was revised from 2 to 3 for the surface and co-recovery findings because internalization or clearance could also affect these endpoints.

## December 28, 2026 · H2 version 12

### 1. Who did the work

Team Maan set the research question. OpenAI Codex compared the published figures, source sheets and article text and reviewed which controls answer the question about receptor recycling.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo37_matched_recovery_20261228_203734.py](algo37_matched_recovery_20261228_203734.py) with Python 3.14.0 and openpyxl 3.1.5. The numerical check uses medians and leave-one-receptor-out validation. No fitted model supplied any reported observation.

### 3. How papers were found

We searched for APOE4, ARF6, receptor recycling, NHE6 and ABCA1 in neurons and astrocytes, including human stem cell models. We screened titles from [41 citing records](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34617884/citations?format=json&pageSize=1000) and [108 references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34617884/references?format=json&pageSize=1000) of Pohlkamp et al. We checked selected abstracts. The [neuronal translation study](https://pubmed.ncbi.nlm.nih.gov/41219002/) and [astrocyte tau study](https://pubmed.ncbi.nlm.nih.gov/37668005/) describe different endpoints. The [earlier receptor study](https://pubmed.ncbi.nlm.nih.gov/20547867/) was already covered. This limited search did not establish a new direct human ARF6 result.

### 4. How to reproduce the checks

Download [Figure 6 source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig6-data1.xlsx) without resaving it. Compare the condition names with [Figure 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC6261251.1/elife-40048-fig6.jpg) and the [article](https://elifesciences.org/articles/40048). The preceding H4 instructions for algo36 cover the additional checks on Figures 2 and 4 of this paper.

```sh
python algo37_matched_recovery_20261228_203734.py elife-40048-fig6-data1.xlsx report.json
```

The script checks the digest and headers, reads the three observations for each of 32 bars and reports means and sample standard errors. Columns D and E give the scrambled RNA controls without and with ApoE4. F through H give three knockdown measurements under ApoE4. For each knockdown, divide its gain over E by the deficit D minus E. Leave out one observation per arm in all 27 combinations to assess sensitivity to individual values without assuming row pairing. These ranges are descriptive.

### 5. What a human checked

No independent human review was performed. Codex inspected the source labels, the comparison lines and the lane numbers. The legend lists lanes 6–7 for three knockdowns. The blot and data show lanes 6–8. The marked comparisons start at lane 1 and end at lanes 2 and 5. Neither line compares a knockdown with the scrambled RNA under ApoE4.

### 6. Other decisions and limitations

Across the twelve knockdown means, the smallest increase over the matched ApoE4 control across the omissions was 62.45 percentage points. The pharmacological comparison used B and C separately. The rat neuron data address surface abundance. They cannot isolate receptor return from uptake or establish an ARF6 effect. We retained the LRP1 and LDLR null findings and left unreported pairwise P values unavailable.

For a retrospective check, we withheld all three knockdown means for one receptor at a time. For each construct we used the median recovery fraction of the other three receptors to predict the held-out gain from its own D minus E deficit. Mean absolute error across twelve held-out means was 1.855 percentage points, compared with 1.864 for the median of the other receptors' raw construct means, 2.017 for the matched reference D and 2.183 for A. Using the drug level C gave 3.792, and transferring the drug recovery fraction (C minus B) divided by (A minus B) gave 5.303. The difference between the best two methods is too small to draw a conclusion from four related panels in one paper. There is no external test or estimate of competition score.

## December 29, 2026 · H1 version 11

### 1. Who did the work

Team Maan set the research question. OpenAI Codex reviewed the articles, checked the definition of each contrast and read the endothelial plots at two resolutions.

### 2. Model and version

OpenAI Codex (GPT-6) used Python 3.14.0. [algo38_contrast_rounding_20261229_064217.py](algo38_contrast_rounding_20261229_064217.py) uses the standard library. [algo39_endosome_quantiles_20261229_064344.py](algo39_endosome_quantiles_20261229_064344.py) uses PyMuPDF 1.28.0, Pillow 11.3.0 and NumPy 2.3.4.

### 3. How papers were found

We searched for APOE3 and APOE4 with endosomal pH, acidification, pHrodo and LysoSensor in human brain cells. We screened Europe PMC titles linked to the [endothelial](https://europepmc.org/article/MED/40845853), [neuronal](https://europepmc.org/article/MED/36825945) and [lysosomal proteomics](https://europepmc.org/article/MED/41103078) papers. The searches returned 81 citing records and 309 references before deduplication. To repeat, replace ID in `https://www.ebi.ac.uk/europepmc/webservices/rest/MED/ID/citations?format=json&pageSize=1000` with 40845853, 36825945 or 41103078 and repeat using `references` in place of `citations`. Counts may change.

The [microglial study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13622849/) used pHrodo to track uptake. In the [astrocyte study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13228211/) our text search found no direct endosomal pH comparison. The screen did not establish another direct human measurement.

### 4. How to reproduce the checks

Save the original [mouse neuron article text](https://pmc-oa-opendata.s3.amazonaws.com/PMC12357307.1/PMC12357307.1.txt), [endothelial PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/PMC12447338.1.pdf) and [Figure 5 JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/gr5.jpg) without conversion. The scripts verify their digests. Read the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12447338.1/mmc1.pdf) on pages 4 and 19 for the cell pairs and how the investigators combined the two signals.

```sh
python algo38_contrast_rounding_20261229_064217.py PMC12357307.1.txt contrasts.json
python algo39_endosome_quantiles_20261229_064344.py PMC12447338.1.pdf gr5.jpg quantiles.json
```

**Percentage differences.** The mouse study defines mean difference using the average of the two groups as the denominator. The first script reads the figures in caption order and compares each printed percentage with the result from the printed means. It then allows each number half a unit in its last printed place. It tests alternative assignments only within panels that report multiple comparisons. It never changes P values.

**Endothelial ratios.** The second script reads Figure 5F from PDF page 10 and the separate JPEG. Each rendering has its own five tick marks. A baseline uses pixels with all three color channels below 95. The alternative weights strokes by darkness, requires broad horizontal coverage for quartiles and uses the narrower cap width for whiskers. Manual coordinates select the axes and groups. Moving each median by up to one pixel in either direction with fixed axes tests how sensitive the relative changes are to line position.

### 5. What a human checked

No independent human review was performed. Codex inspected both studies and used the visible plots to refine the scan boundaries. The two images represent the same experiment. Their agreement measures consistency across renderings. Absolute accuracy and competition performance remain unknown.

### 6. Other decisions and limitations

The printed point estimates reproduced 4 of 11 caption percentages at the reported precision. Allowing for rounding made 9 of 11 compatible. Using the comparator alone as denominator gave zero compatible values. In Figure 4H the KO and E4 percentages are consistent with exchanging their assignments. The source cannot resolve which quantities were misassigned. Both LysoTracker contrasts in 4J and 4K were compatible as printed. The published differences of 35.6% and 19.8% correspond to decreases of about 30.4% and 18.1% when expressed relative to the displayed E3 means. The two normalizations answer different questions.

For the 12 quartile and median positions, mean absolute disagreement fell from 0.00575 to 0.00160 fluorescence ratio units. For seven readable whiskers it fell from 0.00447 to 0.00241. The remaining lower whisker meets the zero line. Across the two methods and two images, the one-pixel sensitivity ranges were decreases of 6.5–16.7% and 15.3–24.8% for pairs 1 and 2. These are reading tolerances only. The lower ratios in both pairs indicate higher inferred endosomal pH with APOE4, opposing H1. The genotype test covers both pairs. No pair-specific P or calibration to absolute pH was inferred.

## December 29, 2026 · H5 version 14

### 1. Who did the work

Team Maan set the objective. OpenAI Codex reviewed the primary papers and supplements, checked the plotted groups and compared printed summary statistics with published tests.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo40_omnibus_rounding_audit_20261229_140831.py](algo40_omnibus_rounding_audit_20261229_140831.py) with Python 3.14.0 and PyMuPDF 1.28.0. The earlier [percentage check](algo38_contrast_rounding_20261229_064217.py) uses the same article text.

### 3. How papers were found

We searched for human APOE3 versus APOE4 studies of lipid loading, lysosomal degradation, autophagy and rescue in astrocytes, neurons and microglia. We also screened Europe PMC titles linked to [Nyberg et al.](https://europepmc.org/article/MED/40675218), [the astrocyte cholesterol study](https://europepmc.org/article/MED/37777962) and [the miBrain study](https://europepmc.org/article/MED/42636814). Use the Europe PMC citation and reference queries in the preceding H1 section with IDs 40675218, 37777962 and 42636814. They returned 97 citing records and 245 references before deduplication.

For example, [the human neuron and astrocyte study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13003211/) impaired cholesterol transport to induce lipid loading. This reverses the direction of the H5 test. The [autophagy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8917355/) tested flux in HEK293 cells. [Human microglial proteomics](https://pmc.ncbi.nlm.nih.gov/articles/PMC13655218/) identified proteins associated with lysosomal activity. This limited search did not verify a new causal test of H5 in human brain cells.

### 4. How to reproduce the checks

Save the original [PMC text](https://pmc-oa-opendata.s3.amazonaws.com/PMC12357307.1/PMC12357307.1.txt) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12357307.1/mmc1.pdf) without resaving or converting them. Both scripts verify their input digests. See also the [article PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12357307.1/PMC12357307.1.pdf) on pages 8–9 and 11–12. Supplement pages 3–4 show the panels and captions. Pages 7–8 list the corresponding group means and SDs.

```sh
python algo38_contrast_rounding_20261229_064217.py PMC12357307.1.txt contrasts.json
python algo40_omnibus_rounding_audit_20261229_140831.py PMC12357307.1.txt mmc1.pdf omnibus.json
```

The new check enumerates all group sizes allowed by a caption. For each choice it first calculates the ordinary three-group ANOVA P using the displayed means and SDs. A second calculation lets each statistic vary within half a unit in its last printed place. The maximum between-group sum of squares occurs at a corner of the resulting box. To find the minimum, the script projects a common center onto the three intervals and locates its weighted mean by bisection. It combines these limits with the extremes of the pooled within-group variation. The calculation assumes independent groups and allows printed values to vary separately. This can overstate the range for normalized data.

### 5. What a human checked

There was no independent human review. Codex inspected the figures, labels, sample counts and significance marks. Counts inferred from dots are approximate. The fixed panel labels and counts are recorded in the script. The analysis is retrospective. Raw observations were unavailable.

### 6. Other decisions and limitations

Across 13 selected panels, the printed means and SDs alone did not reproduce any P at its exact printed precision for the caption counts. The rounding intervals accommodated nine. A check using other panels’ distinct P labels accepted 36 of 154 reassignments, versus 2 of 154 with point estimates. Compatibility is a weak consistency check. It cannot validate an individual P. The four unresolved panels were 6J, S3X, S3Y and S4C.

The joint caption for 6I–J gives 7–8 embryos per group. The plotted subset in 6J appears to contain 7 knockout, 5 E3 and 5 E4 observations. Those counts give an approximate P of 0.000468, consistent with the reported 0.0005. The outcome-based selection limits interpretation. For 6L the E4 plot appears to contain six points despite the stated range of 4–5. The exact count remains unresolved.

In 4H, the reported E4 and knockout differences versus E3 are 20% and 17.8%. The means imply 17.9% and 20.1% using the paper’s definition. Exchanging the percentages would reconcile them within rounding. This does not identify the original error. We retained the published assignments and P values and documented the discrepancy.

The supplement adds three null comparisons. After cholesterol loading at day 18, E4 had about 52% of the E3 mean DQ-BSA signal, with a three-group P of 0.18. At day 25 without loading, the group tests for signal per somatic punctum and integrated dendritic signal gave P values of 0.309 and 0.334. These endpoints limit the interpretation of the lower total somatic signal. No pairwise P, evidence of equivalence or human causal mechanism was inferred.

## December 29, 2026 · H3 version 14

### 1. Who did the work

Team Maan set the research question. OpenAI Codex reviewed the experiments, checked the source tables and figures, and wrote the statistical verification code.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo41_replicate_pairing_audit_20261229_170834.py](algo41_replicate_pairing_audit_20261229_170834.py), version 1, with Python 3.14.0, openpyxl 3.1.5, NumPy 2.3.4 and SciPy 1.17.1. It extends the [accession check](algo05_h3_protein_accession_match_20261224_112131.py) to the P values. The test uses no trained weights.

### 3. How papers were found

We searched for APOE4 versus APOE3 aggregation, self-association, oligomers and insoluble protein in endosomes or lysosomes of human neurons, astrocytes and microglia. We screened titles in Europe PMC [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34982109/references?format=json&pageSize=1000) and [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34982109/citations?format=json&pageSize=1000) for PMIDs 34982109, 39419029, 28684412, 31641056 and 39532095 by substituting the PMID in each URL. These returned 378 references and 380 citations before deduplication. We checked selected primary records. [Hatters et al.](https://pubmed.ncbi.nlm.nih.gov/16890957/) described aggregation in vitro, and the [human microglia study](https://pubmed.ncbi.nlm.nih.gov/40457456/) measured lysosomal dysfunction. Neither abstract establishes isoform-specific aggregation inside human brain-cell lysosomes. No new paper was added.

### 4. How to obtain the full text and reproduce the checks

Use the PMC articles for [Krogsaeter et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758178/) and [Fote et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8917355/). Download [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/KAUP_A_2576613_SM9712.xlsx) and the [Fote supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8917355.1/joces-135-258687-s1.pdf). The original Table S1 SHA-256 is `576598ebe177bbb084a62b1abb4c9668fa817b46252774cf1ccfd3ce208bd818`.

```sh
python -m pip install openpyxl==3.1.5 numpy==2.3.4 scipy==1.17.1
python algo41_replicate_pairing_audit_20261229_170834.py KAUP_A_2576613_SM9712.xlsx pairing.json
```

Use S1D and S1E in their original order after removing headers. Require a matching nonmissing symbol and join S1A by accession. Select tagged untreated triplicates by their column headers. Convert S1A from log2 to linear intensity and keep S1D in TMEM192-normalized linear units. Require six positive values and agreement with the published log2 ratio of arithmetic means within 0.000001. Compare the reported negative log10 P with two-sided tests to within 0.0000001. For each scale, test Welch, pooled variance and all six possible column pairings. APOE was examined first and excluded from comparison counts.

For P02649 check S1A row 287, S1D row 1244 and S1E row 1242. For the separate bafilomycin condition use the [table extractor](algo27_table_span_extraction_20261227_033621.py) with PyMuPDF installed. Call `span(path, "D", 1244, "GHIJKLMNO")` with the original XLSX path. In this contiguous excerpt the first and last triplets are treated E3 and E4. The middle triplet is untreated E4. In Fote compare Fig. 3A–B with Table S5 on supplementary PDF p. 16 and Fig. S6B on p. 9 with Table S5 on p. 17. [rebuild.mjs](rebuild.mjs) allows more height for the accumulated model history.

### 5. What a human checked

No independent human verification was recorded for this revision (0 of 7 affected findings). Codex checked all seven against the article text, source numbers or figures. The workbook and local verification records remain separate from the public code.

### 6. Other decisions and limitations

The linear paired test in the published order reproduced 4,463 of 4,463 eligible non-APOE comparisons. Counts were 1,095 whole-cell and 1,130 lysosomal comparisons against E3, plus 1,130 and 1,108 against the parental line. The other 15 settings each matched zero at the stated precision. These are correlated comparisons from one retrospective dataset. The match establishes numerical consistency. Biological pairing cannot be confirmed from column order alone.

For E4 versus E3, the lysosomal result was 5.258-fold (P = 0.02295) and the whole-cell result was 2.210-fold (P = 0.06452). Across the six possible pairings P ranged from 0.02289 to 0.02647 for lysosomes and 0.04803 to 0.24119 for whole cells. We kept the published values. The quotient of the two folds is 2.379, or 1.250 on the log2 scale. We could not reconcile that calculation with the separate APOE entry of 1.498 in S1F. No interaction P was assigned. The parental line retains mouse Apoe and has measurable P02649 signal despite lacking human APOE, limiting species attribution.

Under bafilomycin the lysosomal E4/E3 ratio of means is 5.252 by our calculation. S1D gives the individual values. We reported their ranges and left the paper's unreported treated fold change and P unavailable. Abundance in engineered mouse cells cannot establish aggregation in human brain cells.

In Fote, the APOE puncta and lysosomes both enlarged. Images were averaged within wells. The native gel shows three lanes per isoform, but S5 specifies three wells for S6A alone among the S6 panels. We left the number of independent samples in S6B unavailable. The extracellular gel cannot resolve intracellular aggregation.

## December 29, 2026 · H4 version 13

### 1. Who did the work

Team Maan selected the question. OpenAI Codex traced citations, compared receptor experiments and checked the article figures, statistical annotations and supporting data.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo42_chromatic_marker_audit_20261229_200226.py](algo42_chromatic_marker_audit_20261229_200226.py), version 1, with Python 3.14.0, NumPy 2.3.4, Pillow 11.3.0, PyMuPDF 1.28.0 and SciPy 1.17.1. No fitted parameters or downloaded weights were used.

### 3. How papers were found

Search terms combined APOE3 and APOE4 with insulin receptor, sortilin, ApoER2, affinity, endosomal retention, human neurons, iPSC and receptor recycling. We traced Europe PMC [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/28957663/references?format=json&pageSize=1000) and [citing records](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/28957663/citations?format=json&pageSize=1000) for PMIDs 28957663, 32588544 and 38217595 by replacing the PMID in each link. The first paper cites [Chan et al.](https://doi.org/10.1038/srep13842). Their measurements point in the opposite direction from the solution binding experiment in [Zhao et al.](https://doi.org/10.1016/j.neuron.2017.09.003). A later [human study](https://pubmed.ncbi.nlm.nih.gov/29450841/) reported a comparison among Alzheimer cases. We could not verify that study's full panels and excluded it.

### 4. How to obtain the full text and reproduce the checks

Read [Chan](https://pmc.ncbi.nlm.nih.gov/articles/PMC4561911/) and download the [article PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC4561911.1/PMC4561911.1.pdf), [Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC4561911.1/srep13842-f4.jpg) and [supplementary PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC4561911.1/srep13842-s1.pdf). Save the three original files under their original names in a directory called `inputs`. The script checks their hashes.

```sh
python -m pip install numpy==2.3.4 Pillow==11.3.0 PyMuPDF==1.28.0 scipy==1.17.1
python algo42_chromatic_marker_audit_20261229_200226.py inputs markers.json
```

The reference for 24 markers in panels 4A and 4C is the midpoint of the coloured extent in the 2475 × 1729 graphic embedded on PDF page 6. The input is the 787 × 550 JPEG. Fit a linear scale to the marked y ticks in each rendering and use categorical x positions. The baseline adapts [algo06](algo06_h3_pellet_marker_detection_20261224_112131.py) by weighting the excess of the target channel over the other two, with a 45-level cutoff. The candidate uses those colour positions to isolate each symbol, excludes its central error bar and refines the centre using the red-channel deficit. Divide E4 by E3 within each matched dose. In [Fig. 3B](https://pmc-oa-opendata.s3.amazonaws.com/PMC4561911.1/srep13842-f3.jpg), read each grey bar relative to the white bar at the same age.

Check all 18 printed t statistics on supplement p. 3 against the manually read stars in 4A–C. Allow half a unit in the last digit. The diagnostic assumes two independent groups of four, equal variances and two tails (6 degrees of freedom). A star denotes P below 0.05 and two denote P below 0.001 in this figure. The script reports intervals conditional on those assumptions. It leaves unmarked comparisons unclassified.

For [Zhao](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/), check [Fig. 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2a6e/5621659/bce1da2f7af7/nihms907120f5.jpg), [Fig. 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2a6e/5621659/60847e72bc63/nihms907120f6.jpg) and [Figs. S8–S9](https://ars.els-cdn.com/content/image/1-s2.0-S0896627317307912-mmc1.pdf#page=9). Use the labelled ordinates for the estimates. The washout denominator in S8B is the time-zero signal. S8A and S9 use the maximal signal. For the E3–E4 contrast in S9 use the hash mark at 60 minutes. The star concerns the insulin-only control.

### 5. What a human checked

No independent human review was recorded for this revision (0 of 14 affected findings). Codex checked the source passages and figure locations for all 14.

### 6. Other decisions and limitations

Both methods placed all 24 markers within one JPEG pixel of the reference. Mean absolute error in absorbance units was 0.000944 for the baseline and 0.001035 for the candidate. We kept the baseline estimates. The reference is another rendering of the same data. This retrospective test cannot assess biological accuracy.

Eight of 15 starred comparisons did not meet the stated bound under the assumed test. They were 4A at 0 and 10 nM, 4B at 500 and 1000 nM and 4C at 0, 10, 150 and 500 nM. Panel B measures amyloid beta. Only A and C contribute receptor measurements. At 0 nM in A, t = 3.365 implies P near 0.015 under these assumptions despite two stars. We kept the legend's bound and flagged the discrepancy. The Results and Methods also describe different orders for peptide incubation and capture.

Chan detected less insulin receptor with E4 in mouse brain lysate. In the 78-week APP cohort, ApoE itself was also lower, which complicates interpretation. Zhao measured more receptor per unit of E4 in a recombinant system. The apparent binding constants, tissue co-recovery and intracellular time courses address different questions. The human neuroblastoma cells showed greater basal intracellular receptor with E4, no significant isoform difference after insulin stimulation and no significant difference in lysosomal overlap in either condition. None of these experiments establishes the full proposed mechanism in healthy human brain cells.

## December 30, 2026 · H2 version 13

### 1. Who did the work

Team Maan selected the question. OpenAI Codex recovered the supplementary figures, checked the experiments and compared two ways of reading the plotted summaries.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo43_sortilin_interval_audit_20261230_111834.py](algo43_sortilin_interval_audit_20261230_111834.py), version 1, with Python 3.14.0, NumPy 2.3.4, Pillow 11.3.0 and PyMuPDF 1.28.0. The code uses fixed figure coordinates and no trained weights.

### 3. How papers were found

We searched for combinations of APOE3, APOE4, ARF6, recycling endosomes, receptor recycling, ABCA1 and human brain cell types. We checked the first 100 of 252 Europe PMC matches by title for leads, with focused searches for astrocyte studies. We traced [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/29946028/references?format=json&pageSize=1000) and [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/29946028/citations?format=json&pageSize=1000) of PMIDs 29946028, 34557909 and 42239208. Substitute each PMID into the two URLs. The records included the insulin receptor study. We searched by DOI for [Asaro et al.](https://doi.org/10.1002/alz.12121) and followed the institutional record to the missing control graphs. We did not find a new study establishing the entire causal chain in human brain cells.

### 4. How to obtain the full text and reproduce the checks

The [Max Delbrück Center record](https://edoc.mdc-berlin.de/18922/) identifies both the [article](https://edoc.mdc-berlin.de/id/eprint/18922/1/18922oa.pdf) and the [supplement](https://edoc.mdc-berlin.de/id/eprint/18922/2/18922suppl.pdf). Save these as `18922oa.pdf` and `18922suppl.pdf`. See article PDF pages 7–9 and supplementary pages 6, 9 and 14. When matching the Results text, join the line break in “Fig-” followed by “ures” in the S5C,D reference.

```sh
python -m pip install numpy==2.3.4 Pillow==11.3.0 PyMuPDF==1.28.0
python algo43_sortilin_interval_audit_20261230_111834.py 18922oa.pdf 18922suppl.pdf intervals.json
```

The program checks embedded figure hashes and fits a straight line to the labelled axis ticks. The baseline reads the centre of the strongest horizontal band at half height. The alternative looks for ink on both outer ends of a long mean line. It searches for shorter error-bar caps at matching distances above and below the mean. It requires one stable mean across darkness thresholds of 0.60, 0.70 and 0.80, and withholds uncertain standard errors. Coordinates are in the original embedded images. Inspect the individual threshold results in the JSON.

For [Zhao et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/), we checked [Fig. 5H](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2a6e/5621659/bce1da2f7af7/nihms907120f5.jpg), [Fig. 6C–E](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2a6e/5621659/60847e72bc63/nihms907120f6.jpg) and [supplementary Figs. S8–S9](https://ars.els-cdn.com/content/image/1-s2.0-S0896627317307912-mmc1.pdf#page=9). We reused the panel readings documented under H4 version 13. The S8B legend includes 10 minutes, but the displayed washout series and lane labels omit that point. S8B measures residual label relative to time zero. The S8A and S9 graphs use percent of maximum. In S9 the hash denotes the isoform comparison.

### 5. What a human checked

No independent human review was recorded for the 13 affected findings. Codex reviewed the published article and supplementary evidence, including the normalizations and the two different sample counts in S5.

### 6. Other decisions and limitations

The mean absolute error for four labelled means was 0.117 percentage points for the baseline and 0.063 for the alternative. Three of the four targets were E3 reference values normalized to 100. Only the E4 mean in Fig. 6E was a non-reference target. The two SEM estimates for 6E differed from the printed values by 0.084 and 0.155 percentage points. We used the printed values in the workbook. These are retrospective checks within one paper. The alternative returned eight of ten means. It abstained for E4 in 5C and 5D, so we used the visually checked baseline for both groups in those panels.

In S5B the E4 mean was about 110% of the E3 mean for sortilin internalization at 15 minutes. In S5D it was about 105% for uptake of ApoE at 30 minutes. The authors found no difference for either endpoint. No numeric P was available for either. We did not infer an SEM from the crowded S5B E4 symbols. In contrast, Fig. 6E reports less return of internalized sortilin with E4. The plotted quantity subtracts residual intracellular label from the internalized pool and normalizes to E3. Two negative points are on that difference scale. The cell model is CHO expressing mouse sortilin. The human neuroblastoma imaging and mouse insulin receptor time courses likewise leave ARF6 dependence unresolved.

## December 30, 2026 · H4 version 14

### 1. Who did the work

Team Maan selected the question. OpenAI Codex traced papers, read the figures and tables, and compared two ways to recover experimental summaries from the LRP4 figure.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo44_lrp4_cap_symmetry_20261230_140213.py](algo44_lrp4_cap_symmetry_20261230_140213.py), version 1, with Python 3.14.0, NumPy 2.3.4 and Pillow 11.3.0. The detector uses manually located bars and deterministic image measurements. The sortilin estimates use [algo43](algo43_sortilin_interval_audit_20261230_111834.py) as documented under H2 version 13.

### 3. How papers were found

We searched for ApoE3 and ApoE4 with receptor affinity, acidic pH, endosomal retention, sortilin, LRP6 and human astrocytes. We traced [citing papers](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34180138/citations?format=json&pageSize=1000) and [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34180138/references?format=json&pageSize=1000) for PMIDs 34180138, 32588544, 33930462 and 39532095. Substitute each identifier in the two links. We searched for the receptor in [the earlier LRP4 work](https://pubmed.ncbi.nlm.nih.gov/17889837/) alongside the two isoforms and checked [papers citing the resulting study](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/32457076/citations?format=json&pageSize=1000). A separate [myotube study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8965242/) found Lrp4 recycling in Fig. 1D. It does not establish ApoE-dependent recycling in human brain cells.

We required an informative comparison between E4 and E3. For instance, [Park et al.](https://www.biorxiv.org/content/10.64898/2026.05.20.726622v1.full.pdf) show both isoforms in images but the quantitative comparison in Fig. 4L, O and R is E2 versus E4. We did not use those ratios as evidence for E4 versus E3.

### 4. How to obtain the full text and reproduce the checks

Read [Zhang et al., Fig. 9G–H and accompanying Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7343327/). Download the [original PMC JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b478/7343327/afff6e30dc93/SN-JNSJ200192F009.jpg) without resizing. The code verifies its SHA-256. Run these commands in the directory containing the script and JPEG.

```sh
python -m pip install numpy==2.3.4 Pillow==11.3.0
python algo44_lrp4_cap_symmetry_20261230_140213.py SN-JNSJ200192F009.jpg caps.json
```

The baseline uses the bar edge for the mean and the distance to the upper cap for the SEM. The alternative subtracts nearby colour profiles to isolate both ends of the error bar. It estimates the mean from the midpoint and the SEM from half the distance between caps. The primary bands start three pixels from the centre. The two sensitivity runs start at two and four pixels. In panel H the zero and one ticks are at rows 523 and 358. The order is E3, E2, E4.

For calibration we used the printed unpaired t statistics in C, D and F and the three-group F statistic in H. These statistics are used for evaluation only. C, D and F are different endpoints. We reconstructed pooled variance from the SEMs and caption group sizes. In H the degrees of freedom are consistent with three groups of three, among other allocations. We used equal sizes only to test consistency and left n unavailable in the finding. The dots in G are representative images.

Additional checks used [Chow Fig. 7D–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC8373092/) and [the corresponding image](https://pmc-oa-opendata.s3.amazonaws.com/PMC8373092.1/ADVS-8-2004993-g006.jpg), [LRP1 Table 1 and Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC8164048/), the [Asaro paper and supplement](https://edoc.mdc-berlin.de/18922/) and [Zhao Fig. S8B](https://ars.els-cdn.com/content/image/1-s2.0-S0896627317307912-mmc1.pdf#page=9). The preceding H2 entry gives the sortilin reproduction steps. The [quotation check](algo19_quotation_alignment_20261224_132932.py) accepts saved article HTML or plain text. [rebuild.mjs](rebuild.mjs) and the [release check](algo21_release_verification_20261224_132932.py) were unchanged.

### 5. What a human checked

No independent human review was recorded for the 12 affected findings. Codex checked the sources, including four new and six revised quotations and two location clarifications.

### 6. Other decisions and limitations

Mean absolute relative error across the four printed statistics was 11.05% for the single-cap baseline and 0.13% for the paired method. For H, the paired reconstruction gave F = 16.80 against 16.84 printed. Across all three band offsets, both methods put the E4/E3 mean ratio between 0.606 and 0.608. These retrospective checks use one figure and do not establish performance on unseen figures. The E3 versus E4 bracket has two stars (P < 0.01). P = 0.0035 is the overall ANOVA. The pairwise procedure is unspecified.

The weaker E4 signal in the LRP4 dot blot limits generalization across receptors. A single binding condition does not determine affinity. In Chow the association assay used HEK293T cells, while the surface observations used human astrocytes. In the LRP1 study kinetic and equilibrium fits share the same data. In Asaro the uptake controls and later recycling experiment address different stages. None establishes that tighter binding caused impaired return in human brain cells.

## December 30, 2026 · H5 version 15

### 1. Who did the work

Team Maan selected the hypothesis. OpenAI Codex retrieved the supplementary measurements, read the labels and captions, and checked whether the plotted values justified a more precise interpretation.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo45_astrocyte_radial_contrast_20261230_170649.py](algo45_astrocyte_radial_contrast_20261230_170649.py), version 1. The program uses Python 3.14.0, PyMuPDF 1.28.0, Pillow 11.3.0, NumPy 2.3.4 and SciPy 1.17.1. It has fixed coordinates for the source images and no trained weights.

### 3. How papers were found

We searched for APOE4 and APOE3 with lysosomal proteolysis, lipid metabolism, cholesterol, ABCA1, astrocyte senescence and microglia. We checked [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39901180/references?format=json&pageSize=1000) and [citing papers](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39901180/citations?format=json&pageSize=1000) for PMIDs 39901180, 32632205, 37777962 and 42636814. Substitute the PMID in each link. We followed the cholesterol and senescence literature to the [Hugo et al. conference abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC13837580/). Its human astrocyte comparison specifically includes etoposide. The earlier [ABCA1 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11792374/) reports different experiments. We did not transfer its sample sizes to the abstract.

### 4. How to obtain the full text and reproduce the checks

Open [Lin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6023751/) and [TCW et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9340815/). Download the [Lin supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0896627318303805-mmc1.pdf) as `Lin-supp.pdf`, [Lin Fig. 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b271/6023751/95e862f9a2a6/nihms971235f3.jpg) as `lin3.jpg` and [TCW Fig. 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8165/9340815/e0d97c362625/nihms-1816616-f0006.jpg) as `tcw6.jpg`. Save the originals without resizing. The program checks the SHA-256 of the embedded image on supplement page 5 and both JPEGs.

```sh
python -m pip install PyMuPDF==1.28.0 Pillow==11.3.0 numpy==2.3.4 scipy==1.17.1
python algo45_astrocyte_radial_contrast_20261230_170649.py Lin-supp.pdf lin3.jpg tcw6.jpg radial.json
```

For quotation checks use the PMC text files for [Lin](https://pmc-oa-opendata.s3.amazonaws.com/PMC6023751.1/PMC6023751.1.txt), [TCW](https://pmc-oa-opendata.s3.amazonaws.com/PMC9340815.1/PMC9340815.1.txt) and [Hugo](https://pmc-oa-opendata.s3.amazonaws.com/PMC13837580.1/PMC13837580.1.txt). Append the text of pages 1 and 5 of the Lin supplement to the Lin manuscript for the S3 caption. The [Lin correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048952/) concerns Fig. 6A. The script for [quotation matching](algo19_quotation_alignment_20261224_132932.py), [workbook exporter](rebuild.mjs) and [release verifier](algo21_release_verification_20261224_132932.py) were unchanged.

### 5. What a human checked

No independent human check was recorded for the seven affected findings. Codex reviewed the five new and two revised quotations against the sources and checked group labels, comparison brackets and denominators.

### 6. Other decisions and limitations

In Lin S3B–D the baseline finds peaks of the distance from black pixels to the background. The alternative samples 48 directions around a potential marker, looking for transitions between radii of 8.5 and 11.8 pixels. The main setting requires transitions on at least 25% of the rays. We tested 20% and 30% as sensitivity checks. After seeing double detections at bar and error-cap intersections, we also tested an 18-pixel minimum spacing in place of 14 pixels.

The comparison used the caption counts for ten groups, including five measurements per group in S3D. Neither detector used counts as input. At the main setting the baseline and radial method each matched 5 of 10 groups. Mean absolute count error was 0.7 and 0.8 respectively. The exploratory spacing change matched 6 of 10 with mean absolute error 0.6. This retrospective comparison has no independent dot coordinates. Agreement on counts can hide missed and spurious detections. We used the caption counts and measured the bar outlines separately. The distance baseline matched all three S3D counts and its inferred means came within 0.04 of all three bar readings.

S3D shows intracellular Aβ42 with inhibitors divided by the level without them. The E3 ratio was about 3.29 and the two E4 ratios were 1.99 and 1.73. The two comparisons use the same E3 control and Dunnett thresholds. There were two independent cultures. Both edits came from one parental line derived from an unaffected 75-year-old donor. In S3B the medium cholesterol scale puts the two E4 groups near 230 and 222 relative to an E3 reference of 100. The cell counts in S3C have separate genotype controls. In the main figure the filipin axes start at 70 and 30,000. Clearance and uptake both fell, so differences in substrate delivery complicate the interpretation of lysosomal degradation.

For TCW Fig. 6H we retained the authors’ threefold estimate and N = 4. In Hugo et al. the abstract does not specify a functional assay, a sample count or a P value for the genotype contrast. The association between cholesterol and dysfunction after senescence induction leaves the direction of causation open.

## December 30, 2026 · H3 version 15

### 1. Who did the work

Team Maan selected the hypothesis. OpenAI Codex compared the cell lines listed in two studies, checked the source figures and revised the interpretation of the organoid measurements.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo46_organoid_ring_matching_20261230_201030.py](algo46_organoid_ring_matching_20261230_201030.py), version 1. The script uses fixed image coordinates, Python 3.14.0, NumPy 2.3.4, Pillow 11.3.0 and PyMuPDF 1.28.0. It compares ring detectors, including an adaptation of [algo45](algo45_astrocyte_radial_contrast_20261230_170649.py) for hollow markers. The last revision adds a check of cell line overlap. No trained weights are required.

### 3. How papers were found

Searches paired APOE3 and APOE4 with insoluble ApoE, oligomerization, self-association, endolysosomes, human astrocytes and cerebral organoids. For PMIDs 34453582, 34586832, 39419029 and 24675880 we checked [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34453582/references?format=json&pageSize=1000) and [citing records](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34453582/citations?format=json&pageSize=1000). Substitute each PMID into both paths. The primary comparison uses the studies by Zhao and colleagues from [2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8500881/) and [2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7608683/). The latter has an [axis correction](https://doi.org/10.1038/s41467-021-23081-4).

### 4. How to obtain the full text and reproduce the checks

Download these five originals in argument order. The script checks their SHA-256 hashes.

1. [Zhao 2021 PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC8500881.1/PMC8500881.1.pdf), saved as `org.pdf`.
2. [Tamboli Fig. 8 TIFF](https://journals.plos.org/plosone/article/figure/image?size=original&id=10.1371/journal.pone.0093120.g008), saved as `fig8.tif`.
3. [Tamboli Table S1](https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0093120.s007), saved as `table.pdf`.
4. [Zhao 2021 supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8500881.1/401_2021_2361_MOESM1_ESM.pdf), saved as `supp21.pdf`.
5. [Zhao 2020 supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/41467_2020_19264_MOESM1_ESM.pdf), saved as `supp20.pdf`. The same supplement is in the [Europe PMC archive](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7608683/supplementaryFiles).

```sh
python -m pip install PyMuPDF==1.28.0 Pillow==11.3.0 numpy==2.3.4
python algo46_organoid_ring_matching_20261230_201030.py org.pdf fig8.tif table.pdf supp21.pdf supp20.pdf rings.json
```

For the four quotations, use the [2021 text](https://pmc-oa-opendata.s3.amazonaws.com/PMC8500881.1/PMC8500881.1.txt) and [2020 text](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/PMC7608683.1.txt) with [algo19](algo19_quotation_alignment_20261224_132932.py). See the H3 version 13 checks for the 2020 [source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC7608683.1/41467_2020_19264_MOESM6_ESM.xlsx) and adjusted comparisons. The [exporter](rebuild.mjs) and [release verifier](algo21_release_verification_20261224_132932.py) were unchanged.

### 5. What a human checked

No independent human review was recorded. Codex read marker positions visually, checked the plotted significance symbols and compared the two supplementary tables. The reference positions are approximate readings of the same image used in the trial.

### 6. Other decisions and limitations

In Zhao 2021 Fig. 5b–d and f–h, all detectors used the caption count of five points per group, a 10-pixel minimum spacing and an initial radius of 5.5 pixels. A simple chromatic ring put 15 of 60 sorted vertical positions within two pixels of the visual readings. Subtracting the surrounding colour gave 54. Both green-channel contrast with colour masking and a 48-direction comparison with inner and outer neighbours gave 60. Their mean absolute errors were 0.47 and 0.43 pixels respectively. The paired rays also gave 60 at radii of 5 and 6 pixels. This last comparison was exploratory. These are retrospective checks on a single plot style. Sorted heights cannot verify point identities.

The two strongest methods agreed on the ApoE ratios at the main setting. With all 252 rank allocations for two groups of five, both reproduced five of six significance categories. In panel b one rank was ambiguous. A one-pixel uncertainty per point in panel h permits two-sided P values on either side of 0.05. We retained the published star. In panel d the result remained nonsignificant with two pixels of uncertainty. Dropping one line per group in each of 25 combinations gave mean ratios of 1.13–1.30 for insoluble ApoE and 0.71–0.88 for soluble ApoE. These ranges describe sensitivity to line selection.

All ten control line IDs, genotypes, sampling ages, sexes and cell sources match across the 2021 supplement on page 11 and the 2020 supplement on page 12. The assays used different extractions, normalization and organoid ages. Treat them as measurements on shared lines. Neither establishes where the insoluble protein accumulated.

We also checked [Tamboli et al.](https://doi.org/10.1371/journal.pone.0093120) Fig. 8B–C. Its caption lists 24 samples, while Table S1 lists 30 and fewer E3 homozygotes than the figure. These postmortem Alzheimer samples do not resolve the target compartment or the discrepancy in counts. We kept this comparison out of the evidence set.

## December 30, 2026 · H1 version 12

### 1. Who did the work

Team Maan selected the hypothesis. OpenAI Codex checked the neuronal acidity measurement, the authors’ indirect check using active cathepsin D, and the tracer controls in the astrocyte and fibroblast study.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo47_neuronal_ph_controls_20261230_234203.py](algo47_neuronal_ph_controls_20261230_234203.py), version 1. Python 3.14.0, PyMuPDF 1.28.0, NumPy 2.3.4, Pillow 11.3.0 and SciPy 1.17.1 were used. There are no trained weights.

### 3. How papers were found

Searches combined APOE3 and APOE4 with endosomal acidification, dextran, NHE6, SLC9A6, cortical neurons, microglia and human astrocytes. We followed [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/29946028/references?format=json&pageSize=1000) and [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/29946028/citations?format=json&pageSize=1000) for PMIDs 29946028, 42182449 and 42636814 by substituting each ID in these links. We also checked the [authors’ response on page 17](https://pmc-oa-opendata.s3.amazonaws.com/PMC10112969.1/joces-136-259875_review_history.pdf#page=17) to identify the control experiment in Somogyi et al. The final paper and figure legends determine the comparisons.

### 4. How to obtain the full text and reproduce the checks

Download the original [Figure 3 JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC10112969.1/joces-136-259875-g3.jpg) and [supplementary PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10112969.1/joces-136-259875-s1.pdf) with their original names. Run the command below. Both input hashes are checked.

```sh
python -m pip install PyMuPDF==1.28.0 Pillow==11.3.0 numpy==2.3.4 scipy==1.17.1
python algo47_neuronal_ph_controls_20261230_234203.py joces-136-259875-g3.jpg joces-136-259875-s1.pdf contrast.json
```

Read the [Somogyi text](https://pmc-oa-opendata.s3.amazonaws.com/PMC10112969.1/PMC10112969.1.txt) alongside Fig. 3C–D and Fig. S2F–I. For Prasad and Rao, use [Figs. 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/) and [appendix pages 2, 4, 8 and 9](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/470/S-EPMC6048470/Files/pnas.1801612115.sapp.pdf). For quotation matching, append pages 2, 4 and 9 from the appendix to the main text. [algo19](algo19_quotation_alignment_20261224_132932.py), [algo21](algo21_release_verification_20261224_132932.py) and the [exporter](rebuild.mjs) were unchanged.

### 5. What a human checked

No independent human review was recorded. Codex checked the figure labels, comparisons, sample units, author response and exact passages. It also checked the separate transferrin and dextran uptake controls against their captions.

### 6. Other decisions and limitations

The Fig. 3C JPEG uses the centre of the baseline for zero. The first implementation looked for a left tick there and stopped on a blank window. The revised calibration uses three left ticks and the baseline. We compared plotted mean strokes with three markers per genotype. Both gave E4/E3 around 1.026. Allowing a one-pixel shift in opposite directions gives about 0.99–1.06. Three plates per genotype each contributed two wells. The paper reports no significant difference. This fluorescence ratio cannot be converted to an absolute pH or assigned exclusively to early endosomes.

For Fig. S2G–I, the script measures the three vector markers and checks them against the plotted mean and SEM caps. It compares two-group tests with a four-group pooled analysis using the stated three biological replicates per group. We tested multipliers of one, three and six against three numerical P values printed for two panels. Using all six pairwise comparisons and pooled residual variance gave the correct star category three times with either measurement method. Mean absolute P error was 0.00037 from caps and 0.00023 from markers. The two-group calculation with the same multiplier gave 0.05161. These are retrospective checks of the same figures, with no independent replication.

The reported spot intensity comparisons concern E4 versus E2 and knockout. The reported area comparison concerns E4 versus E2. We left E4 versus E3 P unavailable. Active cathepsin D staining depends on several factors, including the amount of active enzyme. It cannot by itself determine endosomal acidity. The fibroblast pH comparison has one donor per genotype with different disease status.

## December 31, 2026 · H5 version 16

### 1. Who did the work

Team Maan selected H5. OpenAI Codex examined the full panel of six cholesterol-directed treatments in human astrocytes, including treatments with no evident rescue, and checked the second donor separately.

### 2. Model and version

OpenAI Codex (GPT-6) used [algo48_astrocyte_auc_reconciliation_20261231_140425.py](algo48_astrocyte_auc_reconciliation_20261231_140425.py), version 1. The script compares the inside edge of bar outlines with the adaptive contrast method from [algo15](algo15_h5_adaptive_bar_contrast_20261224_122810.py). It also integrates coloured time courses separately from the bars. It uses Python 3.14.0 with the packages below and has no trained weights.

### 3. How papers were found

Searches combined APOE3, APOE4, lysosomal function, proteolysis, cholesterol, lipid trafficking, microglia, neurons and astrocytes. We traced [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42636814/citations?format=json&pageSize=1000) and [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42636814/references?format=json&pageSize=1000) by substituting PMIDs 40457456, 40675218, 42182449, 42539043 and 42636814. The [neuronal proteome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13419530/) combined lysosomal and proteasomal inhibition without isolating a lipid mechanism. We returned to the [Mesentier-Louro study](https://doi.org/10.1016/j.stem.2026.08.001) because it directly tested multiple interventions in human astrocytes.

### 4. How to obtain the full text and reproduce the checks

Save the [published article PDF](https://img1.wsimg.com/blobby/go/e4f706db-f60f-4fdd-82ed-dad4cb163255/downloads/9d28d40c-16fa-4fd0-b7b4-1fbb4258fee7/Mesentier-Louro_2025.pdf?ver=1790698893141) as `journal.pdf`, the [earlier version](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839026.2/PMC11839026.2.pdf) as `preprint.pdf` and the [journal supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1934590926003024-mmc1.pdf) as `supplement.pdf`. The script checks the PDF hashes and native image dimensions.

```sh
python -m pip install PyMuPDF==1.28.0 Pillow==11.3.0 numpy==2.3.4
python algo48_astrocyte_auc_reconciliation_20261231_140425.py journal.pdf preprint.pdf supplement.pdf areas.json
```

Read journal pages 1468–1470 and the treatment section on PDF page 29. Check supplement pages 10–11. For matching quotations, combine the [journal manuscript text](https://pmc-oa-opendata.s3.amazonaws.com/PMC13528747.1/PMC13528747.1.txt) and text extracted from the supplement. The [quotation matcher](algo19_quotation_alignment_20261224_132932.py), [exporter](rebuild.mjs) and [release checks](algo21_release_verification_20261224_132932.py) were unchanged.

### 5. What a human checked

No independent human review was recorded. Codex read the axes, treatment labels, replicate units, statistical brackets and version differences. The comparison uses fixed locations specific to these figures. It has no independent raw measurements.

### 6. Other decisions and limitations

In Fig. 5B the four non-cyclodextrin arms had mean DQ-BSA areas about 82%, 72%, 31% and 33% of the shared APOE4 vehicle mean, in plot order. The paper groups these interventions in its description. We found no individual P values for them and no confirmation that each changed cholesterol in the tested cells. These are indirect tests of the input to H5. A numerical decrease alone cannot establish harm.

Fig. S5C reports a separate donor and a different fluorescence scale. The vehicle comparison there is about 58% of the APOE3 mean. The two-star bracket compares methyl-β-cyclodextrin with APOE4 vehicle. We used the journal P values throughout. The earlier version gives different P values, including a value for the second donor’s hydroxypropyl treatment that the journal does not report. Fig. S5D measures fluorescent staining, which can change with both acidity and organelle abundance. Its two treatment comparisons do not establish protein degradation.

The trial measured the eight areas in journal Fig. 5B and preprint Fig. 4C. Relative to the preprint reading by the same method, mean absolute percentage differences were 2.83% for adaptive contrast and 0.39% for inside edges. At 35%, 50% and 65% of the bar fill brightness, all four non-cyclodextrin ratios stayed below one. The same held after shifting the numerator and denominator by one pixel in opposite directions. The versions share the experiment.

An initial colour match missed purple diamonds under black error bars. Requiring red and blue to exceed green recovered more of these points. Trapezoids span the visible markers from hour 0 to 23 in Fig. 4C and 0 to 24 in S5C. Missing interior points use linear interpolation. The report includes both a flat extension and a zero-start sensitivity check when initial markers are hidden. We excluded four overlapping black traces from integration. For the eight coloured series, both methods agreed with seven integrated areas to within 5%. Adaptive contrast had lower mean absolute percentage difference here (2.27% versus 2.84%). The previous four main-panel estimates also agreed more closely with the integrated curves (1.30% versus 2.01%), while the new readings were closer to the visual preprint bar estimates (0.27% versus 1.21%). We used the journal bars for area estimates. The second donor’s hydroxypropyl curve varied from 44.3 to 50.4 million under the two assumptions. The bar gives about 46 million. All comparisons are retrospective.

## December 31, 2026 · H2 version 14

### 1. Who did the work

Team Maan used Codex to search the literature, check the assays and reconcile supplementary tables. The new comparison concerns total ARF6 protein in human neurons. Receptor recycling and ARF6 activation remain open questions in these samples.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the papers and wrote [algo49](algo49_arf6_normalization_audit_20261231_170319.py). The numerical checks use Python 3.14.0 and openpyxl 3.1.5. The script uses no model weights.

### 3. How papers were found

We searched separately for APOE3 versus APOE4 receptor recycling, ARF6 in brain cells, and proteomic studies of isogenic human neurons, astrocytes and microglia. We followed references and citations in Europe PMC for PMIDs 31641056, 40845853 and 40983680. To repeat the search, use [this citations request](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/31641056/citations?format=json&pageSize=1000), substitute each PMID and repeat with `references` in place of `citations`. The lists change over time. We looked for ARF6 under its protein accession P62330 even where it was absent from the main text. We excluded the lipid droplet fraction from [Supplementary Data 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC13582944/) because its abundance after loading does not resolve receptor return.

### 4. How to obtain the full text and reproduce the checks

Read the [neuronal preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13419530/) alongside Fig. 3A. Save [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13419530.1/media-4.xlsx) as `media-4.xlsx` without resaving it in Excel. The script checks the file digest.

```sh
python -m pip install openpyxl==3.1.5
python algo49_arf6_normalization_audit_20261231_170319.py media-4.xlsx output-directory
```

The script writes `normalization.json` and `excerpt.txt`. Use the latter to check the stored numbers in AW through BA of S3B row 2003. For comparison, [Table S2 of the earlier neuron study](https://doi.org/10.1038/s41467-026-80275-4) gives 22287.17 divided by 14621.22 in All_Quantifiable row 4854, consistent with the reported ratio of 1.5243. We used the existing table extraction procedure (algo27), quotation alignment (algo19), workbook exporter (`rebuild.mjs`) and release checks (algo21).

### 5. What a human checked

No independent human review was recorded for this revision. Codex checked the cell models, replicates, figure labels and text against the primary sources. In [Rawat et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6880458/), compare Fig. 1F with G for surface and total ABCA1. Fig. 1I reports P = 0.02 for ARF6. In Fig. 3, the caption and methods give different times for the knockdown blot. The CSF sample counts in G cannot establish n for D or E. In Fig. 5C the left pair gives total ABCA1 at about 0.97 times control, with no numerical P reported. The three stars apply to ARF6 on the right at about 0.54 times control. We estimated ratios from bar heights above zero.

### 6. Other decisions and limitations

The preprint used neurons derived from one donor with Alzheimer’s disease and an isogenic corrected comparator. Fig. 3A gives n = 6. Each genotype has three measurements in each of six differentiation blocks. For ARF6 the E4/E3 ratio was 1.1755 after housekeeping normalization (P = 0.070754, adjusted P = 0.246420). With batch correction alone it was 1.0071 (P = 0.859811). Omitting one matched block at a time gave ranges of 1.111–1.219 and 0.975–1.036 respectively. These are sensitivity checks on one experiment. Neither analysis establishes a genotype effect, and we cannot assume that the finding generalizes to donors without Alzheimer’s disease.

We tested whether an extracted protein row could be assigned to the wrong normalization. Keep original sheet labels whenever available. The baseline joined unique accessions, checked gene identity and used sample headers to check counts, means, log ratios, P ranges and significance flags. Algo49 also required agreement with S3C on log2 fold change and adjusted P within 0.000001. The code separately reproduced the Benjamini–Hochberg adjustments for all 7,126 S3A and 6,969 S3B rows within this tolerance.

Of 4,543 shared accessions, 3,590 had all measurements on both sheets. Both procedures accepted all 3,590 complete S3B records. After deliberate substitution with the same accession from S3A, the baseline accepted 3,545 incorrect assignments and the additional comparison accepted zero. Tightening tolerance to 0.00000001 retained 3,584 correct records and widening it to 0.0001 retained all 3,590. Across the full set only 3,806 S3B records passed at 0.000001. We did not infer missing measurements. This retrospective test uses synthetic substitutions and a reference table derived from the same study. It measures consistency within one supplement and offers no independent estimate of biological validity.

## January 1, 2027 · H4 version 15

### 1. Who did the work

Team Maan used Codex to compare measurements of ApoE binding to TREM2 and uptake in human microglia. The aim was to check whether an apparent isoform preference survived the assay controls. We retained conflicting results.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the articles and wrote [algo50](algo50_trem2_control_matching_20270101_035626.py). The numerical trial used Python 3.14.0, NumPy 2.3.4, Pillow 11.3.0 and openpyxl 3.1.5. No learned weights were used.

### 3. How papers were found

We searched for APOE3 and APOE4 with receptor affinity, dissociation, endosomal recycling, TREM2 binding and human microglial uptake. We checked recent molecular models against the requirement for an experimental comparison. We followed [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33097708/references?format=json&pageSize=1000) and [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33097708/citations?format=json&pageSize=1000) for PMIDs 33097708, 33090700 and 28320424 by substituting the PMID in each request. References 56 and 57 of [McQuade et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7584603/) led to two primary binding studies. [Yin et al.](https://pubmed.ncbi.nlm.nih.gov/27717139/) established a role for recycling of this receptor in microglia. They provide background only.

### 4. How to obtain the full text and reproduce the checks

Save each original file under the indicated name in a directory called `inputs`. The script checks the file hashes and uses native image coordinates.

| Article | Input |
| --- | --- |
| [Atagi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4646257/) | [Atagi1.jpg](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/070b/4646257/c6dfb1e8e803/zbc0481529800001.jpg) |
| [Bailey et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4646256/) | [Bailey4.jpg](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4216/4646256/1ee04c3f6166/zbc0481529780004.jpg) |
| [McQuade et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7584603/) | [mcq3.jpg](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2931/7584603/5e97871c12d9/41467_2020_19227_Fig3_HTML.jpg) and [McQ.xlsx](https://pmc-oa-opendata.s3.amazonaws.com/PMC7584603.1/41467_2020_19227_MOESM12_ESM.xlsx) |

```sh
python -m pip install numpy==2.3.4 Pillow==11.3.0 openpyxl==3.1.5
python algo50_trem2_control_matching_20270101_035626.py inputs output
```

Read `output/audit.json`. The script matches wells by label, reorders the eight groups in Fig. 3a to follow the plot, and calculates the mean for each group. Panels b through e are additional checks on digitization. We used the [corrected signs for R406](https://www.nature.com/articles/s41467-023-36930-1). The caption and source sheet disagree on the dose. We made no dose-specific inference. The release process also uses algo19, algo21 and `rebuild.mjs`.

### 5. What a human checked

No independent human verification was recorded. Codex inspected each new or revised comparison against the text, figure or table, including [Kober et al., Fig. 1B and N](https://pmc.ncbi.nlm.nih.gov/articles/PMC8026773/), [Jendresen et al., Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5360024/) and [Cooper et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8164048/).

### 6. Other decisions and limitations

**Reading the plots.** The baseline detects a bar top at half its local contrast, with an outline correction as in algo48. We also fitted a step with a dark border, integrating the fraction of each pixel covered and minimizing absolute residuals over a 0.05-pixel grid. Both use the same median profile on either side of each bar centre. The first pass misplaced the zero line in panel e and included a separate error cap in the Bailey marker. Revision 2 uses the visible tick positions and bar centres and selects the longest continuous band of marker colour. These adjustments followed inspection of the results, so the comparison is retrospective.

Across 24 McQuade bars the mean absolute percentage error against the authors’ well means was 1.53% with the contrast method and 0.69% with the fitted step. Respectively 22 and 24 estimates were within 5%. Shifting the profile left or right by one pixel left 24 or 23 fitted estimates within 5%. In panel a alone the mean errors were 1.80% and 0.73%. Source measurements take precedence over image estimates. These errors describe one figure and cannot establish accuracy for other papers.

**Binding controls.** In Atagi Fig. 1B, ApoE4/ApoE3 signal ratios were about 0.88 for recombinant protein and 0.93 for astrocyte-derived protein. The star spans two different preparations. In Bailey Fig. 4C the first dilution gave a ratio of about 1.8 with TREM2-Ig and about 1.5 with the control antiserum. Unequal coating could explain the apparent preference. Those image estimates lack independent well data. Kober’s longer soluble receptor gave similar affinities for the two isoforms, while the isolated Ig domain had a lower apparent Kd for E4.

**Microglial uptake.** In McQuade Fig. 3a the added ligand varied while the cells were APOE3/3. The caption and data give three wells per group, although the general methods describe four. For wild-type cells the E4/E3 ratio was 1.365 and varied from 1.192 to 1.606 when omitting one well per group in all nine combinations. The knockout ratio was 1.169, with neither ligand significantly above vehicle. We did not assign vehicle or genotype P values to the isoform comparison. These results do not establish that tighter binding slows receptor recycling.

## January 1, 2027 · H1 version 13 and neuronal protein checks

### 1. Who did the work

Team Maan used Codex to check how the measurements change between genotypes, which cells contributed data and how much precision the figures support. We kept baseline and challenged comparisons separate.

### 2. Model and version

OpenAI Codex (GPT-6) reviewed the sources and wrote [algo51](algo51_neuronal_batch_contrasts_20270101_140839.py) revision 1 and [algo52](algo52_microglia_ph_dispersion_20270101_173737.py) revision 2. Both trials used Python 3.14.0. The table checks used openpyxl 3.1.5. The figure checks used PyMuPDF 1.28.0, Pillow 11.3.0 and NumPy 2.3.4. Both are deterministic and use no trained weights.

### 3. How papers were found

We searched for APOE3 and APOE4 with human neurons, astrocytes, microglia, endosomal acidification, pH, NHE6, SLC9A6 and ApHID. We followed [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42182449/references?format=json&pageSize=1000) and [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42182449/citations?format=json&pageSize=1000) of PMIDs 42182449, 29946028 and 42636814 using the same paths with each identifier. Reference 54 in [Revanna et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13192593/) led to the [probe study](https://pubmed.ncbi.nlm.nih.gov/41092905/). The assay paper helps interpret the measurement. It does not supply an APOE genotype comparison. We also screened [work on NHE6 disruption](https://pubmed.ncbi.nlm.nih.gov/42098086/). We found no additional qualifying direct human endosomal pH comparison in this search.

### 4. How to obtain the full text and reproduce the checks

Download [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13419530.1/media-4.xlsx) from the [neuronal proteomics preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13419530/) as `media-4.xlsx`. Keep [algo49](algo49_arf6_normalization_audit_20261231_170319.py) next to algo51. Download the [microglia preprint PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC13192593.1/PMC13192593.1.pdf) as `PMC13192593.1.pdf`. Run from the repository root with the packages above.

```sh
python algo51_neuronal_batch_contrasts_20270101_140839.py media-4.xlsx table-check
python algo52_microglia_ph_dispersion_20270101_173737.py PMC13192593.1.pdf ph.json
```

Both scripts check the input SHA-256. For the neuronal trial inspect `table-check/contrasts.json` and `table-check/excerpts.txt`. Compare normalized S3B with S3C using protein accession, gene, log₂ fold change and adjusted P. Check intensities, counts, significance flags, ratios and means. Reconstruct the E4 minus E3 contrast within each differentiation D1 through D6 using the available log₂ measurements. Combine blocks with both groups present using weights n₃n₄/(n₃+n₄). This is the fixed effect estimate after accounting for differentiation. We also ran pooled and equal-block estimates without imputation.

Use PDF pages 19 and 28 for Figs. 3G and 7M. In `ph.json`, 3 and 4 denote APOE3/3 and APOE4/4. D denotes debris and B bafilomycin. Four tick centers determine a linear pH scale per panel. The script fits three overlapping circular markers per group with absolute pixel error, starting from visually identified locations. Nominal radii are 3.6 and 1.85 native pixels. Each center can move 1.5 pixels in each direction, with successive step sizes of 0.5, 0.25 and 0.125 pixels. Compare the resulting means and estimated SEMs with the horizontal lines and legible caps. The script includes the visual readings and the earlier mean-bar differences. Revision 2 adds a comparison across radii and reports the range across nine ways to omit one marker per group, allowing a further half-pixel displacement in opposite directions. Retain the earlier rounded change if a 10% smaller or larger radius changes the rounding. We used this rule after examining the first pass.

For the two indirect findings compare [Prasad and Rao Fig. 4C](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/#fig04) with [McHugh Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80275-4/MediaObjects/41467_2026_80275_MOESM4_ESM.xlsx). For the latter use All_Quantifiable, row 8718, columns A through AG. The earlier [table extractor](algo27_table_span_extraction_20261227_033621.py) preserves the stored cell values. Divide M by L, compare with Q and read P through T as a contiguous span. Check source passages with [algo19](algo19_quotation_alignment_20261224_132932.py) and verify the export from [rebuild.mjs](rebuild.mjs) with [algo21](algo21_release_verification_20261224_132932.py). Keep workbook inputs and article copies local.

### 5. What a human checked

No independent human review of these estimates is claimed. Codex checked the plots, legends, methods and table headings. The visual reference readings and fitted markers use the same figures. There are no independent raw well measurements in this comparison.

### 6. Other decisions and limitations

**Neuronal proteins.** At a tolerance of 0.000001, the weighted estimate matched all 1,633 incomplete S3B rows against 49 pooled and 32 equal-weight matches. All three matched 5,336 complete rows. The corresponding incomplete S3A counts were 1,741, 46 and 19. With the cross-sheet checks, 4,543 of 4,543 entries matched, up from 3,806 using algo49. Both pipelines rejected all 4,543 wrong-normalization controls and 216 within-gene accession swaps. Tightening the cross-sheet tolerance to 0.00000001 reduced matches to 4,536 and 3,799. These are retrospective checks of author tables and synthetic errors. Neither Q92581-2 nor Q92581-3 differed significantly by genotype. Their abundance provides no measurement of compartmental pH. We kept this extra dataset as a verification check only.

**Indirect observations.** Prasad and Rao reported roughly 45% lower NHE6 protein in mouse astrocytes carrying human APOE4 (P = 0.0009, n = 4). McHugh's human neurons showed a small increase of 1.88% (P = 0.2703, q = 0.2313). The latter table lists 24 ratios and four unique peptides. The culture count is six per genotype. Different species and cell types limit comparison. Neither abundance result measures exchanger activity.

**Microglial pH.** Compared with the visual references, mean absolute error decreased from 0.00183 pH units for the initial marker positions to 0.00070 after fitting across ten means. Both approaches were within 0.005 for all ten. Across eight readable cap pairs, estimated SEM gave a mean absolute error of 0.00028 compared with 0.00032 at the initial positions and 0.00976 for fitted SD. The other two cap pairs were obscured. Pixel fitting and the visual references share the same source, so these numbers measure agreement within a figure. No P values were calculated from pixels.

The figures report three wells per group, with nine frames per well in 3G and 25 in 7M. The pH sensor and reference channel cover late endosomes and lysosomes together. The fixed-cell pH 5.0 calibration wells are separate. After debris exposure, the approximate E4 minus E3 difference remained positive across the sensitivity checks in both lines (KOLF2.1J +0.035 to +0.119 and UCI5 +0.152 to +0.182 pH units). The UCI5 baseline range crossed zero. These ranges describe sensitivity to image reading and marker omission. They are not confidence intervals. The text describes the KOLF2.1J baseline comparison as nonsignificant. There is no baseline genotype bracket in 7M. For the APOE4/4 bafilomycin control in 3G all three fits gave about +0.27 after rounding, versus the earlier +0.26 from mean bars. Changes use unrounded group estimates. We retained the original P bounds and classification of the pooled pH measurements as indirect evidence.

## January 1, 2027 · Verification of reported P and q values

### 1. Who did the work

Team Maan used Codex to check whether a transcription error affecting significance alone could escape the earlier protein ratio checks.

### 2. Model and version

OpenAI Codex (GPT-6) wrote [algo53](algo53_proteomic_rank_consistency_20270101_235326.py) revision 1. The deterministic trial used Python 3.14.0 and openpyxl 3.1.5.

### 3. How papers were found

We selected the [McHugh study](https://doi.org/10.1038/s41467-026-80275-4) from the existing neuronal evidence because the authors provide the original P and q columns for every protein group. This test covers one table.

### 4. How to obtain the full text and reproduce the checks

Download [Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80275-4/MediaObjects/41467_2026_80275_MOESM4_ESM.xlsx) as `h2v6-new-2026-S2.xlsx`. Run the command below in that directory with the script.

```sh
python algo53_proteomic_rank_consistency_20270101_235326.py h2v6-new-2026-S2.xlsx rank.json
```

The script reproduces the [algo08](algo08_h1_isoform_cycle_check_20261224_122810.py) cycle check at relative tolerance 0.00001. Within the APOE4 / APOE3 comparison, remove the test row and find the nearest strictly lower and higher P values. Check whether the reported q lies between their q values, allowing 0 and 1 as outer limits. Repeat with P alone, q alone and both together taken from the next protein in worksheet order, wrapping to the first protein at the end. Also interchange P and q within each row. Exclude unchanged controls.

### 5. What a human checked

No independent human labels were collected. Source rows were presumed intact. Codex checked the protein and column identifiers and the stored values at the two focal rows.

### 6. Other decisions and limitations

Both methods accepted all 4,270 source records. The cycle check accepted all synthetic changes to P and q. At absolute tolerance 10⁻¹², adding the order check detected all 4,270 P-only and 4,270 q-only shifts and 4,255 of 4,269 within-row interchanges. At 10⁻⁵, four shifts of each individual column and 89 interchanges passed. Both methods missed every joint shift, which preserves a plausible pair. This limits use of the check to flagging individual fields for review. Its ordering assumption must be checked for other tables and adjustment procedures. The check supports retaining the values reported for NHE6 and ARF6. It cannot recover a missing P value or verify the statistical model that generated it. No workbook change was warranted.

## January 2, 2027 · Checking the reported multiple-testing adjustment

### 1. Who did the work

Team Maan used Codex to investigate whether the published protein table alone could reproduce its adjusted probabilities well enough to flag small transcription errors.

### 2. Model and version

OpenAI Codex (GPT-6) wrote [algo54](algo54_proteomic_qvalue_calibration_20270102_000050.py) revision 1. The numerical check used Python 3.14.0, openpyxl 3.1.5 and NumPy 2.3.4.

### 3. How papers were found

We returned to [McHugh et al.](https://www.nature.com/articles/s41467-026-80275-4.pdf#page=17) because two indirect findings use the same proteomics table. The DIA methods on page 17 of the article-in-press PDF identify a paired t test and Storey correction. Figure 3 specifies six cultures per group. We followed reference 90 to the [Storey method](https://doi.org/10.1111/1467-9868.00346) and consulted the [reference implementation](https://github.com/StoreyLab/qvalue/blob/master/R/qvalue.R) for the reverse cumulative minimum.

### 4. How to obtain the full text and reproduce the checks

Download [Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80275-4/MediaObjects/41467_2026_80275_MOESM4_ESM.xlsx) as `h2v6-new-2026-S2.xlsx`. The script checks its SHA-256.

```sh
python algo54_proteomic_qvalue_calibration_20270102_000050.py h2v6-new-2026-S2.xlsx adjusted.json
```

We retained all reported P values and split the 4,270 protein groups by the first byte of SHA-256 of each group identifier. Values below 128 went into calibration except that Q92581 and P62330 always went into evaluation. The split was identical across three contrasts. For sorted P values we took the reverse cumulative minimum of P times list size divided by rank. We fitted a scale in [0, 1] using the median ratio of reported q to positive unscaled values in 2,106 calibration groups. We compared an unscaled estimate, one pooled list, separate lists with a shared scale and separate lists with individual scales. This empirical approximation does not reconstruct Spectronaut's internal adjustment.

### 5. What a human checked

No independent human review or external validation was performed. The held-out q values came from the same author table. The corresponding P values remained in the ranking.

### 6. Other decisions and limitations

Separate scales yielded the smallest mean absolute error across 6,492 held-out values (0.00738 compared with 0.01249 using a shared scale). They still disagreed with 29 decisions at q below 0.05. For APOE4 versus APOE3, only 86 of 2,164 original values matched within 0.000001. The [neighbor check](algo53_proteomic_rank_consistency_20270101_235326.py) retained all 2,164 originals at 10⁻¹² tolerance. It missed 717 synthetic increases of 0.0001, four substitutions from another contrast and zero next-row shifts. The fitted method rejected all increases but also rejected most originals, so we ruled it out as a replacement.

For NHE6 and ARF6 the approximate q values were 0.23781 and 0.16272. We retained the reported 0.23133 and 0.16144. Neither is significant under the authors' criteria. The table does not establish what full set of tests and software settings would reproduce these adjustments. We neither revised the paper's probabilities nor treated total protein abundance as evidence of endosomal pH or receptor return.

## January 2, 2027 · H5 version 17, controls for lysosomal proteolysis

### 1. Who did the work

Team Maan used Codex to check whether changes in lysosomal marker abundance could account for reduced proteolysis in human APOE4/4 astrocytes. We examined a dextran-normalized assay and the corresponding inhibition controls in each genotype.

### 2. Model and version

OpenAI Codex (GPT-6) wrote [algo55](algo55_astrocyte_control_tracking_20270102_150534.py) revision 2. The analysis used Python 3.14.0, PyMuPDF 1.28.0, Pillow 11.3.0 and NumPy 2.3.4. It uses fixed image geometry and dynamic programming without trained weights.

### 3. How papers were found

We searched for APOE4 and APOE3 with cholesterol, lipid loading, proteolysis, cyclodextrin, lysosomal rescue, DQ-BSA and human glia. We screened [references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42636814/references?format=json&pageSize=1000) and [citations](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/42636814/citations?format=json&pageSize=1000) of the primary astrocyte paper. A [co-culture study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13003211/) measured responses to inhibition of cholesterol export. [Microglial protein changes](https://pmc.ncbi.nlm.nih.gov/articles/PMC13655218/) also warranted review. We found no additional direct functional rescue measurement in those reports that justified adding a paper.

### 4. How to obtain the full text and reproduce the checks

Consult the [journal article](https://doi.org/10.1016/j.stem.2026.08.001), [open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13528747/) and [published supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1934590926003024-mmc1.pdf). Save the supplement as `supplement.pdf`. Place [algo48](algo48_astrocyte_auc_reconciliation_20261231_140425.py) next to algo55. Run the following command.

```sh
python algo55_astrocyte_control_tracking_20270102_150534.py supplement.pdf controls.json
```

The script verifies the PDF digest and extracts the native image on page 8. In S4E, filled circles and squares denote untreated cells. Hollow symbols denote bafilomycin controls. The script compares the earlier colour-centroid method on the two coloured traces with marker templates on all four. For each hour it scores pixels inside, around and just outside the outline. The linked variant finds the highest scoring sequence, rewarding ink along connecting segments and penalizing displacement by 0.012 per vertical pixel. We tested half and 1.5 times the link weight and a one-pixel shift in each horizontal direction. We integrated the 13 visible points with hourly trapezoids and compared the estimates with the separately plotted areas under the curve (AUCs).

Revision 1 mistook lower error caps inside the bars for the bar tops. Revision 2 requires a nearly black horizontal span across 21 pixels for at least four consecutive rows. Thresholds of 8, 12 and 18 on a 0–255 grayscale agreed. Bar centers in the S4E crop were at rows 109, 163, 242 and 217. For S4D read the two pairs separately against the scale from 0 to 1.5. For Fig. 5D use the main paper, page 1469. Keep each treatment paired with the vehicle in the same donor panel. We used the existing [quotation check](algo19_quotation_alignment_20261224_132932.py), [exporter](rebuild.mjs) and [row verification](algo21_release_verification_20261224_132932.py).

### 5. What a human checked

No independent human review is claimed. Codex checked both figures, the control labels, sample counts and statistical comparisons against the captions and Results. Curves and bars are two presentations of the same experiment. The benchmark is retrospective.

### 6. Other decisions and limitations

Across four traces, linking reduced mean absolute percentage disagreement with plotted AUCs from 4.98% to 4.50%. Both methods were within 5% on only two traces. For the untreated pair, colour centroids alone performed slightly better (2.39% vs 2.45%). The linked method could follow the hollow markers even where their black edges overlapped. The time axis stops at 12 h while the caption specifies 24 h. We used the displayed AUC bars for effect estimates and did not extrapolate.

In S4E the treated-to-untreated AUC ratios were approximately 0.22 for APOE3/3 and 0.54 for APOE4/4. The paper reports P below 0.0001 and P = 0.0174, respectively. These tests compare inhibition within each genotype. They do not test a difference in the degree of inhibition between genotypes. LAMP1 staining in S4D varied between the two donor pairs. Protein abundance cannot determine lysosome number or proteolytic function by itself. Fig. 5D provides no separate significance label for the hydroxypropyl compound versus APOE4/4 vehicle. We kept that comparison separate from donor 3 in S5D. None of these controls establishes lipid mediation on its own.

## January 2, 2027 · Does naming the aggregating protein improve H3 retrieval?

### 1. Who did the work

Team Maan used OpenAI Codex for retrieval, code, paper checks and reporting. This trial did not change the H3 workbook.

### 2. Model and version

[algo56](algo56_aggregation_subject_reranking_20270102_222147.py), revision 2, uses the [MedCPT cross-encoder](https://pmc.ncbi.nlm.nih.gov/articles/PMC12478430/) with the existing algo01, algo17 and algo23 modules. The run used Codex (GPT-6), Python 3.14.0, PyTorch 2.9.0 CPU with four threads, and Transformers 4.57.1. No fine-tuning was performed.

### 3. How papers were found

Two Europe PMC searches combined the ApoE terms in algo17 with endosomal aggregation or protein self-association terms through December 24, 2026. The cached pages had 47 and 87 records. Merging by DOI, with identifier as fallback, left 129 records, one without an abstract. We scored the full pool with the general H3 question and its human iPSC version. The hybrid combines both model ranks, biological features and the original search ranks with weights 2, 2, 1 and 1, respectively, and reciprocal rank offset 20. The original search fusion uses offset 60.

A sentence rule gives four points for a direct match between ApoE and an assembly term, one for proximity within 36 characters and one for a compartment or acidity cue. It deducts two for a competing cargo such as tau without a direct match. The best nonnegative score multiplies the hybrid by one plus 0.20 times that score. Sensitivity runs use 0.10 and 0.40. These rules can still mistake a proposed mechanism for a measurement.

Separate searches covered fluorescence lifetime imaging, endosomal pH, lipidation, microglia and organoids. Citation tracing followed references and citing articles for PMIDs 28684412, 31641056, 34982109, 39419029 and 39532095. The December 29 snapshot yielded 696 distinct nonempty titles and 30 title matches for screening.

### 4. How to obtain the full text and reproduce the checks

From the repository root, install the versions above and download [ncbi/MedCPT-Cross-Encoder at revision 71caf65](https://huggingface.co/ncbi/MedCPT-Cross-Encoder/tree/71caf65d4927987813984f54c284405a13fcca49) into `.mec-work/medcpt-71caf65`. Use a fresh output directory for a new search. Existing input pages are reused.

```sh
python algo56_aggregation_subject_reranking_20270102_222147.py fetch analysis-output
python algo56_aggregation_subject_reranking_20270102_222147.py rank analysis-output
python algo56_aggregation_subject_reranking_20270102_222147.py trace analysis-output/citations
```

Inspect `ranking.json` for input hashes, queries, individual ranks and metrics, and `citations/trace.json` for the title screen. Europe PMC coverage and ordering change. The citation pass takes up to 1,000 records per seed and direction and reports returned and available counts. Follow the DOI or PubMed links to the primary papers. In [Zhao et al., Figs. 6 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5621659/) receptor localization and whole mouse cortex detergent insolubility came from different assays. [Kaji et al., Figs. 3 and 4](https://doi.org/10.1016/j.immuni.2024.09.014) distinguish cell-free aggregation and microglial observations. The [structural proteomics study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13718710/) measured purified protein.

### 5. What a human checked

No independent human adjudication is claimed. Codex checked the identity of the measured protein, species, material, comparison and compartment for selected leads. The [split-luciferase preprint](https://doi.org/10.64898/2026.05.09.26352797) appeared as PPR1264900 and PMID 42180376. Revision 2 matched all reference DOIs alongside PMIDs and recalculated the metrics from unchanged rankings. This restored one missed reference.

### 6. Other decisions and limitations

Ten of the 14 previously identified papers appeared in this pool. The reference set includes indirect evidence. Average precision (AP) uses only the ten retrieved references in its denominator. The counts below measure overlap with this incomplete retrospective set. They cannot establish clinical relevance, causal strength or competition performance.

| Ranking | Top 5 | Top 10 | Top 20 | AP in pool |
|---|---:|---:|---:|---:|
| Original search fusion | 2 | 2 | 4 | 0.286 |
| Biological features | 1 | 3 | 4 | 0.300 |
| General MedCPT | 3 | 3 | 7 | 0.424 |
| Human-cell MedCPT | 2 | 4 | 9 | 0.531 |
| Hybrid | 3 | 3 | 8 | 0.498 |
| Protein rule 0.10 | 2 | 5 | 7 | 0.466 |
| Protein rule 0.20 | 2 | 3 | 6 | 0.404 |
| Protein rule 0.40 | 2 | 3 | 5 | 0.365 |

The human-cell query retained the most references at depth 20. The protein rule at 0.10 brought one more reference into the first ten but lost two by depth 20. We retained the human-cell query for broader screening. None of the newly checked leads established increased ApoE4 aggregation relative to ApoE3 inside endolysosomes of non-aged, non-Alzheimer human brain cells.

## January 2, 2027 · Finding H3 studies through citations

### 1. Who did the work

Team Maan used Codex for a separate study of citation-based retrieval and to check selected experimental systems.

### 2. Model and version

[algo57](algo57_citation_neighborhood_search_20270102_223313.py), revision 2, uses the same two MedCPT queries, model revision and software versions as algo56. Codex (GPT-6) wrote and ran the code. Only titles entered the ranking model for this test.

### 3. How papers were found

The five papers listed in the preceding citation screen served as starting points. Each search went one step backward and forward in Europe PMC. We excluded the seed IDs before scoring, grouped title-bearing records by identifier and kept their links to each seed. This produced 696 records. The baseline combines BM25 (k1 = 1.2, b = 0.75) with each of the two MedCPT rankings using equal weights and reciprocal rank offset 20.

In the new approach, each starting paper distributes an equal share of the total weight evenly across its neighbors. A paper connected to several small reference lists can therefore receive more weight. We multiply its baseline score by `1 + log(1 + N * weight) / 2`, where N is the number of records. Ties are resolved by identifier. The evaluation uses previously known PubMed IDs after ranking.

### 4. How to obtain the full text and reproduce the checks

Use the repository root and the model setup in algo56. This command downloads the ten public citation pages or reuses the copies already in the indicated directory. It writes the ranked titles, input hashes, scores and both evaluation variants to the output file.

```sh
python algo57_citation_neighborhood_search_20270102_223313.py analysis-output/citations citation-ranking.json
```

Follow the PubMed or Europe PMC identifiers for the primary articles. For example, [Xu et al.](https://pubmed.ncbi.nlm.nih.gov/15054100/) used a split-label control to attribute the fluorescence signal to interaction within one ApoE molecule. [Human microglia exposed to differently lipidated ApoE](https://pmc.ncbi.nlm.nih.gov/articles/PMC13655218/) showed lipid droplet and metabolic changes. [Measurements of proximity to amyloid in Alzheimer brain](https://pmc.ncbi.nlm.nih.gov/articles/PMC13251902/) address a different analyte and disease setting. None establishes H3 in the required cells.

### 5. What a human checked

No independent human labels were obtained. Codex inspected title duplicates and checked selected leads against primary reports. Revision 2 paired a preprint and a PubMed record only when exactly one of each shared a title after case folding and removing non-alphanumeric characters. It kept their higher score for each method and evaluated using the PubMed identifier. This grouped 14 pairs into single screening items, leaving 682 items. Different versions with changed titles may still be counted separately.

### 6. Other decisions and limitations

Five known non-seed papers were in this pool, including [PMID 41103078](https://pubmed.ncbi.nlm.nih.gov/41103078/) and [PMID 37290814](https://pubmed.ncbi.nlm.nih.gov/37290814/) which were absent from the two earlier text searches. All five were already represented in H3. Before grouping, fusion and citation-weighted fusion had within-pool AP of 0.1073 and 0.1094. After grouping, the respective values were 0.1096 and 0.1119. General MedCPT alone reached 0.0805, BM25 0.0817 and the human-cell query 0.0571. Both fusion methods found one of the five in the first 20 and three in the first 50. The citation weight moved PMID 31058310 up to rank 41 and PMID 37290814 down to 53. The small retrospective sample and unchanged counts give insufficient reason to prefer the new ranking. We kept citation searching as a separate source of leads and retained H3 unchanged.

## January 2, 2027 · Human astrocyte LDLR expression and ApoE localization

### 1. Who did the work

Team Maan used OpenAI Codex to check two indirect H2 findings and the corresponding controls. The goal was to distinguish receptor levels at the cell surface, the amount of internalized ligand, its localization and the expression of the receptor gene.

### 2. Model and version

Codex (GPT-6) used [algo58](algo58_ldlr_marker_reconstruction_20270102_230105.py) revision 1. The run used Python 3.14.0, NumPy 2.3.4, Pillow 11.3.0 and PyMuPDF 1.28.0. The algorithm estimates symbol centers from the published plots. It uses no fitted model or training data.

### 3. How papers were found

We searched for APOE3 and APOE4 with LDLR recycling, surface return, ARF6, trafficking, endosomal retention and human astrocytes. Citation checks included the December 29 Europe PMC snapshot for [Guo et al.](https://pubmed.ncbi.nlm.nih.gov/39532095/) with 81 references and 91 citing records. The earlier [neuronal surface assays](https://pmc.ncbi.nlm.nih.gov/articles/PMC2900641/) and [recycling blockade study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6261251/) remain distinct experiments. This update uses Guo's existing study and adds no paper to the list.

### 4. How to obtain the full text and reproduce the checks

Use [Guo et al., Results, Fig. 2 and statistical methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11724755/), the [full Figure 2 JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ba5d/11724755/612f653ab941/nihms-2034721-f0003.jpg) at 1436 × 1800 and [supplement page 2](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/755/S-EPMC11724755/Files/NIHMS2034721-supplement-1.pdf#page=2). Save the two image inputs as shown below. A complete PDF has seven pages. No article files are distributed here.

```sh
python algo58_ldlr_marker_reconstruction_20270102_230105.py Figure2.jpg NIHMS2034721-supplement-1.pdf results.json
```

The expected SHA-256 values are `23479141c060b8c5ea4a4ad94dc752d09e808063a6a16acd671eb4dcc5eb605c` for the JPEG and `9da4121909e19ba2587ad03fbcf05ec8401f8b30e45b8c3b8abe77b982685e67` for the PDF. The script renders PDF page 2 at 2020 pixels wide. The panel table records the axis ticks, color groups, search windows and marker radii. Each group contains three visible points. A circular filter subtracts 0.7 times the mean color signal in a surrounding ring from the center disk mean. Suppression within 1.62 radii prevents repeat picks. A local color centroid refines each point. The baseline uses the entire colored region, including the error bars. We varied radii by ±10% and tested color thresholds 12, 18 and 24.

For an authorized local workbook use the existing algo19 source checks, rebuild.mjs and algo21 verification. The H2 changes affect P4 only. Update the surface and uptake comparisons in F1 and F2, then add the directional overlap and transcript controls in F3 and F4. Use the original paper identifier and preserve all other rows. Keep the full commit hash in Method B5. The official validator is separate.

### 5. What a human checked

No independent human review is claimed. Codex checked marker positions, units, group labels, comparison brackets and the direction of the two overlap measures. The authors' printed coefficients served as reference values for one panel. This is a retrospective check against the same paper. The plots do not give individual-level raw measurements.

### 6. Other decisions and limitations

| Readout | ApoE3 | ApoE4 | Interpretation |
|---|---:|---:|---|
| Surface LDLR, Fig. 2D | ~0.94 | ~0.94 | Similar means. The indicated significance comparisons involve ApoE2. |
| Internalized ApoE, Fig. 2I left | ~1.25 | ~2.24 | E4/E3 about 1.79. One star for the Sidak comparison, P below 0.05. |
| LAMP1 signal overlapping ApoE, Fig. 2I right | 0.410 | 0.497 | Printed coefficients. No E3 versus E4 P value supplied. |
| ApoE signal overlapping LAMP1, Results | 0.903 | 0.900 | The denominator is reversed. |
| LDLR transcript, Fig. S2C left | ~1.71 | ~1.41 | Both above the no-ApoE reference of about 1. No pairwise P supplied. |

For the three printed means in Fig. 2I right, the mean absolute error was 0.00167 for the color centroid and 0.00097 for the circular filter. The estimated standard errors differed from the three printed standard errors by 0.00081 on average. The nine settings gave approximate E4/E3 ranges of 1.000–1.009 for surface LDLR, 1.7898–1.7902 for intracellular ApoE, and 0.822–0.824 for LDLR transcript. These ranges describe sensitivity to image settings only. The printed overlap coefficients take precedence over digitized values. Greater ligand accumulation can accompany similar surface receptor staining. Uptake, clearance and receptor expression remain alternative explanations. The assays do not establish an ARF6-dependent rate of return to the surface.
