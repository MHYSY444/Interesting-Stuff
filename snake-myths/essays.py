#!/usr/bin/env python3
"""Essay pages: mechanism explainers and the false-fatalities section.

Each entry is one A4 page. `body` is the two-column HTML.
"""

MECHANISM_PAGES = [
    dict(
        kicker="Mechanism one",
        title="Long-chain and short-chain",
        standfirst="Both are three-finger toxins, both block the same receptor, and both paralyse "
                   "a mouse. Only one of them does it to a person with anything like the same "
                   "efficiency, and almost every surprise in this volume follows from that.",
        body="""
<h3>What divides them</h3>
<p class="small">Alpha-neurotoxins share a fold: three loops of beta sheet extending from a
disulphide-bonded core, like fingers from a palm. They split on size and on disulphides.
Short-chain toxins run 60 to 62 residues with four disulphide bridges. Long-chain toxins run
66 to 79 residues with five, the extra bridge sitting in the tip of the second loop, the part
that reaches furthest into the receptor's binding pocket [Bar13].</p>
<p class="small">That extra loop changes what they can bind. Short-chain toxins are
near-exclusive for the muscle-type receptor. Long-chain toxins block the muscle type and the
neuronal alpha-7 receptor as well [Bar13]. For a mouse at the point of death both are simply
paralytic.</p>

<h3>The gap that matters</h3>
<p class="small">Human and rodent muscle receptors are not the same protein. At two positions
in loop C of the alpha-1 subunit, which shapes the mouth of the binding site, the rodent carries
tryptophan and phenylalanine where the human carries serine and threonine [Sil18].</p>
<p class="small">Expressed in oocytes and tested side by side, short-chain toxins were six to
nineteen times less potent at the human receptor than the rat. Two long-chain toxins were
equipotent across both. The reversibility split was starker still: short-chain blockade washed
off human receptors completely within about six minutes, while on rat receptors it reversed
slowly or not at all, and both long-chain toxins stayed more than sixty-five per cent bound
after fifteen minutes on either species [Sil18].</p>

<h3>What follows for the ranking</h3>
<p class="small">A venom killing mice chiefly through short-chain toxins is being scored
against the more sensitive of two receptors, and against a form of block that a human
neuromuscular junction sheds in minutes. A venom killing through long-chain toxins is being
scored fairly.</p>
<p class="small">This is why the sea snakes and the erabu sea krait fall and the cobras and the
mamba rise. It is not that marine venoms are weak or that cobra venom is strong. It is that one
group's lethal fraction translates and the other's does not.</p>

<h3>Two warnings</h3>
<p class="small">The gap is a class generalisation. The toxins actually measured came from the
red-bellied black snake and the coastal taipan [Sil18]; no sea snake or sea krait toxin has been
run in the same assay, so every marine page in this volume rests on the assumption that
erabutoxin behaves like its relatives.</p>
<p class="small">And postsynaptic does not reliably mean recoverable. The short-chain neurotoxin
of the western desert taipan is pseudo-irreversible in nerve-muscle preparations and was not
reversed by washing [Bar16]. The class divides the data well. It does not divide it perfectly.</p>
""",
    ),
    dict(
        kicker="Mechanism two",
        title="Presynaptic and postsynaptic",
        standfirst="The distinction the assay cannot see at all. Both kinds of neurotoxin stop "
                   "the signal between nerve and muscle; one of them can be undone and the other "
                   "cannot, and a mouse dying of either dies the same way.",
        body="""
<h3>Two places to cut the same wire</h3>
<p class="small">A motor nerve ending releases acetylcholine into a narrow cleft; receptors on
the muscle face bind it and the fibre contracts. A toxin can attack either side.</p>
<p class="small">Postsynaptic alpha-neurotoxins occupy the receptor. They are competitive
antagonists: they sit in the acetylcholine site and hold it shut, and nothing is destroyed.
Raise the local antibody concentration, or simply wait while the toxin dissociates and is
cleared, and transmission returns.</p>
<p class="small">Presynaptic beta-neurotoxins are phospholipases. They bind the nerve terminal
and hydrolyse its membrane. Vesicle release first rises, then fails, and the terminal itself
degenerates. There is no occupied site to vacate [Pra05, Ran13].</p>

<h3>Why only one yields to treatment</h3>
<p class="small">Against postsynaptic block, antivenom works and works quickly. Against
established presynaptic damage it does almost nothing, because recovery waits on the terminal
regrowing over days to weeks.</p>
<p class="small">The common krait makes the point in patients. Antivenom cleared circulating
venom effectively but neither prevented the paralysis worsening nor reversed it; people still
required intubation and ventilation, and subclinical dysfunction persisted for weeks [Sil16a].
Where mechanical ventilation is available this is survivable. Where it is not, it is the
difference between a bite and a death.</p>

<h3>What the assay records</h3>
<p class="small">Nothing of this. A mouse given a lethal dose of a cobra venom and a mouse given
a lethal dose of a krait venom both stop breathing, and the LD<sub>50</sub> notes only the dose.
It has no column for whether the death was preventable.</p>
<p class="small">Two of the largest promotions in this volume &mdash; the many-banded krait and
the coastal taipan &mdash; are promotions on this axis rather than on potency. Both carry
presynaptic phospholipase complexes, beta-bungarotoxin and taipoxin, that take the mechanism
beyond the reach of treatment. The death adder falls for the mirror reason: its paralysis is
real, clinically established, and competitive.</p>

<h3>A third kind, and a bridge</h3>
<p class="small">Not every receptor antagonist is a three-finger toxin. Some vipers carry short
linear peptides that block the same muscle receptor by a different chemistry: waglerin from
Wagler's pit viper at 22 residues, azemiopsin from Fea's viper. These are postsynaptic and
competitive like the alpha-neurotoxins, but their binding is far more selective about which
receptor subunits they meet &mdash; which is how one of them became the cleanest demonstration
in this book that a venom can be tuned to a mouse. That case is in the last section.</p>

<h3>A complication worth keeping</h3>
<p class="small">Many venoms carry both, and the fractions need not act on the same timescale.
Brown snake venom has presynaptic activity in nerve-muscle preparations comparable with the
taipans', yet human brown snake envenoming is an isolated coagulopathy and paralysis is rare
[Bar12]. Having the toxin and delivering the syndrome are different claims, and in vitro
pharmacology routinely predicts the first while saying nothing about the second.</p>
""",
    ),
    dict(
        kicker="Mechanism three",
        title="Erabutoxin",
        standfirst="The molecule the sea krait argument rests on, and one of the most thoroughly "
                   "dissected proteins in toxinology. Its binding site has been mapped residue "
                   "by residue, and that map is what makes the human prediction more than a "
                   "guess.",
        body="""
<h3>What it is</h3>
<p class="small">Erabutoxins a, b and c are 62-residue short-chain alpha-neurotoxins from the
venom of the erabu sea krait, differing from one another by single substitutions. The fold is
the three-finger scaffold: four disulphide bridges assembled into a central core, with three
long loops emerging from it, the whole molecule shaped like a shallow elongated saucer [Low76].
They carry more than ninety per cent of the venom's lethal activity, and erabutoxin c kills a
mouse at 0.13 micrograms per gram intramuscularly [Tam72].</p>

<h3>What it does</h3>
<p class="small">It is curaremimetic. The toxin occupies the acetylcholine binding sites of the
muscle nicotinic receptor and holds them shut, so the transmitter cannot depolarise the endplate
and the fibre never fires [Tam73b]. Paralysis follows from silence at the junction, not from
damage to anything.</p>
<p class="small">The cleanest demonstration is an old one. Erabutoxin abolishes a muscle's
contracture in response to acetylcholine while leaving its contracture to potassium chloride
intact [Tam72]. The muscle can still contract perfectly well. It simply can no longer be told
to.</p>

<h3>The functional site</h3>
<p class="small">Ménez's group spent years mutating it. The residues that matter for binding to
the muscle receptor are Lys27, Trp29, Asp31, Phe32, Arg33 and Lys47, with Gln7, Ser8, Gln10 and
Glu38 also costing more than tenfold in affinity when substituted [Tre95, Gau00]. Five carry
most of the binding: Ser8, Gln10, Lys27, Arg33 and Lys47 [Mal02].</p>
<p class="small">The two conserved cations, Lys27 and Arg33, sit on loop II &mdash; the middle
finger, the one that reaches deepest &mdash; and bind against the receptor alpha-subunit in the
stretch between residues 188 and 200, with Arg33 closest to Val188 [Mal02].</p>

<h3>Why single residues decide everything</h3>
<p class="small">This interface is extraordinarily intolerant. Replacing serine 8 of erabutoxin
with glycine costs 176-fold in affinity; replacing it with threonine &mdash; one methyl group
&mdash; costs 780-fold [Gau00]. A conservative substitution at one position, on one side of the
contact, is worth nearly three orders of magnitude.</p>
<p class="small">That is the fact that makes the human prediction credible. Human and rodent
muscle receptors differ in loop C at positions 187 and 189, the rodent carrying tryptophan and
phenylalanine where the human carries serine and threonine [Sil18] &mdash; inside the same
188-to-200 stretch that erabutoxin's loop II binds against. The toxin was shaped by selection
against one version of that surface. The human version differs at exactly the residues its
functional site reaches for.</p>

<h3>What is still missing</h3>
<p class="small">A measurement. Erabutoxin has not been run against human and rodent receptors
in the same assay; the six- to nineteen-fold gap reported for short-chain toxins was obtained
with toxins from the red-bellied black snake and the coastal taipan [Sil18]. What the
mutagenesis establishes is that erabutoxin's contacts fall on the segment that differs, and that
differences there are worth orders of magnitude. That is a well-grounded prediction, and it is
still a prediction.</p>
"""
    ),
]

FALSE_FATALITY_PAGES = [
    # + Section 2 (False danger), chapter 2. Previous "How a reputation outruns its evidence"
    # + intro page was absorbed into the Section 2 blurb; Wagler's expanded from one page to
    # + three to carry the nAChR / prey discussion.
    dict(
        kicker="Wagler's pit viper &middot; one",
        title="A reputation, and a sore hand",
        binomial="Tropidolaemus wagleri",
        standfirst="A spectacular arboreal pit viper with a lethal reputation, a potent "
                   "waglerin-dominated venom, and a clinical record of bites that produce local "
                   "pain and little else.",
        body="""
<h3>The animal</h3>
<p class="small">A heavy-bodied, slow, strikingly patterned arboreal pit viper of Southeast Asian
forest, with pronounced sexual dimorphism: small green males, large black-and-yellow females. It
is the snake kept in the Penang snake temple, handled by visitors for photographs for over a
century, which is itself a piece of evidence.</p>
<p class="small">Its diet is instructive, and the chapter's puzzle begins with it. Adult females
eat rodents, birds, lizards and frogs; juveniles and males feed almost entirely on small
reptiles, especially geckos [Wik26t, Lkc22]. Seven classes of vertebrate, warm- and cold-blooded,
distributed across every major lineage with a muscle nicotinic receptor.</p>

<h3>The toxin profile</h3>
<p class="small">The venom is unusual for a pit viper. Rather than the haemorrhagic
metalloproteinases that define the group, it is dominated by small neurotoxic peptides, the
waglerins &mdash; six forms making up 38 per cent of total venom protein, with little in the way
of haemotoxic proteinases [Tan17b]. The intravenous murine LD<sub>50</sub> of the whole venom is
0.56 to 0.63 &micro;g/g, and the lethality tracks with the waglerin fraction [Tan17b].</p>

<h3>The clinical record</h3>
<p class="small">It does not match. Across 310 Tropidolaemus bites consulted to a Malaysian remote
envenomation service between 2015 and 2021, 120 of them T. wagleri, the picture was local: pain
in 77 per cent and swelling in 27 per cent, with mild pain the commonest complaint [Ism23]. Both
Tropidolaemus species are described as producing envenoming limited to local effects &mdash;
pain, mild oedema, erythema, paraesthesia &mdash; and as atypical among pit vipers [Ism23]. The
snake temple is not folklore. Children are handled with these animals draped on them.</p>

<h3>The puzzle</h3>
<p class="small">A venom demonstrably lethal in a mouse and demonstrably unimpressive in a
person. The next two pages take that gap apart. First at the receptor &mdash; where the toxin
has been mapped residue by residue and the species specificity resolved to individual amino
acids. Then at the prey, where the picture gets stranger: the toxin is tuned for a receptor its
own usual prey, on the best current evidence, does not carry.</p>
"""
    ),
    dict(
        kicker="Wagler's pit viper &middot; two",
        title="A toxin selective for a mouse",
        standfirst="Waglerin-1 is a 22-residue peptide that binds the acetylcholine receptor at "
                   "one specific interface, in one developmental stage, at residues specific to "
                   "the laboratory mouse.",
        body="""
<h3>Three specificities, each sharper</h3>
<p class="small">Waglerin-1 is a competitive antagonist at the muscle nicotinic acetylcholine
receptor &mdash; and its selectivity narrows in three stages. First the subunit interface: it is
2,100-fold tighter at the alpha-epsilon interface than the alpha-delta interface of the adult
mouse receptor [Mol02]. Second the developmental stage: the epsilon subunit appears only at the
adult endplate, replacing the foetal gamma subunit, so neonatal mice resist waglerin-1 and adult
mice engineered to lack epsilon resist it too, while their heterozygous littermates die [McA99].
Third the species: waglerin-1 binds the mouse alpha-epsilon interface about a hundred times more
tightly than the rat or human equivalent [Mol02].</p>

<h3>The two residues</h3>
<p class="small">The rat&ndash;mouse difference, mapped by mutagenesis, resolves to positions 59
and 115 of the epsilon subunit [Mol02]. These are not in the acetylcholine binding pocket
itself. They are nearby. Swapping the mouse residues onto a rat epsilon subunit transfers the
toxin's sensitivity along with them.</p>
<p class="small">That is a strong claim with a strong basis. Species specificity resolved to
individual amino acids, outside the orthosteric site, is the kind of observation that explains
why a venom can be measurably lethal in one laboratory species and a sore hand in a related one.
On the mouse the toxin lands cleanly. On the rat and the human the two residues are wrong and
the affinity collapses.</p>

<h3>What this says about the murine ranking</h3>
<p class="small">Waglerin-1 is the cleanest demonstration in this book that a laboratory
LD<sub>50</sub> can describe a chemistry that does not translate. The toxin is not weakly active
on humans by some general principle of orthology. It is specifically tuned to residues the human
receptor does not carry, in a stretch where the murine and human proteins happen to differ. A
ranking that treats the mouse endplate as a universal target has no mechanism for seeing this.</p>

<h3>A note the mechanism chapter already carried</h3>
<p class="small">Waglerin is a short linear peptide rather than a three-finger toxin, so the
long-chain against short-chain argument that moves most of the sea snakes does not apply to it.
This is a different route to the same place: competitive block of the muscle receptor, tuned by
evolution against a particular prey species' receptor rather than against the mammalian class in
general.</p>
"""
    ),
    dict(
        kicker="Wagler's pit viper &middot; three",
        title="A toxin whose prey does not carry its target",
        standfirst="The receptor the toxin is tuned to is the adult mammalian endplate. Birds, "
                   "reptiles and amphibians do not carry it. Which is awkward, because a female "
                   "wagleri eats rodents, birds, lizards and frogs, and the juveniles and males "
                   "eat lizards almost exclusively.",
        body="""
<h3>Where the epsilon subunit is found</h3>
<p class="small">Epsilon-containing muscle nicotinic receptors are a vertebrate lineage trait.
Mammals replace the foetal gamma subunit with epsilon at the adult neuromuscular junction; birds,
non-avian reptiles and amphibians retain a gamma-like subunit through life and do not express
mammalian-type epsilon [Wik26t]. The adult mouse endplate against which waglerin-1 was
characterised does not describe the endplate of a gecko, a chick or a frog.</p>
<p class="small">So the toxin's exquisite selectivity is for a target that a male or juvenile
wagleri almost never encounters in prey. Geckos and other small lizards carry the
non-mammalian arrangement, and so do the small birds that adult females also take [Lkc22]. The
one prey class that does carry adult epsilon is the rodents the adult females take alongside the
rest, and the frogs, birds and lizards do not.</p>

<h3>Three accounts of the mismatch</h3>
<p class="small"><b>The rest of the venom does the work.</b> Waglerin is 38 per cent of the
proteome. The other 62 per cent includes phospholipase A<sub>2</sub>, serine proteinases, snake
C-type lectins and metalloproteinases [Tan17b]. On a lizard or a frog the subdual may be running
on PLA<sub>2</sub> and procoagulant components rather than on the receptor-selective peptide, and
the waglerin is doing what metabolically expensive toxins do when they do nothing useful: being
retained because it is cheap to make copies of a 22-residue peptide and nothing has yet selected
against it. This is the most parsimonious reading.</p>
<p class="small"><b>Waglerin binds something else, too.</b> The 1999 and 2002 studies looked at
mouse and rat receptors. Nobody has run the assay against a chick, a gecko or a frog muscle
receptor. The orthosteric interface is more conserved across vertebrates than the residues at
positions 59 and 115, and a residual binding at non-mammalian receptors, even at weaker
affinity, could still contribute to subdual. This is a testable claim and it has not been
tested.</p>
<p class="small"><b>The ancestral prey carried the right receptor.</b> The waglerin family is
deeply conserved across Tropidolaemus and related genera [Tan17b], and the selection that tuned
positions 59 and 115 would have acted on whatever the ancestral prey was. That need not be the
Southeast Asian gecko the modern animal eats. A snake that once relied on murid rodents and has
since broadened its diet would retain a toxin specialised for a receptor its present prey
rarely carries.</p>

<h3>How to tell these apart</h3>
<p class="small">Run waglerin-1 against the muscle nicotinic receptors of a gecko, a chick and a
frog, in the same preparation and the same investigator's hands. Measure the whole venom's
LD<sub>50</sub> on each class of prey. Both are small experiments and neither has been done. Until
they are, the position is that a toxin making up 38 per cent of this venom and dominating its
murine lethality is matched to a receptor its own prey, on present evidence, rarely carries.
That is in keeping with the broader theme of this book, which is that the LD<sub>50</sub> on a
mouse is often describing the mouse rather than the snake.</p>
"""
    ),
]

ESSAY_REFERENCES = [
    ("Gau00",
     "Gaucher JF, et al. High resolution X-ray analysis of two mutants of a curaremimetic snake "
     "toxin. Eur J Biochem. 2000;267(13):4017-26."),
    ("Low76",
     "Low BW, et al. Three dimensional structure of erabutoxin b neurotoxic protein: inhibitor "
     "of acetylcholine receptor. Proc Natl Acad Sci USA. 1976;73(9):2991-4."),
    ("Mal02",
     "Malany S, et al. Identification of pairwise interactions in the alpha-neurotoxin-nicotinic "
     "acetylcholine receptor complex through double mutant cycles. J Biol Chem. 2002. "
     "Author list unverified."),
    ("Tam73b",
     "Tamiya N. Erabutoxins a, b and c in sea snake Laticauda semifasciata venom. Toxicon. "
     "1973;11(1):95-7."),
    ("Tre95",
     "Tremeau O, Lemaire C, Drevet P, Pinkasfeld S, Ducancel F, Boulain JC, et al. Genetic "
     "engineering of snake toxins: the functional site of erabutoxin a, as delineated by "
     "site-directed mutagenesis, includes variant residues. J Biol Chem. 1995;270(16):9362-9."),
    ("Rcp24",
     "Hump-nosed pit viper (Hypnale hypnale) envenoming: a snake once believed mildly venomous. "
     "Royal College of Physicians of Edinburgh, clinical review. Author list unverified."),
    ("Hen26",
     "Henricksen M. Creatine kinase elevation in Calliophis envenoming, revision 3. "
     "Interesting-Stuff, snake-myths/sources, revision 3, 7 October 2026. Reviews "
     "Takasaki 1991, Harrison 1957, "
     "Tansuwannarat 2026, Tan 2016 and 2019, Yang 2016, Dashevsky and Fry 2021, and "
     "Tasoulis 2020."),
    ("Ism23",
     "Ismail AK, Abd Hamid MNH, Ariff NA, et al. Frequency, clinical characteristics and "
     "outcomes of Tropidolaemus species bite envenomations in Malaysia. PLoS Negl Trop Dis. "
     "2023;17(1):e0010983."),
    ("McA99",
     "McArdle JJ, Lentz TL, Witzemann V, Schwarz H, Weinstein SA, Schmidt JJ. Waglerin-1 "
     "selectively blocks the epsilon form of the muscle nicotinic acetylcholine receptor. "
     "J Pharmacol Exp Ther. 1999;289(1):543-50."),
    ("Mol02",
     "Molles BE, Rezai P, Kline EF, McArdle JJ, Sine SM, Taylor P. Identification of residues at "
     "the alpha and epsilon subunit interfaces mediating species selectivity of waglerin-1 for "
     "nicotinic acetylcholine receptors. J Biol Chem. 2002;277(7):5433-40."),
    ("Tan17b",
     "Tan CH, et al. Venom proteome of the temple pit viper Tropidolaemus wagleri: sex-based "
     "venom divergence and abundant waglerins with little haemotoxic proteinase. PMC5327433."),
    ("Wik26t",
     "Wikipedia contributors. Tropidolaemus wagleri; nicotinic acetylcholine receptor subunits "
     "[Internet]. Wikimedia Foundation; cited 2026 Dec 21. Diet summary (rodents, birds, "
     "lizards); subunit distribution across vertebrate classes."),
    ("Lkc22",
     "Aman J, Koh KH, Dubey K, Yap CJG. Prey of Wagler's pit-vipers in Singapore. Nature in "
     "Singapore. 2022;15:e2022115. Observations of juvenile and male T. wagleri feeding on "
     "small lizards including geckos, and females on larger vertebrate prey."),
    ("Tan26",
     "Tansuwannarat P, Trakulsrichai S, Pathumarak J, Tongpoo A. Clinical characteristics and "
     "outcomes of Asian coral snake bites in Thailand: a retrospective cohort study. "
     "Toxins. 2026;18(4):177."),
    ("Yan16",
     "Yang DC, et al. The snake with the scorpion's sting: novel three-finger toxin sodium "
     "channel activators from the venom of the long-glanded blue coral snake (Calliophis "
     "bivirgatus). Toxins. 2016;8(10):303."),
]
