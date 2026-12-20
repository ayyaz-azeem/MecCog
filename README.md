# Team Maan — MecCog Step 1

## H1 evidence review

This workbook records findings on whether human APOE4 is associated with lower endosomal pH than APOE3 in brain-cell models. The exact hypothesis is in `Submission!A2`.

## 1. Who did the work

The team lead selected H1, started the official workbook, and entered the first paper and its initial finding description. OpenAI Codex coordinated the literature search, checked primary sources, and completed the workbook. Separate Codex agents checked the starter paper, searched for independent results, and tested the official validator.

For H3, one Codex agent extracted the original findings. For the fifth version, a second agent checked the Guo paper and a third searched for independent isoform comparisons. The coordinator read the primary graph, checked the comparison against the caption and statistical key, selected the evidence, and updated the workbook. The team lead directed the work. No independent human review of the new H3 finding has been recorded.

For H2, the coordinator worked with the original extraction agent and, for the fifth version, three further Codex agents. They checked the Rawat figures, searched for independent receptor studies, and recovered the Narayan supplement, respectively. The coordinator checked the figures and captions, selected the comparisons, and assembled the workbook. The team lead directed the work. Human review of these extracted values remains pending.

For H4, the coordinator extracted the original evidence and assembled version six. Three additional Codex agents searched for independent receptor binding studies, checked human cell data and reviewed the Zhao supplement, respectively. The team lead directed the work. No independent human review of the new results has been recorded.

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

We ran separate searches for the hypothesis wording, for assays and cell models, and for complementary receptors or cell types. We traced references from relevant reviews to primary papers and deduplicated search results by title and paper identity. In H2 the query variants targeted ARF6, ABCA1, transferrin, ApoER2, insulin receptor, and biotin pulse-chase. In H5 they targeted lysosomal cholesterol, cyclodextrin rescue, DQ-BSA, and microglial degradation. We used reciprocal rank fusion to combine the H2 search and citation results. It ranked the two added H2 papers third and seventh. For H5 we screened the microglia query results and also inspected the reranked results. Code for the ranking pilot is in `retrieval_pilot.py`.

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

We compared four new configurations on 50 deduplicated title-and-excerpt candidates from the existing pilot, split into 21 H2 and 29 H5 documents. The table counts known relevant papers recovered at five and ten ranks. H2 contained four of five known positive papers and H5 contained five of five. Unlabeled papers were unjudged. This is a retrospective test in a fixed candidate pool. The script records the input digest, scoring configurations, and per-hypothesis rankings. [Trial code](daily_rank_trial.py) · [NCBI MedCPT](https://huggingface.co/ncbi/MedCPT-Cross-Encoder)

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

We ran three-query MedCPT reciprocal rank fusion on a fresh pool of 26 papers drawn from searches about APOE4, lysosomal proteolysis, cholesterol traffic, and lipid-mobilization rescue, along with citation neighbors. The run used the same NCBI model revision `71caf65d4927987813984f54c284405a13fcca49`, three ranked query lists, and a rank constant of 60. The input SHA-256 was `476ca9cf69b279b4066e34e8b6dc1957530cbd365682742c5e20ba9830b4eccc`. Three-query MedCPT recovered four of five already-known H5 papers in its top ten, compared with three for single-query MedCPT and five for search-list fusion on this pool. The lists prioritized source review and were evaluated against already-known papers with incomplete labels. [Ranking code](daily_rank_trial.py)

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

We compared four ways to combine the saved top-ten lists from public search, single-query MedCPT, and three-query MedCPT. We used the December 17 results for the 21-paper H2 pool, the 29-paper H5 pilot, and the newer 26-paper H5 pool. The fixed model revision was `71caf65d4927987813984f54c284405a13fcca49`. Weighted reciprocal rank fusion used weights 2:1:1 and rank constant 10. Borda awarded ten points for rank one down to one point for rank ten. Median rank assigned 11 to an absent paper. Pairwise Copeland scored majority wins minus losses across the three lists. All trials used the same saved rankings without tuning on the known-paper labels. [Code](rank_fusion_trial.py) · [Reciprocal Rank Fusion reference](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)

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

We searched for ApoE isoforms, lysosomal proteolysis, cholesterol esters, lipid peroxidation, and cathepsin activity. We also traced primary sources on cholesterol retention and neuronal cargo handling. We tested four ranking methods on overlapping public-paper snapshots of 29 and 26 candidates. Each snapshot contained five known relevant papers. Other papers were unjudged. The table reports known papers recovered in the first five and ten results. These retrospective counts measure screening performance. The earlier MedCPT comparisons used NCBI revision `71caf65d4927987813984f54c284405a13fcca49`. The four new methods are deterministic and use no model weights. [Trial code](h5_rank_trial.py)

| Method | 29-paper pool at 5 / 10 | 26-paper pool at 5 / 10 |
| --- | --- | --- |
| BM25F | 2 / 3 | 0 / 2 |
| Evidence-facet coverage | 2 / 4 | 3 / 5 |
| Lexical maximal marginal relevance | 2 / 4 | 3 / 4 |
| Query-seeded lexical PageRank | 1 / 3 | 3 / 4 |
| Prior weighted rank fusion | 3 / 4 | 3 / 5 |
| Prior public-search rank fusion | 1 / 3 | 4 / 5 |

Evidence-facet coverage was the strongest new method at ten results across these pools. It combines a public-search reciprocal rank prior (0.30), coverage of five evidence facets (0.55), and joint coverage of human brain-cell, lipid, and functional terms (0.15). Applied to a separate 12-paper shortlist of manually summarized titles and excerpts, it ranked Guo and Tcw third and fourth, the highest-ranked papers absent from H5 v4. The shortlist was assembled from assay searches and citation tracing before reranking. No relevance labels were supplied for this run. To reproduce the screening method, pass an H5 JSON record containing `query` and `documents` to `python h5_rank_trial.py --fresh-input h5-pool.json --output h5-rankings.json`. Each document contains `title`, `snippet`, `url`, and per-channel one-based `ranks`. The shortlist input SHA-256 was `2bb4b6b3d5612a7fdafabc020a16c4d9e904659bae831d08870f22abb698d01a`.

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

