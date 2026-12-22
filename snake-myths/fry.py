#!/usr/bin/env python3
"""Bryan Fry's publication list, rated for usefulness to this book.

Source: the Venom Evolution Lab publication list at venomdoc.com/lab-publications,
read in full on 22 December 2026. Roughly 180 journal articles from 1999 to 2026,
two books and 27 book chapters.

Stars follow the rule set for this appendix:
  5  a species in this book, and the paper gives case studies or mechanism
  4  a species in this book, but not directly bearing on the argument
  3  not a species in this book, but the method or the principle transfers
  2  venom work on other animals
  1  outside venom entirely

The summaries are written from the titles, author lists and journals as the lab
publishes them, not from reading every paper. Where a summary states a finding,
that finding is stated in the title.
"""

FRY = [
# ---- five stars -------------------------------------------------------
(5, "Jones L, Lay M, Seneci L, Hodgson WC, Koludarov I, Senoner T, Soria R, Fry BG",
 2025, "Neurotoxic sleight of fang: differential antivenom efficacy against mamba "
 "(Dendroaspis spp.) venom spastic-paralysis presynaptic/synaptic vs. flaccid-paralysis "
 "postsynaptic effects", "Toxins",
 "The single most useful paper on this list for the black mamba page. It separates the "
 "spastic-paralysis presynaptic component from the flaccid-paralysis postsynaptic one and "
 "shows that antivenom does not neutralise them equally. That distinction is the whole of "
 "this book's reversibility argument, applied to the species that ranks third in the jars "
 "ordering, and it is the kind of result no lethality assay can produce."),

(5, "Morecroft H, Zdenek CN, Chowdhury A, Dunstan N, Hay C, Fry BG",
 2025, "X marks the clot: evolutionary and clinical implications of divergences in "
 "procoagulant Australian elapid snake venoms", "Toxins",
 "Directly underwrites the correction factor this book applies to the taipans, the brown "
 "snakes and the tiger snakes. The procoagulant mechanisms of Australian elapids are not "
 "one thing, and the divergences have clinical consequences that a murine lethality figure "
 "averages away. Read alongside the Factor VII paper below, it is the best available "
 "account of why group C and group D activators behave differently in a person."),

(5, "Chandrasekara U, Chowdhury A, Seneci L, Zdenek CN, Dunstan N, Fry BG",
 2024, "From venom to vein: Factor VII activation as a major pathophysiological target "
 "for procoagulant Australian elapid snake venoms", "Toxins",
 "Identifies Factor VII activation as a major target, which matters here because the "
 "rodent resistance this book leans on is usually described in terms of prothrombin and "
 "Factor V. A second procoagulant route changes how confidently the murine figure can be "
 "discounted, and it is directly relevant to the eastern brown snake entry, which is the "
 "most contested position in the ranking."),

(5, "Chowdhury A, Fry BG, Samuel SP, Bhalla A, Vaiyapuri S, Bhargava P, Carter RW, Lewin MR",
 2024, "In vitro anticoagulant effects of Bungarus venoms on human plasma which are "
 "effectively neutralized by the PLA2-inhibitor varespladib", "Toxicon",
 "Krait venoms are treated in this book as a purely presynaptic neurotoxic problem, which "
 "is how the clinical literature describes them. This paper adds an anticoagulant action "
 "on human plasma, and shows it is neutralised by a phospholipase inhibitor rather than by "
 "antivenom. It bears on the common krait, the many-banded krait, the Malayan krait and "
 "the banded krait, all four of which are in the thirty."),

(5, "Zdenek CN, Hay C, Arbuckle K, Jackson TNW, Bos MHA, op den Brouw B, Debono J, Allen L, "
 "Dunstan N, Morley T, Herrera M, Gutierrez JM, Williams DJ, Fry BG",
 2019, "Coagulotoxic effects by brown snake (Pseudonaja) and taipan (Oxyuranus) venoms and "
 "the efficacy of a new antivenom", "Toxicology in Vitro",
 "Covers five of the thirty at once: the eastern brown, the gwardar, the dugite and both "
 "taipans. It is a direct comparison of coagulotoxic effect and antivenom efficacy across "
 "the two genera that dominate the top of the murine list, and it is the paper this book "
 "would reach for first in defending the taipans' positions."),

(5, "Zdenek CN, op den Brouw B, Dashevsky D, Gloria A, Youngman N, Watson E, Green P, Hay C, "
 "Dunstan N, Allen L, Fry BG",
 2019, "Clinical implications of convergent procoagulant toxicity and differential antivenom "
 "efficacy in Australian elapid snake venoms", "Toxicology Letters",
 "Convergent procoagulant toxicity across Australian elapids, with antivenom efficacy that "
 "does not follow the convergence. The second half is the useful part for this book: it is "
 "an instance of species that look alike on a potency measure diverging on the thing that "
 "decides whether a patient lives."),

(5, "Lister C, Arbuckle K, Jackson TNW, Debono J, Zdenek CN, Dashevsky D, Dunstan N, Allen L, "
 "Hay C, Bush B, Gillett A, Fry BG",
 2017, "Catch a tiger snake by its tail: differential toxicity, co-factor dependence and "
 "antivenom efficacy in a procoagulant clade of Australian venomous snakes",
 "Comparative Biochemistry and Physiology C",
 "The tiger snake entry in this book merges four forms whose published murine figures range "
 "over nearly threefold, and this paper is the justification for treating them as one group "
 "with internal variation rather than as four ranks. Cofactor dependence is the mechanism "
 "that separates group C from group D activators, which is exactly the distinction the "
 "correction factor turns on."),

(5, "Zdenek CN, Youngman NJ, Hay C, Dobson J, Dunstan N, Allen L, Milanovic L, Fry BG",
 2020, "Anticoagulant activity of black snake (Elapidae: Pseudechis) venoms: mechanisms, "
 "potency, and antivenom efficacy", "Toxicology in Vitro",
 "The mulga snake, the red-bellied black snake, Collett's snake and the spotted black snake "
 "are four of the thirty and all four sit near the bottom of the derived ranking. This paper "
 "is the mechanistic basis for the anticoagulant rather than procoagulant description this "
 "book gives them, and for the claim that their clinical problem is myotoxicity rather than "
 "bleeding."),

(5, "Chowdhury A, Youngman NJ, Liu J, Lewin MR, Carter RW, Fry BG",
 2022, "The relative efficacy of chemically diverse small-molecule enzyme-inhibitors against "
 "anticoagulant activities of black snake (Pseudechis spp.) venoms", "Toxins",
 "The companion to the paper above, and useful for the same four species. Its wider value "
 "here is the demonstration that small-molecule inhibitors can do what antivenom does not, "
 "which is a point this book makes about presynaptic neurotoxins and which turns out to "
 "generalise."),

(5, "Zdenek CN, Chowdhury A, Haw GYH, Violette A, Fourmy R, Christ T, Vonk FJ, Fry BG",
 2021, "Taxon-selective venom variation in adult and neonate Daboia russelii (Russell's "
 "viper), and antivenom efficacy", "Toxicology in Vitro",
 "Russell's viper is first in the world for deaths caused and eighth in the jars ordering, "
 "and this paper gives both the ontogenetic variation and the taxon-selectivity that the "
 "murine figure cannot carry. Taxon-selective venom is the central mechanism of this book's "
 "second chapter, found here in the species that kills the most people."),

(5, "op den Brouw B, Coimbra FCP, Casewell NR, Ali SA, Vonk FJ, Fry BG",
 2021, "A genus-wide bioactivity analysis of Daboia (Viperinae: Viperidae) viper venoms "
 "reveals widespread variation in haemotoxic properties", "Toxins",
 "Widespread variation within a genus whose published LD50 is a single number. This is the "
 "same objection this book raises against the saw-scaled viper figure, made independently "
 "and with data, for the other member of the Big Four that appears in the thirty."),

(5, "Rogalski A, Soerensen C, op den Brouw B, Lister C, Dashevsky D, Arbuckle K, Gloria A, "
 "Zdenek CN, Casewell NR, Gutierrez JM, Wuster W, Ali SA, Masci P, Rowley P, Frank N, Fry BG",
 2017, "Differential procoagulant effects of saw-scaled viper (Serpentes: Viperidae: Echis) "
 "snake venoms on human plasma and the narrow taxonomic ranges of antivenom efficacies",
 "Toxicology Letters",
 "The strongest single piece of support for this book's treatment of the saw-scaled viper. "
 "Differential procoagulant effects across the genus, measured on human plasma rather than "
 "in mice, with antivenoms that work across narrow taxonomic ranges. It is the mechanistic "
 "counterpart to the Sri Lankan case series that recorded no deaths."),

(5, "Barker A, Jones L, Bourke LA, Seneci L, Chowdhury A, Violette A, Fourmy R, Soria R, "
 "Aldridge M, Fry BG",
 2025, "Snake venom makeover: age-dependent variations in procoagulant biochemistry of "
 "Egyptian saw-scaled viper (Echis pyramidum) venom", "Toxins",
 "Age-dependent variation within one saw-scaled viper species. A murine LD50 is measured on "
 "pooled venom from animals of unrecorded age, so this is a second axis of variation that "
 "the published figure silently averages, on a species this book already argues is "
 "mis-ranked."),

(5, "Yang DC, Deuis JR, Dashevsky D, Dobson J, Jackson TNW, Brust A, Xie B, Koludarov I, "
 "Debono J, Hendrikx I, Hodgson WC, Josh P, Nouwens A, Baillie GJ, Bruxner TJ, Alewood PF, "
 "Lim KK, Frank N, Vetter I, Fry BG",
 2016, "The snake with the scorpion's sting: novel three-finger toxin sodium channel "
 "activators from the venom of the long-glanded blue coral snake (Calliophis bivirgatus)",
 "Toxins",
 "The paper that found calliotoxin, and the foundation of this book's third chapter. A "
 "three-finger toxin repurposed to activate a muscle sodium channel, producing spastic "
 "rather than flaccid paralysis: the clearest case anywhere of a venom doing something the "
 "assay has no category for. It is also the paper that makes the maticotoxin gap visible, "
 "because it was found by running an assay nobody had thought to run."),

(5, "Dashevsky D, Rokyta D, Frank N, Nouwens A, Fry BG",
 2021, "Electric blue: molecular evolution of three-finger toxins in the long-glanded coral "
 "snake species Calliophis bivirgatus", "Toxins",
 "The transcriptomic companion to the calliotoxin paper, and the source of the "
 "transcript-to-protein divergence this book flags as unexplained. It is also where the "
 "cytotoxin annotation is challenged on phylogenetic grounds, which is half of the argument "
 "in the chapter's closing pages."),

(5, "Dashevsky D, Deuis JR, Vetter I, Huynh T, Hodgson WC, Tan CH, Nouwens A, Fry BG",
 2021, "Novel neurotoxic activity in Calliophis intestinalis venom", "Toxicon",
 "Extends the Calliophis work to a second species, which matters because the Thai cohort "
 "pooled three Calliophis species and this book argues that pooling is a problem. The "
 "comparison between C. intestinalis and C. bivirgatus is one of the studies the appendix "
 "on the maticotoxin gap says could be done from existing records."),

(5, "Dashevsky D, Harris RJ, Zdenek CN, Benard-Valle M, Alagon A, Portes-Junior JA, "
 "Tanaka-Azevedo AM, Grego KF, Sant'Anna SS, Frank N, Fry BG",
 2024, "Red-on-yellow queen: bio-layer interferometry reveals functional diversity within "
 "Micrurus venoms and toxin resistance in prey species", "Journal of Molecular Evolution",
 "Functional diversity within Micrurus plus resistance in the prey, which is the coral "
 "snake chapter's argument in one title. The prey-resistance half is the mechanism this "
 "book uses to explain Wagler's pit viper, found independently in the New World coral "
 "snakes."),

(5, "Dashevsky D, Benard-Valle M, Neri-Castro E, Youngman NJ, Zdenek CN, Alagon A, "
 "Portes-Junior JA, Frank N, Fry BG",
 2020, "Anticoagulant Micrurus venoms: targets and neutralization", "Toxicology Letters",
 "Coral snake venoms are described almost everywhere, including in this book, as "
 "neurotoxic. An anticoagulant action with identified targets is a second mechanism in a "
 "genus the chapter treats as mechanistically uniform, and it is a correction this book "
 "should absorb."),

(5, "Yang DC, Dobson J, Cochran C, Dashevsky D, Arbuckle K, Benard M, Boyer L, Alagon A, "
 "Hendrikx I, Hodgson WC, Fry BG",
 2017, "The bold and the beautiful: a neurotoxicity comparison of New World coral snakes in "
 "the Micruroides and Micrurus genera and relative neutralization by antivenom",
 "Neurotoxicity Research",
 "A direct neurotoxicity comparison across the New World coral snakes with antivenom "
 "neutralisation, which is what the chapter's New World pages rest on. The antivenom half "
 "is the part this book under-uses."),

(5, "Debono J, Xie B, Violette A, Fourmy R, Jaeger M, Fry BG",
 2016, "Viper venom botox: the molecular origin and evolution of the waglerin peptides used "
 "in anti-wrinkle skin cream", "Journal of Molecular Evolution",
 "The molecular evolution of the waglerins, which are the subject of this book's second "
 "chapter. The cosmetic framing undersells it: this is the origin story of a peptide "
 "selective for a receptor interface that human beings do not have, and the reason Wagler's "
 "pit viper has a reputation it has never earned."),

(5, "Harris RJ, Youngman NJ, Zdenek CN, Huynh TM, Nouwens A, Hodgson WC, Harrich D, "
 "Dunstan N, Portes-Junior JA, Fry BG",
 2020, "Assessing the binding of venoms from aquatic elapids to the nicotinic acetylcholine "
 "receptor orthosteric site of different prey models", "International Journal of Molecular Sciences",
 "Four sea snakes sit in this book on venom composition and inferred mechanism because no "
 "human bite has ever been documented for them. This paper measures binding against the "
 "receptors of different prey, which is the closest available evidence on whether their "
 "neurotoxins would translate to a human receptor. It should be cited on those four pages "
 "and currently is not."),

(5, "Chandrasekara U, Harris RJ, Fry BG",
 2022, "The target selects the toxin: specific amino acids in snake-prey nicotinic "
 "acetylcholine receptors that are selectively bound by king cobra venoms", "Toxins",
 "Specific residues in the prey receptor that decide whether a king cobra's toxins bind. "
 "This is the receptor-orthology argument of this book stated at the level of amino acids, "
 "for a species that is tenth in the jars ordering."),

(5, "Harris RJ, Zdenek CN, Harrich D, Frank N, Fry BG",
 2019, "An appetite for destruction: detecting prey-selective binding of alpha-neurotoxins "
 "in the venom of Afro-Asian elapids", "Toxins",
 "Prey-selective binding of alpha-neurotoxins across the cobras and their relatives. Along "
 "with the king cobra paper it is the empirical basis for discounting short-chain "
 "alpha-neurotoxins when the recipient is a person rather than the intended prey."),

(5, "Harris RJ, Fry BG",
 2021, "Electrostatic resistance to alpha-neurotoxins conferred by charge reversal "
 "mutations in nicotinic acetylcholine receptors", "Proceedings of the Royal Society B",
 "The mechanism by which a receptor stops binding a neurotoxin, in a single clean result. "
 "This book's correction for receptor orthology is an inference from potency differences; "
 "this paper supplies the molecular reason those differences exist."),

(5, "Khan MA, Dashevsky D, Kerkkamp H, Kordis D, de Bakker MAG, Wouters R, van Thiel J, "
 "op den Brouw B, Vonk F, Kini RM, Nazir J, Fry BG, Richardson MK",
 2020, "Widespread evolution of molecular resistance to snake venom alpha-neurotoxins in "
 "vertebrates", "Toxins",
 "Resistance to alpha-neurotoxins is widespread across vertebrates, which is the general "
 "case of the specific claim this book makes about the human endplate. If resistance is "
 "common, a venom's measured lethality in one rodent species is a statement about that "
 "rodent and not about vertebrates."),

(5, "Harris RJ, Nekaris KAI, Fry BG",
 2021, "Monkeying around with venom: an increased resistance to alpha-neurotoxins supports "
 "an evolutionary arms race between Afro-Asian primates and sympatric cobras",
 "Toxins",
 "Primates sympatric with cobras are more resistant to alpha-neurotoxins than primates that "
 "are not. This is the most direct evidence on the list that the human receptor is not the "
 "mouse receptor, and that the difference has an evolutionary cause rather than being an "
 "accident of assay conditions."),

(5, "Zdenek CN, Rodrigues CFB, Bourke LA, Tanaka-Azevedo AM, Monagle P, Fry BG",
 2023, "Children and snakebite: snake venom effects on adult and paediatric plasma",
 "Toxins",
 "Venom acting differently on paediatric plasma than on adult plasma. A murine LD50 is "
 "expressed per kilogram and scaled to a seventy-kilogram adult, and this paper is direct "
 "evidence that the scaling fails within our own species, let alone between species. It "
 "belongs in the derivation chapter."),

(5, "Fry BG",
 2018, "Snakebite: when the human touch becomes a bad touch", "Toxins",
 "Fry's own account of bites sustained by handlers and keepers, which is where a large part "
 "of the clinical record for the rarer species in this book comes from. Collett's snake, "
 "the spotted black snake and the inland taipan are all documented mainly through keepers, "
 "and this paper is the honest description of that evidence base."),

(5, "Fry BG, Wickramaratna JC, Hodgson WC, Winkel K, Wuster W",
 2003, "Effectiveness of snake antivenom: species and regional venom variation and its "
 "clinical impact", "Journal of Toxicology - Toxin Reviews",
 "An early statement of the problem this book spends a chapter on: one species name covers "
 "venoms that differ by region, and an antivenom or a figure derived from one population "
 "may not hold for another. The saw-scaled viper pages are this argument with a body count "
 "attached."),

(5, "Ukuwela KDB, de Silva A, Mumpuni, Fry BG, Lee MSY, Sanders KL",
 2013, "Molecular evidence that the deadliest sea snake Enhydrina schistosa (Elapidae: "
 "Hydrophiinae) consists of two convergent species", "Molecular Phylogenetics and Evolution",
 "The beaked sea snake, which is tenth on the murine list and ninth in the jars ordering, "
 "is two species that converged on the same appearance. Every LD50, every yield figure and "
 "every death attributed to it is therefore pooled across two lineages, which is the same "
 "problem this book raises for the saw-scaled viper."),

(5, "Chetty N, Du A, Hodgson WC, Winkel K, Fry BG",
 2004, "The in vitro neuromuscular activity of Indo-Pacific sea-snake venoms: efficacy of "
 "two commercially available antivenoms", "Toxicon",
 "One of very few functional studies covering the sea snakes in this book's lower reaches, "
 "and the only one that tests antivenom against them. Where there is no clinical record, "
 "this is the evidence the ranking has to use."),

(5, "Kornhauser R, Hart AJ, Reeve S, Smith AI, Fry BG, Hodgson WC",
 2010, "Variations in the pharmacological profile of post-synaptic neurotoxins isolated from "
 "the venoms of the Papuan and coastal taipans", "Neurotoxicology",
 "Two subspecies of the coastal taipan with pharmacologically different postsynaptic "
 "neurotoxins. The coastal taipan is second in the jars ordering on a single figure, and "
 "this is evidence that the figure covers more than one thing."),

(5, "Wickramaratna JC, Fry BG, Hodgson WC",
 2003, "Species-dependent variations in the in vitro myotoxicity of death adder "
 "(Acanthophis) venoms", "Toxicological Sciences",
 "Myotoxicity varying by species within the death adders. This book treats the common death "
 "adder as purely postsynaptic and reversible, which is what the clinical record says; a "
 "myotoxic component measured in vitro is a qualification that page should carry."),

(5, "Fry BG, Wickramaratna JC, Jones A, Alewood P, Hodgson WC",
 2001, "Species and regional variations in the effectiveness of antivenom against the in "
 "vitro neurotoxicity of death adder (Acanthophis) venoms",
 "Toxicology and Applied Pharmacology",
 "Antivenom efficacy varying by species and region within one genus. The death adder's near-"
 "zero treated mortality in this book's ledger rests on Australian antivenom against "
 "Australian animals, and this paper is the reason that figure should not be generalised."),

(5, "Ramasamy S, Fry BG, Hodgson WC",
 2005, "The neurotoxic effects of venoms from seven species of Australasian black snakes "
 "(Pseudechis): efficacy of CSL black and CSL tiger snake antivenoms",
 "Clinical and Experimental Pharmacology and Physiology",
 "Seven Pseudechis species tested for neurotoxicity with two antivenoms. Four of those "
 "species are in this book and all four are described here as myotoxic rather than "
 "neurotoxic, so a measured neurotoxic component is a correction worth making."),

(5, "Hodgson WC, Eriksson CO, Alewood PF, Fry BG",
 2003, "Comparison of the in vitro neuromuscular activity of venom from three Australian "
 "snakes (Hoplocephalus stephensi, Austrelaps superbus and Notechis scutatus): efficacy of "
 "tiger snake antivenom", "Clinical and Experimental Pharmacology and Physiology",
 "Covers the lowland copperhead and the mainland tiger snake, two of the thirty, with tiger "
 "snake antivenom tested against both. The lowland copperhead sits twenty-third in this "
 "book on a thin record, and this is part of that record."),

(5, "Cipriani V, Debono J, Goldenberg J, Jackson TNW, Arbuckle K, Dobson J, Koludarov I, "
 "Li B, Hay C, Dunstan N, Allen L, Hendrikx I, Kwok HF, Fry BG",
 2017, "Correlation between ontogenetic dietary shifts and venom variation in Australian "
 "brown snakes (Pseudonaja)", "Comparative Biochemistry and Physiology C",
 "Diet changes with age and the venom changes with it. For the eastern brown, the gwardar "
 "and the dugite this means the published figure describes an animal of a particular age "
 "eating a particular thing, which is a further reason the single number does not carry "
 "what it is asked to carry."),

(5, "Ali SA, Yang DC, Jackson TNW, Undheim EAB, Koludarov I, Wood K, Jones A, Hodgson WC, "
 "McCarthy S, Ruder T, Fry BG",
 2013, "Venom proteomic characterization and relative antivenom neutralization of two "
 "medically important Pakistani elapid snakes (Bungarus sindanus and Naja naja)",
 "Journal of Proteomics",
 "The Indian cobra is twentieth on the murine list and seventh in the jars ordering, and "
 "its entry rests on WHO delivered-dose figures rather than on proteomics. This paper "
 "supplies the composition and the antivenom neutralisation for both it and a krait."),

(5, "Panagides N, Jackson TNW, Ikonomopoulou MP, Arbuckle K, et al., Fry BG",
 2017, "How the cobra got its flesh-eating venom: cytotoxicity as a defensive innovation and "
 "its co-evolution with hooding, aposematic marking, and spitting", "Toxins",
 "Cobra cytotoxicity as a defensive rather than predatory trait. This book's cobra pages "
 "argue that the lasting harm is tissue loss rather than death and that no lethality assay "
 "scores it; this paper explains why that tissue-destroying fraction is there at all, and "
 "it is evolutionary evidence that it evolved to be used on us."),
]

FRY += [
# ---- four stars -------------------------------------------------------
(4, "Zdenek CN, Llinas J, Dobson J, Allen L, Dunstan N, Sousa LF, Moura da Silva AM, Fry BG",
 2020, "Pets in peril: the relative susceptibility of cats and dogs to procoagulant snake "
 "venoms", "Comparative Biochemistry and Physiology C",
 "Cats and dogs are not equally susceptible to the same procoagulant venoms. Not a human "
 "result, but it is the cleanest demonstration on this list that susceptibility is a "
 "property of the recipient species, which is the book's whole argument stated in a "
 "veterinary clinic."),
(4, "Goldenberg J, Cipriani V, Jackson TNW, Arbuckle K, Debono J, Dashevsky D, Panagides N, "
 "Ikonomopoulou MP, Kuruppu S, Fry BG", 2018,
 "Proteomic and functional variation within black snake venoms (Elapidae: Pseudechis)",
 "Comparative Biochemistry and Physiology C",
 "Composition and function varying within the black snakes. Supports the four Pseudechis "
 "entries in this book but adds no clinical material to them."),
(4, "Reeks T, Lavergne V, Sunagar K, Jackson TNW, Undheim EAB, Dunstan N, Fourmy R, "
 "Violette A, Fry BG", 2015,
 "Deep venomics of the Pseudonaja genus reveals inter- and intra-specific variation",
 "Journal of Proteomics",
 "Transcriptome-level variation within the brown snakes, including within single species. "
 "Relevant to three of the thirty, though the book's objection to the brown snake figure "
 "is clinical rather than proteomic."),
(4, "Jackson TNW, Koludarov I, Ali SA, Dobson J, Zdenek CN, Dashevsky D, op den Brouw B, "
 "Masci PP, Nouwens A, Josh P, Goldenberg J, Cipriani V, Hay C, Hendrikx I, Dunstan N, "
 "Allen L, Fry BG", 2016,
 "Rapid radiations and the race to redundancy: an investigation of the evolution of "
 "Australian elapid snake venoms", "Toxins",
 "The evolutionary frame for the Australian elapids that fill the top of both orderings in "
 "this book. Useful background on why their venoms are so variable, without bearing on any "
 "individual species page."),
(4, "Jackson TNW, Sunagar K, Undheim EAB, Koludarov I, Chan AHC, Sanders K, Ali SA, "
 "Hendrikx I, Dunstan N, Fry BG", 2013,
 "Venom down under: dynamic evolution of Australian elapid snake toxins", "Toxins",
 "Companion to the paper above. Background rather than evidence for any claim in this book."),
(4, "Maddock ST, Childerstone A, Fry BG, Williams DJ, Barlow A, Wuster W", 2016,
 "Multi-locus phylogeny and species delimitation of Australo-Papuan blacksnakes (Pseudechis "
 "Wagler, 1830: Elapidae: Serpentes)", "Molecular Phylogenetics and Evolution",
 "Species limits within the black snakes. It matters to this book only because pooled venom "
 "and pooled bite records inherit whatever species concept was in use, which is the same "
 "problem the beaked sea snake has."),
(4, "Wuster W, Dumbrell AJ, Hay C, Pook CE, Williams DJ, Fry BG", 2004,
 "Snakes across the Strait: trans-Torresian phylogeographic relationships in three genera "
 "of Australasian snakes (Acanthophis, Oxyuranus and Pseudechis)",
 "Molecular Phylogenetics and Evolution",
 "Covers the death adders, the taipans and the black snakes, which between them account for "
 "seven entries in this book. Phylogeography rather than toxinology, but it is the reason "
 "Papuan and Australian populations should not be assumed interchangeable."),
(4, "Youngman NJ, Lewin MR, Carter R, Naude A, Fry BG", 2021,
 "Efficacy of varespladib and commercial antivenoms in rescuing murine whole blood from "
 "fibrinogen clotting dysfunction caused by Bitis and Echis venoms", "Toxins",
 "Saw-scaled viper venom among others, with a small-molecule rescue. Noted here for the "
 "species, though the model is murine blood, which is the thing this book spends a chapter "
 "arguing against."),
(4, "Chandrasekara U, Mancuso M, Seneci L, Bourke L, Trembath DF, Sumner J, Zdenek CN, Fry BG",
 2025, "Soft on the inside: Australian skinks are resistant to the alpha-neurotoxins of "
 "sympatric elapid snakes", "Comparative Biochemistry and Physiology C",
 "Prey resistance to the alpha-neurotoxins of the elapids that eat them. Same mechanism as "
 "the primate paper, in the actual prey, and therefore the natural control for it."),
(4, "Youngman NJ, Zdenek CN, Dobson JS, Bittenbinder MA, Gillett A, Kuruppu S, Fry BG", 2021,
 "Mud in the blood: novel potent anticoagulant coagulotoxicity in the venoms of the "
 "Australian elapid snake genus Denisonia and relative antivenom efficacy", "Toxicology Letters",
 "Not a species in this book, but Denisonia is an Australian elapid whose venom turns out "
 "to do something unexpected, which is an argument for not assuming the uncharacterised sea "
 "snakes in this book's lower reaches are understood."),
(4, "op den Brouw B, Fernandez-Rojo MA, Charlton T, Fry BG, Ikonomopoulou MP", 2023,
 "Venom on the brain: the cytotoxic activity of king cobra (Ophiophagus hannah) venom is "
 "modulated by age and geography", "Toxicon",
 "Cytotoxic activity of king cobra venom varying by age and geography. The king cobra entry "
 "in this book rests on a yield figure and a handful of case reports, and this is a reason "
 "to treat that yield figure as a range."),
(4, "Chowdhury A, Lewin MR, Carter RW, Soria R, Aldridge M, Fry BG", 2021,
 "Extreme procoagulant potency in human plasma of venoms from the African viperid genera "
 "Atheris, Cerastes and Proatheris and the relative efficacy of antivenoms and synthetic "
 "enzyme-inhibitors", "Toxins",
 "Procoagulant potency measured in human plasma rather than in mice. None of these genera "
 "is in this book, but the method is exactly the one this book argues should replace the "
 "murine assay, and the paper is a model of it."),
(4, "Chowdhury A, Zdenek CN, Lewin MR, Carter R, Jagar T, Ostanek E, Harjen H, Aldridge M, "
 "Soria R, Haw G, Fry BG", 2021,
 "Venom-induced blood disturbances by palearctic viperid snakes, and their relative "
 "neutralization by antivenoms and enzyme-inhibitors", "Frontiers in Immunology",
 "As above, for the palearctic vipers. Method rather than species."),
(4, "Steuten J, Winkel K, Carroll T, Williamson NA, Ignjatovic V, Fung K, Purcell AW, Fry BG",
 2007, "The molecular basis of cross-reactivity in the Australian snake venom detection kit",
 "Toxicon",
 "The detection kit is how Australian hospitals decide which antivenom to give, and this "
 "paper is about when it points at the wrong genus. The brown snake and tiger snake entries "
 "in this book both depend on patients having been given the right antivenom."),
(4, "Fry BG, Wickramaratna JC, Hodgson WC, Alewood PF, Kini RM, Ho H, Wuster W", 2002,
 "Electrospray liquid chromatography/mass spectrometry fingerprinting of Acanthophis (death "
 "adder) venoms: taxonomic and toxinological implications",
 "Rapid Communications in Mass Spectrometry",
 "Death adder venoms differ enough between populations to be told apart by mass spectrometry. "
 "Relevant to the common death adder entry as a caution on the single published figure."),
(4, "Wickramaratna JC, Fry BG, Aguilar MI, Kini RM, Hodgson WC", 2003,
 "Isolation and pharmacological characterisation of a phospholipase A2 myotoxin from the "
 "venom of the Irian Jayan death adder (Acanthophis rugosus)", "British Journal of Pharmacology",
 "A myotoxin in a death adder venom, in a species adjacent to the one in this book. Part of "
 "the case that the death adder's clinical picture is not purely neurotoxic."),
(4, "Wickramaratna J, Fry BG, Loiacono RE, Aguilar MI, Hodgson WC", 2004,
 "Isolation and characterization at cholinergic nicotinic receptors of a neurotoxin from "
 "the venom of the Acanthophis sp. Seram death adder", "Biochemical Pharmacology",
 "A death adder neurotoxin characterised at the receptor. Useful as the mechanistic basis "
 "for the reversibility this book attributes to postsynaptic blockade."),
(4, "Li M, Fry BG, Kini RM", 2005,
 "Eggs-only diet: its implications for the toxin profile changes and ecology of the "
 "marbled sea snake (Aipysurus eydouxii)", "Journal of Molecular Evolution",
 "A sea snake that eats only fish eggs and has lost its postsynaptic neurotoxicity. The "
 "sharpest available demonstration that a venom's lethality tracks what the animal eats, "
 "not some intrinsic dangerousness, which is the premise of this book's second chapter."),
(4, "Li M, Fry BG, Kini RM", 2005,
 "Putting the brakes on snake venom evolution: the unique molecular evolutionary patterns "
 "of Aipysurus eydouxii D49 phospholipase A2 toxins", "Molecular Biology and Evolution",
 "The molecular companion to the paper above."),
(4, "Pahari S, Bickford D, Fry BG, Kini RM", 2007,
 "Expression pattern of three-finger toxin and phospholipase A2 genes in the venom glands "
 "of two sea snakes, Lapemis curtus and Acalyptophis peronii: comparison of evolution of "
 "these toxins in land snakes, sea kraits and sea snakes", "BMC Evolutionary Biology",
 "Gene expression in two sea snakes, with sea kraits for comparison. Background for the "
 "four sea snake entries whose pages rest on composition rather than on bites."),
(4, "Fry BG, Wuster W, Kini RM, Brusic V, Khan A, Venkataraman D, Rooney AP", 2003,
 "Molecular evolution and phylogeny of elapid snake venom three finger toxins",
 "Journal of Molecular Evolution",
 "The reference account of three-finger toxin evolution across the elapids. It is the "
 "framework within which calliotoxin is an anomaly, and so it is the background the coral "
 "snake chapter assumes."),
(4, "Fry BG", 1999,
 "Structure-function properties of venom components from Australian elapids", "Toxicon",
 "An early survey of the Australian elapid venoms, and still a useful single source for "
 "which component does what in the eleven Australian species in this book."),
(4, "Pung YF, Wong PTH, Kumar PP, Hodgson WC, Kini RM", 2005,
 "Ohanin, a novel protein from king cobra venom, induces hypolocomotion and hyperalgesia in "
 "mice", "Journal of Biological Chemistry",
 "A king cobra protein producing reduced movement and increased pain sensitivity. Included "
 "because the king cobra is in this book, though the effects are measured in the species "
 "this book argues is the wrong one to measure in."),
(4, "Fry BG, Wickramaratna JC, Hodgson WC, Kuruppu S, Winkel K, Wuster W, Kini RM", 2005,
 "Novel natriuretic peptides from the venom of the inland taipan (Oxyuranus "
 "microlepidotus): isolation, chemical and biological characterisation",
 "Biochemical and Biophysical Research Communications",
 "The inland taipan is first in both orderings in this book and has killed nobody. These "
 "peptides are part of why its venom is so potent in a rodent, and they are not part of why "
 "no human has died of it."),
(4, "Jesupret C, Baumann K, Jackson TNW, Ali SA, Yang DC, Greisman L, Kern L, Steuten J, "
 "Jouiaei M, Casewell NR, Undheim EAB, Koludarov I, Debono J, Low DHW, Rossi S, Panagides N, "
 "Winter K, Ignjatovic V, Summerhayes R, Jones A, Nouwens A, Dunstan N, Hodgson WC, "
 "Winkel KD, Monagle P, Fry BG", 2014,
 "Vintage venoms: proteomic and pharmacological stability of snake venoms stored for up to "
 "eight decades", "Journal of Proteomics",
 "Venom stored for eighty years is still active. Quietly important for this book, because "
 "many of the published LD50 figures it criticises were measured decades ago on material of "
 "unrecorded provenance, and this paper says the age of the sample is not the objection."),
]

FRY += [
# ---- three stars: method or principle transfers -----------------------
(3, "Fry BG, Lumsden N, Wuster W, Wickramaratna J, Hodgson WC, Kini RM", 2003,
 "Isolation of a neurotoxin (alpha-colubritoxin) from a non-venomous colubrid: evidence "
 "for early origin of venom in snakes", "Journal of Molecular Evolution",
 "A neurotoxin in a snake classified as non-venomous. The principle transfers: a label "
 "applied to a species can be contradicted by what is actually in the gland."),
(3, "Fry BG, Vidal N, Norman JA, Vonk FJ, Scheib H, Ramjan SFR, Kuruppu S, Fung K, Hedges SB, "
 "Richardson MK, Hodgson WC, Ignjatovic V, Summerhayes R, Kochva E", 2006,
 "Early evolution of the venom system in lizards and snakes", "Nature",
 "The Toxicofera paper. Background for the whole field rather than for this book."),
(3, "Fry BG, Roelants K, Champagne DE, Scheib H, Tyndall JDA, King GF, Nevalainen TJ, "
 "Norman JA, Lewis RJ, Norton RS, Renjifo C, de la Vega RCR", 2009,
 "The toxicogenomic multiverse: convergent recruitment of proteins into animal venoms",
 "Annual Review of Genomics and Human Genetics",
 "Convergent recruitment across animal venoms. Conceptual background."),
(3, "Casewell NR, Wuster W, Vonk FJ, Harrison RA, Fry BG", 2013,
 "Complex cocktails: the evolutionary novelty of venoms", "Trends in Ecology and Evolution",
 "A review of venom as an evolutionary novelty. Useful framing for the argument that a "
 "venom is a tool shaped for particular prey."),
(3, "Lumsden NG, Fry BG, Kini RM, Hodgson WC", 2004,
 "In vitro neuromuscular activity of colubrid snake venoms: clinical and evolutionary "
 "implications", "Toxicon",
 "Neuromuscular activity in venoms from snakes not usually considered medically important."),
(3, "Lumsden NG, Fry BG, Ventura S, Kini RM, Hodgson WC", 2004,
 "The in vitro and in vivo pharmacological activity of Boiga dendrophila (mangrove "
 "catsnake) venom", "Autonomic and Autacoid Pharmacology",
 "A rear-fanged colubrid with measurable pharmacological activity."),
(3, "Fry BG, Wuster W, Ramjan SFR, Jackson T, Martelli P, Kini RM", 2003,
 "Analysis of Colubroidea snake venoms by liquid chromatography with mass spectrometry: "
 "evolutionary and toxinological implications", "Rapid Communications in Mass Spectrometry",
 "A broad survey of venom composition across the advanced snakes."),
(3, "Fry BG, Scheib H, van der Weerd L, Young B, McNaughtan J, Ramjan SFR, Vidal N, "
 "Poelmann RE, Norman JA", 2008,
 "Evolution of an arsenal: structural and functional diversification of the venom system "
 "in the advanced snakes (Caenophidia)", "Molecular and Cellular Proteomics",
 "Structural and functional diversification of the venom system across the advanced snakes."),
(3, "Fry BG, Scheib H, Junqueira de Azevedo IDLM, Silva DA, Casewell NR", 2012,
 "Novel transcripts in the maxillary venom glands of advanced snakes", "Toxicon",
 "Transcripts not previously described, in glands assumed to be well characterised. The "
 "same point as the maticotoxin gap: absence of a finding is often absence of a look."),
(3, "Fry BG, Winter K, Norman JA, Roelants K, Nabuurs RJA, van Osch MJP, Teeuwisse WM, "
 "van der Weerd L, McNaughtan JE, Kwok HF, Scheib H, Greisman L, Kochva E, Miller LJ, "
 "Gao F, Karas J, Scanlon D, Lin F, Kuruppu S, Shaw C, Wong L, Hodgson WC", 2010,
 "Functional and structural diversification of the Anguimorpha lizard venom system",
 "Molecular and Cellular Proteomics", "Lizard venom systems."),
(3, "Koludarov I, Jackson TNW, Sunagar K, Nouwens A, Hendrikx I, Fry BG", 2014,
 "Fossilized venom: the unusually conserved venom profiles of Heloderma species "
 "(beaded lizards and gila monsters)", "Toxins", "Helodermatid venom conservation."),
(3, "Dobson J, Yang DC, op den Brouw B, Cochran C, Huynh T, Kurrupu S, Sanchez EE, "
 "Hendrikx I, Fry BG", 2018,
 "Rattling the border wall: pathophysiological implications of functional and proteomic "
 "venom variation between Mexican and US subspecies of the desert rattlesnake Crotalus "
 "scutulatus", "Comparative Biochemistry and Physiology C",
 "The Mojave rattlesnake's two venom types, split by geography. Not a species in this book, "
 "but the canonical example of one species name covering two clinical problems, and the "
 "precedent for the saw-scaled viper argument."),
(3, "Bourke LA, Zdenek CN, Neri-Castro E, Benard-Valle M, Alagon A, Gutierrez JM, "
 "Sanchez EF, Aldridge M, Fry BG", 2022,
 "Pan-American lancehead pit-vipers: coagulotoxic venom effects and antivenom efficacy of "
 "Bothrops asper and B. atrox", "Toxins",
 "Coagulotoxic effects measured on human plasma for two of the most medically significant "
 "New World vipers. Method relevant, species not in this book."),
(3, "Sousa LF, Zdenek CN, Dobson JS, op den Brouw B, Coimbra FCP, Gillett A, Del-Rei THM, "
 "Chalkidis HM, Sant'Anna S, Teixeira-da-Rocha MM, Grego K, Travaglia Cardoso SR, "
 "Moura da Silva AM, Fry BG", 2018,
 "Species-specific coagulotoxic and neurotoxic effects of Bothrops venoms and their "
 "neutralization by antivenom", "Toxins", "As above, across the genus."),
(3, "Debono J, Dobson J, Casewell NR, Romilio A, Li B, Kurniawan N, Mardon K, Weisbecker V, "
 "Nouwens A, Kwok HF, Fry BG", 2017,
 "Coagulating colubrids: evolutionary, pathophysiological and biodiscovery implications of "
 "venom variations between boomslang and twig snake", "Toxins",
 "The boomslang, which kills by coagulopathy and has no murine LD50 anyone cites. A useful "
 "counter-case: a snake whose danger is undisputed and whose potency figure is irrelevant."),
(3, "Op den Brouw B, Coimbra FCP, Bourke LA, Huynh TM, Vlecken DHW, Ghezellou P, Visser JC, "
 "Dobson JS, Fernandez-Rojo MA, Ikonomopoulou MP, Casewell NR, Ali SA, Elahi E, "
 "Hodgson WC, Fry BG", 2021,
 "Extensive variation in the activities of Pseudocerastes and Eristicophis viper venoms "
 "suggests divergent envenoming strategies", "Toxins", "Variation across two viper genera."),
(3, "Youngman NJ, Walker A, Naude A, Coster K, Sundman E, Fry BG", 2020,
 "Varespladib (LY315920) neutralises phospholipase A2 mediated prothrombinase inhibition "
 "induced by Bitis snake venoms", "Comparative Biochemistry and Physiology C",
 "Small-molecule neutralisation of a phospholipase effect."),
(3, "Seneci L, Zdenek CN, Chowdhury A, Rodrigues CFB, Neri-Castro E, Bénard-Valle M, "
 "Alagón A, Fry BG", 2021,
 "A clot twist: extreme variation in coagulotoxic mechanisms of Mexican neotropical "
 "rattlesnake venoms", "Frontiers in Immunology", "Extreme within-genus variation."),
(3, "Fry BG, Casewell NR, Wuster W, Vidal N, Young B, Jackson TNW", 2012,
 "The structural and functional diversification of the Toxicofera reptile venom system",
 "Toxicon", "Review."),
(3, "Chowdhury A, Zdenek CN, Fry BG", 2022,
 "Diverse and dynamic alpha-neurotoxicity within venoms from the palearctic viperid snake "
 "clade of Daboia, Macrovipera, Montivipera, and Vipera", "Neurotoxicity Research",
 "Alpha-neurotoxicity in vipers, which are not supposed to have much of it. Includes Daboia, "
 "which is in this book, but the Russell's viper pages are about coagulopathy."),
]

FRY += [
# ---- two and one star: other animals, or outside venom ----------------
(2, "Various, with Fry BG", 0,
 "Approximately forty papers on the venoms of scorpions, spiders, centipedes, cone snails, "
 "jellyfish, octopuses, giant water bugs, assassin bugs, remipedes, vampire bats and "
 "platypus", "various",
 "Venom work on animals other than snakes. Methodologically continuous with the snake work "
 "and occasionally the source of a technique, but outside this book entirely."),
(1, "Various, with Fry BG", 0,
 "A small number of papers on reptile conservation, wildlife trade, snakebite health policy "
 "and research practice", "various",
 "Outside venom biochemistry. The snakebite policy pieces touch on this book's final "
 "chapter but add nothing to the ranking."),
]

BOOKS = [
 ("Fry BG", 2015, "Venomous Reptiles: Evolution, Pathophysiology and Biodiscovery",
  "Oxford University Press", 5,
  "Fry edited this volume and wrote or co-wrote eighteen of its twenty-five chapters. "
  "Chapter 2, on the signs, symptoms and treatment of envenomation, with Boyer, Jackson, "
  "Sunagar and Chippaux, is the single most useful chapter here: it is a clinical account "
  "organised by what happens to a patient rather than by what happens to a mouse. Chapter 4, "
  "on ineffective traditional and modern treatments, bears directly on the treated-mortality "
  "column in this book's death ledger. Chapters 8 and 20 to 21, on three-finger toxins and "
  "the two phospholipase groups, are the reference descriptions of the two toxin families "
  "this book talks about most."),
 ("Fry BG", 2015, "Venom Doc", "Hachette Australia", 2,
  "Fry's memoir. Entertaining, occasionally a primary source for a bite he took himself, "
  "and not evidence for anything in this book."),
]
