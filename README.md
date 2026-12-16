# Team Maan — MecCog Step 1, H1

This workbook records findings on whether human APOE4 is associated with lower endosomal pH than APOE3 in brain-cell models. The exact hypothesis is in `Submission!A2`.

## 1. Who did the work

The team lead selected H1, started the official workbook, and entered the first paper and its initial finding description. OpenAI Codex coordinated the literature search, checked primary sources, and completed the workbook. Separate Codex agents checked the starter paper, searched for independent results, and tested the official validator.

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

Prasad and Rao's main Results report lower endosomal pH in patient fibroblasts and cite Supplementary Figure S2E. The comparison involves different donors and a peripheral cell model. The workbook includes the direction reported in the main text and records that numerical values from the supplement could not be checked. Studies measuring only lysosomal pH or mixed-compartment LysoTracker intensity were reviewed for scope. [Prasad and Rao, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/) · [LysoTracker study](https://pubmed.ncbi.nlm.nih.gov/40675218/) · [Lysosomal pH study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10112969/)

## Code and prompts

The procedure was to locate a primary panel, trace its numerical values to text or legend, record the exact comparison and experimental system, and apply the organizers’ directness classes. The official MecCog validator was used to check the resulting workbook. [Challenge format and directness rules](https://meccog-meccog-challenge.static.hf.space/rules.html)
