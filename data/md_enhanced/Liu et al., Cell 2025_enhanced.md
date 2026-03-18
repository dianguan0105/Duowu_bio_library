![](_page_0_Picture_1.jpeg)

# Conserved genetic basis for microbial colonization of the gut

## **Graphical abstract**

![](_page_0_Figure_4.jpeg)

## **Authors**

Menghan Liu, Sydney B. Blattman, Mai Takahashi, ..., Panos Oikonomou, Sohail F. Tavazoie, Saeed Tavazoie

## Correspondence

st2744@columbia.edu

## In brief

Tree-of-life scale genotype-habitat association reveals conserved gene modules across thousands of gut microbial species and identifies previously undescribed factors that modulate microbial colonization in the murine gut. This study introduces a powerful hybrid framework that combines large-scale analysis with experimental validation for functional microbiome research.

## **Highlights**

- Genotype-habitat association reveals microbial gene modules linked to gut colonization
- E. coli proteins TrhP and YigZ are bona fide gut colonization factors
- Overexpressing yigZ enhances gut colonization of E. coli MG1655 by over 100-fold
- Natural allelic variations in yigZ modulate colonization efficiency

![](_page_0_Picture_16.jpeg)

![](_page_0_Picture_17.jpeg)

Cell

![](_page_1_Picture_1.jpeg)

## **Article**

# Conserved genetic basis for microbial colonization of the gut

Menghan Liu,¹ Sydney B. Blattman,¹ Mai Takahashi,⁴,⁵ Nandan Mandayam,⁴,⁵ Wenyan Jiang,¹,⁶ Panos Oikonomou,¹ Sohail F. Tavazoie,⁴ and Saeed Tavazoie¹,²,³,7,\*

<span id="page-1-7"></span>\*Correspondence: st2744@columbia.edu https://doi.org/10.1016/j.cell.2025.03.010

#### **SUMMARY**

Despite the fundamental importance of gut microbes, the genetic basis of their colonization remains largely unexplored. Here, by applying cross-species genotype-habitat association at the tree-of-life scale, we identify conserved microbial gene modules associated with gut colonization. Across thousands of species, we discovered 79 taxonomically diverse putative colonization factors organized into operonic and non-operonic modules. They include previously characterized colonization pathways such as autoinducer-2 biosynthesis and novel processes including tRNA modification and translation. *In vivo* functional validation revealed YigZ (IMPACT family) and tRNA hydroxylation protein-P (TrhP) are required for *E. coli* intestinal colonization. Overexpressing YigZ alone is sufficient to enhance colonization of the poorly colonizing MG1655 *E. coli* by >100-fold. Moreover, natural allelic variations in YigZ impact inter-strain colonization efficiency. Our findings highlight the power of large-scale comparative genomics in revealing the genetic basis of microbial adaptations. These broadly conserved colonization factors may prove critical for understanding gastrointestinal (GI) dysbiosis and developing therapeutics.

## **INTRODUCTION**

Microbial organisms inhabit a vast variety of habitats. The molecular mechanisms by which individual bacteria achieve high fitness in such diverse and specific environments remain largely unexplored. As we aspire to engineer microbes and microbial ecosystems to benefit human health and environmental sustainability, we need next-generation approaches to determine the genetic basis of niche colonization systematically and rapidly across the biosphere.

The mammalian gastrointestinal (GI) tract is a complex and dynamic environment colonized by a diverse array of microbes. Understanding the genetic factors that influence the colonization of commensal organisms is crucial not only for elucidating the mechanisms underlying gut microbiome dysbiosis in disease states 11–14 but also for developing effective live biotherapeutic products (LBPs) with robust colonization capabilities to achieve desired clinical efficacy. 15,16 However, studies systematically identifying colonization factors (CFs) have been limited to only a few species, 17–26 mostly within the *Bacteroides* genus. Expanding these efforts to include a wider range of commensals, particularly those that are un-

culturable or genetically intractable, presents a significant challenge.

Computational identification of microbial genes associated with specific habitat colonization offers a potentially powerful approach for predicting CFs. However, this approach has been largely limited to narrow analyses of closely related species. <sup>27,28</sup> With the increasing metagenomic sampling of diverse habitats <sup>29–34</sup> and accumulation of metagenome-assembled genomes (MAGs), it is now finally feasible to perform comparative genomic analyses across the tree of life to infer potential common CFs among diverse organisms. Despite this progress, such analyses remain challenging due to the extremely high taxonomic <sup>31,32</sup> and genomic diversity <sup>35</sup> and the large fraction of proteins of unknown function. <sup>36</sup>

Here, we present a robust computational framework that overcomes these challenges and enables the systematic analysis of  $\sim\!\!3,\!700$  microbial species selected from an initial pool of  $\sim\!\!280,\!000$  genomes (Figures 1A and S1A). We present the initial set of putative gut CFs and their modular organization, encompassing both known and previously undescribed gut colonization processes. *In vivo* functional validation in mice demonstrates that this strategy reveals previously undescribed, bona

![](_page_1_Picture_21.jpeg)

<span id="page-1-0"></span><sup>&</sup>lt;sup>1</sup>Department of Biological Sciences, Columbia University, New York, NY 10027, USA

<span id="page-1-4"></span><sup>&</sup>lt;sup>2</sup>Department of Systems Biology, Columbia University, New York, NY 10032, USA

<span id="page-1-5"></span><sup>&</sup>lt;sup>3</sup>Department of Biochemistry and Molecular Biophysics, Columbia University, New York, NY 10032, USA

<span id="page-1-1"></span><sup>&</sup>lt;sup>4</sup>Laboratory of Systems Cancer Biology, The Rockefeller University, New York, NY 10065, USA

<span id="page-1-2"></span><sup>&</sup>lt;sup>5</sup>These authors contributed equally

<span id="page-1-3"></span><sup>&</sup>lt;sup>6</sup>Present address: Icahn School of Medicine at Mount Sinai, New York, NY 10029, USA

<span id="page-1-6"></span><sup>7</sup>Lead contact

![](_page_2_Picture_0.jpeg)

![](_page_2_Picture_1.jpeg)

fide CFs of large effect. Furthermore, we show that presence and absence of these factors are stable within various species, making them challenging to identify through comparative genomic analysis limited to closely related species. Collectively, our findings highlight the power of large-scale cross-species association studies in uncovering novel genetic basis for niche colonization.

## RESULTS

### Tree-of-life scale genotype-habitat association reveals conserved protein families as putative CFs

We hypothesized that diverse bacterial taxa utilize common, conserved colonization mechanisms, and that the genetic basis of these mechanisms could be inferred by the computational identification of genes specific to mammalian (human and murine) gut microbes compared with those from environmental habitats. To enable this analysis, we carefully selected 9,475 high-quality genomes ([Table S1\)](#page-12-1) from an initial pool of 208K genomes with the goal of minimizing genomic redundancy while maintaining taxonomic and geographical diversity ([Figure 1](#page-3-0)A step 1; [Figures S1A](#page-25-0)–S1C). These genomes include both culture-dependent microbial isolates and culture-independent metagenome-assembled genomes (MAGs), enabling us to study a broad range of species regardless of their cultivability status across the tree of life.

Accurately identifying homologs across distantly related organisms poses a significant challenge in cross-species genomic comparison at this scale. To address this, instead of clustering proteins based solely on amino acid identity, we employed a computationally intensive, alignment-based method with a customized computational module optimized for speed and accuracy (see [STAR Methods](#page-17-0) for details). This enabled exhaustive identification of homologs across the genomes analyzed on practical time scales [\(Figure 1A](#page-3-0), step 2; see [STAR Methods](#page-17-0) for details). Proteins from three datasets (mouse MAGs, human MAGs, and human isolates) underwent an all-against-all alignment, which allowed us to generate a reliable binary phylogenetic profile (PP) that reflects the presence or absence of the protein's homologs across all genomes ([Figure 1](#page-3-0)A step 2; [Figure S1D](#page-25-0)). We then utilized mutual information (MI)[37](#page-14-1)[,38](#page-14-2) to identify proteins whose distribution across genomes (PP) is highly informative of their binary habitat colonization: mammalian gut versus other habitats ([Figure 1A](#page-3-0) step 2). MI values were converted to MI *Z* scores using frequency-matched *null* distributions [\(Figure S1](#page-25-0)D). Notably, this database-independent approach allows for assessing the association of every protein with gut colonization, including those of unknown function.

To this end, we identified 16,307, 5,436, and 5,353 proteins as the top gut colonization-associated proteins (top 0.2%, MI *Z* scores > 1,548, 1,087, and 139) from three datasets (mouse MAGs, human MAGs, and human isolates), respectively [\(Fig](#page-3-0)[ure 1](#page-3-0)B). Grouping these proteins (*n* = 27,096) based on sequence similarity [\(Figure 1](#page-3-0)A step 3) using hierarchical network clustering yielded 82 protein families [\(Figure S1E](#page-25-0); [STAR Methods\)](#page-17-0). This indicates that only a small set of functions are enriched in these high-scoring proteins, as evidenced by simulations in which random sampling of an equivalent number of proteins produced an average of 17,000 protein families ([Figure S1F](#page-25-0)). Re-evaluation of these 82 protein families using a more precise alignment mode yielded 79 families that were significantly associated with at least one dataset (human isolates, human GI MAGs, and mouse GI MAGs) ([STAR Methods](#page-17-0); [Figures S2A](#page-27-0)–S2C), providing a final set of 79 putative *CFs* [\(Table S2\)](#page-12-1).

### Taxonomically diverse CFs largely overlap between human and mouse gut microbes

Notably, 37 of the 79 CFs were common across all datasets [\(Fig](#page-3-0)[ure 1](#page-3-0)C), highlighting potentially common microbial adaptation mechanisms for mouse and human gut colonization that are independent of cultivability. Nine CFs are unique to the human microbes [\(Figure 1C](#page-3-0)). Some CFs are potentially culture-dependent with 16 and 13 CFs specific to isolates or MAGs, respectively [\(Fig](#page-3-0)[ure 1C](#page-3-0)). These CFs are robust to variations in the critical alignment parameter: ''query protein coverage'' ([Figures S2D](#page-27-0) and S2E).

The CFs are highly prevalent in gut microbes, some of which are encoded by more than 90% of gut MAGs analyzed [\(Figure 1D](#page-3-0)). The non-gut-associated proteins (gray dots in [Figures 1D](#page-3-0), [S2F](#page-27-0), and S2G) and randomly selected protein families (gray dots in [Figure S2](#page-27-0)H) are either rare or prevalent in a non-habitat distinguishable manner. The MI *Z* scores of CFs in the human and mouse MAG datasets are significantly correlated [\(Figure 1](#page-3-0)E). Most CFs are orthogonal with no detectable sequence homology [\(Figure 1F](#page-3-0)). A small number of CFs share homology but are sufficiently divergent to be classified as separate CFs, a distinction captured by our hierarchical homolog consolidation approach [\(Figure S1E](#page-25-0); see [STAR Methods\)](#page-17-0). For instance, CFs 2\_4 and 2\_7, which are from the same highranking protein family, show divergence in amino acid sequence [\(Figure S2](#page-27-0)I) and taxonomic distributions [\(Figure S2J](#page-27-0)). We, thus, find that putative CFs are conserved protein families consistently associated with gut colonization regardless of host species (mouse and human) and technical variations (genome recovery method and pipeline alignment parameters), underscoring the statistical robustness of their inference.

### De novo identification of CMs reveals operonic and nonoperonic functional links among CFs

To better understand the higher-level organization of CFs, we next sought to group them into functionally coherent modules. We previously demonstrated that genes contributing to a phenotype can be organized into modules based on their patterns of cross-species coinheritance [\(Figure 1A](#page-3-0), step 4), revealing functionally coherent pathways or protein complexes.[38](#page-14-2) Consistent with this notion, we observed that cross-genomic occurrences of 79 CFs, as indicated by their PPs, exhibited a highly modular structure ([Figure 2A](#page-4-0), left). We therefore calculated the pairwise coinheritance strength among the 79 CFs [\(Figure 2](#page-4-0)A, right; [STAR Methods\)](#page-17-0), based on which we grouped the CFs into 47 *colonization modules* (CMs), comprising 23 multi-CF CMs (denoted by CM#) and 24 single-CF CMs ([Figures 2B](#page-4-0) and [S3;](#page-29-0) [Tables S2](#page-12-1) and [S3;](#page-12-1) [STAR Methods\)](#page-17-0).

Investigating the genomic context of multi-CF CMs in three representative species (*E. coli*, *B. thetaiotaomicron*, and *C. difficile*) revealed that CMs are associated with both operonic and non-operonic structures ([Figure 2C](#page-4-0); [Table S4\)](#page-12-1). For instance, operonic CM1 corresponds to the *nrdD*-*nrdG*, which encodes

![](_page_3_Picture_0.jpeg)

![](_page_3_Picture_1.jpeg)

<span id="page-3-0"></span>![](_page_3_Figure_2.jpeg)

Figure 1. Identification of microbial CFs across mouse and human gut microbes

(A) Top panel shows the schematic of computational pipeline. See [Figure S1](#page-25-0) and [STAR Methods](#page-17-0) for details. Bottom panel shows steps for dataset-specific (steps 1 and 2) and combined (steps 3 and 4) analyses.

- (B) Distribution of MI *Z* scores (MI-Z) of the 8.15, 2.72, and 2.58 million proteins from mouse gut MAGs, human gut MAGs, and human microbial isolates, showing their associations with gut colonization phenotype. For each dataset, the top 0.2% of proteins with the highest MI-Z were selected for further analysis with text indicating the number of proteins selected. Red dashed lines indicate MI-Z cutoff.
- (C) The number of CFs that are significantly associated with colonization in three datasets. [STAR Methods](#page-17-0) on how significant associations of CFs were determined.
- (D) Prevalence of 63 CFs (highly associated with colonization in mouse or human gut MAGs) across habitats. (D) compares CF prevalence in environmental MAGs versus mammalian gut MAGs. Gray dots are all 16,985 protein families from a random simulation of 27,000 proteins random non-colonization-associated protein families (refer to [Figure S2F](#page-27-0) for details).
- (E) Correlation of MI *Z* scores of 63 CFs in mouse and human gut MAGs (R: Pearson correlation coefficient). CF color in (D) and (E) corresponds to (C). (F) Network of 79 CFs showing homologous connections (edge: e value < 1E10).
- See also [Figures S1](#page-25-0) and [S2](#page-27-0).

the anaerobic ribonucleoside-triphosphate reductase (RNR) crucial for DNA synthesis [\(Figure 2](#page-4-0)D), and CM6 corresponds to an uncharacterized operon that is only present in *C. difficile* [\(Fig-](#page-4-0) [ure 2E](#page-4-0)). The majority of CMs are non-operonic ([Figure 2C](#page-4-0)). Some of them nevertheless capture functionally linked CFs, as shown by CM11 [\(Figure 2F](#page-4-0)), which consists of genes encoding Pfs

![](_page_4_Picture_0.jpeg)

<span id="page-4-0"></span>![](_page_4_Figure_2.jpeg)

Figure 2. De novo inferred coinherited CMs capture colonization-related biological processes

(A) Phylogenetic profiles (left) and their pairwise coinheritance strength (right) of 79 CFs across the 9,472 genomes (genomes with no CFs are not shown). For phylogenetic profile, gray/white indicate presence/absence of homologs across genomes. The left annotation bars show the CF-dataset relationship (as categorized in [Figure 1](#page-3-0)C). The top annotation bars show the genomes' metadata, including habitat (blue/green) and type (MAG or isolates: red or blue, respectively). The CMs detailed in (D)–(H) are highlighted.

(B) CM identification workflow. See [STAR Methods](#page-17-0) for details.

(C) Number of CMs in each category. ''Homology'' indicates that all member CFs are homologous to each other as defined in [Figure 1F](#page-3-0). Genomic context (operon, non-operon) is defined based on genomes of three representative species: *E. coli* K12, *Bacteroides thetaiotaomicron* VPI5482, and *Clostridium difficile* S-0253.

*(legend continued on next page)*

##### Article

![](_page_5_Picture_1.jpeg)

and LuxS that catalyze the two-step reactions for the biosynthesis of quorum-sensing molecule autoinducer-2 and L-homocysteine from S-adenosylhomocysteine (SAH).[39](#page-14-3)[,40](#page-14-4) Non-operonic CMs also contain high-scoring CFs with uncharacterized relationships, such as CM12 ([Figure 2G](#page-4-0)), which consists of the prevalent IMPACT family protein YigZ (CF9)[41](#page-14-5) and the GTP-binding protein YihA/YsxC (CF69).[42–45](#page-14-6)

Some operonic CMs exhibit further gene duplications [\(Fig](#page-4-0)[ure 2C](#page-4-0)) in a species-specific manner [\(Figures 2H](#page-4-0), [S3B](#page-29-0), and S3C). For example, CM18 corresponds to acetate (*pta*-*ackA*) and butyrate (*ptb*-*buk*) fermentation operons ([Figure 2H](#page-4-0)). *E. coli* encodes *pta*-*ackA* and a second copy of phosphotransacetylase (*eutD*) [\(Figure 2H](#page-4-0)) that is evolutionarily related to *pta*, which can fulfill the same role as *pta* under some conditions despite differential regulation and enzymatic efficiency.[46](#page-14-7)[,47](#page-14-8) *C. difficile* encodes two *ptb*-*buk* operons with two additional *buk* homologs ([Figure 2](#page-4-0)H). CFs and CMs, thus, correspond to broad protein families, and species-specific duplications may indicate their differential utilization/dependency on specific modes of colonization. Some of the CFs correspond to protein families with no functional annotation ([Figures 2I](#page-4-0), [S3D](#page-29-0), and S3E). In summary, these multi-CF CMs captured known operonic and non-operonic functional relationships and predicted novel links among CFs that require further investigation.

### CMs reveal known and novel colonization mechanisms

To characterize the biological processes enriched in CMs, we functionally annotated them using the BioCyc and UniRef databases [\(Tables S2](#page-12-1) and [S3](#page-12-1); [Figure S3D](#page-29-0)-E, [STAR Methods](#page-17-0)). The CMs include genes functioning in metabolic processes, such as nucleoside catabolism and cofactor metabolism (CM1, CM3, CF46, CF37) ([Figure S3](#page-29-0)F). Other functions involve transporters and ion-binding proteins (CM5, CM7, CM14, F54, CM21, CM22, CF49\_65, and CF0\_6), quorum sensing (CM11), and transcriptional regulators (CF38, CF7) [\(Figure S3G](#page-29-0); [Table S3](#page-12-1)). Many of the CFs have metal ion- or ATP-binding functions [\(Figure S3](#page-29-0)G). However, a subset of CMs, including those with the highest association signals (CM3, CF20), are proteins of unknown functions [\(Figures 2I](#page-4-0) and [S3E](#page-29-0)) or proteins with conserved domains of unknown function (CF21: DUF1846, CF64: DUF2179). In summary, these CMs revealed a compact set of processes, including known mechanisms of gut colonization, such as metabolic niche[,17](#page-13-3),[21,](#page-13-10)[48](#page-14-9) quorum sensing[,49](#page-14-10) and sugar phosphotransferase (PTS) systems.[50,](#page-14-11)[51](#page-14-12) However, many of the CMs had not been previously associated with gut colonization, including several genes of unknown function.

### Translation-related factors are among the top-scoring CMs

Intriguingly, the top-scoring CMs include several factors related to tRNA processing and translation ([Figure 3](#page-6-0)A red and blue points, [Figures S3F](#page-29-0) and [S4A](#page-31-0)), which, unlike those associated with anaerobic growth (CM1, anaerobic RNR) ([Figure 3](#page-6-0)A, green points), represent functions not previously linked to gut colonization. Specifically, CM2 includes two tRNA-modifying enzymes (CF15 and 22, [Figure S4](#page-31-0)A). CM12 encompasses IMPACT family proteins (CF9) with evidence of genetic interactions with proteins involved in translation[41](#page-14-5) and GTP-binding protein YihA/YsxC (CF69) that directly bind to rRNA affecting ribosome assembly[42–45](#page-14-6) ([Figure S4](#page-31-0)A). CF7 corresponds to YbaK (CystRNAPro and Cys-tRNACys deacylase) ([Figure S4](#page-31-0)A). CF24\_29 and CF24\_46 correspond to epoxyqueuosine reductase [\(Fig](#page-31-0)[ure S4](#page-31-0)A). The recurrence of these translation-related functions among top CMs motivated us to experimentally determine their role in murine gut colonization.

### TrhP and YigZ are bona fide CFs in murine gut colonization

*E. coli* strains exhibit a wide spectrum of colonization efficiencies [\(Figure 3](#page-6-0)B). At the two extremes, the MG1655 (K12) laboratory strain is a poor colonizer,[52–54](#page-14-13) while the MP1 strain shows highly robust colonization,[55](#page-14-14) offering the opportunity to evaluate essentiality and sufficiency of CFs in murine gut colonization [\(Fig](#page-6-0)[ure 3](#page-6-0)B). Among all translation-related CFs ([Figure S4A](#page-31-0)), we focused on the four genes (*yigZ*, *tcdA*, *trhP*, and *ybaK*) that satisfied three key criteria ([Figure S4](#page-31-0)B): (1) significant across all three analyses (human GI MAGs, mouse GI MAGs, and human isolates), (2) part of the *E. coli* core genome, and (3) non-essential *in vitro*, allowing for the generation of knockouts. All four genes are present in the genomes of the *E. coli* strains under study [\(Fig](#page-6-0)[ure 3B](#page-6-0)). However, sequence comparisons revealed amino acid substitutions in YigZ, TrhP, TcdA, and YbaK in all gut-colonizing strains compared with MG1655 ([Figure 3](#page-6-0)C). Therefore, we set out to test the contribution of the four CFs in the colonization of *E. coli* MP1 and MG1655 strains.

The *E. coli* MP1 strain was isolated from mice and exhibits high colonization capacity.[55](#page-14-14) Two fluorescence-tagged derivatives of MP1 exist: MP7 (mCherry) and MP13 (GFP).[55](#page-14-14) We generated single knockouts of each of the four genes in the MP13 background for *in vivo* competition with MP7 as the control strain [\(Figure 3D](#page-6-0)). To facilitate colonization, the mice were pretreated with streptomycin for 72 h and then recovered for 24 h as previously described.[55](#page-14-14) The mice were single housed to ensure strict independence across biological samples. Each MP13 strain was grown to the early exponential phase, combined in equal proportions with MP7, and administered to mice via oral gavage [\(Figures 3](#page-6-0)D and [S4](#page-31-0)C).

Colonization of D*yigZ* and D*trhP* strains was significantly diminished in all mice compared with MP7 ([Figure 3](#page-6-0)E). Importantly, D*yigZ* and D*trhP* strains showed no detectable growth defects *in vitro* [\(Figure S4D](#page-31-0)). D*tcdA* and D*ybaK* showed much higher inter-individual variation [\(Figure 3E](#page-6-0)). Heterogeneity in

<sup>(</sup>D–H) Example of CMs in representative species. (D and E) Operonic CMs: CM1 and CM6. (F and G) Non-operonic CMs: CM11 and CM12. (H) An example of operonic CM with duplication (CM18).

<sup>(</sup>I) Annotation status of the 63 MAG-associated CFs based on external databases. Refer to [STAR Methods](#page-17-0) and [Figure S3D](#page-29-0) for criteria of annotation status. From top to bottom: whether protein is annotated using BioCyc, UniRef50 database, BioCyc or UniRef50 database, Gene Ontology (GO) biological process (UniRef50 GO BP), or molecular function (UniRef50 GO MF). Gray bars represent unannotated genes per annotation database. See also [Figures S3](#page-29-0).

![](_page_6_Picture_0.jpeg)

<span id="page-6-0"></span>![](_page_6_Figure_2.jpeg)

Figure 3. YigZ and TrhP are required for E. coli MP13 colonization

(A) The rank of 79 CFs based on their MI *Z* score in human gut MAGs. The top three CFs (CF1, CF2\_4, and CF2\_7), which correspond to anaerobic RNR pathway, are highlighted in green. The tRNA modification factors (CF15, 22, 7, 24\_29, and 24\_46) and other translation-related CFs (CF9, 56, and 69) are highlighted in red and blue, respectively.

- (B) Differential habitat and host preferences across *E. coli* strains.
- (C) Protein sequence comparisons of YigZ, TrhP, TcdA, and Ybak across four *E. coli* strains. The position of amino acid substitutions relative to MG1655 is highlighted with numbers. Yellow indicates no substitutions.
- (D) Study design for evaluating the impact on colonization fitness following deletion of four genes of interest through *in vivo* competition of MP7 wild type versus MP13 wild type or mutants.
- (E) Log10-transformed normalized ratios of wild-type MP13 or its mutants to MP7, determined by colony counting of mCherry and GFP colonies. See [STAR](#page-17-0) [Methods](#page-17-0) and [Table S5](#page-12-1) for details. Samples of post-gavage day > 12 include intestinal content directly collected from the cecum, colon, and small intestine during mouse sacrifice. *p* values are calculated using one-sided Students' t tests: \**p* < 0.05, \*\**p* < 0.01, \*\*\**p* < 0.001. See also [Figures S4.](#page-31-0)

colony morphology was observed in D*ybaK* cells recovered from feces after day 3 post-gavage, suggesting that a subpopulation of this strain may have acquired compensatory mutations [\(Fig](#page-31-0)[ure S4E](#page-31-0)). In summary, our findings reveal that *yigZ* and *trhP* are required for intestinal colonization of *E. coli* MP1 strain.

### Overexpression of yigZ is sufficient to enhance colonization of E. coli K12 (MG1655)

The domesticated ''wild-type (WT)'' *E. coli* strain K12 MG1655 has been cultured and passaged in lab for nearly a century and exhibits poor colonization in mice[52](#page-14-13) and humans.[53,](#page-14-15)[54](#page-14-16) Sequence comparisons revealed amino acid substitutions in YigZ, TrhP, TcdA, and YbaK in all gut-colonizing strains compared with MG1655 [\(Figure 3C](#page-6-0)). We, therefore, wondered whether these CF allelic variants in MG1655 contribute to its reduced colonization potential, and if so, whether complementing these proteins from a gut-colonizing strain (MP1) could enhance MG1655's colonization capacity.

To improve quantification sensitivity and throughput, we developed an intergenic genomic barcoding system [\(Figures 4](#page-7-0)A and [S5A](#page-33-0)–S5C), which allowed us to evaluate the *in vivo* fitness of multiple strains, in parallel, in a single animal ([Figure 4B](#page-7-0)). We generated 6 barcoded MG1655 mutants and transformed each with a gain-of-function (GoF) plasmid [\(Figures 4B](#page-7-0) and 4C). These GoF plasmids contained three components: (1) pSC101 replication origin, which ensures a tight control of the plasmid copy number (5 copies per cell)[57,](#page-14-17)[58](#page-14-18); (2) a GoF gene cassette [\(Figure 4](#page-7-0)C), each with one of the four CFs, or all combined, cloned from *E. coli* MP13; and (3) the *CmR* gene that confers chloramphenicol resistance. A plasmid with an empty GoF cassette served as

![](_page_7_Picture_1.jpeg)

<span id="page-7-0"></span>![](_page_7_Figure_2.jpeg)

Figure 4. YigZ overexpression is sufficient to enhance gut colonization of E. coli MG1655

(A) Diagram of the genomic barcoding system for simultaneous *in vivo* fitness profiling of multiple *E. coli* strains. To introduce the genomic barcode, a dsDNA containing a random 20 bp sequence was generated through PCR. This dsDNA was chromosomally integrated into the intergenic locus between *rprA* and *ydiL*, which is conserved among multiple *E. coli* strains, using the lambda-red system.[56](#page-14-19) See [STAR Methods,](#page-17-0) [Figures S5](#page-33-0)A–S5C, and [Table S6](#page-12-1) for details.

(B) Study design of the GoF mouse experiment: barcoded MG1655 strains, each with a unique genomic barcode and gain-of-function (GoF) plasmid, are coadministered to mice pretreated with streptomycin. Stool samples are then collected for metagenomic DNA analysis to assess barcode frequencies and selective plating to estimate absolute colonization levels.

(C) Design of the variable gene cassette in the GoF plasmids, featuring genes with their native promoters cloned from the *E. coli* MP13 genome. Control plasmid contains no additional sequences in this region. The constant region containing the replication origin SC101 and a chloramphenicol resistance gene are not shown.

(D) Normalized frequencies of different strains on post-gavage days 2 (left) and 3 (right). Statistics were done using Student's t tests. *p* value: \**p* < 0.05, \*\**p* < 0.01. See [STAR Methods](#page-17-0) and [Table S5](#page-12-1) for details. See also [Figures S5](#page-33-0).

control ([Figure 4](#page-7-0)C). All CFs are driven by their endogenous promoters cloned from MP13.

Remarkably, overexpressing *yigZ*mp13 in MG1655 enhanced colonization by 114-fold at day 2 and 302-fold at day 3 relative to control ([Figure 4D](#page-7-0)). The strain with the plasmid containing all four genes exhibited 29- and 76-fold enhanced colonization at days 2 and 3, respectively ([Figure 4](#page-7-0)D). Overexpression of *tcdA*mp13 slightly reduced MG1655 colonization [\(Figure 4D](#page-7-0)). A significant reduction in MG1655 colonization was observed across all mice at day 7 [\(Figure S5D](#page-33-0)). The *yigZ*mp13 overexpressing strain was outcompeted *in vitro* [\(Figures S5E](#page-33-0) and S5F), suggesting that the fitness advantage of *yigZ*mp13 was specific to the *in vivo* environment. These results demonstrate that a modest gene copy increase (5-fold) of *yigZ*mp13 can significantly enhance early intestinal colonization of *E. coli*. Altogether, our loss-of-function and GoF experiments revealed that two out of the four translation-related CFs tested are bona fide *E. coli* CFs.

### Gut adaptation is associated with greater diversity of CMs across diverse phyla

Building on our experimental validation, we set out to investigate the distribution and evolution of CMs among diverse microbial species. CMs and CFs are widespread across major gut microbial taxa [\(Figures 5](#page-8-0)A and [S6A](#page-35-0)). TrhP- and YigZ-containing CMs are among the most widespread ones among the gut microbes, with the exception that YigZ is absent in Verrucomicrobia [\(Figure 5](#page-8-0)A, highlighted with black boxes on the x axis). As expected, genomes of gut microbes, both MAGs and isolates, contain more CMs than genomes from environmental sources [\(Figure 5B](#page-8-0)). Within each taxonomic class, gut microbes encode a larger set of CMs compared with taxonomically similar counterparts [\(Figure 5C](#page-8-0)). This trend persists even within Alpha- and Gamma-proteobacteria, which are more commonly found in environmental habitats [\(Figure 5C](#page-8-0)). The species similarity in terms of the presence of CMs and taxonomic distance follows the distance-decay

![](_page_8_Picture_0.jpeg)

![](_page_8_Picture_1.jpeg)

<span id="page-8-0"></span>![](_page_8_Figure_2.jpeg)

Figure 5. Taxonomic distribution and genomic coding pattern of CMs

(A) Distribution of the 35 MAG-associated CMs across major gut microbial classes. Only classes with more than 5 species are shown. The bar plot on the right shows the number of unique species per class. A total of 5,149 host-associated microbes (both MAGs and isolates) are used to calculate species CM profile. (Refer to [STAR Methods](#page-17-0) and [Figure S6](#page-35-0)A for details.) TrhP- and YigZ-containing CMs are highlighted with black boxes on the x axis.

(B and C) Total number of unique CMs per genome across genomes collected from different habitats combined (B) or by microbial classes (C). Text reflects median number for each group. *p* values are calculated by Wilcoxon rank-sum test with the aquatic and terrestrial genomes combined as the reference group: \**p* < 0.01, \*\**p* < 2.2 3 1016. The phylum labels are shown above in (C). See also [Figures S6](#page-35-0) and [S7.](#page-37-0)

relationship [\(Figure S6B](#page-35-0)), resembling a similar pattern of species habitat distribution shown previously.[59](#page-14-20)

### CF distribution and conservation across the tree of life

The 9K genomes selected for genotype-habitat association were limited to high-quality genomes with well-defined habitat annotations. To achieve a more comprehensive characterization of CFs across a truly representative tree of life, we expanded our analysis to include the complete set of 113,103 representative genomes from the Genome Taxonomy Database (GTDB)[60,](#page-14-21)[61](#page-14-22) using MMseqs profile search[62,](#page-14-23)[63](#page-14-24) [\(Figure S7](#page-37-0)A; [STAR Methods\)](#page-17-0). We observed that CFs display varying degrees of cross-phylum prevalence [\(Figure S7B](#page-37-0), left) and withinphylum conservation [\(Figure S7](#page-37-0)B, right). The phyla with the highest average number of CFs include Fusobacteriota, Bacillota, and Spirochaetota ([Figure S7C](#page-37-0)). Notably, these CF-rich phyla are distributed across diverse branches of the tree rather than being confined to closely related clades [\(Figure S7](#page-37-0)A, phyla highlighted in red), suggesting that the roles of CFs in species habitat adaptation may have been conserved across long evolutionary time scales. Furthermore, CF gene set completeness is lower than that of GTDB single-copy marker genes across all phyla [\(Figure S7](#page-37-0)C), suggesting greater species divergence and variability of CFs across bacterial lineages.

To quantitatively assess the degree to which each CF is associated with phylogeny, we calculated the phylogenetic signal of each CF [\(Figures S7](#page-37-0)D and S7E) in the top 5 largest genera across four major classes ([Figure 5](#page-8-0)A). We observed a complex, yet intriguing, pattern that a CF may exhibit drastically varying phylogenetic patterns, with statistically significant phylogenetic signal in one genus, but absent in another ([Figure S7](#page-37-0)D). For instance, CF10 (branched-chain amino acid transporter BrnQ) shows a strong phylogenetic signal in the genus *Flavobacterium* within the Bacteroidia class ([Figure S7E](#page-37-0), delta *Z* score: 287) but weak signals in other genera (delta *<sup>Z</sup>* score: 0.15 to 11) ([Figure S7E](#page-37-0)). Similarly, CF43 exhibits a strong signal in *Paraburkholderia* from Gammaproteobacteria (delta *Z* score: 400) but is weakly correlated in others ([Figure S7E](#page-37-0), delta *Z* score: < 2). By contrast, the experimentally validated CF YigZ is prevalent across all studied genera and shows no significant phylogenetic association ([Figure S7](#page-37-0)E). These findings suggest that, depending on the taxonomic context, CFs may be acquired through various mechanisms, such as vertical selection within

![](_page_9_Picture_0.jpeg)

![](_page_9_Picture_1.jpeg)

<span id="page-9-0"></span>![](_page_9_Figure_2.jpeg)

Figure 6. Within-species stability of CMs

(A) Within-species frequencies of CMs. The tile color indicates the within-species frequency. Only species with more than 10 genomes were included in this analysis. The phylogenetic tree is derived from the GTDB bacterial taxonomy tree (r95) and collapsed at the genus level (see [STAR Methods](#page-17-0) for details). TrhP- and YigZ-containing CMs are highlighted with black boxes.

(B) Histogram of CM within-species frequencies in *C. difficile* (*n* = 794 genomes) and *E. coli* (*n* = 3,533 genomes). Blue and red dashed lines show CM withinspecies frequency at 10% and 90%, respectively. See [STAR Methods](#page-17-0) and [Table S4](#page-12-1) for details. See also [Figures S6](#page-35-0).

specific lineages or horizontal transfer, and at different points in evolutionary time. In summary, while CFs are broadly distributed across the tree of life, they exhibit distinct patterns in taxonomic range, conservation, and phylogenetic signal. Future studies will be needed to determine how these patterns influence the role of CFs in gut colonization and ecological niche specialization.

### Bimodal distribution of consistently present or absent CMs across diverse species

To assess the conservation of CMs at the species level, we calculated the frequency of each CM across all genomes for a set of diverse species [\(Figure 6A](#page-9-0)). The within-species frequencies of CMs exhibited a striking bimodal distribution [\(Figures 6](#page-9-0)A and [S6](#page-35-0)C), dividing the CMs into two groups—consistently present or absent in most genomes from the same species. Although different species encode different subsets of CMs [\(Figure 6](#page-9-0)A), this bimodal distribution of within-species CM frequency persists for every species analyzed [\(Figure S6C](#page-35-0)). An expanded analysis with 794 and 3,533 high-quality *C. difficile* and *E. coli* genome assemblies further substantiates this pattern [\(Figure 6B](#page-9-0)). Such bimodal within-species frequency is also observed at the CF level ([Figures S6D](#page-35-0) and S6E). In summary, CFs/CMs consistently display a bimodal distribution, being either predominantly present or largely absent. Consequently, these CFs will not emerge as differentially present when only comparing closely related genomes, underscoring the necessity of performing genotype-habitat association at the tree-oflife scale.

### Natural allelic variations in yigZ lead to differential colonization capacity

Despite the conserved presence of CMs within species, some CMs exhibit non-synonymous coding ([Figure 3](#page-6-0)C) and copynumber [\(Figures S6](#page-35-0)F and S6G) variations across strains. We thus sought to investigate whether these within-species variations can lead to variability in a strain's gut colonization phenotype, using YigZ as a test case. An in-depth analysis of 2,948 naturally occurring *E. coli* isolates revealed that YigZ harbors two frequent amino acid substitutions at the 25th and 146th residues [\(Figure 7A](#page-10-0)). The two residues, located separately in the ancient N-terminal IMPACT domain[65–70](#page-14-25) or the C-terminal elongation factor G (EF-G)-like domain ([Figure 7](#page-10-0)B), also differentiate YigZK12 and YigZMP1 (M25L and H146S) from the domesticated K12 strain and host-associated MP1 strain, respectively [\(Fig](#page-6-0)[ure 3](#page-6-0)C). To test whether *yigZ*K12 and *yigZ*MP1 confer differential colonization capacity, we cloned the CDS and promoter region of *yigZ* separately from both MG1655 (K12) and MP1 strains [\(Figures 3C](#page-6-0) and [S5](#page-33-0)G) and overexpressed them, in combinations, in MG1655 for *in vivo* competition. We found that PyigZmp1- YigZMP1 confers approximately a 4.5-fold higher colonization advantage than PyigZK12-YigZK12 at post-gavage day 3 [\(Fig](#page-10-0)[ure 7C](#page-10-0)). Replacing either the promoter or CDS to the MG1655 version reduced the GoF effects [\(Figure 7C](#page-10-0)). More broadly, at the population level, YigZMP1-coding strains were more frequently observed among the 1,135 human-associated *E. coli* isolates relative to those from the environment ([Figure 7D](#page-10-0)). These findings, based on laboratory experiments and ecological observations, highlight that sequence-level evolution of CMs can

![](_page_10_Picture_1.jpeg)

<span id="page-10-0"></span>![](_page_10_Figure_2.jpeg)

Figure 7. Natural YigZ allelic variation contributes to the colonization differences among E. coli strains

(A) The sequence variation of YigZ residues (entropy) among the 3,112 *E. coli* isolates collected from the NCBI Pathogen Detection Project (PDP). Entropy values were computed for each residue position in the aligned YigZ sequences, with YigZK12 as the reference, via the *entropy* function from the *infotheo* R package. (B) Structure of YigZK12 (PDB: 1vi7)[64](#page-14-26) with the two frequently variable sites highlighted in red.

(C) *In vivo* frequencynorm of barcoded MG1655 strains harboring a control plasmid (gray) or YigZ GoF cassette (PyigZMP1-YigZMP1: dark green, PyigZK12-YigZMP1: light green, PyigZMP1-YigZK12: dark blue, or PyigZK12-YigZK12: light blue) at post-gavage day 3 (*n* = 12 mice). Each dot reflects the mean frequencynorm of the indicated strains in one mouse (see [STAR Methods](#page-17-0) for frequencynorm calculation). Fold changes relative to the control, indicated at the bottom, were calculated using the median frequencynorm values across all mice. Statistical significance was determined using Wilcoxon rank-sum test with Benjamin-Hochberg multiple comparisons adjustment; *p* values: \*\*\*\**p* < 0.0001, \*\*\**p* < 0.001, \*\**p* < 0.01, \**p* < 0.05.

(D) Frequency distribution of YigZ variants based on the two non-synonymous mutations (M25L and H146S) among human-associated and environmentally associated *E. coli* isolates. The variants were categorized into YigZMG1655, single mutations (M25L and H146S), and double mutations (M25L + H146S, YigZmp13). The frequencies for each variant were calculated separately for the human and environmental-associated groups and indicated with text. \**p* = 0.006, by one-sided two-sample equal proportion test.

See also [Figures S5.](#page-33-0)

further drive differential habitat adaptation across closely related strains from the same species.

## DISCUSSION

We hypothesized that common conserved mechanisms of gut colonization are preferentially enriched in microbes that have adapted to the gut environment relative to those that live in distinct (aquatic and terrestrial) habitats. We, thus, developed a computational framework for microbial genotype-habitat association at the tree-of-life scale and applied it to identify putative genetic factors for mammalian gut colonization. The scale of our study was enabled by the critical efforts to survey diverse microbial habitats[29](#page-13-6)[,71–74](#page-15-0) and methodologies developed for assembling genomes directly from metagenomes.[75,](#page-15-1)[76](#page-15-2) Utilizing both isolate genomes and MAGs, we identified putative CFs independent of organisms' cultivability. Examining millions of proteins across thousands of unique species from diverse habitats, we identified 79 broadly conserved CFs that strongly associate with human and/or mouse GI colonization. These CFs were organized into coinherited CMs, reflecting putative key biological processes that may causally contribute to mammalian gut colonization across diverse commensal gut bacteria.

The identified CMs correspond to distinct biological processes, some of which align with previously known mechanisms of gut colonization, including metabolic niche,[17](#page-13-3),[21,](#page-13-10)[48](#page-14-9) quorum sensing[,49](#page-14-10) and sugar PTS systems.[50](#page-14-11)[,51](#page-14-12) The quorum-sensing molecule AI-2 (CM11) has been shown to mediate murine gut colonization by *E. coli*[77](#page-15-3) and multi-species biofilm formation.[78](#page-15-4) It is also suggested to be a universal communication molecule among microbes due to its broad prevalence.[40](#page-14-4) Our discovery of these processes as CMs highlights potentially broader roles for these functions in the colonization of other commensal bacteria. Although our experimental study is only conducted in *E. coli*, some CFs have been suggested to be essential for colonization in *B. thetaiotaomicron* in a transposon mutagenesis study,[17](#page-13-3) including CM19 (BT0370, Galactokinase; BT4127: glucosamine-6-phosphate deaminase), CM9 (BT4126, FprA family A-type flavoprotein), and CM10 (BT4699, Cof-type HAD-IIB family hydrolase). Whether overexpression of a subset of CMs is essential or sufficient to enhance other species' colonization needs to be tested experimentally in future studies.

Although CMs were initially identified in a binary-mode analysis, we observed more nuanced variations, including gene duplications [\(Figures 2C](#page-4-0) and 2H; [Figures S6F](#page-35-0) and S6G) and sequence variations ([Figure 3C](#page-6-0)) both within and across species. In the case study of the gene *yigZ*, experimental and ecological

## Article

![](_page_11_Picture_1.jpeg)

evidence suggest that these finer-scale variations can significantly impact colonization capacity. Thus, the full colonization potential of a chosen genome relies on the specific subset of CMs encoded/utilized, their copy numbers, and any additional coding sequence variations.

Our work revealed several translation-related CFs, among which we showed that TrhP and YigZ are essential for *E. coli* colonization, resonating with recent work that demonstrated gut colonization by *Bacteroides* requires alternative protein synthesis factors.[79,](#page-15-5)[80](#page-15-6) These data together suggest a broader role for alternative translational control in the colonization of commensal bacteria in murine and human guts. Remarkably, a 5-fold increase in the copy number of *yigZ*mp13 led to a 100 to 300-fold increase in colonization of *E. coli* MG1655. This finding suggests a potential avenue for using CFs to enhance the fitness of gut commensal strains, particularly for LBPs, whose colonization success directly impacts clinical efficacy, as reported by a recent clinical trial.[15](#page-13-1)

YigZ, encoded by 91% of the mouse and human gut microbes analyzed [\(Figure 1](#page-3-0)D), is a 204 amino-acid protein in *E. coli*. Previous work has implicated *yigZ* in early biofilm formation by *E. coli* BW25113.[81](#page-15-7) YigZ contains two conserved domains. Intriguingly, its N terminus domain, IMPACT, is conserved across kingdoms, with homologs in yeast (Yih1[\)67](#page-15-8) and human (*IMPACT*) [67](#page-15-8) involved in regulating the critical GCN2-eIF2 axis.[65–70](#page-14-25) YigZ interacts with multiple translation-related proteins[,41](#page-14-5) and knockout of *yigZ* increases translation readthrough.[41](#page-14-5) YigZ physically interacts with the large ribosomal subunit assembly factor BipA.[82](#page-15-9) Structurally, YigZ C-terminal domain resembles EF-G[.64](#page-14-26) Whether and how these translation-related roles impact gut colonization are critical questions for future research.

Successful gut colonization likely requires distinct mechanisms evolved to optimize the various temporal phases of the process, including seeding, expansion, competition, and longterm persistence. Our genotype-habitat association approach lacks the resolution for determining how each of the inferred CMs contributes to these phases. Indeed, *yigZ*mp13 overexpression in MG1655 led to long-term persistence in only one of eight mice beyond 74 days [\(Figure S5D](#page-33-0), mouse B9). The MG1655 strain is likely missing other auxiliary functions required for long-term colonization. Expansion of loss-of-function and GoF studies to combinations of CMs promises to delineate these distinct contributions.

Other studies have explored similar questions using different computational approaches. A previous study used clustering of microbial genes to demonstrate that most species-level genes are habitat-specific.[35](#page-13-9) Another study[83](#page-15-10) developed an elegant phylogenetic-correction-based method to associate genes with species gut prevalence within the four major gut phyla (Bacteroidetes, Firmicutes, Proteobacteria, or Actinobacteria). Another study employed a clustering-based method to group proteins into clusters, identifying those associated with plant colonization across nine phyla.[84](#page-15-11) Other studies have used comparative genomics to study colonization but narrowly focused on the same or closely related species.[18](#page-13-11) We approached this question differently by searching for common conserved genes specifically present in genomes recovered from mammalian gut, relative to other distinct habitats. To do this, we employed the gold-standard BLATP alignment to reliably identify remote protein homologs across diverse species and rank each protein's association with habitat quantitatively against a frequency-matched *null* distribution. Our pipeline, thus, enables genotype-habitat association at the tree-of-life scale. Critically, we bypass the computationally intensive task of first clustering proteins into orthogroup at a large scale—a typical bottleneck that could affect the precision and statistical power of association.[85](#page-15-12)

Microbial phylogeny is an active area of research, and factors such as tree construction methods and marker gene selection introduce uncertainty to a true tree-of-life phylogenetic scale. Additionally, recent studies suggest that gut microbial phylogeny does not always mirror their phenotypes.[86](#page-15-13) Therefore, we chose not to include phylogenetic correction in the initial steps of protein-habitat association. Indeed, the expanded analysis reveals that CFs and CMs are widely distributed across diverse gut phyla and classes and show varying phylogenetic signal within distinct phylogenetic contexts. The high within-species conservation of CFs underscores the power of a cross-genomic approach covering broad phylogeny, as their discovery would have been challenging if performed at the intra-species level alone.[87](#page-15-14)

As a potential future improvement, incorporating *de novo* clustering into our pipeline could allow for PP to be generated at the representative cluster level, reducing storage requirements, the number of associations, and potentially reducing the false discovery rate (FDR). Furthermore, with the accumulation of accurately predicted/solved protein structures and advancements in rapid structural search tools like Foldseek,[88–90](#page-15-15) incorporating structural alignment could further enhance the detection of homologs from distantly related organisms, thereby enabling higher precision for tree-of-life genotype-phenotype association, as shown in this study.

In conclusion, our cross-genomic genotype-habitat association approach has uncovered both known and previously undescribed mechanisms for microbial gut colonization. Our successful experimental validation of 2 of 4 translation-related factors in *E. coli* and the large impact of YigZ suggest the broader validity of our findings. Once broadly validated, the encoding functions of CMs would provide a foundation for mechanistic understanding of microbiota population dynamics in healthy and disease states. As we show for YigZ, context-dependent expression of CFs can strongly modulate colonization of individual species, providing a powerful strategy for microbiome manipulation for both scientific investigation and therapeutic intervention.

## Limitations of the study

One limitation of our approach is the representation of habitat as a binary variable (GI versus environment) instead of a continuous phenotype, reflecting species' quantitative fitness within each native habitat. Furthermore, although CMs are strongly associated with gut microbes, they do not necessarily reflect casual adaptation mechanisms. In addition, by focusing on high-quality MAGs, we likely biased our analysis to the most abundant or conserved species in each habitat, though this may also exclude non-growing species and relic DNA.[91](#page-15-16) We did not account for host effects, such as host genetics[92](#page-15-17)[,93](#page-15-18) and diet,[18](#page-13-11) which could alter the genetic requirements for microbial gut colonization.

![](_page_12_Picture_0.jpeg)

![](_page_12_Picture_1.jpeg)

Furthermore, in our animal experiment, mice were single-housed to prevent coprophagia and maintain independent biological signals; however, this could potentially impact their physiology.

Although a major advantage of our approach is the discovery of conserved mechanisms of gut colonization across diverse species, it overlooks species-specific colonization mechanisms. Therefore, integrating experimental approaches like transposo[n17,](#page-13-3)[23–26](#page-13-12) or CRISP[R94](#page-15-19) screening would complement our findings by elucidating species-specific colonization mechanisms. Furthermore, our analyses revealed significant overlap in CFs among gut microbesfrom human and mouse; however, expanding to a broader set of mammalian species could enhance statistical power and uncover new CFs, providing deeper insights into CF host specificity.

#### RESOURCE AVAILABILITY

#### <span id="page-12-2"></span>Lead contact

Requests for information and reagents should be directed to Saeed Tavazoie ([st2744@columbia.edu\)](mailto:st2744@columbia.edu).

#### Materials availability

Further information and requests for resources and reagents should be directed to the [lead contact](#page-12-2). All unique/stable reagents generated in this study are available from the [lead contact](#page-12-2) with a completed materials transfer agreement.

#### <span id="page-12-1"></span>Data and code availability

The computational tool is available at [https://tavazoielab.c2b2.columbia.edu/](https://tavazoielab.c2b2.columbia.edu/GHA) [GHA.](https://tavazoielab.c2b2.columbia.edu/GHA) The processed phylogenetic profile data and downstream analysis code can be downloaded from Zenodo: [https://doi.org/10.5281/zenodo.12516934.](https://doi.org/10.5281/zenodo.12516934) The sequencing results can be accessed through SRA under SRA: PRJNA1126302.

#### ACKNOWLEDGMENTS

We thank the Tavazoie laboratories for insightful advice and enlightening discussions throughout the project. We thank Mark Goulian for sharing the MP strains. We appreciate Zhenrun J. Zhang and Jongwon Im for advice on the mouse colonization experiments. We also thank Mo Xu, Yihui Shen, and Carlotta Ronda for their enlightening discussions. We thank Lama Nazzal and Alexa Nicolas for insightful comments on the manuscript. The work was supported by grants from NIH (R01AI077562 and R01GM139215 to S.T.). S.F.T. was supported by a U54 grant from the National Cancer Institute of the National Institute of Health award U54CA261701, an NCI R35 grant award R35CA27444602, and NCI grant award R01CA257153; the Breast Cancer Research Foundation; and the Black Family Foundation. M.T. was supported by an NIH award (UL1TR001866).

## AUTHOR CONTRIBUTIONS

M.L. and S.T. conceived the study. M.L. developed the computational pipeline and performed data analysis and experiments. S.F.T. oversaw the mouse experiments. S.B.B. assisted with validation experiments. M.L., M.T., and N.M. performed the mouse experiments. W.J. advised on bacterial genetics and GoF plasmid design. P.O. assisted with developing barcode-seq. M.L. and S.T. wrote the paper. S.B.B., P.O., W.J., and S.F.T. reviewed and edited the paper.

## DECLARATION OF INTERESTS

Columbia University has filed a patent application based on this work. S.F.T. is a member of *Cell*'s advisory board.

#### STAR+METHODS

Detailed methods are provided in the online version of this paper and include the following:

- d [KEY RESOURCES TABLE](#page-17-1)
- d [EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS](#page-18-0)
  - B Mouse model for intestinal colonization
- d [METHOD DETAILS](#page-18-1)
  - B Genomes data curation
  - B Protein alignment
  - B Phylogenetic profiles (PP)
  - B Protein-habitat association
  - B Procedures for enhancing pipeline speed
  - B Colonization factor (CF) discovery
  - B Colonization module (CM) discovery
  - B Functional annotation of CFs and CMs
  - B Calculating inter- and intra-taxa distance
  - B Deduplication of NCBI pdp *E. coli* genomes
  - B Searching CFs against the GTDB database
  - B Quantifying phylogenetic signal associated with each CF
  - B Culture conditions
  - B Bacterial strains
  - B Plasmid cloning
  - B Mouse model for intestinal colonization
  - B Bacterial inoculum
  - B *In vivo* fitness of *E. coli* MP strain
  - B Genomic barcode system
  - B Evaluation of in vivo fitness of MG1655 strain
- d [QUANTIFICATION AND STATISTICAL ANALYSIS](#page-24-0)

### SUPPLEMENTAL INFORMATION

Supplemental information can be found online at [https://doi.org/10.1016/j.cell.](https://doi.org/10.1016/j.cell.2025.03.010) [2025.03.010](https://doi.org/10.1016/j.cell.2025.03.010).

Received: August 26, 2024 Revised: December 2, 2024 Accepted: March 6, 2025

Published: April 4, 2025; Corrected online: April 10, 2025

## REFERENCES

- <span id="page-12-0"></span>1. Devlin, A.S., Marcobal, A., Dodd, D., Nayfach, S., Plummer, N., Meyer, T., Pollard, K.S., Sonnenburg, J.L., and Fischbach, M.A. (2016). Modulation of a Circulating Uremic Solute via Rational Genetic Manipulation of the Gut Microbiota. Cell Host Microbe *20*, 709–715. [https://doi.org/10.](https://doi.org/10.1016/j.chom.2016.10.021) [1016/j.chom.2016.10.021](https://doi.org/10.1016/j.chom.2016.10.021).
- 2. Guo, C.-J., Allen, B.M., Hiam, K.J., Dodd, D., Van Treuren, W., Higginbottom, S., Nagashima, K., Fischer, C.R., Sonnenburg, J.L., Spitzer, M.H., et al. (2019). Depletion of microbiome-derived molecules in the host using Clostridium genetics. Science *366*, eaav1282. [https://doi.org/10.](https://doi.org/10.1126/science.aav1282) [1126/science.aav1282.](https://doi.org/10.1126/science.aav1282)
- 3. Sun, S., Luo, L., Liang, W., Yin, Q., Guo, J., Rush, A.M., Lv, Z., Liang, Q., Fischbach, M.A., Sonnenburg, J.L., et al. (2020). Bifidobacterium alters the gut microbiota and modulates the functional metabolism of T regulatory cells in the context of immune checkpoint blockade. Proc. Natl. Acad. Sci. USA *117*, 27509–27515. [https://doi.org/10.1073/pnas.](https://doi.org/10.1073/pnas.1921223117) [1921223117](https://doi.org/10.1073/pnas.1921223117).
- 4. Chen, Y.E., Bousbaine, D., Veinbachs, A., Atabakhsh, K., Dimas, A., Yu, V.K., Zhao, A., Enright, N.J., Nagashima, K., Belkaid, Y., et al. (2023). Engineered skin bacteria induce antitumor T cell responses against melanoma. Science *380*, 203–210. [https://doi.org/10.1126/science.abp9563.](https://doi.org/10.1126/science.abp9563)
- 5. Din, M.O., Danino, T., Prindle, A., Skalak, M., Selimkhanov, J., Allen, K., Julio, E., Atolia, E., Tsimring, L.S., Bhatia, S.N., et al. (2016). Synchronized cycles of bacterial lysis for in vivo delivery. Nature *536*, 81–85. [https://doi.org/10.1038/nature18930.](https://doi.org/10.1038/nature18930)

## Article

![](_page_13_Picture_1.jpeg)

- 6. Gurbatri, C.R., Arpaia, N., and Danino, T. (2022). Engineering bacteria as interactive cancer therapies. Science *378*, 858–864. [https://doi.org/10.](https://doi.org/10.1126/science.add9667) [1126/science.add9667](https://doi.org/10.1126/science.add9667).
- 7. Savage, T.M., Vincent, R.L., Rae, S.S., Huang, L.H., Ahn, A., Pu, K., Li, F., de Los Santos-Alexis, K., Coker, C., Danino, T., et al. (2023). Chemokines expressed by engineered bacteria recruit and orchestrate antitumor immunity. Sci. Adv. *9*, eadc9436. <https://doi.org/10.1126/sciadv.adc9436>.
- 8. Hahn, J., Ding, S., Im, J., Harimoto, T., Leong, K.W., and Danino, T. (2024). Bacterial therapies at the interface of synthetic biology and nanomedicine. Nat. Rev. Bioeng. *2*, 120–135. [https://doi.org/10.1038/](https://doi.org/10.1038/s44222-023-00119-4) [s44222-023-00119-4](https://doi.org/10.1038/s44222-023-00119-4).
- 9. Vincent, R.L., Gurbatri, C.R., Li, F., Vardoshvili, A., Coker, C., Im, J., Ballister, E.R., Rouanne, M., Savage, T., de los Santos-Alexis, K., et al. (2023). Probiotic-guided CAR-T cells for solid tumor targeting. Science *382*, 211–218. [https://doi.org/10.1126/science.add7034.](https://doi.org/10.1126/science.add7034)
- 10. Lawson, C.E., Harcombe, W.R., Hatzenpichler, R., Lindemann, S.R., Lo¨ ffler, F.E., O'Malley, M.A., Garcı´a Martı´n, H., Pfleger, B.F., Raskin, L., Venturelli, O.S., et al. (2019). Common principles and best practices for engineering microbiomes. Nat. Rev. Microbiol. *17*, 725–741. [https://doi.](https://doi.org/10.1038/s41579-019-0255-9) [org/10.1038/s41579-019-0255-9](https://doi.org/10.1038/s41579-019-0255-9).
- <span id="page-13-0"></span>11. Brandl, K., Plitas, G., Mihu, C.N., Ubeda, C., Jia, T., Fleisher, M., Schnabl, B., DeMatteo, R.P., and Pamer, E.G. (2008). Vancomycin-resistant enterococci exploit antibiotic-induced innate immune deficits. Nature *455*, 804–807. <https://doi.org/10.1038/nature07250>.
- 12. Kim, S.G., Becattini, S., Moody, T.U., Shliaha, P.V., Littmann, E.R., Seok, R., Gjonbalaj, M., Eaton, V., Fontana, E., Amoretti, L., et al. (2019). Microbiota-derived lantibiotic restores resistance against vancomycin-resistant Enterococcus. Nature *572*, 665–669. [https://doi.org/10.1038/](https://doi.org/10.1038/s41586-019-1501-z) [s41586-019-1501-z.](https://doi.org/10.1038/s41586-019-1501-z)
- 13. Shan, Y., Lee, M., and Chang, E.B. (2022). The Gut Microbiome and Inflammatory Bowel Diseases. Annu. Rev. Med. *73*, 455–468. [https://doi.](https://doi.org/10.1146/annurev-med-042320-021020) [org/10.1146/annurev-med-042320-021020](https://doi.org/10.1146/annurev-med-042320-021020).
- 14. Caruso, R., Lo, B.C., and Nu´ n˜ ez, G. (2020). Host-microbiota interactions in inflammatory bowel disease. Nat. Rev. Immunol. *20*, 411–426. [https://](https://doi.org/10.1038/s41577-019-0268-7) [doi.org/10.1038/s41577-019-0268-7](https://doi.org/10.1038/s41577-019-0268-7).
- <span id="page-13-1"></span>15. Louie, T., Golan, Y., Khanna, S., Bobilev, D., Erpelding, N., Fratazzi, C., Carini, M., Menon, R., Ruisi, M., Norman, J.M., et al. (2023). VE303, a Defined Bacterial Consortium, for Prevention of Recurrent Clostridioides difficile Infection: A Randomized Clinical Trial. JAMA *329*, 1356–1366. [https://doi.org/10.1001/jama.2023.4314.](https://doi.org/10.1001/jama.2023.4314)
- <span id="page-13-2"></span>16. Dsouza, M., Menon, R., Crossette, E., Bhattarai, S.K., Schneider, J., Kim, Y.G., Reddy, S., Caballero, S., Felix, C., Cornacchione, L., et al. (2022). Colonization of the live biotherapeutic product VE303 and modulation of the microbiota and metabolites in healthy volunteers. Cell Host Microbe *30*, 583–598.e8. <https://doi.org/10.1016/j.chom.2022.03.016>.
- <span id="page-13-3"></span>17. Goodman, A.L., McNulty, N.P., Zhao, Y., Leip, D., Mitra, R.D., Lozupone, C.A., Knight, R., and Gordon, J.I. (2009). Identifying genetic determinants needed to establish a human gut symbiont in its habitat. Cell Host Microbe *6*, 279–289. [https://doi.org/10.1016/j.chom.2009.08.003.](https://doi.org/10.1016/j.chom.2009.08.003)
- <span id="page-13-11"></span>18. Wu, M., McNulty, N.P., Rodionov, D.A., Khoroshkin, M.S., Griffin, N.W., Cheng, J., Latreille, P., Kerstetter, R.A., Terrapon, N., Henrissat, B., et al. (2015). Genetic determinants of in vivo fitness and diet responsiveness in multiple human gut Bacteroides. Science *350*, aac5992. [https://](https://doi.org/10.1126/science.aac5992) [doi.org/10.1126/science.aac5992](https://doi.org/10.1126/science.aac5992).
- 19. Liu, C.H., Lee, S.M., Vanlare, J.M., Kasper, D.L., and Mazmanian, S.K. (2008). Regulation of surface architecture by symbiotic bacteria mediates host colonization. Proc. Natl. Acad. Sci. USA *105*, 3951–3956. [https://](https://doi.org/10.1073/pnas.0709266105) [doi.org/10.1073/pnas.0709266105](https://doi.org/10.1073/pnas.0709266105).
- 20. Donaldson, G.P., Chou, W.C., Manson, A.L., Rogov, P., Abeel, T., Bochicchio, J., Ciulla, D., Melnikov, A., Ernst, P.B., Chu, H., et al. (2020). Spatially distinct physiology of Bacteroides fragilis within the proximal colon of gnotobiotic mice. Nat. Microbiol. *5*, 746–756. [https://doi.org/](https://doi.org/10.1038/s41564-020-0683-3) [10.1038/s41564-020-0683-3.](https://doi.org/10.1038/s41564-020-0683-3)

- <span id="page-13-10"></span>21. Shepherd, E.S., DeLoache, W.C., Pruss, K.M., Whitaker, W.R., and Sonnenburg, J.L. (2018). An exclusive metabolic niche enables strain engraftment in the gut microbiota. Nature *557*, 434–438. [https://doi.](https://doi.org/10.1038/s41586-018-0092-4) [org/10.1038/s41586-018-0092-4.](https://doi.org/10.1038/s41586-018-0092-4)
- 22. Lee, S.M., Donaldson, G.P., Mikulski, Z., Boyajian, S., Ley, K., and Mazmanian, S.K. (2013). Bacterial colonization factors control specificity and stability of the gut microbiota. Nature *501*, 426–429. [https://doi.org/10.](https://doi.org/10.1038/nature12447) [1038/nature12447.](https://doi.org/10.1038/nature12447)
- <span id="page-13-12"></span>23. Jung, H.J., Littmann, E.R., Seok, R., Leiner, I.M., Taur, Y., Peled, J., van den Brink, M., Ling, L., Chen, L., Kreiswirth, B.N., et al. (2019). Genome-Wide Screening for Enteric Colonization Factors in Carbapenem-Resistant ST258 Klebsiella pneumoniae. mBio *10*, e02663-18. [https://](https://doi.org/10.1128/mBio.02663-18) [doi.org/10.1128/mBio.02663-18](https://doi.org/10.1128/mBio.02663-18).
- 24. Fu, Y., Waldor, M.K., and Mekalanos, J.J. (2013). Tn-Seq analysis of Vibrio cholerae intestinal colonization reveals a role for T6SS-mediated antibacterial activity in the host. Cell Host Microbe *14*, 652–663. [https://doi.](https://doi.org/10.1016/j.chom.2013.11.001) [org/10.1016/j.chom.2013.11.001.](https://doi.org/10.1016/j.chom.2013.11.001)
- 25. Kennedy, M.S., Zhang, M., DeLeon, O., Bissell, J., Trigodet, F., Lolans, K., Temelkova, S., Carroll, K.T., Fiebig, A., Deutschbauer, A., et al. (2023). Dynamic genetic adaptation of Bacteroides thetaiotaomicron during murine gut colonization. Cell Rep. *42*, 113009. [https://doi.org/](https://doi.org/10.1016/j.celrep.2023.113009) [10.1016/j.celrep.2023.113009.](https://doi.org/10.1016/j.celrep.2023.113009)
- 26. Shiver, A.L., Sun, J., Culver, R., Violette, A., Wynter, C., Nieckarz, M., Mattiello, S.P., Sekhon, P.K., Friess, L., Carlson, H.K., et al. (2023). A mutant fitness compendium in Bifidobacteria reveals molecular determinants of colonization and host-microbe interactions. Preprint at bioRxiv. [https://doi.org/10.1101/2023.08.29.555234.](https://doi.org/10.1101/2023.08.29.555234)
- <span id="page-13-4"></span>27. Guerrero-Egido, G., Pintado, A., Bretscher, K.M., Arias-Giraldo, L.M., Paulson, J.N., Spaink, H.P., Claessen, D., Ramos, C., Cazorla, F.M., Medema, M.H., et al. (2024). bacLIFE: a user-friendly computational workflow for genome analysis and prediction of lifestyle-associated genes in bacteria. Nat. Commun. *15*, 2072. [https://doi.org/10.1038/s41467-](https://doi.org/10.1038/s41467-024-46302-y) [024-46302-y.](https://doi.org/10.1038/s41467-024-46302-y)
- <span id="page-13-5"></span>28. Xiao, Y., Zhao, J., Zhang, H., Zhai, Q., and Chen, W. (2021). Mining genome traits that determine the different gut colonization potential of Lactobacillus and Bifidobacterium species. Microb. Genom. *7*, 000581. [https://doi.org/10.1099/mgen.0.000581.](https://doi.org/10.1099/mgen.0.000581)
- <span id="page-13-6"></span>29. Nayfach, S., Roux, S., Seshadri, R., Udwary, D., Varghese, N., Schulz, F., Wu, D., Paez-Espino, D., Chen, I.M., Huntemann, M., et al. (2021). A genomic catalog of Earth's microbiomes. Nat. Biotechnol. *39*, 499–509. <https://doi.org/10.1038/s41587-020-0718-6>.
- 30. Tully, B.J., Graham, E.D., and Heidelberg, J.F. (2018). The reconstruction of 2,631 draft metagenome-assembled genomes from the global oceans. Sci. Data *5*, 170203. <https://doi.org/10.1038/sdata.2017.203>.
- <span id="page-13-7"></span>31. Human Microbiome Project Consortium (2012). Structure, function and diversity of the healthy human microbiome. Nature *486*, 207–214. <https://doi.org/10.1038/nature11234>.
- <span id="page-13-8"></span>32. Thompson, L.R., Sanders, J.G., McDonald, D., Amir, A., Ladau, J., Locey, K.J., Prill, R.J., Tripathi, A., Gibbons, S.M., Ackermann, G., et al. (2017). A communal catalogue reveals Earth's multiscale microbial diversity. Nature *551*, 457–463. [https://doi.org/10.1038/nature24621.](https://doi.org/10.1038/nature24621)
- 33. Nayfach, S., Shi, Z.J., Seshadri, R., Pollard, K.S., and Kyrpides, N.C. (2019). New insights from uncultivated genomes of the global human gut microbiome. Nature *568*, 505–510. [https://doi.org/10.1038/s41586-](https://doi.org/10.1038/s41586-019-1058-x) [019-1058-x.](https://doi.org/10.1038/s41586-019-1058-x)
- 34. Hug, L.A., Baker, B.J., Anantharaman, K., Brown, C.T., Probst, A.J., Castelle, C.J., Butterfield, C.N., Hernsdorf, A.W., Amano, Y., Ise, K., et al. (2016). A new view of the tree of life. Nat. Microbiol. *1*, 16048. [https://](https://doi.org/10.1038/nmicrobiol.2016.48) [doi.org/10.1038/nmicrobiol.2016.48](https://doi.org/10.1038/nmicrobiol.2016.48).
- <span id="page-13-9"></span>35. Coelho, L.P., Alves, R., Del Rı´o, A´ .R., Myers, P.N., Cantalapiedra, C.P., Giner-Lamia, J., Schmidt, T.S., Mende, D.R., Orakov, A., Letunic, I., et al. (2022). Towards the biogeography of prokaryotic genes. Nature *601*, 252–256. [https://doi.org/10.1038/s41586-021-04233-4.](https://doi.org/10.1038/s41586-021-04233-4)

![](_page_14_Picture_0.jpeg)

![](_page_14_Picture_1.jpeg)

- <span id="page-14-0"></span>36. Rodrı´guez Del Rı´o, A´ ., Giner-Lamia, J., Cantalapiedra, C.P., Botas, J., Deng, Z., Herna´ ndez-Plaza, A., Munar-Palmer, M., Santamarı´a-Hernando, S., Rodrı´guez-Herva, J.J., Ruscheweyh, H.J., et al. (2024). Functional and evolutionary significance of unknown genes from uncultivated taxa. Nature *626*, 377–384. [https://doi.org/10.1038/s41586-023-](https://doi.org/10.1038/s41586-023-06955-z) [06955-z.](https://doi.org/10.1038/s41586-023-06955-z)
- <span id="page-14-1"></span>37. Jim, K., Parmar, K., Singh, M., and Tavazoie, S. (2004). A cross-genomic approach for systematic mapping of phenotypic traits to genes. Genome Res. *14*, 109–115. <https://doi.org/10.1101/gr.1586704>.
- <span id="page-14-2"></span>38. Slonim, N., Elemento, O., and Tavazoie, S. (2006). Ab initio genotypephenotype association reveals intrinsic modularity in genetic networks. Mol. Syst. Biol. *2*, 2006.0005. [https://doi.org/10.1038/msb4100047.](https://doi.org/10.1038/msb4100047)
- <span id="page-14-3"></span>39. Surette, M.G., Miller, M.B., and Bassler, B.L. (1999). Quorum sensing in Escherichia coli, Salmonella typhimurium, and Vibrio harveyi: a new family of genes responsible for autoinducer production. Proc. Natl. Acad. Sci. USA *96*, 1639–1644. [https://doi.org/10.1073/pnas.96.4.1639.](https://doi.org/10.1073/pnas.96.4.1639)
- <span id="page-14-4"></span>40. Vendeville, A., Winzer, K., Heurlier, K., Tang, C.M., and Hardie, K.R. (2005). Making 'sense' of metabolism: autoinducer-2, LuxS and pathogenic bacteria. Nat. Rev. Microbiol. *3*, 383–396. [https://doi.org/10.](https://doi.org/10.1038/nrmicro1146) [1038/nrmicro1146](https://doi.org/10.1038/nrmicro1146).
- <span id="page-14-5"></span>41. Gagarinova, A., Stewart, G., Samanfar, B., Phanse, S., White, C.A., Aoki, H., Deineko, V., Beloglazova, N., Yakunin, A.F., Golshani, A., et al. (2016). Systematic Genetic Screens Reveal the Dynamic Global Functional Organization of the Bacterial Translation Machinery. Cell Rep. *17*, 904–916. [https://doi.org/10.1016/j.celrep.2016.09.040.](https://doi.org/10.1016/j.celrep.2016.09.040)
- <span id="page-14-6"></span>42. Wicker-Planquart, C., Foucher, A.E., Louwagie, M., Britton, R.A., and Jault, J.M. (2008). Interactions of an essential Bacillus subtilis GTPase, YsxC, with ribosomes. J. Bacteriol. *190*, 681–690. [https://doi.org/10.](https://doi.org/10.1128/JB.01193-07) [1128/JB.01193-07](https://doi.org/10.1128/JB.01193-07).
- 43. Schaefer, L., Uicker, W.C., Wicker-Planquart, C., Foucher, A.E., Jault, J.M., and Britton, R.A. (2006). Multiple GTPases participate in the assembly of the large ribosomal subunit in Bacillus subtilis. J. Bacteriol. *188*, 8252–8258. [https://doi.org/10.1128/JB.01213-06.](https://doi.org/10.1128/JB.01213-06)
- 44. Ni, X., Davis, J.H., Jain, N., Razi, A., Benlekbir, S., McArthur, A.G., Rubinstein, J.L., Britton, R.A., Williamson, J.R., and Ortega, J. (2016). YphC and YsxC GTPases assist the maturation of the central protuberance, GTPase associated region and functional core of the 50S ribosomal subunit. Nucleic Acids Res. *44*, 8442–8455. [https://doi.org/10.1093/nar/](https://doi.org/10.1093/nar/gkw678) [gkw678.](https://doi.org/10.1093/nar/gkw678)
- 45. Cooper, E.L., Garcı´a-Lara, J., and Foster, S.J. (2009). YsxC, an essential protein in Staphylococcus aureus crucial for ribosome assembly/stability. BMC Microbiol. *9*, 266. <https://doi.org/10.1186/1471-2180-9-266>.
- <span id="page-14-7"></span>46. Bologna, F.P., Campos-Bermudez, V.A., Saavedra, D.D., Andreo, C.S., and Drincovich, M.F. (2010). Characterization of Escherichia coli EutD: a phosphotransacetylase of the ethanolamine operon. J. Microbiol. *48*, 629–636. [https://doi.org/10.1007/s12275-010-0091-0.](https://doi.org/10.1007/s12275-010-0091-0)
- <span id="page-14-8"></span>47. Brinsmade, S.R., and Escalante-Semerena, J.C. (2004). The eutD gene of Salmonella enterica encodes a protein with phosphotransacetylase enzyme activity. J. Bacteriol. *186*, 1890–1892. [https://doi.org/10.1128/](https://doi.org/10.1128/JB.186.6.1890-1892.2004) [JB.186.6.1890-1892.2004](https://doi.org/10.1128/JB.186.6.1890-1892.2004).
- <span id="page-14-9"></span>48. Wang, M., Osborn, L.J., Jain, S., Meng, X., Weakley, A., Yan, J., Massey, W.J., Varadharajan, V., Horak, A., Banerjee, R., et al. (2023). Strain dropouts reveal interactions that govern the metabolic output of the gut microbiome. Cell *186*, 2839–2852.e21. [https://doi.org/10.1016/j.cell.2023.](https://doi.org/10.1016/j.cell.2023.05.037) [05.037.](https://doi.org/10.1016/j.cell.2023.05.037)
- <span id="page-14-10"></span>49. Pen˜ a-Dı´az, J., Woodward, S.E., Creus-Cuadros, A., Serapio-Palacios, A., Ortiz-Jime´ nez, S., Deng, W., and Finlay, B.B. (2023). Quorum sensing modulates bacterial virulence and colonization dynamics of the gastrointestinal pathogen Citrobacter rodentium. Gut Microbes *15*, 2267189. [https://doi.org/10.1080/19490976.2023.2267189.](https://doi.org/10.1080/19490976.2023.2267189)
- <span id="page-14-11"></span>50. Yang, Y., Nguyen, M., Khetrapal, V., Sonnert, N.D., Martin, A.L., Chen, H., Kriegel, M.A., and Palm, N.W. (2022). Within-host evolution of a gut pathobiont facilitates liver translocation. Nature *607*, 563–570. [https://doi.](https://doi.org/10.1038/s41586-022-04949-x) [org/10.1038/s41586-022-04949-x.](https://doi.org/10.1038/s41586-022-04949-x)

- <span id="page-14-12"></span>51. Hullahalli, K., and Waldor, M.K. (2021). Pathogen clonal expansion underlies multiorgan dissemination and organ-specific outcomes during murine systemic infection. eLife *10*, e70910. [https://doi.org/10.7554/eL](https://doi.org/10.7554/eLife.70910)[ife.70910](https://doi.org/10.7554/eLife.70910).
- <span id="page-14-13"></span>52. Russell, B.J., Brown, S.D., Siguenza, N., Mai, I., Saran, A.R., Lingaraju, A., Maissy, E.S., Dantas Machado, A.C., Pinto, A.F.M., Sanchez, C., et al. (2022). Intestinal transgene delivery with native E. coli chassis allows persistent physiological changes. Cell *185*, 3263–3277.e15. <https://doi.org/10.1016/j.cell.2022.06.050>.
- <span id="page-14-15"></span>53. Anderson, E.S. (1975). Viability of, and transfer of a plasmid from, E. coli K12 in human intestine. Nature *255*, 502–504. [https://doi.org/10.1038/](https://doi.org/10.1038/255502a0) [255502a0](https://doi.org/10.1038/255502a0).
- <span id="page-14-16"></span>54. Smith, H.W. (1975). Survival of orally administered E. coli K 12 in alimentary tract of man. Nature *255*, 500–502. [https://doi.org/10.1038/](https://doi.org/10.1038/255500a0) [255500a0](https://doi.org/10.1038/255500a0).
- <span id="page-14-14"></span>55. Lasaro, M., Liu, Z., Bishar, R., Kelly, K., Chattopadhyay, S., Paul, S., Sokurenko, E., Zhu, J., and Goulian, M. (2014). Escherichia coli isolate for studying colonization of the mouse intestine and its application to twocomponent signaling knockouts. J. Bacteriol. *196*, 1723–1732. [https://](https://doi.org/10.1128/JB.01296-13) [doi.org/10.1128/JB.01296-13](https://doi.org/10.1128/JB.01296-13).
- <span id="page-14-19"></span>56. Datsenko, K.A., and Wanner, B.L. (2000). One-step inactivation of chromosomal genes in Escherichia coli K-12 using PCR products. Proc. Natl. Acad. Sci. USA *97*, 6640–6645. [https://doi.org/10.1073/](https://doi.org/10.1073/pnas.120163297) [pnas.120163297](https://doi.org/10.1073/pnas.120163297).
- <span id="page-14-17"></span>57. Furuno, S., Watanabe-Murakami, Y., Takebe-Suzuki, N., and Yamaguchi, K. (2000). Negative control of plasmid pSC101 replication by increased concentrations of both initiator protein and iterons. J. Gen. Appl. Microbiol. *46*, 29–37. [https://doi.org/10.2323/jgam.46.29.](https://doi.org/10.2323/jgam.46.29)
- <span id="page-14-18"></span>58. Thompson, M.G., Sedaghatian, N., Barajas, J.F., Wehrs, M., Bailey, C.B., Kaplan, N., Hillson, N.J., Mukhopadhyay, A., and Keasling, J.D. (2018). Isolation and characterization of novel mutations in the pSC101 origin that increase copy number. Sci. Rep. *8*, 1590. [https://doi.org/10.1038/](https://doi.org/10.1038/s41598-018-20016-w) [s41598-018-20016-w](https://doi.org/10.1038/s41598-018-20016-w).
- <span id="page-14-20"></span>59. von Mering, C., Hugenholtz, P., Raes, J., Tringe, S.G., Doerks, T., Jensen, L.J., Ward, N., and Bork, P. (2007). Quantitative phylogenetic assessment of microbial communities in diverse environments. Science *315*, 1126–1130. <https://doi.org/10.1126/science.1133420>.
- <span id="page-14-21"></span>60. Parks, D.H., Chuvochina, M., Rinke, C., Mussig, A.J., Chaumeil, P.A., and Hugenholtz, P. (2022). GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. Nucleic Acids Res. *50*, D785– D794. [https://doi.org/10.1093/nar/gkab776.](https://doi.org/10.1093/nar/gkab776)
- <span id="page-14-22"></span>61. Zhou, C., Xu, Q., He, S., Ye, W., Cao, R., Wang, P., Ling, Y., Yan, X., Wang, Q., and Zhang, G. (2020). GTDB: an integrated resource for glycosyltransferase sequences and annotations. Database (Oxford), baaa047. <https://doi.org/10.1093/database/baaa047>.
- <span id="page-14-23"></span>62. Steinegger, M., and So¨ ding, J. (2017). MMseqs2 enables sensitive protein sequence searching for the analysis of massive data sets. Nat. Biotechnol. *35*, 1026–1028. <https://doi.org/10.1038/nbt.3988>.
- <span id="page-14-24"></span>63. Hauser, M., Steinegger, M., and So¨ ding, J. (2016). MMseqs software suite for fast and deep clustering and searching of large protein sequence sets. Bioinformatics *32*, 1323–1330. [https://doi.org/10.1093/](https://doi.org/10.1093/bioinformatics/btw006) [bioinformatics/btw006](https://doi.org/10.1093/bioinformatics/btw006).
- <span id="page-14-26"></span>64. Park, F., Gajiwala, K., Eroshkina, G., Furlong, E., He, D., Batiyenko, Y., Romero, R., Christopher, J., Badger, J., Hendle, J., et al. (2004). Crystal structure of YIGZ, a conserved hypothetical protein from Escherichia coli k12 with a novel fold. Proteins *55*, 775–777. [https://doi.org/10.1002/](https://doi.org/10.1002/prot.20087) [prot.20087](https://doi.org/10.1002/prot.20087).
- <span id="page-14-25"></span>65. Harjes, E., Jameson, G.B., Tu, Y.H., Burr, N., Loo, T.S., Goroncy, A.K., Edwards, P.J.B., Harjes, S., Munro, B., Go¨ bl, C., et al. (2021). Experimentally based structural model of Yih1 provides insight into its function in controlling the key translational regulator Gcn2. FEBS Lett. *595*, 324–340. [https://doi.org/10.1002/1873-3468.13990.](https://doi.org/10.1002/1873-3468.13990)

## Article

![](_page_15_Picture_1.jpeg)

- 66. Silva, R.C., Dautel, M., Di Genova, B.M., Amberg, D.C., Castilho, B.A., and Sattlegger, E. (2015). The Gcn2 Regulator Yih1 Interacts with the Cyclin Dependent Kinase Cdc28 and Promotes Cell Cycle Progression through G2/M in Budding Yeast. PLoS One *10*, e0131070. [https://doi.](https://doi.org/10.1371/journal.pone.0131070) [org/10.1371/journal.pone.0131070](https://doi.org/10.1371/journal.pone.0131070).
- <span id="page-15-8"></span>67. Cambiaghi, T.D., Pereira, C.M., Shanmugam, R., Bolech, M., Wek, R.C., Sattlegger, E., and Castilho, B.A. (2014). Evolutionarily conserved IMPACT impairs various stress responses that require GCN1 for activating the eIF2 kinase GCN2. Biochem. Biophys. Res. Commun. *443*, 592–597. <https://doi.org/10.1016/j.bbrc.2013.12.021>.
- 68. Waller, T., Lee, S.J., and Sattlegger, E. (2012). Evidence that Yih1 resides in a complex with ribosomes. FEBS J. *279*, 1761–1776. [https://doi.org/](https://doi.org/10.1111/j.1742-4658.2012.08553.x) [10.1111/j.1742-4658.2012.08553.x](https://doi.org/10.1111/j.1742-4658.2012.08553.x).
- 69. Sattlegger, E., Barbosa, J.A.R.G., Moraes, M.C.S., Martins, R.M., Hinnebusch, A.G., and Castilho, B.A. (2011). Gcn1 and actin binding to Yih1: implications for activation of the eIF2 kinase GCN2. J. Biol. Chem. *286*, 10341–10355. <https://doi.org/10.1074/jbc.M110.171587>.
- 70. Sattlegger, E., Swanson, M.J., Ashcraft, E.A., Jennings, J.L., Fekete, R.A., Link, A.J., and Hinnebusch, A.G. (2004). YIH1 is an actin-binding protein that inhibits protein kinase GCN2 and impairs general amino acid control when overexpressed. J. Biol. Chem. *279*, 29952–29962. <https://doi.org/10.1074/jbc.M404009200>.
- <span id="page-15-0"></span>71. Sunagawa, S., Coelho, L.P., Chaffron, S., Kultima, J.R., Labadie, K., Salazar, G., Djahanschiri, B., Zeller, G., Mende, D.R., Alberti, A., et al. (2015). Ocean plankton. Structure and function of the global ocean microbiome. Science *348*, 1261359. <https://doi.org/10.1126/science.1261359>.
- <span id="page-15-20"></span>72. Beresford-Jones, B.S., Forster, S.C., Stares, M.D., Notley, G., Viciani, E., Browne, H.P., Boehmler, D.J., Soderholm, A.T., Kumar, N., Vervier, K., et al. (2022). The Mouse Gastrointestinal Bacteria Catalogue enables translation between the mouse and human gut microbiotas via functional mapping. Cell Host Microbe *30*, 124–138.e8. [https://doi.org/10.1016/j.](https://doi.org/10.1016/j.chom.2021.12.003) [chom.2021.12.003.](https://doi.org/10.1016/j.chom.2021.12.003)
- <span id="page-15-21"></span>73. Mukherjee, S., Stamatis, D., Bertsch, J., Ovchinnikova, G., Sundaramurthi, J.C., Lee, J., Kandimalla, M., Chen, I.-M.A., Kyrpides, N.C., and Reddy, T.B.K. (2021). Genomes OnLine Database (GOLD) v.8: overview and updates. Nucleic Acids Res. *49*, D723–D733. [https://doi.org/10.](https://doi.org/10.1093/nar/gkaa983) [1093/nar/gkaa983.](https://doi.org/10.1093/nar/gkaa983)
- <span id="page-15-22"></span>74. Chen, I.A., Chu, K., Palaniappan, K., Ratner, A., Huang, J., Huntemann, M., Hajek, P., Ritter, S., Varghese, N., Seshadri, R., et al. (2021). The IMG/M data management and analysis system v.6.0: new tools and advanced capabilities. Nucleic Acids Res. *49*, D751–D763. [https://doi.](https://doi.org/10.1093/nar/gkaa939) [org/10.1093/nar/gkaa939.](https://doi.org/10.1093/nar/gkaa939)
- <span id="page-15-1"></span>75. Nayfach, S., Camargo, A.P., Schulz, F., Eloe-Fadrosh, E., Roux, S., and Kyrpides, N.C. (2021). CheckV assesses the quality and completeness of metagenome-assembled viral genomes. Nat. Biotechnol. *39*, 578–585. <https://doi.org/10.1038/s41587-020-00774-7>.
- <span id="page-15-2"></span>76. Tyson, G.W., Chapman, J., Hugenholtz, P., Allen, E.E., Ram, R.J., Richardson, P.M., Solovyev, V.V., Rubin, E.M., Rokhsar, D.S., and Banfield, J.F. (2004). Community structure and metabolism through reconstruction of microbial genomes from the environment. Nature *428*, 37–43. [https://doi.org/10.1038/nature02340.](https://doi.org/10.1038/nature02340)
- <span id="page-15-3"></span>77. Laganenka, L., Lee, J.W., Malfertheiner, L., Dieterich, C.L., Fuchs, L., Piel, J., von Mering, C., Sourjik, V., and Hardt, W.D. (2023). Chemotaxis and autoinducer-2 signalling mediate colonization and contribute to coexistence of Escherichia coli strains in the murine gut. Nat. Microbiol. *8*, 204–217. <https://doi.org/10.1038/s41564-022-01286-7>.
- <span id="page-15-4"></span>78. Laganenka, L., and Sourjik, V. (2018). Autoinducer 2-Dependent Escherichia coli Biofilm Formation Is Enhanced in a Dual-Species Coculture. Appl. Environ. Microbiol. *84*, e02638-17. [https://doi.org/10.1128/AEM.](https://doi.org/10.1128/AEM.02638-17) [02638-17](https://doi.org/10.1128/AEM.02638-17).
- <span id="page-15-5"></span>79. Townsend, G.E., 2nd, Han, W., Schwalm, N.D., 3rd, Hong, X., Bencivenga-Barry, N.A., Goodman, A.L., and Groisman, E.A. (2020). A Master Regulator of Bacteroides thetaiotaomicron Gut Colonization Controls

- Carbohydrate Utilization and an Alternative Protein Synthesis Factor. mBio *11*, e03221-19. <https://doi.org/10.1128/mBio.03221-19>.
- <span id="page-15-6"></span>80. Han, W., Peng, B.Z., Wang, C., Townsend, G.E., Barry, N.A., Peske, F., Goodman, A.L., Liu, J., Rodnina, M.V., and Groisman, E.A. (2023). Gut colonization by Bacteroides requires translation by an EF-G paralog lacking GTPase activity. EMBO J. *42*, e112372. [https://doi.org/10.15252/](https://doi.org/10.15252/embj.2022112372) [embj.2022112372.](https://doi.org/10.15252/embj.2022112372)
- <span id="page-15-7"></span>81. Holden, E.R., Yasir, M., Turner, A.K., Wain, J., Charles, I.G., and Webber, M.A. (2021). Massively parallel transposon mutagenesis identifies temporally essential genes for biofilm formation in Escherichia coli. Microb. Genom. *7*, 000673. <https://doi.org/10.1099/mgen.0.000673>.
- <span id="page-15-9"></span>82. Butland, G., Peregrin-Alvarez, J.M., Li, J., Yang, W., Yang, X., Canadien, V., Starostine, A., Richards, D., Beattie, B., Krogan, N., et al. (2005). Interaction network containing conserved and essential protein complexes in Escherichia coli. Nature *433*, 531–537. [https://doi.org/10.1038/](https://doi.org/10.1038/nature03239) [nature03239.](https://doi.org/10.1038/nature03239)
- <span id="page-15-10"></span>83. Bradley, P.H., Nayfach, S., and Pollard, K.S. (2018). Phylogeny-corrected identification of microbial gene families relevant to human gut colonization. PLoS Comput. Biol. *14*, e1006242. [https://doi.org/10.](https://doi.org/10.1371/journal.pcbi.1006242) [1371/journal.pcbi.1006242.](https://doi.org/10.1371/journal.pcbi.1006242)
- <span id="page-15-11"></span>84. Levy, A., Salas Gonzalez, I., Mittelviefhaus, M., Clingenpeel, S., Herrera Paredes, S., Miao, J., Wang, K., Devescovi, G., Stillman, K., Monteiro, F., et al. (2017). Genomic features of bacterial adaptation to plants. Nat. Genet. *50*, 138–150. [https://doi.org/10.1038/s41588-017-0012-9.](https://doi.org/10.1038/s41588-017-0012-9)
- <span id="page-15-12"></span>85. Dutilh, B.E., Backus, L., Edwards, R.A., Wels, M., Bayjanov, J.R., and van Hijum, S.A.F.T. (2013). Explaining microbial phenotypes on a genomic scale: GWAS for microbes. Brief. Funct. Genomics *12*, 366–380. [https://doi.org/10.1093/bfgp/elt008.](https://doi.org/10.1093/bfgp/elt008)
- <span id="page-15-13"></span>86. Han, S., Van Treuren, W., Fischer, C.R., Merrill, B.D., DeFelice, B.C., Sanchez, J.M., Higginbottom, S.K., Guthrie, L., Fall, L.A., Dodd, D., et al. (2021). A metabolomics pipeline for the mechanistic interrogation of the gut microbiome. Nature *595*, 415–420. [https://doi.org/10.1038/](https://doi.org/10.1038/s41586-021-03707-9) [s41586-021-03707-9](https://doi.org/10.1038/s41586-021-03707-9).
- <span id="page-15-14"></span>87. VanEvery, H., Franzosa, E.A., Nguyen, L.H., and Huttenhower, C. (2023). Microbiome epidemiology and association studies in human health. Nat. Rev. Genet. *24*, 109–124. <https://doi.org/10.1038/s41576-022-00529-x>.
- <span id="page-15-15"></span>88. Hutson, M. (2023). Foldseek gives AlphaFold protein database a rapid search tool. Published online June 29, 2023. Nature. [https://doi.org/10.](https://doi.org/10.1038/d41586-023-02205-4) [1038/d41586-023-02205-4.](https://doi.org/10.1038/d41586-023-02205-4)
- 89. van Kempen, M., Kim, S.S., Tumescheit, C., Mirdita, M., Lee, J., Gilchrist, C.L.M., So¨ ding, J., and Steinegger, M. (2024). Fast and accurate protein structure search with Foldseek. Nat. Biotechnol. *42*, 243–246. [https://](https://doi.org/10.1038/s41587-023-01773-0) [doi.org/10.1038/s41587-023-01773-0](https://doi.org/10.1038/s41587-023-01773-0).
- 90. Barrio-Hernandez, I., Yeo, J., Ja¨ nes, J., Mirdita, M., Gilchrist, C.L.M., Wein, T., Varadi, M., Velankar, S., Beltrao, P., and Steinegger, M. (2023). Clustering predicted structures at the scale of the known protein universe. Nature *622*, 637–645. [https://doi.org/10.1038/s41586-023-](https://doi.org/10.1038/s41586-023-06510-w) [06510-w](https://doi.org/10.1038/s41586-023-06510-w).
- <span id="page-15-16"></span>91. Carini, P., Marsden, P.J., Leff, J.W., Morgan, E.E., Strickland, M.S., and Fierer, N. (2016). Relic DNA is abundant in soil and obscures estimates of soil microbial diversity. Nat. Microbiol. *2*, 16242. [https://doi.org/10.1038/](https://doi.org/10.1038/nmicrobiol.2016.242) [nmicrobiol.2016.242](https://doi.org/10.1038/nmicrobiol.2016.242).
- <span id="page-15-17"></span>92. Zhernakova, D.V., Wang, D., Liu, L., Andreu-Sa´ nchez, S., Zhang, Y., Ruiz-Moreno, A.J., Peng, H., Plomp, N., Del Castillo-Izquierdo, A´ ., Gacesa, R., et al. (2024). Host genetic regulation of human gut microbial structural variation. Nature *625*, 813–821. [https://doi.org/10.1038/](https://doi.org/10.1038/s41586-023-06893-w) [s41586-023-06893-w.](https://doi.org/10.1038/s41586-023-06893-w)
- <span id="page-15-18"></span>93. Goodrich, J.K., Davenport, E.R., Waters, J.L., Clark, A.G., and Ley, R.E. (2016). Cross-species comparisons of host genetic associations with the microbiome. Science *352*, 532–535. [https://doi.org/10.1126/science.](https://doi.org/10.1126/science.aad9379) [aad9379.](https://doi.org/10.1126/science.aad9379)
- <span id="page-15-19"></span>94. Jiang, W., Oikonomou, P., and Tavazoie, S. (2020). Comprehensive Genome-wide Perturbations via CRISPR Adaptation Reveal Complex

![](_page_16_Picture_0.jpeg)

![](_page_16_Picture_1.jpeg)

- Genetics of Antibiotic Sensitivity. Cell *180*, 1002–1017.e31. [https://doi.](https://doi.org/10.1016/j.cell.2020.02.007) [org/10.1016/j.cell.2020.02.007](https://doi.org/10.1016/j.cell.2020.02.007).
- <span id="page-16-9"></span>95. Parks, D.H., Imelfort, M., Skennerton, C.T., Hugenholtz, P., and Tyson, G.W. (2015). CheckM: assessing the quality of microbial genomes recovered from isolates, single cells, and metagenomes. Genome Res. *25*, 1043–1055. [https://doi.org/10.1101/gr.186072.114.](https://doi.org/10.1101/gr.186072.114)
- <span id="page-16-10"></span>96. Parks, D.H., Chuvochina, M., Waite, D.W., Rinke, C., Skarshewski, A., Chaumeil, P.A., and Hugenholtz, P. (2018). A standardized bacterial taxonomy based on genome phylogeny substantially revises the tree of life. Nat. Biotechnol. *36*, 996–1004. <https://doi.org/10.1038/nbt.4229>.
- <span id="page-16-11"></span>97. Chaumeil, P.A., Mussig, A.J., Hugenholtz, P., and Parks, D.H. (2019). GTDB-Tk: a toolkit to classify genomes with the Genome Taxonomy Database. Bioinformatics *36*, 1925–1927. [https://doi.org/10.1093/bioin](https://doi.org/10.1093/bioinformatics/btz848)[formatics/btz848](https://doi.org/10.1093/bioinformatics/btz848).
- <span id="page-16-2"></span>98. Buchfink, B., Xie, C., and Huson, D.H. (2015). Fast and sensitive protein alignment using DIAMOND. Nat. Methods *12*, 59–60. [https://doi.org/10.](https://doi.org/10.1038/nmeth.3176) [1038/nmeth.3176](https://doi.org/10.1038/nmeth.3176).
- <span id="page-16-3"></span>99. Buchfink, B., Reuter, K., and Drost, H.-G. (2021). Sensitive protein alignments at tree-of-life scale using DIAMOND. Nat. Methods *18*, 366–368. [https://doi.org/10.1038/s41592-021-01101-x.](https://doi.org/10.1038/s41592-021-01101-x)
- <span id="page-16-12"></span>100. Girgis, H.S., Liu, Y., Ryu, W.S., and Tavazoie, S. (2007). A comprehensive genetic characterization of bacterial motility. PLoS Genet. *3*, 1644–1660. <https://doi.org/10.1371/journal.pgen.0030154>.
- <span id="page-16-13"></span>101. van Dongen, S., and Abreu-Goodger, C. (2012). Using MCL to extract clusters from networks. Methods Mol. Biol. *804*, 281–295. [https://doi.](https://doi.org/10.1007/978-1-61779-361-5_15) [org/10.1007/978-1-61779-361-5\\_15.](https://doi.org/10.1007/978-1-61779-361-5_15)
- <span id="page-16-14"></span>102. Karp, P.D., Billington, R., Caspi, R., Fulcher, C.A., Latendresse, M., Kothari, A., Keseler, I.M., Krummenacker, M., Midford, P.E., Ong, Q., et al. (2019). The BioCyc collection of microbial genomes and metabolic pathways. Brief. Bioinform. *20*, 1085–1093. [https://doi.org/10.1093/bib/](https://doi.org/10.1093/bib/bbx085) [bbx085.](https://doi.org/10.1093/bib/bbx085)
- <span id="page-16-15"></span>103. Soudy, M., Anwar, A.M., Ahmed, E.A., Osama, A., Ezzeldin, S., Mahgoub, S., and Magdeldin, S. (2020). UniprotR: retrieving and visualizing protein sequence and functional information from Universal Protein Resource (UniProt knowledgebase). J. Proteomics *213*, 103613. [https://doi.org/](https://doi.org/10.1016/j.jprot.2019.103613) [10.1016/j.jprot.2019.103613.](https://doi.org/10.1016/j.jprot.2019.103613)

- <span id="page-16-16"></span>104. Supek, F., Bosnjak, M., Skunca, N., and Smuc, T. (2011). REVIGO sum marizes and visualizes long lists of gene ontology terms. PLoS One *6*, e21800. <https://doi.org/10.1371/journal.pone.0021800>.
- <span id="page-16-8"></span>105. Ondov, B.D., Treangen, T.J., Melsted, P., Mallonee, A.B., Bergman, N.H., Koren, S., and Phillippy, A.M. (2016). Mash: fast genome and metagenome distance estimation using MinHash. Genome Biol. *17*, 132. <https://doi.org/10.1186/s13059-016-0997-x>.
- <span id="page-16-17"></span>106. Borges, R., Machado, J.P., Gomes, C., Rocha, A.P., and Antunes, A. (2019). Measuring phylogenetic signal between categorical traits and phylogenies. Bioinformatics *35*, 1862–1869. [https://doi.org/10.1093/bio](https://doi.org/10.1093/bioinformatics/bty800)[informatics/bty800.](https://doi.org/10.1093/bioinformatics/bty800)
- <span id="page-16-18"></span>107. Pagel, M. (1999). Inferring the historical patterns of biological evolution. Nature *401*, 877–884. [https://doi.org/10.1038/44766.](https://doi.org/10.1038/44766)
- <span id="page-16-7"></span>108. Revell, L.J. (2024). phytools 2.0: an updated R ecosystem for phylogenetic comparative methods (and other things). PeerJ *12*, e16505. <https://doi.org/10.7717/peerj.16505>.
- <span id="page-16-6"></span>109. Shen, W., Le, S., Li, Y., and Hu, F. (2016). SeqKit: A Cross-Platform and Ultrafast Toolkit for FASTA/Q File Manipulation. PLoS One *11*, e0163962. <https://doi.org/10.1371/journal.pone.0163962>.
- <span id="page-16-0"></span>110. Van Dongen, S. (2008). Graph clustering via a discrete uncoupling process. SIAM J. Matrix Anal. Appl. *30*, 121–141. [https://doi.org/10.1137/](https://doi.org/10.1137/040608635) [040608635](https://doi.org/10.1137/040608635).
- <span id="page-16-1"></span>111. Enright, A.J., Van Dongen, S., and Ouzounis, C.A. (2002). An efficient algorithm for large-scale detection of protein families. Nucleic Acids Res. *30*, 1575–1584. [https://doi.org/10.1093/nar/30.7.1575.](https://doi.org/10.1093/nar/30.7.1575)
- <span id="page-16-4"></span>112. Carpenter, A.E., Jones, T.R., Lamprecht, M.R., Clarke, C., Kang, I.H., Friman, O., Guertin, D.A., Chang, J.H., Lindquist, R.A., Moffat, J., et al. (2006). CellProfiler: image analysis software for identifying and quantifying cell phenotypes. Genome Biol. *7*, R100. [https://doi.org/10.1186/](https://doi.org/10.1186/gb-2006-7-10-r100) [gb-2006-7-10-r100](https://doi.org/10.1186/gb-2006-7-10-r100).
- <span id="page-16-5"></span>113. Stirling, D.R., Swain-Bowden, M.J., Lucas, A.M., Carpenter, A.E., Cimini, B.A., and Goodman, A. (2021). CellProfiler 4: improvements in speed, utility and usability. BMC Bioinformatics *22*, 433. [https://doi.org/10.](https://doi.org/10.1186/s12859-021-04344-9) [1186/s12859-021-04344-9.](https://doi.org/10.1186/s12859-021-04344-9)
- <span id="page-16-19"></span>114. Sprouffske, K., and Wagner, A. (2016). Growthcurver: an R package for obtaining interpretable metrics from microbial growth curves. BMC Bioinformatics *17*, 172. [https://doi.org/10.1186/s12859-016-1016-7.](https://doi.org/10.1186/s12859-016-1016-7)

![](_page_17_Picture_0.jpeg)

![](_page_17_Picture_1.jpeg)

## <span id="page-17-0"></span>STAR+METHODS

## <span id="page-17-1"></span>KEY RESOURCES TABLE

| REAGENT or RESOURCE                                                    | SOURCE                                     | IDENTIFIER                             |
|------------------------------------------------------------------------|--------------------------------------------|----------------------------------------|
| Bacterial and virus strains                                            |                                            |                                        |
| Escherichia coli MG1655                                                | ATCC                                       | 700926                                 |
| Escherichia coli MP1                                                   | Shared by Mark Goulian; Lasaro et al.55    | N/A                                    |
| Escherichia coli MP7                                                   | Shared by Mark Goulian; Lasaro et al.55    | N/A                                    |
| Escherichia coli MP13                                                  | Shared by Mark Goulian; Lasaro et al.55    | N/A                                    |
| Escherichia coli MP13 DyigZ                                            | This paper                                 | N/A                                    |
| Escherichia coli MP13 DtrhP                                            | This paper                                 | N/A                                    |
| Escherichia coli MP13 DybaK                                            | This paper                                 | N/A                                    |
| Escherichia coli MP13 DtcdA                                            | This paper                                 | N/A                                    |
| Barcoded Escherichia coli MG1655                                       | This paper                                 | N/A                                    |
| Recombinant DNA                                                        |                                            |                                        |
| pSC-ybaK                                                               | This paper                                 | N/A                                    |
| pSC-yigZ                                                               | This paper                                 | N/A                                    |
| pSC-trhP                                                               | This paper                                 | N/A                                    |
| pSC-tcdA                                                               | This paper                                 | N/A                                    |
| pSC-ybaK-yigZ-trhP-tcdA                                                | This paper                                 | N/A                                    |
| pSC-empty                                                              | This paper                                 | N/A                                    |
| pSC-PyigZmp1-YigZK12                                                   | This paper                                 | N/A                                    |
| pSC-PyigZK12-YigZMP1                                                   | This paper                                 | N/A                                    |
| pSC-PyigZK12-YigZK12                                                   | This paper                                 | N/A                                    |
| Deposited data                                                         |                                            |                                        |
| Barcode sequencing data                                                | This paper                                 | SRA: PRJNA1126302                      |
| Processed data for figures                                             | This paper                                 | Zenodo:12516934                        |
| Experimental models: Organisms/strains                                 |                                            |                                        |
| C57BL/6J mice                                                          | The Jackson Laboratory                     | 000664                                 |
| Oligonucleotides                                                       |                                            |                                        |
| See Table S6                                                           | N/A                                        | N/A                                    |
| Software and algorithms                                                |                                            |                                        |
| Computational pipeline for microbial<br>genotype-phenotype association | This paper                                 | https://github.com/ml3958/gephe        |
| Markov clustering algorithm                                            | Van Dongen110 Enright et al.111            | http://micans.org/mcl/                 |
| DIAMOND                                                                | Buchfink et al.98,99                       | https://github.com/bbuchfink/diamond   |
| CellProfiler                                                           | Carpenter et al.112, Stirling et al.113    | https://cellprofiler.org               |
| Seqkit                                                                 | Shen et al.109                             | https://bioinf.shenwei.me/seqkit/      |
| ChimeraX-1.6.1                                                         | N/A                                        | https://www.cgl.ucsf.edu/chimerax/     |
| Phytools, v2.3.0                                                       | Revell 108                                 | http://www.phytools.org                |
| Mash, v2.3                                                             | Ondov et al.105                            | https://mash.readthedocs.io/en/latest/ |
| MMseqs v15.6f452                                                       | Hauser et al.63, Steinegger and So¨ ding62 | https://github.com/soedinglab/mmseqs2  |

![](_page_18_Picture_0.jpeg)

![](_page_18_Picture_1.jpeg)

#### <span id="page-18-0"></span>EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS

#### Mouse model for intestinal colonization

Six to eight-week-old male C57BL/6 mice were purchased from Jackson Laboratory and kept in SPF mouse facility at Rockefeller University. Before gavage, they were fed streptomycin and glucose in their drinking water, both at a concentration of 5 mg/ml, for 72 h as previously described.[55](#page-14-14) After a 24h recovery with no antibiotic supplementation, the mice were orally gavaged with bacteria inoculum. Mice were single-housed to prevent coprophagia so that each mouse was a strictly independent biological replicate (IACUC: #21054-H).

## <span id="page-18-1"></span>METHOD DETAILS

## Genomes data curation

#### Data download

The metagenome-assembled genomes (MAGs) were collected from GEM[29](#page-13-6) and MGBC.[72](#page-15-20) The isolate genomes were collected from JGI IMG[.73](#page-15-21),[74](#page-15-22) Only genomes designated with 'high-quality' labels (>90% complete with <5% contamination)[95](#page-16-9) were included for downstream selection. For isolates, to honor JGI data usage policy, we only included genomes that are either (i) publicly released ('Is Published'="Yes") or (ii) JGI sequenced genomes ('Sequencing Center'="JGI") released after 2018-11-1 with release days more than 365 days at the time of analysis ('release.after.2018'="Yes") and ('release.days'>365). The 9,475 genomes represent a substantial portion of GTDB taxonomy (based on v207), covering 52.7% (78 out of 148) of bacterial phyla and 46.2% (197 out of 425) of bacterial classes, as well as 40% (8 out of 20) of archaeal phyla and 43.4% (23 out of 53) of archaeal classes. Statistics are generated in alignment with GTDB conventions; for instance, *p\_\_Firmicutes\_A*, *p\_\_Firmicutes\_B*, and *p\_\_Firmicutes\_C* are all counted under *p\_\_Firmicutes*.

#### Reducing taxonomic redundancy

To preserve taxonomic diversity with minimal genomic redundancy, a cutoff was set on the maximum number of genomes per species to be included. The Genomic Taxonomy Database (GTDB)[60](#page-14-21)[,96](#page-16-10),[97](#page-16-11) taxonomy associated with each genome was acquired from the original data source.[29,](#page-13-6)[72–74](#page-15-20) Genomes were sorted by total size, and the top *N* from each species were selected for each habitat to include as many accessory genes as possible. Positive genomes (human and mouse gut microbes) and negative genomes (environmental microbes) were selected separately, with *N* set to 10 or 5, respectively. Such separate selection across datasets aims to: 1) balance the total number of genomes for the positive and negative classes to achieve statistical power, and 2) ensure inclusion of genomes from the same species with distinct habitats labels.

## Protein alignment

The proteomes associated with MAGs and isolates were downloaded from the original sources and subjected to all-against-all alignments. Given the significant computational demands of this step, we opted to use proteins from phenotype-positive genomes (gut microbes) as the query proteins to align against the protein database constructed with the complete set of proteins from positive and negative genomes. This decision assumes that proteins important for gut colonization are predominantly enriched in gut microbes. By doing so, we convert the all-against-all alignment into a semi all-against-all approach, effectively reducing the task's magnitude by half. The pipeline allows users to choose between DIAMOND and MMseqs2.[62](#page-14-23)

For MMseqs2, the parameters below are recommended

'Speed setting: ''-s 4'',

Coverage: ''-c 0.5'',

Exhaustive search: ''–max-seqs 10000'',

Evalue cutoff: ''-e 1E-10'''

In the current study, alignment was performed using the protein aligner DIAMOND (version 2.0.9)[98,](#page-16-2)[99](#page-16-3) blastp unless otherwise noted, with the pipeline parameters:

'ALIGNMENT\_MAX=10000',

'ALIGNMENT\_EVALUE=1e-10',

'ALIGNMENT\_QUERY\_COVERAGE=66',

'ALIGNMENT\_SUBJECT\_COVERAGE=50',which specifies four important aspects:

#### Coverage

To increase the confidence of a hit being a functionally homologous protein to the query protein, we force the aligned region to cover the majority of both the subject and query proteins by setting DIAMOND '*–query-cover=66*' and '*–subject-cover=50*'. This selection aims to reduce the chance of acquiring a protein hit that only partially matches the query protein, for example by just one domain of a multi-domain protein. We also show that most of the CFs are robust to changing this parameter as they are consistently identified when '*–query-cover*' was set to alternative values ([Figures S2](#page-27-0)D and S2E).

## E-value

The maximum E-value to report a protein hit is set to 1e-10 with '*–evalue=1e-10*'. This cutoff has been shown to be successful in previous studies with 202 genomes for various bacterial phenotypes such as chemotaxis and sporulation.[38,](#page-14-2)[100](#page-16-12)

![](_page_19_Picture_0.jpeg)

![](_page_19_Picture_1.jpeg)

#### Maximum reported targets

The default DIAMOND only reports 25 targets per query. To ensure we find all homologs for each query protein to generate an accurate phylogenetic profile, we set the maximum alignment hits to 10,000 by '--max-target-seqs=10000', where 10,000 is greater than the number of genomes we have for the three analyses. We then retrospectively confirmed the actual number of hits per query was smaller than 10,000 to ensure this parameter indeed enables exhaustive search through all the proteomes for every protein.

#### **DIAMOND** mode

The initial alignment was performed under DIAMOND '-very-fast' mode, based on which we generated phylogenetic profiles for each protein used for protein-habitat association. For top habitat-associated proteins identified, their homologs are searched again under DIAMOND '-very-sensitive' mode (See the "Reassessing the association of CF with three datasets" section below). To ensure the highest detection sensitivity of CF homologs in representative species (*E. coli, B. theta, C. difficile*), '-ultra-sensitive' was used (Table S4).

## Phylogenetic profiles (PP)

#### Protein-level PP

The protein-level PP is a binary vector of 0 or 1 to reflect the absence or presence, respectively, of DIAMOND hits across genomes for a particular protein. This is done using the *diamond\_to\_pp* function within the *association.py* script as part of the pipeline.

#### CF-level PP

The protein-level PP is summarized to the CF-level PP under three distinct modes, which are used in different scenarios. (1) <u>Permissive mode</u>. A CF is considered present in a genome if any member protein has a hit for that genome. Permissive PPs were used for protein-habitat association and CF-CF coinheritance analysis (module discovery). (2) <u>Selective mode</u>. Recognizing that a protein hit can be simultaneously assigned to multiple homologous CFs, we, thus assign a protein uniquely to the most related CF, whose member protein shows largest alignment bitscore. If two CFs have equally highest bitscores, the protein is assigned to the larger CF (with more member proteins). Selective mode is used when investigating the distribution of CFs and CMs (Figures 5, 6, S6C, S6D, and S7) and for calculating CM genomic distance (Figure S6B). For example, the PPs of CF2\_4 and 2\_7 are similar under the permissive mode, but distinct under the selective mode (Figure S2J). (3) <u>Copy number mode</u>. For a particular genome, the total number of proteins assigned to a CF under the selective mode was summarized and used as the copy number of CFs in that genome. The copy number mode was used to produce Figures S6F and S6G.

#### **Protein-habitat association**

## Signed Mutual Information (MI)

Given the habitat vector (**H**) and a protein phylogenetic profile (PP)

$$\mathbf{H} \in \{0 \text{ (non-gut)}, 1(\text{gut)}\}^N$$

$$PP \in \{0 \text{ (absent)}, 1 \text{ (present)}\}^N$$

where N is the total number of genomes. The mutual information  $MI^{38}$  and Spearman's rank correlation coefficient ( $\rho$ ) between PP and **H** are calculated to determine the *signed MI*:

Signed MI = 
$$sign(\rho(\mathbf{H}, PP)) \cdot MI(\mathbf{H}; PP)$$

#### MI z-score

To convert a protein's  $signed\ Ml$  into  $Ml\ z$ -score, we generate a frequency-matched null distribution. Specifically, for a given protein with frequency M, its NULL distribution NULL $_M$  is generated by shuffling a PP vector 1000 times:

$$NULL_{M} = (s_{1}, s_{2}, ..., s_{1000})$$

where each element  $s_{Mi} = \text{sign}(\rho(\mathbf{H}, PP^*)) \cdot \text{MI}(\mathbf{H}; PP^*)$  and  $PP^* = \text{shuffle}(PP_M)$  and  $\sum_{i=1}^{N} pp_i = M$ . From this *null* distribution, the mean  $(\mu)$  and standard deviation  $(\sigma)$  are calculated and *signed MI* is converted into *MI z-score*:

$$\mathsf{MI}\,\mathsf{z\text{-}score} = \frac{\mathsf{Signed}\,\mathsf{MI} - \mu}{\sigma}$$

In practice, instead of generating a new *null* distribution for every protein, we pre-generated N-1 *null* vectors that correspond to all possible protein frequencies:  $M \in \{1,2,...,N-1\}$ . When calculating MI z-score for each protein, the  $\sigma$  and  $\mu$  of the corresponding *null* vector were retrieved and used.

## Procedures for enhancing pipeline speed Genome preprocessing

We assigned new designations to input proteins using 'genome|protein', facilitating efficient genome index retrieval to convert protein alignment results to PP vectors for millions of proteins.

![](_page_20_Picture_0.jpeg)

![](_page_20_Picture_1.jpeg)

#### Combining genomes for alignments

Since DIAMOND is optimized for large input files of more than one million proteins,[99](#page-16-3) we amalgamated every 200 proteomes into one query dataset to utilize the full potential of DIAMOND. This strategic decision played a crucial role, allowing us to complete a single run of analyses within a feasible timeframe for pipeline optimization.

## Colonization factor (CF) discovery Grouping top colonization-associated proteins into CFs

The top-colonization associated protein were grouped into protein families (same as CFs) using the Markov Cluster Algorithm (MCL)[101](#page-16-13) based on their sequence homology. First, the pairwise alignment e-value for the top-associated proteins aligned against each other were extracted and transformed with *mcxload* under the following transformation parameters: '*–stream-neg-log10*' and '*-stream-tf ceil(200)*', whose output is a*.abc* file subject for MCL clustering. Then, MCL was performed with inflation (I) values = 1.4, 2.5 or 3, yielding 71, 79, and 82 protein families. Level 1 (I=1.4) and Level 3 (I=3) MCL results were used for CF assignment, resulting in 82 candidate CFs. CFs with names that include an underscore (X\_Y1, X\_Y2) indicate that the level 1 protein family (X) is further divided into subfamilies (Y1 and Y2) at level 3, therefore automatically reflecting homologous relationships. The CF classification is quite consistent across different iterations even though MCL is based on the simulation of stochastic flows in graphs. The significance of these 82 candidate CFs was reassessed as described below.

## Refining MI z-score based on more accurate alignment mode

The initial protein-habitat associations were conducted using protein PP generated under DIAMOND '*–fast*' mode, which offers desired computational speed for the semi-all-against-all alignment step ([Figure 1](#page-3-0)A step 2) but may compromise accuracy.[98,](#page-16-2)[99](#page-16-3) To evaluate the association of the 81 putative CFs with the gut colonization phenotype more accurately, we performed protein alignment again under the DIAMOND '*–very-sensitive*' mode for the 27,096 top-associated proteins and recalculated their *MI z-scores* across three datasets (human GI MAGs, mouse GI MAGs, human isolates). The protein-level *MI z-scores* were subsequently summarized to CF-level *MI z-scores* by taking the maximum *MI z-score* among corresponding member proteins ([Figure S2](#page-27-0)B), referred to as the *refined MI z-scores*.

Reassessing the association of CFs with three datasets. Based on the *refined MI z-scores*, we reassessed the significant association of 82 candidate CFs with the gut colonization phenotype across three datasets: human GI MAGs, mouse GI MAGs, and human isolate. A CF is considered significant for a dataset if its *refined MI z-scores* ([Figure S2](#page-27-0)B) exceed the 95th percentile of the original *MI z-scores* for all proteins from that dataset (human GI MAGs: >382.22, mouse GI MAGs: >579.93, human isolates: >44.20). This reassessment revealed that 79 out of the 82 CFs are significantly associated with at least one dataset and are included for downstream analysis ([Figure 1C](#page-3-0)). Notably, the original *MI z-scores* distribution is skewed towards positive values [\(Figure 1](#page-3-0)B), especially for MAGs, making our significance threshold more stringent. Nevertheless, we decided to focus on only the initial set of highly significant CFs in this study.

## Colonization module (CM) discovery Coinheritance strength

To quantify the degree of CF coinheritance, we calculate the frequency of consensus clustering between any CF pairs among the 79 CFs using the customized function '*get\_cocluster\_freq*' as previously described.[38](#page-14-2) Specifically, 1,000 K-means clustering analyses were performed using the permissive PP of the 79 CFs, from which the frequency of two CFs being in the same cluster was recorded and referred to as their *coinheritance strengths*. Various K values were used to capture clusters at different similarity levels. The current CM result is generated using the parameters as follows: '*k\_min = 0.1*', '*k\_max = 0.8*', '*k\_step = 0.1*', '*k\_times = 1,000*', reflecting K values are assigned from 0.1 to 0.8 times the total number of CFs and a total of 1,000 independent K-means runs.

## CM identification

To group co-inherited CFs into CMs, the inverse of CF pairwise coinheritance (1 - coinheritance) was calculated and stored in a 79 x 79 square matrix, which is used as the distance matrix for hierarchical clustering (*hclust* in R, default parameters). The *hclust* output tree was cut with various heights ranging from 0.4 to 0.9, among which 0.4 was used for final CM identification as it successfully identified groups of operonic CFs into CMs for multiple operons [\(Table S3\)](#page-12-1).

## Functional annotation of CFs and CMs

## CF functional annotation

To functionally annotate the CFs, we exploited two reference databases of protein functions: (1) BioCyc tier 1 database [\(Table S2](#page-12-1)) [102](#page-16-14) was used as the primary resource; (2) UniRef50 was used as supporting evidence, particularly to annotate the proteins with no hits in Biocyc [\(Table S3](#page-12-1)). Furthermore, three well-studied species: *Escherichia coli* K12 MG1655 (from BioCyc), *Bacteroides thetaiotaomicron* VPI5482 (GCA\_014131755.1), and *Clostridium difficile* S-0253 (GCF\_018885085.1) were used as representative reference species ([Table S4](#page-12-1)). To convert protein-level annotation to CF-level, for the 27,096 top-associated proteins, the most similar reference protein from each source was identified using DIAMOND under '*–very-sensitive*' (database-based annotation) or '*–ultra-sensitive*' (representative species-based annotation) mode. The best hits of all member proteins from a given CF are summarized, resulting in CF-level reference proteins associated with a percentage of member proteins. If a CF has no hit or the most similar protein name is blank, it is classified as unannotated.

![](_page_21_Picture_0.jpeg)

![](_page_21_Picture_1.jpeg)

#### Gene Ontology (GO)

The Gene Ontology (GO) terms associated with CFs were acquired by collecting GO terms annotations of corresponding UniRef50 protein hits via the UniprotR[103](#page-16-15) package in R. The GO terms are consolidated using the ReViGO[104](#page-16-16) webserver ('Medium (0.7)'). Then, for each CF, the consensus GO terms associated with >1% member proteins are retained ([Table S3\)](#page-12-1).

### Calculating inter- and intra-taxa distance

To investigate the relationship between the CM presence and taxonomy distance among the gut microbes, we calculate the CM dissimilarity between any genome pair among the mammalian gut microbes (n*n*=5148) via Euclidean distance. A CM is deemed present if any member CF is present under the selective mode. The inter- and intra-taxa distances were collected using customized functions ('*get\_intra\_dist*' and '*get\_inter\_dist*') at each taxonomic level. When calculating intra-taxa distance for a taxonomic level, two filtering steps were performed: 1) genomes with no or unclassified taxonomic labels at that particular taxonomic level were excluded; 2) taxa with only one genome were excluded from intra-taxa distance calculation.

#### Deduplication of NCBI pdp E. coli genomes

*E. coli*.faa files were analyzed using Mash[105](#page-16-8) with all parameters set to default, except for the '-a' option, which specifies the use of the amino acid alphabet. Genomes with 100% identity, collected by the same collector, at the same time, and from the same location, were considered duplicate genomes. A total of 259 genomes were assigned to 95 duplicate clusters, with each cluster represented by a single genome for downstream analysis.

## Searching CFs against the GTDB database

The latest GTDB (v220) database[60](#page-14-21),[61,](#page-14-22)[96](#page-16-10) was downloaded via MMseqs2[62](#page-14-23) by 'mmseqs databases GTDB gtdb'. The GTDB amino acid database was generated using 'mmseqs tar2db' with the following parameters '–tar-include faa.gz\$'. To search CFs against the GTDB database, the 27K top-colonization associated proteins were first clustered using 'MMseqs2 cluster' with the parameter below '-e 1.000E-10', and then the centroid of each cluster was used to query the GTDB amino acid database with parameters '-e 1E-10, -c 0.5, –exhaustive-search -s 4.0 –num-iterations 2'. The 120 single-copy marker gene1 of the v220 GTDB representative genomes are downloaded from the GTDB website.

#### Quantifying phylogenetic signal associated with each CF

We selected four major classes (*Clostridia*, *Bacilli*, *Bacteroidia*, and *Gammaproteobacteria*) from three distinct phyla, as shown in [Fig](#page-8-0)[ure 5A](#page-8-0), to quantify the degree to which each CF is associated with microbial phylogeny. For each genus, the phylogenetic tree of all GTDB representative genomes and their CF profiles (based on MMseqs2 results) were extracted, and their associations were quantified using two metrics: delta[106](#page-16-17) and lambda.[107](#page-16-18) Specifically, delta was calculated using the delta function[106](#page-16-17) with the following parameters: 'sim = 100, thin = 10, burn = 10, lambda0 = 0.1, se = -0.5'. A null distribution of delta from 100 random simulations, frequency-matched with 10 frequency windows per genus, was generated to compute *p*-values and delta z-scores. Lambda, along with its corresponding *p*-values were obtained using the 'phylosig' function from the Phytools[108](#page-16-7) package. Since lambda is designed for continuous traits, it is considered a secondary metric in the current study. If a CF is present in all representative genomes, the calculation for that genus is skipped, and NA values are assigned.

## Culture conditions

*E. coli* strains were routinely grown at 37C with shaking. 1 mL of culture was grown in 14 mL round-bottom culture tubes shaking at 300 rpm. *E. coli* was grown in LB Miller Broth (DF0446-07-5, Fisher Scientific) unless otherwise noted. LB Miller plates were used for growth on solid medium. For plasmid maintenance, plates or broth were supplemented with 25mg/mL chloramphenicol, 50mg/mL kanamycin, 50mg/mL carbenicillin or 15mg/mL tetracycline. Cells were routinely pelleted by centrifugation at 5,000xg for 5-10 minutes.

## Bacterial strains

All strains, plasmids and oligos used are listed in [Table S6.](#page-12-1)

## MP13 deletion strains

Deletions were generated by lambda-red mediated homologous recombination.[56](#page-14-19) The recombination templates were generated through PCR from pKD4 with the following primers: M3 and M4 (*ybaK*), M5 and M6 (*yigZ*), M11 and M12 (*trhP*), M13 and M14 (*tcdA*). The chromosomal kanR was removed with plasmid pCP20,[56](#page-14-19) which was subsequently lost after non-selective overnight growth at 42C. All strains were confirmed to have lost pCP20 and pKD46 with no remaining antibiotic resistance.

## Barcoded MG1655 strains

Primers M42 (containing a 20bp stretch of Ns as barcode) and M43 were used to amplify the PCR product from pKD4 for lambdared mediated recombination (see section Genomic barcode system for details). The six barcoded bcMG1-6 strains were transformed with GoF plasmids pML10-15, respectively. All strains were confirmed to have lost pKD46 with no remaining ampicillin resistance.

![](_page_22_Picture_0.jpeg)

![](_page_22_Picture_1.jpeg)

## Plasmid cloning

All GoF plasmids generated are listed in [Table S6,](#page-12-1) and plasmid maps are available in [tavazoielab.c2b2.columbia.edu/GHA](https://tavazoielab.c2b2.columbia.edu/GHA). NEB HiFi assembly (E2621L, NEB) was used to generate the GoF plasmids. The GoF plasmid backbone was amplified from pBbS6C-RFP (Addgene, 35293) with primers M116/M117. The other insert was generated with PCR performed using previously generated plasmids (pML1 – pML4) as templates, which contain GoF gene cassettes amplified from MP13 genomic DNA. The inserts for pML10, pML11, pML12 and pML13 were PCR products generated from plasmid pML1 with primers M120/M121 (ybaKp*-ybaK*), plasmid pML2 and primers M122/M123 (yigZp*-yigZ*), plasmid pML3 and primers M124/M125 (trhPp*-trhP*), plasmid pML4 and primers M126/M127 (tcdAp*-tcdA*), respectively.

The GoF plasmid pML14 with four genes combined was constructed using HiFi assembly (E2621L, NEB) of 4 PCR products amplified using pML10 with primers M134/M135, pML11 with primers M136/M137, pML12 with primers M140/M141, and pML13 with primers M138/M139. The empty control plasmid pML15 was constructed using linear T4 ligase (NEB, M0202L) of PCR product generated from plasmid pBbS6C-RFP (Addgene, 35293) and primers M116/M117. The final GoF plasmids were confirmed using either Sanger sequencing of the insert region or long-read sequencing of the whole plasmid for pML14 (Genewiz, Plasmid-EZ).

## Mouse model for intestinal colonization

Six to eight-week-old male C57BL/6 mice were purchased from Jackson Laboratory and kept in SPF mouse facility at Rockefeller University. Before gavage, they were fed streptomycin and glucose in their drinking water, both at a concentration of 5 mg/ml, for 72 h as previously described.[55](#page-14-14) After a 24h recovery with no antibiotic supplementation, the mice were orally gavaged with bacteria inoculum. Mice were single-housed to prevent coprophagia so that each mouse was a strictly independent biological replicate.

## Bacterial inoculum

*Escherichia coli* cells in the exponential (log) phase, with an optical density (OD600) of 0.4 to 0.6, were prepared for use as an inoculum. The *E. coli* strains were initially revived from frozen stocks and cultured overnight on LB agar plates containing the appropriate antibiotics. On the day prior to the experiment (Day -1), a single bacterial colony was selected and cultured in LB broth with the appropriate antibiotics for an overnight incubation.

## Inoculum for loss-of-function experiment

On the day of the experiment (Day 0), the overnight cultures of MP7 and MP13 strains were diluted at a 1:200 ratio and grown in LB Lennox (Sigma-Aldrich, L7275-500TAB) for 2-3 hours until the OD600 reached 0.4. Subsequently, the bacterial cells were pelleted by centrifugation at 5,000 rpm for 10 minutes and resuspended in cold phosphate-buffered saline (PBS). Each mouse was administered 10<sup>9</sup> bacterial cells suspended in 100 mL of PBS, encompassing MP7 and MP13 (wildtype or mutants) equally.

#### Inoculum for gain-of-function experiment

On the day of the experiment (Day 0), the overnight culture MG strains were diluted at a 1:200 ratio and grown in LB with kanamycin and chloramphenicol for 2-3 hours until OD600 reached 0.4. The actual OD600 ranged from 0.41-0.49 across the 6 strains. Subsequently, the bacterial cells were pelleted by centrifugation at 5000 rpm for 10 minutes and resuspended in cold PBS. Each mouse was administered a total of 6 x 10<sup>9</sup> cells suspended in 100 mL of PBS, encompassing 6 barcoded strains harboring different GoF plasmids evenly.

## In vivo fitness of E. coli MP strain Fecal sample collection and plating

Fecal pellets were collected from each mouse, weighed, and then homogenized in PBS using pre-filled soft tissue homogenizing beads (1.4 mm Ceramic Beads, Omni). These homogenized samples were serially diluted and plated on LB agar plates containing tetracycline (15 mg/mL), which activates the fluorescence cassette. For each mouse, a 100 mL fecal-PBS slurry was plated on LB plates with tetracycline (to induce fluorescence) in triplicates for different dilutions. After overnight incubation, plates displaying a countable range of colony-forming units (CFUs) were imaged for colony counting. The fecal-PBS slurry was kept in the 4C refrigerator to allow for the possibility of plating a higher dilution the next day if the initial dilution did not yield sufficient colonies for counting. After this, the fecal-PBS slurry was moved to -80C for long-term storage.

## Image and colony counting

Plates were imaged using a Bio-Rad ChemiDoc system with multi-view using two channels Alexa Fluor<sup>488</sup> (GFP) and Alexa Fluor<sup>546</sup> (mCherry). These images were subsequently processed for the quantification of green (MP13) and red (MP7) fluorescent colonies using a customized CellProfiler pipeline. Briefly, for each plate, the Alexa Fluor<sup>488</sup> and Alexa Fluor<sup>546</sup> images were rescaled, and putative colonies were identified using the *IdentifyPrimaryObjects* function using the '*Otsu*' thresholding method and '*adaptive*' thresholding strategy (see pipeline for other parameters). The candidate colony objects were filtered using shape ('*pixel units*' = 1-25) and size ('*Eccentricity*' < 0.8). For each colony, the GFP and mCherry intensity was quantified from the Alexa Fluor<sup>488</sup> and Alexa Fluor<sup>546</sup> images. Plating colonies' GFP and mCherry on a scatterplot, we identified the cutoff line dividing two major populations (Y = 1.3X - 0.1). Therefore, if a colony has

*GFP* <sup>R</sup> <sup>1</sup>:<sup>3</sup> *mCherry* <sup>0</sup>:1;

![](_page_23_Picture_0.jpeg)

![](_page_23_Picture_1.jpeg)

it is classified as GFP; otherwise, it is classified as mCherry. The colonies that are classified as GFP or mCherry, as well as colonies removed during the filtering step, were summarized and combined into three separate masked images for manual checking to determine if corrections need to be made or if an image needs to be manually counted.

#### Calculating MP13 over MP7 ratio

The ratio of MP13 wildtype or mutants to MP7 was calculated for each mouse with 2-3 replicate plates. The ratio was then normalized to the corresponding ratio at the inoculum:

$$Ratio_{normalized} = \frac{MP13/MP7}{MP13_{inoculum}/MP7_{inoculum}}$$

as described in Lasaro et al.[55](#page-14-14) For visualization in [Figure 3](#page-6-0)E, the samples with zero colonies for GFP (MP13) or RFP (MP7) was represented with 10<sup>4</sup> (MP13 not detected) or 10<sup>3</sup> (MP13 took over), respectively, to avoid negative infinity during log10 transformation or errors due to division by zero. Additionally, one mouse (2-1) that received D*ybaK* mutants displayed the characteristic small colony morphology of D*ybaK*, and eventually, D*ybaK* became dominant (see [Figure S4E](#page-31-0)). This sample was excluded from the data analysis in [Figure 3E](#page-6-0). All the sample metadata and CFU counts are available in [Table S5](#page-12-1).

#### Genomic barcode system

To increase the throughput of *in vivo* colonization profiling, we developed a barcoding system that allows us to determine the frequency of multiple strains via next-generation sequencing (NGS). We chose a genomic location for barcode insertion based on two criteria: 1) an intergenic region with no functional elements such as promoters or terminators, to avoid impacting gene expression; 2) conservation among multiple *E. coli* strains, allowing for efficient use in inter-strain competition in the future. We conducted a systematic analysis of the genomes of three *E. coli* strains (MG1655, Nissle, MP1) and identified one locus located 29 bp downstream from the small regulatory RNA gene RprA and 90 bp upstream from the DUF1870 domain-containing protein YdiL. This locus was manually examined to exclude any known functional motifs, such as DNA-binding motifs or terminators. A PCR product containing a 20 bp random barcode and kanR was generated using the pKD4 plasmid and primers M42 and M43 and was chromosomally integrated into *E. coli* using lambda-red-mediated homologous recombination. Colonies with successful barcode integration were verified by PCR using primers M28 and W1043. The barcode sequence was determined through Sanger sequencing. The procedure for recovering the barcode from mouse fecal samples is described in the next section.

## Evaluation of in vivo fitness of MG1655 strain

## Absolute colonization levels

Fecal pellets from mice colonized with the MG1655 strain were collected and processed in the same way as in the previous mouse experiment with MP strains. Serial dilution of fecal-PBS slurry was dot-plated (5 mL) on LB agar plates with kanamycin (for the genomic barcode) and chloramphenicol (for GoF plasmid maintenance) for overnight incubation to determine the absolute abundance of *E. coli* by counting CFUs. The same plating was done on LB plates containing only kanamycin to screen for plasmid loss. No significant plasmid loss was observed across all samples, as they exhibit colonies at the same dilution. The only exception was one mouse (B4) at one timepoint (day 2), but it did not show significant plasmid loss at the latter timepoint, thus was still included in the analysis.

### Fecal metagenomic DNA extraction

The fecal slurry suspended in PBS was subsequently stored at -80C until it was ready for sample preparation for barcode sequencing (barcode-seq). Only samples that exhibited colonies based on plating data were included for DNA extraction and barcode-seq. For DNA extraction, 100 mL of the fecal slurry was processed using the Qiagen PowerSoil kit (Qiagen, 47014). The extracted DNA was then eluted in either 30 or 50 mL of molecular-grade water.

#### Barcode-seq

To determine the frequency of barcoded MG1655 strains in the mouse fecal metagenome [\(Figures 4D](#page-7-0) and [7](#page-10-0)C), 1 mL of the metagenomic DNA was used to amplify the 20 nt barcode for sequencing (barcode-seq). The initial barcode-seq library preparation involved two rounds of PCR: first, amplification using custom primers M132/M133, followed by commercial NEB i5/i7 primers from the NEBNext kit (NEB, E7600S), yielding a final PCR product of 204 bp. For a subset of samples, we observed non-specific amplification of a shorter product at high frequency. Therefore, we revised the barcode-seq protocol to include three rounds of PCRs, using primers M154 and M155 (first round), M156 and M157 (second round), and NEB i5 and i7 (third round), yielding a final product of 509 bp. The 3-step protocol efficiently depleted non-specific product formation and was adopted as the default. The library preparation protocol used for each sample is detailed in [Table S5](#page-12-1), in which samples with no text in the 'PCR3' column were processed using the 2-step PCR protocol.

PCRs were performed using a Thermal Cycler (ProFlex, Applied Biosystems-) with Q5 (NEB, #M0491). For the 2-step barcodeseq protocol, the first PCR was performed with the following settings: initial denaturation: 98C 30 s; 8 or 16 cycles (8 or 16 were used for pure *E. coli* DNA from inoculum or fecal metagenome, respectively): 98C 10 s, 58C 20 s, 72C 30 s; 72C 2 min. The PCR product was cleaned with the Zymo-Clean-5 kit (Zymo, D4014) and eluted in 30 mL of molecular-grade water. A total of 8 mL was used as the template for the second PCR in a 25 mL reaction. Before performing the second PCR, 5 mL from the mixed reaction was taken to run

![](_page_24_Picture_0.jpeg)

![](_page_24_Picture_1.jpeg)

qPCR (QuantStudio5, Applied Biosystems) to determine the number of cycles for PCR to ensure the amplification is within the exponential range, while the rest of the reaction remained on ice or in a 4°C refrigerator. PCR2 was performed as follows: 98°C 30s; 16-19 cycles of (depending on qPCR results): 98°C 10 s, 58°C 20 s, 72°C 45 s; 72°C 2 min. PCR product was cleaned using AMPure XP beads (Beckman Coulter, 1.4x) or Axyprep (Axygen™, 1.4x)

For the 3-step barcode-seq protocol,  $1.5 \,\mu\text{L}$  of metagenome DNA was used as template for a  $35 \,\mu\text{L}$  reaction in the first PCR that ran with the following settings: initial denaturation:  $98^{\circ}\text{C}$  30 s;  $8 \,\text{cycles}$ :  $98^{\circ}\text{C}$  10 s,  $65^{\circ}\text{C}$  30 s;  $72^{\circ}\text{C}$  30 s;  $72^{\circ}\text{C}$  2 min. The PCR product was purified with Axyprep beads (1.2X, Axygen<sup>TM</sup>) and eluted in 20  $\mu\text{L}$ , of which  $2.5 \,\mu\text{L}$  was used as template for PCR2. PCR2 was performed in  $25 \,\mu\text{L}$  reaction with the same settings as PCR1. PCR2 products were cleaned with Axyprep beads (1.2X) and eluted in  $20 \,\mu\text{L}$ , of which  $10 \,\mu\text{L}$  was used as template for PCR3. PCR3 was run in a  $25 \,\mu\text{L}$  reaction. Before performing PCR3,  $5 \,\mu\text{L}$  from the reaction was taken to run qPCR to determine the number of cycles for each sample to ensure the amplification is within the exponential range, while the rest of the reaction remained on  $4^{\circ}\text{C}$ . PCR3 was performed with the following settings: initial denaturation:  $98^{\circ}\text{C}$  for  $30 \,\text{s}$ ;  $5-19 \,\text{cycles}$  (depending on qPCR results):  $98^{\circ}\text{C}$  for  $10 \,\text{s}$ ,  $65^{\circ}\text{C}$  for  $45 \,\text{s}$ ,  $72^{\circ}\text{C}$  for  $30 \,\text{s}$ ;  $72^{\circ}\text{C}$  2 min. The PCR was cleaned using Axyprep beads (0.8X).

The library concentration was measured using the Agilent Bioanalyzer High Sensitivity DNA Kit (5067-4626, Agilent). Libraries were sequenced for 75 cycles using the NextSeq 500/550 High Output Kit v2.5 (20024906, Illumina) or 150 cycles using commercial vendor (Genewiz).

#### **Barcode frequency determination**

For samples processed with the 2-step PCR protocol, R1 fastq file was used; otherwise, R2 was used. To determine the occurrences of the six barcodes in each sample, we supplied a fasta file containing a whitelist of six barcodes and query each fastq file using seq-kit 109 by the command 'seqkit locate –degenerate –pattern-file barcodelist.fa'. The output was analyzed using 'cut -f2|sort|uniq -c' to determine the count of sequences containing each barcode (count<sub>i</sub>). The minimum barcode depth (total count of barcodes) was 50K per sample in the current study. The frequency of each barcode was calculated by  $freq_i = \frac{count_i}{\sum_{i=1}^{n} count_i}$ , where n = 6 (Figure 4) or 9 (Figure 4)

ure 7). If a strain barcode is not detected, a pseudo-count of 1 is used and its frequency is defined as  $\frac{1}{Sequencing\ depth}$ , where sequencing depth refers to the total number of reads in that sample.

The fitness of each MG strains is determined by the frequency of corresponding barcode normalized against the control strain (harbors the empty plasmid) based on their frequencies in the baseline inoculum:  $freq_{i,normalized} = \frac{freq_i}{factor_i}$ , where  $factor_i = \frac{baseline\ freq\ i}{baseline\ freq\ control}$ .

#### <span id="page-24-0"></span>**QUANTIFICATION AND STATISTICAL ANALYSIS**

All statistical analysis has been described in respective figure legends and STAR Methods section.

![](_page_25_Picture_0.jpeg)

![](_page_25_Picture_1.jpeg)

## Supplemental figures

<span id="page-25-0"></span>![](_page_25_Figure_3.jpeg)

Figure S1. Data selection, computational pipeline, and discovery of CFs, related to [Figure 1](#page-3-0)

(A) Criteria and selection of 9,475 genomes for genotype-habitat association. Notably, the data selection is done separately for mouse GI MAGs, human GI MAGs, and human isolates. \*Human isolates include genomes annotated as associated with the gastrointestinal tract and those that are undetermined. See [STAR](#page-17-0) [Methods](#page-17-0) for details.

(B and C) The geographical distribution (B) and taxonomic diversity (C) of the 9,475 genomes selected. For genomes without longitude and latitude information, geographical distribution was inferred using country or region information.

(D) Detailed computational pipeline. Proteins from genomes were collected and subjected to semi all-against-all alignment (see [STAR Methods](#page-17-0) for detailed information and parameter selection) using Diamond default ''*–fast*'' mode. The alignment results were converted to protein PPs. To assess protein-habitat association, the mutual information (MI) and Spearman correlation between protein *PP*s and the binary habitat vector were calculated. Multiplying MI with the sign of corresponding Spearman correlation coefficient yielded signed MI. The signed MI values were converted to MI *Z* score (MI-Z) using frequency-matched MI null distributions (see [STAR Methods](#page-17-0)). Proteins with the highest MI-Z (top-associated proteins) were selected and consolidated into protein families based on amino

![](_page_26_Picture_0.jpeg)

acid sequence similarity as candidate colonization factors (CFs). To assess the candidate CFs more accurately, the *PP*s of CF were regenerated by aligning these top-associated proteins against the whole proteome under the Diamond ''*–very-sensitive*'' mode, and candidate CFs with refined MI *Z* scores above 95% of dataset were kept as CFs (see [STAR Methods\)](#page-17-0), which are subject for CMs identification based on their coinheritance strength.

(E) Hierarchical assignment of 27,096 top-associated proteins identified from three datasets to protein families visualized by Sankey plot. The proteins were assigned to protein families using the graph clustering algorithm Markov cluster (MCL)[101](#page-16-13) with three inflation values (I = 1.4, 2.5, and 3), yielding the formation of 71, 79, and 82 protein families respectively. Displayed are the distribution and flow of proteins across three levels of protein family classification. Levels 1 (I = 1.4) and 3 (I = 3) were used to define CFs. CFs with names that include an underscore indicate they are further divided into subgroups at level 3.

(F) The distribution of protein families identified from randomly selecting same number of proteins (*n* = 27,096) 1,000 times. An inflation value of I = 1.4 was used.

![](_page_27_Picture_1.jpeg)

<span id="page-27-0"></span>![](_page_27_Figure_2.jpeg)

![](_page_28_Picture_0.jpeg)

![](_page_28_Picture_1.jpeg)

#### Figure S2. Re-evaluation of CF significance, related to [Figure 1](#page-3-0)

(A) Comparison of the number of obtained protein hits under DIAMOND's ''*–fast*'' versus ''*–very-sensitive*'' mode. This analysis is conducted separately for each dataset, as shown in [Figure 1](#page-3-0)A bottom panel, with each dot representing one top-habitat-associated protein from the corresponding dataset. (B) Methods for summarizing protein-level MI *Z* scores at the CF level.

- (C) Correlation of CF MI *Z* scores using the human MAGs versus the mouse MAGs (left) or the human isolate dataset (right). Dashed lines indicate significance cutoffs (95th percentile MI *Z* score for all proteins) for the corresponding datasets. Pearson correlation was utilized. See [STAR Methods](#page-17-0) for details. (D and E) Assessing pipeline stability with varying alignment coverage parameters.
- (D) Venn diagram showing the overlap of top colonization-associated proteins from human GI MAGs identified with ''*–query-cover*'' set to 66 (*n* = 6,111), 75 (*n* = 6,445), or 80 (*n* = 6,448). This figure reflects an intermediate analysis during pipeline development.
- (E) Comparison of homologous relationships between proteins identified using non-default parameter (''*–query-cover*'' = 75 or 80) versus the default (''*–querycover*'' = 66). Gray dots represent the 31,746 top proteins identified with the default parameter across human GI MAGs, mouse GI MAGs, and human isolates. Red dots highlight 3,808 top proteins from human GI MAGs identified exclusively with the non-default parameters, indicating they mostly expand existing CFs, suggesting that the CFs acquired with default parameters are robust to varying alignment coverage.
- (F and G) Generating non-habitat-associated protein families as controls protein families. (F) Process for selecting non-habitat-associated proteins. A total of 27,096 proteins were randomly selected from human MAGs and grouped into protein families using MCL (I = 1.4). Protein families with |MI *Z* score| < 50 were considered non-habitat associated. (G) Illustration of the cutoff employed (50 and 50) among the total MI *<sup>Z</sup>* score distribution.
- (H) Same as [Figure 1D](#page-3-0), with gray dots indicating all protein families (*n* = 16,985) from a random sampling of 20,703 proteins as controls.
- (I and J) Case study of homologous CFs: CF2\_4 and CF2\_7. (I) Sequence alignment results of proteins from CF2\_4 and CF2\_7 against the longest protein from two CFs (jgi\_b10634|p953, gem42569|p1388) as the reference protein. Color represents the percentage of identity for the aligned protein regions, based on DIAMOND aligner. Proteins in CF2\_4 exhibit higher sequence identity to the reference protein from CF2\_4 (jgi\_b10634|p953, left) compared with the reference protein from CF2\_7 (gem42569|p1388, right) and vice versa. (J) PPs (selective mode) of CFs 2\_4 and 2\_7, demonstrating their distinct taxonomic distribution. The order of 9,475 genomes were based on hierarchical clustering (*hclust*) using the selective PPs of the complete set of 79 CFs.

![](_page_29_Picture_1.jpeg)

<span id="page-29-0"></span>![](_page_29_Figure_2.jpeg)

![](_page_30_Picture_0.jpeg)

![](_page_30_Picture_1.jpeg)

## Figure S3. Discovery and functional annotation of CMs, related to [Figure 2](#page-4-0)

(A) Hierarchical clustering dendrogram of CFs. based on their PPs in permissive mode. Blue lines indicating attempted height for R's ''cutree'' function (*h*). The final CM discovery in this study was done using *h* = 0.4.

(B and C) Example CMs in three representative species. Panels focus on CM2 (B) and CM7 (C). Representative species are *E. coli* K12, *Bacteroides thetaiotaomicron* VPI5482, and *Clostridium difficile* S-0253.

(D) Criteria for determining the annotation status of CFs based on the UniRef50 and BioCyc databases. Briefly, all top-associated proteins are mapped to both databases to find the best hit, which is then summarized at the CF level, resulting in a CF-level reference protein and percentage of member proteins. If a CF has no hit or if the best hit has no associated protein names in the database, it is classified as unannotated. GO terms were collected through the UniRef50 reference protein and consolidated using the ReViGO webserver (see [STAR Methods](#page-17-0)). For each CF, the consensus GO terms associated with more than 1% of the member proteins are retained.

(E) Annotation status of all 79 CFs, where count numbers over bars correspond to the number of CFs with annotations.

(F and G) The association of CFs with GO terms. Panels focus on GO terms of biological processes (F) and molecular functions (G). GO terms were collected through UniRef50 as described in [Figure S3](#page-29-0)D. Tile colors indicate the percentage of proteins whose best UniRef50 hit is associated with the indicated GO terms. CFs are annotated on the x axis and highlighted in text labels within each tile. See [STAR Methods](#page-17-0) and [Table S3](#page-12-1) for detailed information.

![](_page_31_Picture_0.jpeg)

![](_page_31_Picture_1.jpeg)

<span id="page-31-0"></span>![](_page_31_Figure_2.jpeg)

![](_page_32_Picture_0.jpeg)

![](_page_32_Picture_1.jpeg)

Figure S4. Functional validation of translation-associated CFs and in vitro/in vivo phenotypic analyses, related to [Figure 3](#page-6-0)

(A and B) Expanded information regarding translation-related CFs (A) and selection of four genes for *in vivo* functional validation (B). Prevalence among *E. coli* was calculated using 3,533 complete *E. coli* genome assemblies from the NCBI PDP ([STAR Methods](#page-17-0)).

- (C) The ratio between MP13 and MP7 wild type or mutant in the inoculum. Inoculum was generated by mixing MP7 and the corresponding MP13 strain equally. Inoculum was diluted and a 100 mL volume was plated on selective plate (Luria-Bertani [LB] + tetracycline). The number GFP (MP13) or mCherry (MP7) fluorescing colonies was counted to determine the ratio (see [STAR Methods](#page-17-0) for details). Two to three plates of technical replicates were used for each group.
- (D) Growth curves of MP wild-type and mutant strains in LB broth. Doubling time is estimated using *Growthcurver* R package.[114](#page-16-19) For each strain, a frozen stock was streaked on an LB plate, and two single colonies were picked into LB medium for overnight growth. This overnight culture was then diluted 1:200 into a 96-well plate, with two technical replicates per culture. The OD600 was measured by a plate reader every 10 min.
- (E) Representative image showing small colony phenotype of MP13 D*ybaK* in mouse 2-1 after *in vivo* evolution. Mouse fecal-PBS slurry was grown on selective plate (tetracycline) overnight to induce fluorescence: MP13 (GFP), MP7 (mCherry). Left shows heterogeneous colony size of MP13 D*ybaK* observed in mouse 2-1 at post-gavage day 3. This mouse was excluded from analysis and [Figure 3E](#page-6-0). Right panel shows MP7 and MP13 wild types recovered from control mouse for visual comparison.

![](_page_33_Picture_0.jpeg)

![](_page_33_Picture_1.jpeg)

<span id="page-33-0"></span>![](_page_33_Figure_2.jpeg)

Figure S5. Design and implementation of genomic barcoding system in multiple E. coli strains, related to [Figures 4](#page-7-0) and [7](#page-10-0)

(A) Schematic representation of the barcoding system. Step 1: the conserved intergenic barcode locus (between *rprA* and *ydiL*) was identified by systematic analysis of genomes from three *E. coli* strains (MG1655, Nissle, and MP1). Step 2: a PCR product containing a 20 bp random barcode and *kanR*, flanked by

![](_page_34_Picture_0.jpeg)

![](_page_34_Picture_1.jpeg)

homologous arms targeting the *rprA* and *ydiL* site, was generated using the pKD4 plasmid and primers (M42, M43). Step 3: The PCR product was integrated into the genomes of *E. coli* using the lambda-red recombination system. See [STAR Methods](#page-17-0) for details.

<sup>(</sup>B) Successful insertion of the barcode cassette in three *E. coli* strains MG1655, MP, and Nissle, confirmed by PCR (M28 and W1583).

<sup>(</sup>C) Sanger sequencing confirming 10 random barcode sequences in the 10 barcoded MG1655 strains shown in (B).

<sup>(</sup>D) Tracking the absolute abundance of barcoded MG1655 strains in mouse stools. The absolute abundance of each strain was estimated by multiplying its frequency (determined by barcode sequencing) by the total colony-forming units (CFUs) counted from spot plating 5 mL of fecal-PBS slurry on selective plates (kanamycin and chloramphenicol). Each panel displays data from one of the 8 mice with successful colonization. (E-F) The frequency of the six bcMG1655 strains in the initial inoculum (E) or after 6 h of *in vitro* competition.

<sup>(</sup>F) The inoculum was generated by pooling six individually growing strain (early exponential phase) equally based on their OD600 (see [STAR Methods](#page-17-0) for details). A total of 30 ml of the inoculum was inoculated into 50 ml LB for *in vitro* competition for 6 h (final OD600: 0.92). Barcode frequency of each strain was determined (see [STAR Methods](#page-17-0) for details) and shown. The pink dashed line indicates 17%, which is the hypothetical ratio if the six strains are evenly represented.

<sup>(</sup>G) Sequence comparison of promoter of *pepQ*-*yigZ*-*trkH*-*hemG* operon encoded in the genomes of *E. coli* MG1655, MP1, or Nissle (EcN1918), related to [Figure 7](#page-10-0). Mutations relative to the MG1655 promoter are highlighted in red.

![](_page_35_Picture_1.jpeg)

<span id="page-35-0"></span>![](_page_35_Figure_2.jpeg)

![](_page_36_Picture_0.jpeg)

![](_page_36_Picture_1.jpeg)

#### Figure S6. Distribution of CFs/CMs within and across diverse species, related to [Figures 5](#page-8-0) and [6](#page-9-0)

(A) Procedure to determine species-level CFs and CMs presence, related to [Figure 5](#page-8-0).

(B) The relationship between microbial taxonomy distance and CM profile dissimilarity, related to [Figure 5.](#page-8-0) The pairwise CM dissimilarities are calculated using the Euclidian distance between genomes binary CM PP (selective mode). The points reflect the mean CM dissimilarities for all inter- and intra-taxa genome pairs. (C) Histogram showing the distribution of CMs within-species frequency across bacterial species, related to [Figure 6.](#page-9-0) Species with more than 10 genomes are shown. Both MAGs and isolates are included in this analysis.

(D and E) Histogram showing the distribution of within-species frequency of 79 CFs across various species with more than 10 genomes available (D) and two representative species (E), related to [Figure 6.](#page-9-0) The presence of CF was determined based on the CF PP in selective mode.

(F and G) CM copy number across various species (F) and two representative species (G), related to [Figure 6.](#page-9-0) The phylogenetic tree in (F) is derived from the GTDB bacterial taxonomy tree (r95) and collapsed at the genus level (see [STAR Methods](#page-17-0) for details). The tree tip genera were manually linked with the species using dashed lines. Color indicates the number of CM detected in that genome based on copy-number *PP* (see [STAR Methods](#page-17-0) for details). The two annotation columns on the right show the habitat (blue: aquatic, light green: human, pink: mouse, dark green: terrestrial) and type (MAG: yellow or isolate: blue) for each genome.

## **Cell** Article

![](_page_37_Picture_1.jpeg)

<span id="page-37-0"></span>![](_page_37_Figure_2.jpeg)

![](_page_38_Picture_0.jpeg)

![](_page_38_Picture_1.jpeg)

Figure S7. Investigation of CF distribution, genome completeness, and phylogenetic association with the GTDB database, related to [Figure 5](#page-8-0) (A) Distribution of CFs across GTDB bacterial phyla. The inner part displays the phylogenetic tree of 196 GTDB phyla, with tip sizes proportional to phylum size (the number of unique species per phylum). The middle layer represents CF-species coverage across phyla. Each ring corresponds to one CF, with colors indicating the percentage of species within each phylum positive for that CF. The outermost layer shows the mean CF count per genome for each phylum, with the top 20 phyla (considering only phyla with more than 5 genomes) highlighted in red.

- (B) Frequency (number of phyla, left) and distribution of percent species positive (right) for CFs in positive phyla. A CF is considered present in a phylum if it is detected in any species within that phylum.
- (C) Distribution of gene set completeness for CFs (blue) or the GTDB bacterial single-copy gene set[96](#page-16-10) (pink), and right panel shows phylum size. Gene set completeness is calculated per representative genome by dividing the number of genes present by the total number of genes for the CFs or the 120 ubiquitous bacterial genes.[96](#page-16-10) The boxplot is produced using ggplot ''*geom\_boxplot*''. CF-dataset association is based on [Figure 1](#page-3-0)C.
- (D) Phylogenetic signal in the five largest genera within the classes Clostridia, Bacilli, Bacteroidia, and Gammaproteobacteria. The five classes are selected based on [Figure 5](#page-8-0)A. The top panel focuses on the delta[106](#page-16-17) statistic, which serves as the primary measurement. Delta *Z* scores and *p* values are calculated based on a frequency-matched null distribution (see [STAR Methods](#page-17-0) for details), with higher delta *Z* scores signifying higher phylogenetic signal than random simulations. The bottom panel focuses on Pagel'[s107](#page-16-18) lambda, which is designed for continuous traits and used as a secondary metric. Only significant delta *Z* score and lambda values (*p* < 0.05) are shown.
- (E) Representative CF distribution in genera with the strongest phylogenetic signal across the four major classes. For each CF within the four bacterial classes, the genus with the highest delta *Z* score was selected and plotted. Each tip represents a GTDB representative genome. The genus tree was extracted as a subset from the complete GTDB phylogenetic tree.