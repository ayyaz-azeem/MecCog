# Team Maan — MecCog Step 1, H1

This workbook records findings on whether human APOE4 is associated with lower endosomal pH than APOE3 in brain-cell models. The exact hypothesis is in `Submission!A2`.

## 1. Who did the work

The team lead selected H1, started the official workbook, and entered the first paper and its initial finding description. OpenAI Codex coordinated the literature search, checked primary sources, and completed the workbook. Separate Codex agents checked the starter paper, searched for independent results, and tested the official validator.

## 2. Model and version

The coordinator and the source-checking, literature-search, and validation agents used the GPT-6 model family in Codex. The exact model builds are unavailable in this session.

## 3. How papers were found

We started with the official H1 citation and searched the web and PubMed for `APOE4 APOE3 endosomal pH`, `APOE4 APOE3 endosomal acidification`, and combinations with `astrocytes`, `isogenic`, `microglia`, and `NHE6`. We screened for a stated APOE3 comparator and an assay of endosomal pH or a clearly identified endolysosomal readout. Searches for an independent study that measured the pH of endosomes alone yielded candidate studies of receptor recycling, lysosomal pH, and dye signal in mixed acidic compartments.

## 4. How full text was obtained

We matched DOI and PMID in PubMed and used the primary text, figure legends, and methods in PubMed Central. Both included papers had accessible primary text. [Prasad and Rao, Figure 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC6048470/#fig03) · [Revanna et al., Figure 3G](https://pmc.ncbi.nlm.nih.gov/articles/PMC13192593/#F3) · [Revanna et al., Figure 7M](https://pmc.ncbi.nlm.nih.gov/articles/PMC13192593/#F7)

## 5. What a human checked

The team lead entered the initial paper and first finding description. Codex checked all extracted rows against the cited findings and figure legends. Independent human review of the AI-entered fields is pending.

## 6. Other decisions and limitations

`dpH=-0.84` records an approximate absolute difference in pH units. The negative sign gives the direction as APOE4 minus APOE3. The magnitude came from the Figure 3B legend. The microglia preprint measures pH across late endosomes and lysosomes, so the workbook classifies its genotype comparisons as indirect output. The separate UCI5 finding describes the response within APOE4/4 after debris challenge. Precise effect estimates and exact pairwise P values were unavailable in the text and legends checked. Sample sizes in the preprint rows count wells per group.

This is a targeted first pass. Prasad and Rao also report lower pH in patient fibroblasts in the main text and point to Supplementary Figure S2E. The final supplement could not be inspected through the available routes, so the panel is a follow-up lead. We also screened a study reporting a lower LysoTracker signal in APOE4 neurons and a study reporting similar lysosomal pH across genotypes. Those outcomes have a less specific connection to endosomal pH. [LysoTracker study](https://pubmed.ncbi.nlm.nih.gov/40675218/) · [Lysosomal pH study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10112969/)

## Code and prompts

The procedure was to locate a primary panel, trace its numerical values to text or legend, record the exact comparison and experimental system, and apply the organizers’ directness classes. The official MecCog validator was used to check the resulting workbook. [Challenge format and directness rules](https://meccog-meccog-challenge.static.hf.space/rules.html)
