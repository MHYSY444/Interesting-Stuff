#!/usr/bin/env python3
"""Part: Old World and New World coral snakes, and why Calliophis is different."""

CORAL_PAGES = [
    dict(
        kicker="Coral snakes &middot; one",
        title="Two radiations, one name",
        standfirst="Coral snake is a description, not a lineage. Two separate elapid "
                   "radiations converged on red-and-black banding, and only one of them "
                   "converged on the venom everyone assumes they share.",
        body="""
<h3>The split</h3>
<p class="small">There are 27 species of Old World coral snakes in three genera &mdash;
Calliophis, Hemibungarus and Sinomicrurus &mdash; and 83 New World species in two, Micruroides
and Micrurus. Phylogenetic work places the origin in the Old World, with the American radiation
derived from it [Wik26c]. Calliophis itself sits on the most basal branch of the Elapidae
[Das21].</p>
<p class="small">So the American coral snakes are the offshoot, not the archetype, even though
the clinical and toxinological literature is overwhelmingly about them. Micrurus has 83 species,
an antivenom programme, poison-centre surveillance and decades of case series. The Asian genera
have none of that, and the assumption has generally been that they behave the same way.</p>

<h3>Why the assumption looked safe</h3>
<p class="small">The banding is convergent and striking, the body plans are similar, the animals
are small, secretive, mostly nocturnal and rarely encountered, and bites from either group are
uncommon. Both are elapids. Both have fixed front fangs. It is a reasonable prior.</p>
<p class="small">It is also wrong for one genus, and the way it is wrong is instructive. The
New World coral snakes and the East Asian Sinomicrurus both use the standard elapid formula:
postsynaptic alpha-neurotoxins and phospholipases, producing descending flaccid paralysis and,
untreated, respiratory failure. Calliophis does something else entirely, and the reason is in
what it eats.</p>

<h3>The mimicry complication</h3>
<p class="small">Both radiations are mimicked. Harmless and mildly venomous snakes across both
hemispheres carry red, black and pale banding, and the resemblance is close enough that the
American rhyme about red touching yellow exists to resolve it. The rhyme is reliable only for
the three species in the United States and fails across the rest of the range.</p>
<p class="small">In Southeast Asia the problem is sharper. The blue coral snake is confused with
harmless reed snakes, which share the red tail, and with the red-headed krait, which does not
[Wik26c]. Identification by colour is unreliable in exactly the region where the clinical
literature is thinnest, so an unknown fraction of reported coral snake bites were something else
and an unknown fraction of bites recorded as trivial were never coral snakes at all.</p>

<h3>What this chapter covers</h3>
<p class="small">The Asian species, genus by genus, with the clinical record such as it is.
Then the New World pattern, which is well enough documented to serve as the control. Then
Calliophis, which diverges from both, and the question of why.</p>
<p class="small">The underlying point is the same as the rest of this volume. A shared name and
a shared appearance have been doing the work that a shared measurement should have done, and the
measurements, when finally taken, do not agree with the name.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; two",
        title="The Asian coral snakes",
        standfirst="Three genera, twenty-seven species, and a clinical literature that could be "
                   "read in an afternoon. This is the complete Old World list, with what is "
                   "known about each.",
        body="""
<h3>Calliophis &mdash; tropical Asia, fifteen species</h3>
<p class="small">C. beddomei, C. bibroni, C. bilineatus, C. bivirgatus, C. castoe, C. gracilis,
C. haematoetron, C. intestinalis, C. maculiceps, C. melanurus, C. nigrescens, C. nigrotaeniatus,
C. philippinus, C. salitan, C. suluensis [Wik26c].</p>
<p class="small">Distribution runs from the Western Ghats of India and Sri Lanka through
Myanmar, Thailand and Indochina to the Malay Peninsula, Sumatra, Borneo and the Philippines.
Several carry the elongated venom glands that characterise the genus [Das21]. Venom work exists
for exactly two species, C. bivirgatus and C. intestinalis; the other thirteen are
uncharacterised.</p>

<h3>Sinomicrurus &mdash; East Asia, eleven species</h3>
<p class="small">The East Asian coral snakes, split out of Calliophis in 2001, over half of them
endemic to single islands or small ranges [Rep24]. S. macclellandi is the widespread one, running
from northern India and Nepal through Myanmar, Thailand, Laos and Vietnam to China, Hong Kong,
Taiwan and the Ryukyus. S. japonicus, S. boettgeri, S. iwasakii, S. swinhoei, S. sauteri,
S. hatori, S. annularis and S. kelloggi fill out the genus across Taiwan, the Ryukyu chain and
southern China.</p>
<p class="small">Taxonomy here is unstable: subspecies have been raised to species, others sunk,
and S. annularis resurrected [Vap24]. That matters clinically, because case reports attach to
names that have since moved.</p>

<h3>Hemibungarus &mdash; the Philippines, three species</h3>
<p class="small">H. calligaster, H. gemianulis and H. mcclungi, all Philippine endemics, also
formerly Calliophis [Vap24]. Phylogenetic work suggests Hemibungarus may fall outside the clade
containing the other coral snake genera, which would make the Old World group itself
non-monophyletic.</p>
<p class="small">There is essentially no venom characterisation and essentially no clinical
literature for any of the three.</p>

<h3>Where the names keep moving</h3>
<p class="small">Half of this list has changed genus within living memory. Maticora was folded
into Calliophis in 2001, taking the blue coral snake with it; Sinomicrurus and Hemibungarus were
split out of Calliophis at the same time [Vap24]. Within Sinomicrurus, subspecies have since
been raised to species, S. hatori sunk into S. sauteri, S. nigriventer sunk into
S. macclellandi, and S. annularis resurrected [Vap24].</p>
<p class="small">For a group whose clinical record consists largely of isolated case reports,
this is not a bookkeeping detail. A fatality attributed to Calliophis macclellandi in an older
paper is a Sinomicrurus death now, and venom studies published under Maticora bivirgata are
Calliophis studies. Tracing any claim about these snakes means tracing the name first.</p>

<h3>What the list shows</h3>
<p class="small">Twenty-seven species; venom proteomes for two; a single multi-patient clinical
series covering the group; and one death from 1957, in a two-year-old child, carrying
most of the reputational weight. The confident statements in circulation about Asian coral snakes rest on
roughly this much.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; three",
        title="The New World pattern",
        standfirst="Micrurus is the control case: well sampled, well characterised, and built "
                   "on two toxin families in a ratio that swings from one extreme to the other "
                   "across the genus.",
        body="""
<h3>Two families, eighty per cent of the venom</h3>
<p class="small">New World coral snake venoms are compositionally simple. Phospholipases
A<sub>2</sub> and three-finger toxins dominate, typically making up more than eighty per cent of
the proteome; in the eastern coral snake transcriptome the two accounted for 86 per cent of
toxin reads across fifteen toxin families [Mar13].</p>

<h3>The dichotomy</h3>
<p class="small">What is unusual is the ratio. Across the eighteen or so species sampled out of
roughly eighty-five, venoms sort into two phenotypes: some PLA<sub>2</sub>-predominant, others
3FTx-predominant, with little in between. The split tracks phylogenetic position and geography
along a north-south axis [Lom16].</p>
<p class="small">The extremes are striking. The desert coral snake's venom is 93.6 per cent
three-finger toxin, from about thirty isoforms, with only four protein families present at all
[San16]. Others invert the ratio entirely. This is one genus, with one broad ecology, producing
two quite different chemical solutions to the same problem.</p>

<h3>The other genera</h3>
<p class="small">Micrurus carries the radiation almost single-handedly. Micruroides has one
species, the Sonoran coral snake of the American southwest, and Leptomicrurus, the slender coral
snakes of Amazonia, is now generally folded into Micrurus. Counts of New World coral snakes
therefore range from 65 to over 120 depending on the source and on whether subspecies are
included [Wik26c, Mar13].</p>

<h3>What it means clinically</h3>
<p class="small">Both phenotypes paralyse. The 3FTx-predominant venoms do it postsynaptically,
through alpha-neurotoxins occupying the acetylcholine receptor; the PLA<sub>2</sub>-predominant
venoms through presynaptic and myotoxic phospholipase action. The clinical endpoint converges:
descending flaccid weakness, bulbar involvement, and respiratory failure if it goes far enough.</p>
<p class="small">That convergence is why the New World group can be treated as a single
clinical entity despite the compositional split, and it is the pattern that makes Calliophis
look so strange. Micrurus found two routes to the same syndrome. Calliophis found a different
syndrome.</p>

<h3>A caution about the sampling</h3>
<p class="small">Eighteen species of eighty-five is about a fifth, and the sampled species are
not a random fifth &mdash; they are the ones held in collections and milked for antivenom
production. The dichotomy may be real, or it may be two clusters visible because the middle of
the distribution has not been looked at. The authors say as much [Lom16].</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; four",
        title="What a Micrurus bite does",
        standfirst="The best-documented coral snake envenoming in the world, and a case study "
                   "in how a lethal venom stops killing people without becoming any less "
                   "lethal.",
        body="""
<h3>The syndrome</h3>
<p class="small">Local effects are slight: numbness, paraesthesia, some pain, little swelling and
no necrosis. The danger is systemic and delayed. Descending neuromuscular weakness develops over
hours &mdash; ptosis, diplopia, dysarthria, dysphagia &mdash; and progresses to respiratory
failure, which is the cause of death in severe cases [Sta25]. A normal examination shortly after
the bite does not exclude envenoming, which is what makes these bites dangerous to triage.</p>

<h3>The numbers</h3>
<p class="small">The United States National Poison Data System recorded roughly 1,380 coral
snake bites between 2006 and 2022, about eighty a year. Antivenom was given in 21 per cent and
37 per cent were admitted to critical care. Moderate or major outcomes occurred in about 30 per
cent. There were no deaths [Med25, Nps24].</p>
<p class="small">A Brazilian review of 150 envenomings between 1867 and 2014 found two deaths,
both in 1933, in patients who developed paralysis and respiratory failure without access to
mechanical ventilation [Sta25]. One American death was documented in 2009, the first in more
than forty years, in a man who did not seek care; ELISA put his serum venom at about 47 ng/mL
[Nor09].</p>

<h3>Why the deaths stopped</h3>
<p class="small">Not because the venom changed. Estimates put the lethal dose for an adult at 4
to 5 mg against an average M. fulvius yield of 2 to 12 mg [Nor09], so a full bite is capable of
killing. What changed is that the failure mode is respiratory, and respiratory failure is the
one thing intensive care handles reliably. Ventilate the patient and the paralysis resolves.</p>
<p class="small">The veterinary data make the same point from another angle: of 92 dogs and cats
given antivenom after coral snake exposure, mortality was 6 per cent in dogs and zero in cats,
despite delays of several hours [Vet24].</p>

<h3>The triage problem</h3>
<p class="small">The delay is what makes these bites dangerous to manage. Local signs are
minimal, the patient looks well for hours, and weakness arrives once the toxin has distributed.
A normal early examination does not exclude envenoming [Sta25], so the decision is whether to
observe a well-looking patient for long enough, with the pressure running the other way.</p>

<h3>The antivenom problem</h3>
<p class="small">Wyeth began producing North American coral snake antivenom in 1967 and
production has since lapsed, leaving supply uncertain [Nor09]. The species has not become less
dangerous; the margin protecting people from it has narrowed. That margin is ventilators and
vials, and both are distributed very unevenly.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; five",
        title="Sinomicrurus",
        standfirst="The Asian genus that follows the New World rule. Small, docile, rarely "
                   "encountered, and responsible for at least one death in eight hours from a "
                   "snake thirty centimetres long.",
        body="""
<h3>The animals</h3>
<p class="small">Eleven species of small, slender, banded elapids on montane and submontane
forest floors from the Himalayan foothills to the Ryukyus, living in leaf litter, stone cracks
and decaying wood. S. macclellandi, the most widespread, reaches about 98 cm but is usually far
smaller. They are cathemeral, inoffensive, and reluctant to strike [Rep24].</p>
<p class="small">Over half the genus is endemic to single islands or narrow ranges, which means
most species are encountered by almost nobody and several are legally protected rather than
medically tracked.</p>

<h3>The death</h3>
<p class="small">The reputation of this genus rests largely on one case: the herpetologist Hans
Schnurrenberger, bitten by a S. macclellandi about thirty centimetres long. The bite was
disregarded. Neurotoxic signs appeared roughly six hours later and he died about eight hours
after the bite [Sna24].</p>
<p class="small">Clinical toxinology resources record the position precisely and without
embellishment: rate of envenoming unknown but likely low, untreated lethality rate unknown but
the species has caused a death, and no clinical reports of neurotoxic paralysis for the species
itself, though related species cause flaccid paralysis [Wch24].</p>

<h3>What is actually in the venom</h3>
<p class="small">Almost nothing has been published. No quantitative proteome exists for any
Sinomicrurus species, so the expectation that these snakes carry postsynaptic alpha-neurotoxins
rests on the clinical course of the one death and on the behaviour of related genera
[Wch24].</p>
<p class="small">That is a thinner basis than the confident warnings in circulation imply, and
it cuts both ways: the genus may be exactly what it is assumed to be, or it may hold the same
kind of surprise Calliophis did.</p>

<h3>What a case report can and cannot carry</h3>
<p class="small">The Schnurrenberger death is strong evidence of one thing and no evidence of
another. It establishes that a small Sinomicrurus can deliver a lethal dose to an adult, and the
timing points at a postsynaptic neurotoxin. It says nothing about what proportion of bites do
this, because the denominator &mdash; how many people this genus bites, and how many of those
are envenomed &mdash; has never been counted anywhere.</p>

<h3>Why this case matters</h3>
<p class="small">It is the mirror image of the Calliophis problem. There, a single 1957 death
with no clinical description was amplified into a general claim of lethality that the record
contradicts. Here, a single well-attested death in a small, docile, supposedly harmless snake is
the main thing standing between this genus and the same dismissal.</p>
<p class="small">The honest reading of both is the same. One death establishes that a species
can kill. It establishes nothing about how often, and the interval between the two claims is
where almost all the error in this literature lives. What distinguishes the Sinomicrurus case is
that the clinical course was observed and recorded: six hours to onset, eight to death, which is
the signature of a postsynaptic elapid neurotoxin doing exactly what it does in Micrurus.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; six",
        title="The Thai cohort",
        standfirst="The only substantial clinical series on Asian coral snakes. Fifty-two bites across four species in two genera, no systemic neurotoxicity, no ventilation, no antivenom and no deaths.",
        body="""
<h3>What was found</h3>
<p class="small">A retrospective cohort of Asian coral snake bites reported to a Thai poison
centre found Sinomicrurus macclellandi the most frequently identified species. Most bites
happened in the rainy season and involved the lower limbs. Clinical effects were predominantly
mild and local. There were no cases of systemic neurotoxicity, bulbar weakness, respiratory
compromise or death [Tan26].</p>
<p class="small">The numbers sharpen the point. Fifty-two bites were confirmed to species over
ten years, each snake identified from the animal or a photograph; in only fourteen was any venom delivered, the other thirty-eight being dry. The four species were not equally represented: <i>Sinomicrurus macclellandi</i> accounted for thirty of the fifty-two, <i>Calliophis maculiceps</i> for eight, and <i>C. bivirgata flaviceps</i> and <i>C. intestinalis lineata</i> for seven each [Tan26]. Calliophis supplied twenty-two of the fifty-two
&mdash; eight C. maculiceps, seven blue coral snakes and seven C. intestinalis lineata &mdash;
and Sinomicrurus macclellandi the remaining thirty. A confirmed bite from one of these snakes,
in other words, more often than not delivers no venom at all [Tan26].</p>
<p class="small">Two patients developed anaphylaxis, one after Calliophis bivirgata flaviceps
and one after Sinomicrurus macclellandi. In the C. b. flaviceps subgroup of seven, four had
swelling and two had pain, one severe enough to need intravenous analgesia. Across all 52 cases
no patient was ventilated and none received antivenom [Tan26, Hen26].</p>

<h3>What it does not establish</h3>
<p class="small">The authors note that creatine kinase was not measured systematically, so
subclinical myotoxicity could not be ruled out [Hen26]. Fifty-two bites is also a small
denominator for a claim about a rare outcome: a syndrome occurring in one bite in a hundred
would very likely be absent from this series by chance alone.</p>
<p class="small">And the series cannot speak to the Sinomicrurus death, which happened
elsewhere, decades earlier, in a man who did not present. A poison-centre cohort counts people
who sought care.</p>

<h3>The one laboratory gap</h3>
<p class="small">Creatine kinase is the measurement that would have made this series decisive
for Calliophis. Both characterised Calliophis venoms are myotoxic in mice, and the prediction
from composition is local muscle damage without paralysis &mdash; raised CK in a patient who
looks otherwise well. Serial CK was recommended in print for exactly this reason [Hen26].</p>
<p class="small">It was not systematically measured, so the series records an absence of the
syndrome it was watching for and silence on the one it should have expected.</p>

<h3>What a poison centre counts</h3>
<p class="small">Ascertainment shapes both series. A poison-centre cohort records people who
sought care and whose snake was identified well enough to classify, which in a region with
abundant banded mimics is a strong filter. Mild bites to people who stayed home are invisible,
and so, at the other end, is anyone who deteriorated too fast to present.</p>

<h3>Reading it alongside the New World data</h3>
<p class="small">The contrast with Micrurus is real but should be stated carefully. Against the
American series &mdash; around eighty bites a year, 30 per cent with moderate or major outcomes,
37 per cent admitted to critical care &mdash; the Thai cohort looks like a different animal.
Part of that difference is genuine. Part of it is that Micrurus bites in the United States are
counted by a national surveillance system and Asian coral snake bites largely are not.</p>
<p class="small">What survives both cautions is narrow and useful: no Asian coral snake bite in
this series produced the descending flaccid paralysis that defines the New World syndrome, and
for the Calliophis subgroup that absence is consistent with a venom in which no postsynaptic
neurotoxin has been detected at all.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; seven",
        title="Hemibungarus",
        standfirst="Three Philippine species, no venom proteome, no clinical series, and a "
                   "phylogenetic position that may put them outside the coral snakes "
                   "altogether. A page about an absence.",
        body="""
<h3>What is known</h3>
<p class="small">Hemibungarus calligaster, H. gemianulis and H. mcclungi, all endemic to the
Philippines, all formerly placed in Calliophis and separated out with Sinomicrurus when the Old
World genera were revised [Vap24]. The barred coral snake, H. calligaster, is the one most often
encountered. They are small, banded, terrestrial and nocturnal.</p>
<p class="small">Molecular and morphological work suggests only five of the six traditional coral
snake genera form an exclusive clade &mdash; Calliophis, Sinomicrurus, Micruroides, Micrurus and
Leptomicrurus &mdash; with Hemibungarus falling outside it [New22]. If that holds, the shared
name is doing even less taxonomic work than it appears to.</p>

<h3>What is not known</h3>
<p class="small">Everything else. There is no published venom proteome for any Hemibungarus
species. There is no case series. There is no antivenom raised against them and no
cross-neutralisation data showing whether anything available would work. The clinical toxinology
entries are placeholders.</p>
<p class="small">This is not unusual for the group, and it is worth sitting with rather than
passing over. A genus of venomous elapids in a densely populated archipelago of over a hundred
million people has had no systematic clinical or toxinological study at all.</p>

<h3>Why it matters for the rest of the chapter</h3>
<p class="small">Hemibungarus is the test of whether this chapter's reasoning generalises. If
Calliophis diverged because it eats snakes, then a Philippine genus with ordinary elapid habits
should look ordinary. If Hemibungarus turns out to share the sodium-channel toxin, the trait is
older and broader than diet explains, and the account on the following pages needs
rewriting.</p>

<h3>What would change it</h3>
<p class="small">Very little, as these things go. A venom proteome needs milkings from a handful
of animals and a mass spectrometer. Cross-neutralisation testing against existing Asian elapid
antivenoms needs no new product, only venom and assays. A retrospective pull from Philippine
poison-centre records would establish whether anyone is being bitten at all. None of this is
expensive. It is simply nobody's job.</p>

<h3>Why the gap persists</h3>
<p class="small">Bites are rare, so no clinical urgency drives the work. Specimens are hard to
obtain and yield tiny quantities of venom, so no proteomics group has an easy project. No
antivenom manufacturer has a commercial reason. The result is a stable equilibrium in which
nobody is wrong, nobody is at fault, and nothing gets measured.</p>
<p class="small">The same equilibrium explains most of the gaps in this chapter, and it is worth
naming because it looks from outside like scientific consensus. An absence of reports is not a
finding. For thirteen of the fifteen Calliophis species and all three Hemibungarus, the correct
entry is blank, and a blank is not reassurance.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; eight",
        title="Calliophis diverges",
        standfirst="Long glands, a snake-eating habit, and a venom with no detectable "
                   "postsynaptic neurotoxin. The genus on the most basal branch of the elapids "
                   "solved the problem differently.",
        body="""
<h3>The glands</h3>
<p class="small">Several Calliophis species carry enormously elongated venom glands. In
C. bivirgatus the paired glands extend past the jaw and back along a quarter to a third of the
body, nestled inside the body cavity and displacing the organs behind them [Pal21, Yan16]. An
adult can yield around 150 mg of venom in a single milking [Pal21] &mdash; against 2 to 12 mg
for an adult eastern coral snake [Nor09].</p>
<p class="small">Gland hypertrophy on this scale is rare in snakes and expensive to maintain. It
implies strong selection for delivering a large dose.</p>

<h3>The prey</h3>
<p class="small">C. bivirgatus is ophiophagous: it eats snakes, including fast and venomous ones
[Pal21, Yan16]. That is a prey item with an unusually high chance of escaping and an unusually
high chance of injuring the predator during a struggle. A venom that takes minutes to produce
flaccid paralysis is close to useless against it.</p>

<h3>The composition</h3>
<p class="small">Phospholipase A<sub>2</sub> dominates by mass, around 41 per cent in
C. bivirgata flaviceps and 43 per cent in C. intestinalis, and in the former no postsynaptic
neurotoxin was detected at all [Hen26]. That is the single most important compositional fact in
this chapter. The toxin class that defines coral snake envenoming in the New World, and that
produced the Sinomicrurus death, is absent.</p>
<p class="small">What is abundant instead is maticotoxin, a three-finger toxin at roughly 23 per
cent of the venom, annotated as a cytotoxin on sequence similarity and shown in its own 1991
characterisation not to be cytotoxic. Its actual function is unknown [Hen26].</p>

<h3>A question the basal position raises</h3>
<p class="small">Calliophis sits on the most basal branch of the Elapidae [Das21]. That makes
the direction of change genuinely ambiguous. If the sodium-channel toxin is ancestral, then
elapids began with something like this and the postsynaptic alpha-neurotoxin that defines the
rest of the family is the innovation, with Calliophis retaining the older arrangement. If it is
derived, this genus invented it after diverging.</p>
<p class="small">The three-finger scaffold is shared either way; only its target differs. Nobody
has resolved which way round it happened, and doing so would need the toxin's homologues traced
across the basal elapids, most of which have no transcriptome.</p>

<h3>The consequence</h3>
<p class="small">A venom with no postsynaptic neurotoxin cannot produce the classic coral snake
syndrome, and the clinical record agrees that it does not. What it produces instead is the
subject of the next page, and it is not an absence of effect but a different effect entirely.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; nine",
        title="Spastic, not flaccid",
        standfirst="Every neurotoxic snake venom in this book produces limpness. This one "
                   "produces rigidity, by attacking a sodium channel rather than a receptor, "
                   "and the reason is the prey.",
        body="""
<h3>What calliotoxin does</h3>
<p class="small">Calliotoxin, delta-elapitoxin-Cb1a, is a three-finger toxin that acts not on
the acetylcholine receptor but on NaV1.4, the voltage-gated sodium channel of adult skeletal
muscle. It impairs fast inactivation: the channel opens on depolarisation and then fails to shut
properly [Yan16, Hen26].</p>
<p class="small">The measured effects are large. Inactivation slows about twenty-two-fold, the
persistent current rises roughly ninety-fold, and the activation threshold shifts in the
hyperpolarising direction, so the channel opens more readily and stays open [Hen26]. In intact
muscle the result is rising contraction, fasciculation and abolished nerve-mediated twitch.</p>

<h3>Why that matters for a snake-eater</h3>
<p class="small">Flaccid paralysis takes time. The toxin must reach enough receptors to drop
transmission below threshold, and the prey stays dangerous and mobile throughout. Driving muscle
into sustained contraction instead produces immediate immobilisation &mdash; the animal seizes
rather than relaxes [Yan16].</p>
<p class="small">For a predator whose prey is another venomous snake capable of escaping into
leaf litter or biting back, instantaneous is worth a great deal, and the enormous glands supply
the dose that instantaneous requires. The unusual mechanism, the unusual anatomy and the unusual
diet are one adaptation described three ways.</p>

<h3>Precedents elsewhere</h3>
<p class="small">Toxins that impair sodium channel inactivation are not unique to this snake,
and their human syndromes are informative. Ciguatoxins bind voltage-sensitive channels across
excitable tissues and produce myalgia, paraesthesiae, dysaesthesiae and heightened nociception
that can persist for months [Hen26]. Inherited gain-of-function mutations in SCN4A, the gene for
NaV1.4 itself, cause myotonia, stiffness, delayed relaxation and raised creatine kinase
[Hen26].</p>
<p class="small">Those are the effects to look for in a Calliophis patient, and they are not the
effects anyone has looked for.</p>

<h3>What it does in people</h3>
<p class="small">Less than the mechanism suggests, and nobody is certain why. Calliotoxin shows
no taxon-specific effect at the channel, so human resistance at NaV1.4 does not explain the mild
clinical picture [Hen26]. The likelier explanation is abundance: calliotoxin is probably a minor
component of a venom dominated by phospholipase, and the raised creatine kinase seen in patients
is most parsimoniously direct PLA<sub>2</sub> myotoxicity rather than channel action [Hen26].</p>
<p class="small">The test that would settle it has never been done. Needle electromyography near
the bite site in the acute phase would show myotonic discharges if calliotoxin were acting on
human NaV1.4 in vivo, and would not if the creatine kinase came from phospholipase damage
[Hen26].</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; ten",
        title="Why Calliophis is different",
        standfirst="The generalisation, and its limits. One genus broke the coral snake pattern "
                   "because its prey changed, and the literature went on describing it as "
                   "though it had not.",
        body="""
<h3>The pattern and the exception</h3>
<p class="small">Micrurus and Sinomicrurus are small elapids eating lizards, amphibians and
small snakes, using postsynaptic alpha-neurotoxins and phospholipases to produce descending
flaccid paralysis. Eighty-three species on one side of the world and eleven on the other arrive
at the same syndrome, by two different toxin ratios in the American case, which is strong
evidence that the syndrome is the target rather than the chemistry.</p>
<p class="small">Calliophis bivirgatus specialises on fast, venomous snakes. Its glands run a
quarter of its body length and deliver around 150 mg. Its venom is phospholipase-dominated with
no detectable postsynaptic neurotoxin, and its signature toxin activates a muscle sodium channel
to produce spastic rather than flaccid paralysis. Change the prey and every one of those
parameters changes with it.</p>

<h3>What generalises</h3>
<p class="small">Three things. Venom composition tracks diet more reliably than it tracks
taxonomy, so a shared common name predicts very little. Where prey can escape instantly,
selection favours speed over potency, and speed can require an entirely different target. And
the toxin families available to a lineage constrain the solution: Calliophis did not invent a
new protein, it repurposed a three-finger scaffold from receptor blockade to channel activation.</p>

<h3>What does not</h3>
<p class="small">Only C. bivirgatus and C. intestinalis have been examined. Thirteen Calliophis
species, all three Hemibungarus and most Sinomicrurus have no venom data at all, and it would be
an error of the kind this book is about to extend the blue coral snake's peculiarities to its
relatives on the strength of a shared genus. The elongated glands are a genus-level trait in
several species; the sodium channel toxin has been demonstrated in one.</p>

<h3>What the framework predicts</h3>
<p class="small">If diet drives composition, the untested Calliophis species should sort by what
they eat. The snake-eating species with elongated glands should resemble C. bivirgatus; those
taking lizards and invertebrates should look more like Sinomicrurus. C. intestinalis, the sister
species, already fits: phospholipase-dominated like its relative, and non-lethal to mice, frogs
and geckos even at high doses [Hen26].</p>
<p class="small">That is a testable prediction and a cheap one, and it would either extend this
chapter's argument across a genus or break it.</p>

<h3>The reputational residue</h3>
<p class="small">What makes this chapter belong in this book is not the pharmacology but what
happened around it. A genus with two characterised venoms, no postsynaptic neurotoxin, one
death from 1957 in a two-year-old child and a 52-patient series of adults showing no
neurotoxicity has spent decades described as routinely lethal. Meanwhile its most abundant toxin sits unexamined behind a label
that its own characterisation contradicted.</p>
<p class="small">The venom turned out to be more interesting than the reputation, and nobody
found that out until somebody ran an assay nobody had thought to run.</p>
""",
    ),
    # + The two pages below came from the old Part five (False fatalities). They overlap the Thai
    # + cohort page and "Calliophis diverges" / "Spastic, not flaccid" (the 1957 death, maticotoxin,
    # + calliotoxin); merge by hand where you want to tighten the chapter.
    dict(
        kicker="Coral snakes &middot; eleven",
        title="The blue coral snake",
        binomial="Calliophis bivirgata",
        standfirst="A spectacular animal with a lethal reputation resting on one death in 1957 "
                   "&mdash; a two-year-old girl, bitten by a juvenile snake &mdash; against a "
                   "documented record of adult bites that were painful and nothing worse.",
        body="""
<h3>The reputation</h3>
<p class="small">The claim in circulation is that the majority of human Calliophis bivirgata
envenomations were lethal. Traced back, it rests on a single fatal case reported by Harrison in
1957: a two-year-old girl, bitten by a young specimen between the base of the thumb and the
first finger while playing outside her house near Malacca, dead before she reached hospital
[Har57, Lim70].</p>
<p class="small">Against it stands a record that has accumulated since. Takasaki's 1991 wet bite
to a researcher &mdash; from a snake capable of yielding around 150 mg of venom in one milking
&mdash; produced pain and swelling with recurrent pain over about a month, and nothing more. A
2026 Thai series of seven C. b. flaviceps bites found swelling in four and pain in two, one
requiring intravenous analgesia, one anaphylaxis, and no neurotoxicity at all. Across 52 Asian
coral snake bites in Thailand there was no ptosis, no bulbar weakness, no respiratory
compromise, no paralysis and no death; no patient was ventilated and none received antivenom.
Only seven of those 52 were this species, and only about two of the seven were wet bites, so
the series constrains adult outcomes here far less than its headline suggests [Tan26].</p>

<h3>What the venom contains</h3>
<p class="small">Phospholipase A<sub>2</sub> dominates by mass, around 41 per cent in
C. bivirgata flaviceps and 43 per cent in C. intestinalis, with no detectable postsynaptic
neurotoxin in the former. Both venoms are myotoxic in mice; C. intestinalis venom was non-lethal
to mice, frogs and geckos even at 5 to 10 micrograms per gram [Hen26].</p>
<p class="small">This is the resolution of the paradox. The venom is not inert. It has real,
measured myotoxicity and raises creatine kinase in patients. What it does not do, in any
documented human bite, is paralyse.</p>

<h3>The animal</h3>
<p class="small">A long, slender elapid of Southeast Asian forest floor, iridescent blue-black
down the flanks with a vivid red head and tail, and venom glands that extend back along nearly a
third of the body &mdash; among the longest in any snake. It eats other snakes, which is the
relevant fact about its venom: the prey is a fast, elongate ectotherm that must be stopped
before it can escape into leaf litter.</p>

<h3>What the correction leaves standing</h3>
<p class="small">The 1957 death is not explained away, and probably never will be. A bite still
warrants assessment and a period of observation. What is not supported is the step from one
undescribed fatality to a general statement about how bites by this species end.</p>
<p class="small">The unusual toxin for which this snake is famous, calliotoxin, turns out to be
a minor component, and the label attached to the abundant one turns out never to have been
earned. That is the following page.</p>
""",
    ),
    dict(
        kicker="Coral snakes &middot; twelve",
        title="Calliotoxin, and the word that did the work",
        standfirst="A toxin that makes up roughly a quarter of the blue coral snake's venom has "
                   "been filed under a function nobody demonstrated, for thirty-five years. The "
                   "label is the reason it stopped looking like an open question.",
        body="""
<h3>The toxin that was found</h3>
<p class="small">Calliotoxin, delta-elapitoxin-Cb1a, is a three-finger toxin that does something
no three-finger toxin was expected to do: it acts on the voltage-gated sodium channel of adult
skeletal muscle, NaV1.4. It slows fast inactivation roughly twenty-two-fold and raises the
persistent current about ninety-fold, producing rising contraction and fasciculation rather than
flaccid paralysis &mdash; spastic, not limp [Hen26, Yan16].</p>
<p class="small">It was found because somebody ran an assay nobody had thought to run. Yang and
colleagues report no taxon-specific effect, so the mild clinical picture cannot be explained by
resistance at the channel [Hen26].</p>

<h3>The label that was not earned</h3>
<p class="small">The abundant three-finger toxin in this venom is not calliotoxin but
maticotoxin, at around 23 per cent of total venom protein. It is annotated as a cytotoxin. That
annotation came from sequence similarity, not from activity: no purified Calliophis cytotoxin
has been shown to lyse cells, and maticotoxin's own 1991 characterisation found it not to be
cytotoxic [Hen26].</p>
<p class="small">The criticism has been made twice in print, in 2016 and again in 2021, and the
label has survived both. The single direct measurement that exists is an IC<sub>50</sub> of
about 62 micrograms per millilitre for crude venom against fibroblasts &mdash; crude venom,
which cannot attribute the effect to any component, and a figure that is high for a venom
alleged to be cytotoxin-rich [Hen26].</p>

<h3>What is actually open</h3>
<p class="small">A protein constituting roughly a quarter of this venom, isolated in 1991, has no
established function. It is not cytotoxic. It has not been tested at any ion channel or
receptor. The most likely reason is the label: a protein already filed under "cytotoxin" does
not look like a question [Hen26].</p>
<h3>Three things worth doing</h3>
<p class="small">None of them requires a patient. Run maticotoxin through a modern functional
panel &mdash; nicotinic and muscarinic receptors, sodium, potassium and calcium channels &mdash;
since calliotoxin was found exactly that way and maticotoxin has had no equivalent attempt. Test
it properly for cytotoxicity by nanofractionation against human cell lines, which settles a
thirty-five-year-old label either way. And recover full sequences from the 2021 transcriptome to
match against the 1991 fractions, of which only a partial sequence was ever published [Hen26].</p>
<p class="small">If maticotoxin shares calliotoxin's target, the sodium-channel account of this
venom returns with a quarter of it behind it. If it is genuinely cytotoxic, the older account is
vindicated on evidence rather than on assumption. Either result is better than the present
position, which is that the most abundant three-finger toxin in a medically listed venom has no
known function and nobody is looking.</p>

<h3>The same failure twice</h3>
<p class="small">The parallel with the rest of this volume is exact. A murine LD<sub>50</sub>
and a homology annotation are both provisional findings that hardened into facts through
repetition. In each case the correction needs no new theory, only the discipline of asking what
the original measurement actually was &mdash; and in each case the answer, once asked for, is
considerably thinner than the confidence built on top of it.</p>
""",
    ),

]

CORAL_REFERENCES = [
    ("Gut86", "Gutierrez JM, Arroyo O, Chaves F, Lomonte B, Cerdas L. Pathogenesis of "
              "myonecrosis induced by coral snake (Micrurus nigrocinctus) venom in mice. Br J "
              "Exp Pathol. 1986;67(1):1&ndash;12."),
    ("Arr", "Arroyo O, Rosso JP, Vargas O, Gutierrez JM, Cerdas L. Skeletal muscle necrosis "
            "induced by a phospholipase A2 isolated from the venom of the coral snake Micrurus "
            "nigrocinctus nigrocinctus. Journal and year to be verified."),
    ("Tnk16", "Tan CH, et al. Venom proteome of the Malayan blue coral snake, Calliophis "
              "bivirgata flaviceps. J Proteomics. 2016;132:1&ndash;12. As cited in [Hen26]."),
    ("Tnk19", "Tan KY, Liew JL, Tan NH, Quah ESH, Ismail AK, Tan CH. Co-existence of "
              "neurotoxicity and myotoxicity in the venom of Calliophis intestinalis. J "
              "Proteomics. 2019;192:246&ndash;257. As cited in [Hen26]."),
    ("Tas20", "Tasoulis T, Pukala TL, Isbister GK. Comments on proteomic investigations of two "
              "Pakistani Naja snake venoms. Toxins. 2020;12(12):780. Source of the 23 per cent "
              "maticotoxin figure."),
    ("Tak91", "Takasaki C, et al. Isolation and characterization of maticotoxins from the "
              "venom of the blue coral snake. Toxicon. 1991;29:191&ndash;200. As cited in "
              "[Hen26]."),
    ("Scn25", "SCN4A channelopathies. Genes. 2025. As cited in [Hen26]; volume and page to be "
              "verified."),
    ("Cha19", "Overlap of periodic paralysis and paramyotonia congenita. Channels. "
              "2019;13(1):110&ndash;119. As cited in [Hen26]."),
    ("Das21",
     "Dashevsky D, Rokyta D, Frank N, Nouwens A, Fry BG. Electric blue: molecular evolution of "
     "three-finger toxins in the long-glanded coral snake species Calliophis bivirgatus. "
     "Toxins. 2021;13(2):124."),
    ("Lom16",
     "Lomonte B, Rey-Suarez P, Fernandez J, et al. Venoms of Micrurus coral snakes: evolutionary "
     "trends in compositional patterns emerging from proteomic analyses. Toxicon. "
     "2016;122:7-25. Author list partly unverified."),
    ("Mar13",
     "Margres MJ, Aronow K, Loyacano J, Rokyta DR. The venom-gland transcriptome of the eastern "
     "coral snake (Micrurus fulvius) reveals high venom complexity in the intragenomic evolution "
     "of venoms. BMC Genomics. 2013;14:531."),
    ("Med25",
     "Eastern coral snake (Micrurus fulvius) envenomation: clinical management guideline. "
     "Summarising National Poison Data System figures for 2006-2022."),
    ("New22",
     "Castoe TA, Smith EN, Brown RM, Parkinson CL. Higher-level phylogeny of Asian and American "
     "coralsnakes, their placement within Elapidae, and the systematic affinities of the enigmatic "
     "Asian coralsnake Hemibungarus calligaster. Zool J Linn Soc. 2007;151:809-31. "
     "Citation reconstructed; verify before publication."),
    ("Nor09",
     "Norris RL, Pfalzgraf RR, Laing G. Death following coral snake bite in the United States: "
     "first documented case (with ELISA confirmation of envenomation) in over 40 years. Toxicon. "
     "2009;53(6):693-7."),
    ("Nps24",
     "Epidemiology and characteristics of coral snake bites reported to the National Poison Data "
     "System, 2006-2022. Author list unverified."),
    ("Pal21",
     "Palasuberniam P, Tan KY, Tan CH. De novo venom gland transcriptomics of Calliophis "
     "bivirgata flaviceps: uncovering the complexity of toxins from the Malayan blue coral "
     "snake. J Venom Anim Toxins Incl Trop Dis. 2021;27:e20210024."),
    ("Rep24",
     "Genus Sinomicrurus: taxonomy and distribution. RepFocus, Elapidae. Eleven species, six "
     "endemic."),
    ("San16",
     "Sanz L, et al. Venomic analysis of the poorly studied desert coral snake, Micrurus tschudii "
     "tschudii, supports the 3FTx/PLA2 dichotomy across Micrurus venoms. Toxins. 2016;8(6):178."),
    ("Sna24",
     "Sinomicrurus macclellandi swinhoei, MacClelland's coral snake. Snakes of Taiwan species "
     "account, recording the fatal envenoming of Hans Schnurrenberger."),
    ("Sta25",
     "Coral snake toxicity. StatPearls. Reviews US poison control surveillance 1983-2007 and a "
     "Brazilian series of 150 envenomings, 1867-2014."),
    ("Vap24",
     "Sinomicrurus spp. and Hemibungarus spp., Asian coral snakes. VAPAGuide biomedical "
     "database, terrestrial elapids."),
    ("Vet24",
     "Retrospective evaluation of clinical findings, case management and outcome for dogs and "
     "cats exposed to Micrurus fulvius: 92 cases, 2021-2022. Toxins. 2024;16(6):246."),
    ("Wch24",
     "Sinomicrurus macclellandi. WCH Clinical Toxinology Resources, University of Adelaide."),
    ("Wik26c",
     "Wikipedia contributors. Coral snake; Calliophis [Internet]. Wikimedia Foundation; cited "
     "2026 Dec 20. Species lists cross-checked against Wikispecies and the VAPAGuide catalogue."),
    ("Har57", "Harrison JL. The bite of a blue Malaysian coral snake or Ular Matahari "
               "(Maticora bivirgata). Malayan Nat J. 1957;11(4):130–132."),
    ("Lim70", "Lim BL, Abu Bakar bin Ibrahim. Bites and stings by venomous animals with "
               "special reference to snake bites in West Malaysia. Med J Malaya. "
               "1970;25(2):128–141."),
    ("Imr56", "Institute for Medical Research, Federation of Malaya. Annual report for the "
               "year 1956. Kuala Lumpur: The Institute; 1957. Clinical description of the "
               "Harrison case known only at second hand; see Open questions."),
]


# --- The CK question, from the calliotoxin analysis -----------------------
# Four pages carrying the material that was previously only in the separate
# Calliophis folder: the two competing mechanisms for raised creatine kinase,
# what the human channelopathy literature predicts, the test that would
# separate them, and the toxin nobody has characterised.

CORAL_PAGES.extend([
dict(kicker="Coral snakes &middot; thirteen",
     title="Two mechanisms for one finding",
     standfirst="Patients bitten by these snakes turn up with raised creatine kinase. There "
                "are two candidate explanations, and the literature has largely settled on the "
                "weaker one.",
     body="""
<h3>The finding</h3>
<p class="small">The <i>Handbook of Venoms and Toxins of Reptiles</i> records that local effects
after <i>Calliophis</i> bites are self-limiting within days, with elevated creatine kinase in
some patients and no significant complications. Creatine kinase leaks from damaged muscle, so
something in this venom is injuring muscle at the bite site [Hen26].</p>

<h3>Mechanism A: direct myotoxicity</h3>
<p class="small">The first candidate is the phospholipase fraction, and it is the better
supported. Phospholipase A<sub>2</sub> dominates these venoms by mass &mdash; about 41 per cent
in <i>C. bivirgata flaviceps</i> and 43 per cent in <i>C. intestinalis</i> &mdash; and whole
venom is demonstrably myotoxic in mice for both species [Tnk16, Tnk19, Hen26].</p>
<p class="small">The mechanism is established elsewhere in the same family. Myotoxic
phospholipases bind the sarcolemma and hydrolyse its phospholipids; the membrane loses
integrity, calcium enters, and the cell's contents escape. <i>Micrurus nigrocinctus</i> venom
acts primarily on the sarcolemma, producing wedge-shaped delta lesions at the periphery of the
fibres within fifteen minutes, with a rapid fall in muscle creatine and creatine kinase and an
influx of calcium; the two molecules leave at similar rates, which suggests holes large enough
to pass both [Gut86]. An acidic myotoxic phospholipase purified from that venom reproduces the
effect alone, with serum creatine kinase peaking at an hour and a half [Arr].</p>

<h3>Mechanism B: the sodium channel</h3>
<p class="small">The second candidate is calliotoxin acting at Na<sub>V</sub>1.4, the
voltage-gated sodium channel of adult skeletal muscle. It is a real and strange pharmacology,
set out on the following pages, and it would produce muscle damage by a completely different
route: not by dissolving the membrane but by leaving the channel unable to inactivate.</p>

<h3>Why A is preferred</h3>
<p class="small">Phospholipase is dominant by mass, has an independently established myotoxic
mechanism, and requires no assumptions about dose, kinetics or channel behaviour. It explains
a local, self-limiting rise in creatine kinase and the complete absence of neurotoxicity in the
clinical record. Mechanism B is weakened by abundance: the three-finger toxin that makes up
roughly a quarter of this venom is maticotoxin, not calliotoxin, which is probably a minor
protein component [Tas20, Hen26].</p>
<p class="small">The two are not exclusive, and they predict different findings in a patient.
That is what makes the question answerable.</p>
"""),

dict(kicker="Coral snakes &middot; fourteen",
     title="What impaired fast inactivation does to a person",
     standfirst="Nobody has measured calliotoxin in a human being. But human genetics has run "
                "the experiment already, on the same channel, by mutation.",
     body="""
<h3>The inherited diseases</h3>
<p class="small">Gain-of-function mutations in <i>SCN4A</i>, the gene for Na<sub>V</sub>1.4,
cause sodium-channel myotonia, paramyotonia congenita and the hyperkalaemic and normokalaemic
periodic paralyses. They impair fast inactivation, which is precisely what calliotoxin does to
the channel in vitro [Scn25, Hen26].</p>
<p class="small">What that produces in a living person is myotonia &mdash; stiffness and
delayed relaxation &mdash; episodic weakness when sustained depolarisation inactivates channels
secondarily, myotonic discharges on electromyography, and raised creatine kinase. In a series
of fifty-six paramyotonia congenita patients, forty-nine of them with <i>SCN4A</i> mutations,
about half had mild weakness and most had elevated serum creatine kinase [Cha19, Hen26].</p>
<p class="small">The values are modest, which matters. Around 848 U/L for one common mutation,
279 to 771 in paediatric cases, 276 in another report: the same order as the elevations
recorded after coral snake bites, not the catastrophic figures of rhabdomyolysis. Recurrent
exertional rhabdomyolysis has also been reported in a paramyotonia family carrying
<i>SCN4A</i> variants [Hen26].</p>
<p class="small">This establishes plausibility and nothing more. It is an argument that the
mechanism could produce the finding, not evidence that it does.</p>

<h3>Other activators of the same channel family</h3>
<p class="small">Two human precedents exist for sodium-channel activators causing muscle
symptoms, and both are imperfect. Scorpion envenoming has produced a documented case of
rhabdomyolysis with myocarditis, creatine kinase at 2,129 U/L, but the cardiac markers show the
damage was not purely skeletal and scorpion envenoming involves massive catecholamine release,
so the enzyme cannot be attributed cleanly to channel action [Hen26].</p>
<p class="small">Ciguatera is the closer comparison. Ciguatoxins bind site five on
voltage-sensitive sodium channels across excitable tissues, and the illness includes myalgia,
arthralgia, paraesthesiae and heightened nociception, some of it persisting for months or
years. The single documented wet bite by a blue coral snake produced recurrent pain for about
a month [Tak91, Hen26].</p>
"""),

dict(kicker="Coral snakes &middot; fifteen",
     title="The one death, reopened",
     binomial="Calliophis bivirgata",
     standfirst="The single fatal case was a two-year-old girl bitten by a juvenile snake, and "
                "the series usually set against it contains about two wet bites by this species.",
     body="""
<h3>What the record says</h3>
<p class="small">Harrison's note of 1957, and the review Lim and Abu Bakar published thirteen
years later from the same institute, agree on the particulars. A two-year-old girl was playing
on a concrete area outside her house near Malacca. She was bitten by a young specimen between
the base of the thumb and the first finger, and she died before reaching hospital
[Har57, Lim70].</p>

<p class="small">Two details in that sentence pull against each other. The relevant denominator for a circulating toxin is blood volume rather than body mass, and a three-year-old carries about a fifth of an adult's, so a given quantity of venom reaches a child of that age at roughly five times the concentration [Zde23]. But the animal was a juvenile, and the quantity
a juvenile carries is a fraction of the 150 mg an adult yields in a milking. The product of a
sixfold concentration and an unknown reduction is unknown. What the two details establish together is only that this case cannot be scaled to an adult in either direction, which is precisely what seventy years of citation has done with it. The dilution argument is the whole of it, incidentally: tested against adult and paediatric plasma, most venoms are equipotent on both, so a child's disadvantage is that the same dose is less diluted, not that a child's blood is more susceptible [Zde23].</p>

<h3>A description, at second hand</h3>
<p class="small">Lim and Abu Bakar describe no clinical signs at all, and cite no institutional
report, though both worked at the Institute for Medical Research in Kuala Lumpur. A later
account of a mild <i>Calliophis maculiceps</i> envenoming attributes to that institute's annual
report for 1956 a record of local discoloration, difficulty breathing, frothing at the mouth,
and clenching of the bitten hand [Imr56]. The 1956 date precedes Harrison's paper, which is
consistent with the institute having recorded the case before its own zoologist published it.
The volume is in copyright and held search-only in the libraries that have it, so this rests on
a single secondary quotation.</p>

<p class="small">Of those four signs the clenching is the least informative. This species is
documented above all for the severity of the pain it causes, and a small child will hold a
painful hand closed. The distribution is wrong for a systemic effect in any case: calliotoxin
acts on muscle sodium channels throughout the body, and a single clenched fist at the site of
an agonising bite points at the site. The breathing difficulty and the frothing are the signs
worth having, because they indicate rapid systemic involvement, and because nothing of the kind
appears anywhere in the modern series.</p>

<h3>What the Thai series can and cannot settle</h3>
<p class="small">Of its fifty-two patients, thirty were bitten by <i>Sinomicrurus
macclellandi</i> and seven by <i>Calliophis bivirgata flaviceps</i>; fourteen patients in all
showed any envenoming, the other thirty-eight being dry. The number of wet bites by this
species in that series is therefore about two [Tan26]. It is not the counterweight this chapter
has been treating it as, and reading it as one repeats the error this book attributes to the
saw-scaled viper figure.</p>

<p class="small">What it does record is narrower and still useful. No ptosis, no bulbar
weakness, no respiratory compromise and no paralysis &mdash; all flaccid signs, none of them
what impaired fast inactivation would produce, so on the spastic question the series is silent
rather than negative. But the authors looked for muscle injury, and found no myalgia, no dark
urine and no clinically significant damage in any patient [Tan26]. Sustained contraction driven
by a persistent sodium current should leave some trace of that. At the doses adults received,
it left none.</p>
"""),

dict(kicker="Coral snakes &middot; sixteen",
     title="The test nobody has run",
     standfirst="The two mechanisms predict different things in a patient, and the test that "
                "separates them is a standard one that has apparently never been done.",
     body="""
<h3>What would separate them</h3>
<p class="small"><b>Myotonic discharges on electromyography.</b> Absent under Mechanism A.
Present under Mechanism B, because impaired fast inactivation is the classical cause of them.
This is the single most informative observation available.</p>
<p class="small"><b>Fasciculations near the bite, and stiffness or delayed relaxation.</b>
Neither is expected from a phospholipase. Both are expected from a channel left unable to
inactivate.</p>
<p class="small"><b>The time course of the enzyme.</b> Direct myotoxicity peaks at
twenty-four to forty-eight hours and falls away over days. Channel-mediated damage should track
the presence of the toxin, and peak earlier.</p>
<p class="small"><b>Where the damage is.</b> Confined to envenomed tissue under Mechanism A;
potentially wider under Mechanism B.</p>
<p class="small"><b>Response to a sodium-channel blocker.</b> No effect under Mechanism A.
Mexiletine would be predicted to help under Mechanism B.</p>
<p class="small"><b>Histology.</b> Delta lesions and sarcolemmal disruption under Mechanism A;
fibre damage without primary lysis under Mechanism B [Hen26].</p>

<h3>The experiment</h3>
<p class="small">Needle electromyography near the bite site in the acute phase. Myotonic
discharges would be the first evidence that this toxin does anything at all in a human being.
Their absence, alongside raised creatine kinase, would point firmly at the phospholipase.</p>
<p class="small">As far as can be determined it has never been sought. The largest series
available, fifty-two authenticated Asian coral snake bites over ten years, did not measure
creatine kinase systematically at all, and its authors say so: subclinical myotoxicity could
not be ruled out [Tan26, Hen26].</p>
<p class="small">The rest of the predictions need no new patient either. Serial creatine
kinase with the cardiac isoenzyme, myoglobin in the urine, and a comparison between
<i>C. intestinalis</i> and <i>C. bivirgatus</i> could all be drawn from poison-centre records
that already exist.</p>
"""),

dict(kicker="Coral snakes &middot; seventeen",
     title="The maticotoxin gap",
     standfirst="A quarter of this venom is a protein isolated thirty-five years ago that has "
                "never been shown to do anything, and the reason is the name it was given.",
     body="""
<h3>The hole</h3>
<p class="small">Maticotoxin makes up roughly 23 per cent of blue coral snake venom [Tas20].
It was isolated in 1991 and characterised then as not cytotoxic [Tak91]. It has not been
tested at any ion channel or receptor since. Only a partial sequence was published for
maticotoxin A; for the others, gross amino acid compositions were given, which may never be
matchable to specific sequences [Das21, Hen26].</p>
<p class="small">So the most abundant three-finger toxin in one of the strangest venoms known
has no established function, and almost nobody has noticed, because it has been filed under
<i>cytotoxin</i> since before anyone looked. A protein with a function already written beside
it does not look like an open question.</p>

<h3>Three things worth doing</h3>
<p class="small">None of them requires a patient. Run purified maticotoxin through a modern
functional panel &mdash; nicotinic and muscarinic receptors, sodium, potassium and calcium
channel subtypes. Calliotoxin was found because somebody ran an assay nobody had thought to
run; maticotoxin has never had the equivalent attempt.</p>
<p class="small">Test it properly for cytotoxicity, by nanofractionation against human cell
lines. The platforms exist and have been applied to <i>Naja</i> and <i>Bungarus</i>;
<i>Calliophis</i> has not been run. That would settle a thirty-five-year-old label either
way.</p>
<p class="small">Recover full sequences from the 2021 transcriptome and match them to the 1991
fractions [Pal21]. A re-analysis of the existing proteomic spectra against that transcriptome,
which did not exist when the proteome was annotated, would also put a number on calliotoxin
directly rather than by subtraction. It is computational work on published data.</p>

<h3>Why it matters either way</h3>
<p class="small">If maticotoxin shares calliotoxin's target, Mechanism B returns with a quarter
of the venom behind it. If it is genuinely cytotoxic, Mechanism A is vindicated on evidence
rather than on an annotation. Either result is better than the present position, which is that
nobody knows and the literature reads as though somebody does.</p>
"""),

dict(kicker="Coral snakes &middot; eighteen",
     title="A reputation, and an annotation",
     standfirst="Two failures run through this book, and the blue coral snake carries both of "
                "them at once.",
     body="""
<h3>A reputation that outran its evidence</h3>
<p class="small">The danger attributed to this snake rests on a single death in 1957: a
two-year-old girl, bitten by a juvenile snake in the web of the thumb, who died before reaching
hospital [Har57, Lim70]. From that one case came the assertion that the majority of human
envenomings by this species were lethal.</p>
<p class="small">Against it stand eight or more documented bites, including one large wet bite
from an animal capable of yielding 150 mg in a milking, with minor or local effects, no
systemic neurotoxicity and no deaths [Tak91, Tan26, Hen26]. The claim was never retracted
because nobody had to retract it; it simply kept being cited.</p>

<h3>An annotation that outran its evidence</h3>
<p class="small">The word <i>cytotoxin</i> entered this literature as a label applied by
sequence similarity and has been read ever since as a demonstrated function, to the point of
being offered as the explanation for clinical findings. Yang and colleagues flagged the problem
in 2016; Dashevsky and Fry restated it in 2021. The label persists, attached to a protein whose
own characterisation in 1991 contradicted it [Yan16, Das21, Tak91].</p>

<h3>The same failure twice</h3>
<p class="small">In both cases a provisional claim hardened through repetition into a fact that
nobody had established. That is the shape of every myth in this book. The murine ranking is a
real measurement that became a claim about human danger by being repeated next to the word
<i>deadliest</i>. Wagler's pit viper acquired a reputation for killing people from a toxin that
is selective for a receptor interface people do not have. A plate of poached chicken is not at
issue here, but the mechanism is the same one: a number or a word, correct in its original
setting, carried somewhere it was never tested.</p>
<p class="small">Anyone working on these animals should treat the descriptive vocabulary
&mdash; <i>cytotoxin</i>, <i>medically important</i>, <i>potentially lethal</i>, <i>most
venomous</i> &mdash; as inherited assumptions rather than findings, and check what each one
actually rests on. That is the whole method of this book, and it is not a difficult one.</p>
"""),
])

