"""New and merged species entries for snake myths - busted."""

TIGER_GROUP = dict(
    rank=11,
    name="Tiger snakes",
    binomial="Notechis scutatus and Notechis ater",
    region="Southern Australia, Tasmania and the Bass Strait and Spencer Gulf islands",
    length="1.2 m typical; Chappell Island animals to 2.0 m",
    ld50=[("Subcutaneous, 0.1% BSA", "0.118 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.118 mg/kg", "Bro79")],
    animal=[
        "Heavy-bodied, usually banded snakes of wetlands, creek margins and irrigated "
        "farmland through the cooler south of the continent, together with a set of "
        "island forms left behind when rising seas cut the Bass Strait and Spencer Gulf "
        "populations off from the mainland. Banding runs from strong to absent and ground "
        "colour from yellow-olive to black, so the common name is a poor guide to any of "
        "them.",
        "The mainland animals eat frogs above all, with rodents, lizards and birds as "
        "opportunity allows. The island forms eat whatever a small island supports, and in "
        "one case almost nothing else: the Chappell Island snakes live on shearwater "
        "chicks for a few weeks a year and fast for the rest of it.",
        "This is the reference group for Australian clinical toxinology. Tiger snake "
        "antivenom was the first produced in Australia, in 1930, and still covers several "
        "other genera.",
    ],
    rep="The 1979 series resolved four separate tiger snake forms and placed three of them "
        "inside its top fifteen, which is why the group has carried an outsized share of "
        "every ranking derived from it since.",
    adjust=("up", ""),
    reason=[
        "Treating the four as one entry is the first correction this page makes, and it is "
        "not a cosmetic one. Clinically the forms are a single entity: tiger snake "
        "antivenom covers the complex, the envenoming syndrome is the same group D "
        "procoagulant coagulopathy with myotoxicity and presynaptic neurotoxicity, and no "
        "clinician distinguishes them at the bedside. A ranking that spent three of its "
        "top fifteen places on subspecific variation in one Australian genus, while "
        "omitting Russell's viper and the saw-scaled viper altogether, had a resolution "
        "problem rather than a finding.",
        "On the merits the group rises. Its procoagulant is a group D prothrombin "
        "activator, which unlike the group C enzymes of the taipans and brown snakes needs "
        "the patient's own factor Va before it works efficiently, so the coagulopathy "
        "comes on more slowly than in brown snake envenoming [Isb10]. Slower is materially "
        "better for the patient, and it is the one thing a fixed murine endpoint cannot "
        "record.",
        "What lifts the group is that all three of its mechanisms are established in "
        "envenomed people rather than inferred from a preparation, and that tiger snakes "
        "account for four of the twenty-three Australian snakebite deaths between 2005 and "
        "2015 [Asp20]. On the only ledger that counts bodies they sit second, behind the "
        "brown snakes and ahead of everything else on this list.",
    ],
    points=[
        "Its group D prothrombin activator needs human factor Va to be formed first, "
        "delaying the coagulopathy relative to brown snake venom [Isb10].",
        "Produces notexin, a well-characterised myotoxic phospholipase used as a standard "
        "tool for inducing experimental muscle necrosis.",
        "All three major mechanisms are documented in envenomed people, which is unusual "
        "on this list.",
        "Four of the twenty-three Australian snakebite deaths from 2005 to 2015 are "
        "attributed to tiger snakes [Asp20].",
    ],
    extra=[dict(
        kicker="Tiger snakes &middot; the four forms",
        title="Four forms, four figures, one syndrome",
        standfirst="The 1979 series tested four tiger snakes and returned four different "
                   "numbers. The differences track island isolation and prey, and none of "
                   "them reaches the bedside.",
        body="""
<h3>Mainland tiger snake &mdash; 0.118 mg/kg</h3>
<p class="small">Notechis scutatus scutatus, through the wet south-east including Tasmania. A
frog-dominated diet, a broader prey base than the taipans, and the form behind almost all of
the clinical literature. When threatened it flattens its neck and holds its ground, which
accounts for a fair share of bites [Bro79].</p>

<h3>Black tiger snake &mdash; 0.131 mg/kg</h3>
<p class="small">Notechis ater niger, on the islands of the Sir Joseph Banks Group in Spencer
Gulf. Rising seas isolated these populations after the last glacial maximum and they have
diverged in size, colour and diet since. The Reevesby Island animals are smaller than mainland
tiger snakes and nearly black, which on cool exposed islands is a thermoregulatory advantage,
and they take skinks, nesting birds and seasonal chicks. It carries the lowest
albumin figure of any tiger snake tested, at 0.099 mg/kg [Bro79]. There is essentially no
clinical record, because almost nobody goes there.</p>

<h3>Western tiger snake &mdash; 0.194 mg/kg</h3>
<p class="small">Notechis scutatus occidentalis, in the wetter corner of Western Australia from
Perth south to Albany. Its habitat has been heavily fragmented by drainage and urban expansion,
which concentrates both snakes and people around the remaining swamps, so bites are regularly
reported and well managed.</p>
<p class="small">This form states the methodological problem most plainly. Its two figures
differ by more than fifty per cent: 0.194 mg/kg in saline against 0.124 mg/kg once 0.1% bovine
serum albumin is added to the diluent [Bro79]. The animal has not changed. Only the carrier
protein in the syringe has. Albumin reduces adsorption of venom protein onto glass and plastic,
so more of the nominal dose reaches the mouse, and published rankings mix the two columns
freely.</p>

<h3>Chappell Island tiger snake &mdash; 0.338 mg/kg</h3>
<p class="small">Notechis ater serventyi, on one small island in Bass Strait, and the most
elegant natural experiment on the list. Chappell Island supports an enormous breeding colony of
short-tailed shearwaters and the snakes live on the chicks, which are available for a few weeks
each summer. Selection for the gape to swallow a large chick has produced the biggest tiger
snakes in existence, roughly double the mass of mainland animals.</p>
<p class="small">Its venom is a third less potent in mice than the mainland form's, and the
reason is not mysterious. For twelve thousand years its prey has been a seabird chick taken in
a burrow, which neither fights back nor runs away, and the selection pressure that maintains
mammal-potent venom was lifted. That is the thesis of this volume visible inside a single
genus: potency against mice tracks how recently and how hard a lineage has been selected to
kill mice.</p>

<h3>What the four differences are worth</h3>
<p class="small">Clinically, nothing. The spread from 0.118 to 0.338 mg/kg is real and it is
about diet and isolation. It is not about what happens to a bitten person, who receives the
same antivenom for the same syndrome whichever form bit them. Before any human correction is
applied the list already carries a spread from laboratory technique comparable in size to the
biological differences it claims to measure.</p>
""")],
)

ROUGH_SCALED = dict(
    rank=18,
    name="Rough-scaled snake",
    binomial="Tropidechis carinatus",
    region="Coastal eastern Australia, northern New South Wales to north Queensland",
    length="0.7 m typical, to 1.0 m",
    ld50=[("Subcutaneous, 0.1% BSA", "1.09 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "1.36 mg/kg", "Bro79")],
    animal=[
        "A modest, strongly keeled snake of rainforest and wet sclerophyll along the "
        "eastern seaboard, nocturnal, a capable climber, and much the smallest animal in "
        "the bottom half of this list. The keeled dorsal scales give it both its name and "
        "a passing resemblance to the harmless keelback, which shares its habitat and has "
        "cost people their lives.",
        "It eats frogs principally, with lizards, small mammals and birds taken as they "
        "come. Its range runs through some of the most densely settled country in "
        "Australia, and it is nervous and quick to strike when cornered.",
    ],
    rep="Eighteenth on the composite ranking, with a figure an order of magnitude above the "
        "taipans and no popular reputation at all.",
    adjust=("up", ""),
    reason=[
        "This is the clearest case on the list of a species whose murine rank and whose "
        "human record do not belong to the same animal. At 1.36 mg/kg it is among the "
        "least potent venoms here. In people it produces the full Australian elapid "
        "syndrome: venom-induced consumption coagulopathy, presynaptic neurotoxicity, "
        "myotoxicity with rhabdomyolysis, and acute kidney injury, and it has killed.",
        "The mechanism is the familiar one. Its venom carries a prothrombin activator, so "
        "the coagulopathy is the clinically dominant effect, and rodents resist exactly "
        "that mechanism at realistic doses [Sil22]. Almost none of what makes this snake "
        "dangerous to a person is visible to a twenty-four-hour murine endpoint, and the "
        "myotoxic and renal components develop over days that the assay does not have.",
        "Add the ecology. A small, nocturnal, well-camouflaged snake that is easily "
        "mistaken for a harmless species, living through populated coastal country, is "
        "bitten into far more often than its rank implies. The murine figure describes a "
        "venom; the human hazard is a venom, a mistake in identification and a bare foot "
        "on a wet path.",
    ],
    points=[
        "Carries a prothrombin activator, so coagulopathy dominates the human picture and "
        "is the mechanism rodents resist [Sil22].",
        "Produces rhabdomyolysis and acute kidney injury over days, outside the assay's "
        "endpoint entirely.",
        "Closely resembles the harmless keelback, which shares its habitat, and "
        "misidentification has proved fatal.",
        "Frog-dominated diet, yet the venom performs the full elapid syndrome in a mammal.",
    ],
)

KING_COBRA = dict(
    rank=19,
    name="King cobra",
    binomial="Ophiophagus hannah",
    region="South and Southeast Asia, from India through Indochina to Indonesia",
    length="3 to 4 m typical, to 5.8 m",
    ld50=[("Subcutaneous, 0.1% BSA", "1.91 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "1.8 mg/kg", "Bro79")],
    animal=[
        "The longest venomous snake in the world, and the only one that builds a nest and "
        "guards it. It is ophiophagous in the strict sense: it eats other snakes, "
        "including venomous ones, which is a prey item that can kill the predator during a "
        "struggle and so selects hard for a decisive bite.",
        "It is also, for its reputation, a retiring animal. Most encounters end with the "
        "snake leaving, and the display of a reared king cobra is a warning rather than a "
        "prelude.",
    ],
    rep="Universally named among the world's deadliest snakes, and nineteenth of twenty on "
        "the murine figure that is supposed to justify the claim.",
    adjust=("up", ""),
    reason=[
        "Two corrections apply and both run the same way. The first is receptor "
        "orthology. The lethal fraction here is dominated by long-chain "
        "alpha-neurotoxins, and long-chain toxins show no meaningful human-rodent potency "
        "gap, where short-chain toxins are six to nineteen times weaker at the human "
        "receptor [Sil18]. The venoms around it at the bottom of this list get no such "
        "pass; this one is being scored fairly and still ranks nineteenth.",
        "The second is dose. Broad and colleagues recorded an average yield of 421 mg of "
        "dried venom from the animals they milked [Wik26]. Against a murine figure of 1.80 "
        "mg/kg that is a very large multiple of any plausible lethal quantity, delivered "
        "through fangs on a snake that can raise a third of its body length to do it. "
        "Potency per milligram is the one axis on which this species is unremarkable, and "
        "it is the only axis the ranking measures.",
        "The clinical record agrees. Envenoming produces rapid descending paralysis and "
        "respiratory failure, deaths occur, and the limiting factor is almost always how "
        "far the patient is from a ventilator and from an antivenom that is scarce across "
        "much of the range.",
    ],
    points=[
        "Long-chain alpha-neurotoxins dominate the lethal fraction, so the human receptor "
        "discount that demotes the sea snakes does not apply [Sil18].",
        "Average recorded yield of 421 mg of dried venom, among the largest of any elapid "
        "[Wik26].",
        "Prey is other snakes, so the venom was selected against a reptilian "
        "neuromuscular junction and translates to a mammalian one anyway.",
        "Antivenom supply across much of its range is thin, which converts a treatable "
        "envenoming into a fatal one.",
    ],
)

MULGA = dict(
    rank=20,
    name="Mulga snake",
    binomial="Pseudechis australis",
    region="Most of mainland Australia except the wet south-east and Victoria",
    length="2.0 to 2.5 m, to 3.0 m",
    ld50=[("Subcutaneous, 0.1% BSA", "1.91 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "2.38 mg/kg", "Bro79")],
    animal=[
        "Australia's largest venomous snake and its most widely distributed, also called "
        "the king brown although it is a black snake and takes black snake antivenom. It "
        "ranges across almost the whole continent, which no other species on this list "
        "does.",
        "It eats reptiles heavily, including other snakes, along with mammals, birds and "
        "frogs, and it is notorious among handlers for chewing rather than striking "
        "cleanly, which empties more of the gland into the wound.",
    ],
    rep="Last of the twenty, and routinely described as having a relatively weak venom.",
    adjust=("up", ""),
    reason=[
        "The weakness is real per milligram and almost irrelevant in practice, because no "
        "other snake here delivers anything like as much. An average bite carries about "
        "180 mg of dried venom; one 2.5 m animal milked by a handler gave 1,350 mg, and "
        "then 580, 920 and 780 mg over the following months [Wik26]. Against a figure of "
        "2.38 mg/kg, a single average bite is an enormous multiple of any plausible lethal "
        "quantity.",
        "Delivery is unusually efficient as well. In a laboratory comparison this species "
        "not only injected far more venom than the others tested, it wasted almost none: "
        "0.07 mg of a 62 mg bite was left on the skin [Wik26]. The gap between milking "
        "yield and delivered dose that flatters every other species on this list is "
        "narrower here than anywhere.",
        "And the killing mechanism is one the assay cannot see. The venom is myotoxic and "
        "anticoagulant rather than procoagulant, and human envenoming runs to "
        "rhabdomyolysis with creatine kinase in the tens of thousands and acute kidney "
        "injury developing over days. A twenty-four-hour murine endpoint scores none of "
        "it. Australian series record severe systemic myotoxicity and, with modern "
        "management, few deaths, which is a statement about intensive care rather than "
        "about the venom.",
    ],
    points=[
        "Average bite delivers about 180 mg of dried venom, with 1,350 mg recorded from "
        "one animal [Wik26].",
        "Delivery is efficient: 0.07 mg of a 62 mg experimental bite remained on the skin "
        "[Wik26].",
        "Myotoxins drive rhabdomyolysis and renal injury over days, outside the assay's "
        "endpoint.",
        "Anticoagulant rather than procoagulant, so it does not produce the consumption "
        "coagulopathy that defines brown and tiger snake envenoming.",
    ],
)

NEW_ENTRIES = [ROUGH_SCALED, KING_COBRA, MULGA]


# --- Case records -------------------------------------------------------
# Keyed by species name. Each becomes a further page after that species'
# main page. Where the total human record is small enough to enumerate, it
# is enumerated; where it runs to thousands of bites a year, the entry says
# so and gives the series instead.

CASES = {
"Inland taipan": dict(
    kicker="Inland taipan &middot; case record",
    title="Every documented bite",
    standfirst="The most potent venom ever measured has a complete human case record of "
               "about a dozen envenomings, almost all of them in captivity, and no death.",
    body="""
<h3>The size of the record</h3>
<p class="small">Weinstein and colleagues, reviewing the literature, found eleven
well-documented cases of envenoming by this species, of which only two were inflicted by wild
snakes [Wei25]. A later count puts the formally documented total at approximately twelve
[Wei25]. Almost every patient was a herpetologist, professional handler, venom extractor or
zoo keeper. No death has ever been conclusively attributed to an inland taipan bite [Wei25].</p>

<h3>1967 &mdash; survival without antivenom</h3>
<p class="small">An early case, and for a long time the only one of its kind: the patient
survived without specific antivenom. He was hospitalised for four weeks with a clinical picture
likened to severe myasthenia gravis. The snake was identified at the time by Eric Worrell as a
coastal taipan, and only reassigned to this species after the inland taipan was rediscovered
[Wei25].</p>

<h3>1984 &mdash; the first patient treated with taipan antivenom</h3>
<p class="small">The Australian toxicologist Peter Mirtschin was bitten by a three-week-old
inland taipan and became the first recorded patient to receive taipan antivenom for this
species. He reported it himself as the second recorded case of a bite by the snake, and his
paper is the point at which the antivenom's effectiveness against this venom was established
[Mir84]. The quantity of venom that entered him was very small; the reaction that followed
shortly afterwards was allergic rather than toxic, presumably from previous snakebites
[Wei25].</p>

<h3>2012 &mdash; a wild bite, and a survival</h3>
<p class="small">A Sydney teenager was bitten and survived, one of the few cases not involving
a professional handler [Wei25].</p>

<h3>2025 &mdash; the best-documented case</h3>
<p class="small">A 22-year-old man was bitten on the hand by a captive female inland taipan
during routine maintenance at a public educational reptile exhibit in Florida. He developed
transient loss of consciousness, a profound defibrinating coagulopathy and cranial nerve
palsies &mdash; a severe, genuinely life-threatening envenoming. He was treated successfully
with specific antivenom that was long past its expiry date, and went home after 48 hours with
no lasting effects [Wei25].</p>

<h3>What the record shows</h3>
<p class="small">Three things, and they are the argument of this book in miniature. The venom
is not harmless: the 2025 case produced coagulopathy and cranial nerve palsies, and the 1967
patient spent a month in hospital. Treatment works, including with expired product. And the
denominator is tiny, because this snake lives in the Channel Country and bites people who have
deliberately picked it up.</p>
<p class="small">A ranking built on potency per milligram puts this species first in the world.
A ranking built on the case record would struggle to place it at all.</p>
"""),

"Central Ranges taipan": dict(
    kicker="Central Ranges taipan &middot; case record",
    title="No bite has ever been recorded",
    standfirst="The shortest case record in the book, and the only one that is empty.",
    body="""
<h3>The record</h3>
<p class="small">There is none. The species was described in 2007 from the Central Ranges,
where the Northern Territory, South Australia and Western Australia meet, on the basis of a
very small number of specimens. No human envenoming by Oxyuranus temporalis has been
documented.</p>

<h3>Why it is on the list anyway</h3>
<p class="small">Because a venom sample reached a laboratory and returned a figure of 0.075
mg/kg, which is fifth of twenty. Nothing else about the animal is known at the resolution the
other pages in this chapter assume: not its yield, not its clinical syndrome, not its
antivenom cross-neutralisation in any patient.</p>

<h3>What follows from an empty record</h3>
<p class="small">Not reassurance. An absence of case reports from a species almost nobody
encounters is a statement about the Central Ranges, not about the venom. The honest position is
that this snake occupies a top-five place on a ranking of danger to human beings on the
strength of one number obtained from mice, and that no observation of a bitten person exists
to support or contradict it.</p>
<p class="small">It is the clearest instance in the book of a rank that rests on a measurement
rather than on evidence about people, and it is included rather than quietly dropped for that
reason.</p>
"""),

"Dubois' sea snake": dict(
    kicker="Dubois' sea snake &middot; case record",
    title="Second in the world, and no fatality anywhere",
    standfirst="A species routinely published as the second or third most venomous snake on "
               "earth, with no documented human death attributed to it.",
    body="""
<h3>The record</h3>
<p class="small">No human death has been attributed to Aipysurus duboisii. Encounters are
almost entirely with divers and with trawler crews sorting bycatch, and reported bites have
been mild [Joh22].</p>
<p class="small">Across eighteen years of the Australian Snakebite Project no patient bitten by
an Australian sea snake developed neurotoxicity or coagulopathy; where systemic envenoming
occurred the syndrome was myotoxicity and non-specific illness [Joh22]. The group's clinical
signature is muscle injury, not the paralysis the ranking implies.</p>

<h3>The delivery problem</h3>
<p class="small">The fangs are about 1.8 mm long, short even for a sea snake, and the recorded
venom yield is 0.43 mg [Wik26]. Set that against the figure in circulation for a human lethal
dose and the arithmetic stops being frightening: a full yield is a small fraction of any
plausible lethal quantity, delivered through fangs that struggle with a wetsuit.</p>

<h3>What the record shows</h3>
<p class="small">That potency per milligram and hazard to a person are different quantities,
and that the gap between them can be the whole distance from second in the world to nothing at
all. This species is the sharpest case in the book because nothing about the measurement is
wrong. The venom really is extraordinarily potent in a mouse. It is simply delivered in
microgram quantities, by a short-fanged marine animal, into people wearing neoprene, in
circumstances where almost nobody is bitten.</p>
"""),

"Eastern brown snake": dict(
    kicker="Eastern brown snake &middot; case record",
    title="Seventeen deaths, and a circulating dose in nanograms",
    standfirst="The snake that kills more Australians than all others combined, and the best "
               "quantified human envenoming record of any species in this book.",
    body="""
<h3>The ledger</h3>
<p class="small">Seventeen of the twenty-three deaths recorded by the Australian Snakebite
Project between 2005 and 2015 were attributed to brown snakes, with four to tiger snakes and
two unidentified [Asp20]. The previous decade is the same shape: eleven of eighteen deaths from
1981 to 1991 [Sut92]. No other species on this list comes close.</p>

<h3>How the deaths happen</h3>
<p class="small">Not by paralysis. Ten of the twenty-three deaths followed out-of-hospital
cardiac arrest and six followed intracranial haemorrhage [Asp20]. Across the whole ASP cohort,
venom-induced consumption coagulopathy occurred in 73 per cent of envenomings, myotoxicity in
17 and acute kidney injury in 12, with cardiac arrest in 2.9 per cent [Asp20]. Collapse can be
very early, and a proportion of patients arrest before reaching hospital, which is why
first-aid delay matters so much here.</p>
<p class="small">Sutherland, reviewing the 1981 to 1991 deaths, included two infants who
received unwitnessed massive envenomations, and judged that some patients might have survived
had venom absorption from the bitten area been delayed by correct first aid [Sut92].</p>

<h3>The quantitative part</h3>
<p class="small">In 118 envenomed patients the median peak venom concentration was 1.6 ng/mL,
with a range from 0.15 to 210 ng/mL [Asp14]. Across a few litres of plasma that is a
circulating burden measured in micrograms. The antivenom standard tells the same story from the
other side: one unit neutralises 0.01 mg of dried venom, and the 1,000-unit vial was built to
cover the average yield of a single milking [Asp14].</p>
<p class="small">Prospective measurement also found venom concentrations implying a much
smaller typical venom load than milking suggests, and that only a small proportion of injected
venom reaches the central circulation [Asp14]. A snake yielding single-figure milligrams, of
which a fraction is delivered and a fraction of that absorbed, is the leading cause of
snakebite death on the continent.</p>

<h3>What the record shows</h3>
<p class="small">That lethality is about mechanism and speed, not about milligrams. The venom
does not need to arrive in quantity because it acts catalytically on a substrate the assay
animal does not share.</p>
"""),

"Tiger snakes": dict(
    kicker="Tiger snakes &middot; case record",
    title="Second on the ledger that counts bodies",
    standfirst="Four deaths in the modern Australian record, confirmed cerebral haemorrhage at "
               "autopsy, and a syndrome recorded against the group rather than any one form.",
    body="""
<h3>The ledger</h3>
<p class="small">Four of the twenty-three Australian snakebite deaths between 2005 and 2015
were attributed to tiger snakes, second only to the brown snakes [Asp20]. The 1981 to 1991
record gives four as well, with cerebral haemorrhage confirmed at autopsy in three of the
earlier cases [Sut92]. Across both decades the group sits second on the only ledger in the
world that counts bodies prospectively.</p>

<h3>Attribution is at group level</h3>
<p class="small">Deaths are recorded against tiger snakes, not against Notechis scutatus
scutatus or Notechis ater serventyi. Snake identification in Australian practice rests on venom
detection and circumstance, and the assay does not resolve subspecies. This is the practical
reason the four forms are merged into one entry in this book: the clinical literature has
already merged them, and did so long before the question was asked here.</p>

<h3>The syndrome</h3>
<p class="small">Procoagulant coagulopathy, presynaptic neurotoxicity and myotoxicity, all
three documented in envenomed people rather than inferred from a preparation. The coagulopathy
comes on more slowly than with brown snake envenoming because the group D prothrombin activator
needs the patient's own factor Va to be generated first [Isb10], and that delay is the one
clinically useful thing about this venom.</p>

<h3>Antivenom and reach</h3>
<p class="small">Tiger snake antivenom was the first produced in Australia, in 1930, and covers
not only the Notechis complex but copperheads, broad-headed snakes and the rough-scaled snake
[Gan09]. The breadth of that cover is itself evidence for how similar these venoms are in the
one respect that matters at the bedside.</p>

<h3>Island forms</h3>
<p class="small">There is essentially no clinical record for the Reevesby Island or Chappell
Island animals, because almost nobody goes there. Their murine figures are real; their human
record is empty, and the two facts have no bearing on each other.</p>
"""),

"Coastal taipan": dict(
    kicker="Coastal taipan &middot; case record",
    title="Before and after 1955",
    standfirst="The only snake on this list whose human record divides cleanly into two eras, "
               "with an antivenom as the dividing line and the venom unchanged across it.",
    body="""
<h3>Before the antivenom</h3>
<p class="small">Taipan envenoming was reckoned very close to uniformly fatal. The genus record
contains exactly one person known to have survived an Oxyuranus bite without antivenom: George
Rosendale, a Guugu Yimithirr man bitten at Hope Vale in 1949 [Mur17].</p>
<p class="small">The antivenom itself was obtained at a cost that is part of the record. In
1950 the amateur herpetologist Kevin Budden was among the first to capture a taipan alive, was
bitten while doing it, and died the next day. The snake he caught was the first taipan milked
for venom, by David Fleay and F. C. Morgan, and that venom produced the antivenom released in
1955 [Mur17].</p>

<h3>After</h3>
<p class="small">Two deaths appear in the Australian record for 1981 to 1991 [Sut92], and none
at all in the Australian Snakebite Project series from 2005 to 2015 [Asp20]. Modern series show
severe envenoming surviving with antivenom and mechanical ventilation. Patients can be very ill
indeed; they largely do not die.</p>

<h3>What changed and what did not</h3>
<p class="small">The venom did not change. What changed was a vial, a transport network and an
intensive care bed. Coastal taipan envenoming produces rapid neurotoxicity and, where the
paralysis is presynaptic, antivenom will not reverse what is already established, so
ventilation does the work while the terminal regenerates.</p>
<p class="small">No murine LD<sub>50</sub> can register this, and the point generalises past
this species. For a venom whose mechanism is survivable given a ventilator, the lethal dose in
a human being is not a property of the venom at all. It is a property of the venom and the
health system jointly, and the assay holds only one of those constant.</p>
"""),

"Many-banded krait": dict(
    kicker="Many-banded krait &middot; case record",
    title="Where the ventilator is the treatment",
    standfirst="High untreated lethality, a long delay before the patient looks unwell, and "
               "an antivenom that does not reverse what has already happened.",
    body="""
<h3>The series</h3>
<p class="small">In a Myanmar series of envenoming by this species, neurotoxic signs began 2.5
to 6 hours after the bite and death followed at 12 to 30 hours, by respiratory failure. Three
patients died. Four who were mildly envenomed recovered spontaneously without ventilation. One
severely envenomed patient survived after eight days of intensive respiratory care. Cobra
antivenom was of no value [Myn97].</p>
<p class="small">Vietnamese data are worse in proportion: respiratory failure in 52 of 60
patients, 87 per cent [Kra24]. A Thai series found neurotoxic signs within eight hours in 88.6
per cent and mechanical ventilation required in 76 per cent, with about a fifth of bites
producing no significant envenoming at all [Kra24].</p>

<h3>The shape of the problem</h3>
<p class="small">Three features recur and each defeats a different assumption built into the
murine assay. The delay means a patient can be sent home before anything is visible. The
presynaptic mechanism means antivenom given after paralysis is established does not reverse it,
so the treatment is time and a ventilator rather than neutralisation. And the proportion of dry
or trivial bites means the denominator in any untreated-mortality figure is doing a great deal
of unexamined work.</p>

<h3>What the record supports</h3>
<p class="small">Untreated, a substantial fraction of envenomings by this species are lethal,
and the Myanmar interval of 12 to 30 hours is a real measurement of how long that takes.
Ventilated, the same envenoming is an eight-day admission. That is a factual statement about
two different worlds, and no single number can describe both.</p>
<p class="small">The mouse has no ventilator, so the assay silently scores every case as the
first world.</p>
"""),

"Black mamba": dict(
    kicker="Black mamba &middot; case record",
    title="Twenty-one deaths in seventy-five, then an antivenom",
    standfirst="A historical series with high mortality, a specific antivenom from 1962, and a "
               "modern literature in which almost everyone who reaches hospital survives.",
    body="""
<h3>The historical series</h3>
<p class="small">Of seventy-five recorded cases, sixty-three showed systemic envenoming and
twenty-one died. Patients bitten before 1962 received a polyvalent antivenom that had no effect
on black mamba venom, and fifteen of the thirty-five who received it died. A mamba-specific
antivenom was introduced in 1962 and a fully polyvalent product in 1971 [Mam26].</p>
<p class="small">Collapse can occur within forty-five minutes of the bite [Mam26], which is
the fastest onset claimed for any species in this book.</p>

<h3>The modern literature</h3>
<p class="small">A narrative review of published cases found twenty-five of twenty-nine
patients surviving, with antivenom given to twenty-six of them. Every patient who received the
trivalent mamba antivenom survived. The most recent mortality figure the review could find in
the literature was twenty-eight per cent, from 1981 [Wil21].</p>
<p class="small">The review is explicit about its own bias: patients are frequently bitten far
from any health facility, and the real mortality is higher than the published cases suggest
[Wil21]. A literature assembled from case reports is assembled from people who reached a
hospital and were written up.</p>

<h3>Individual cases</h3>
<p class="small">A snake breeder in Switzerland was bitten, treated, and discharged after four
days with muscle pain as the only residual symptom [Swi17]. A captive bite in the United States
produced respiratory failure requiring intubation within thirty minutes of arrival, five vials
of polyvalent antivenom at 2.5 hours, and intensive care; the patient has been asymptomatic
since [Cap23]. In South Africa, Danie Pienaar survived without antivenom in 1998, having lapsed
into a coma with a prognosis described as poor [Mam26].</p>

<h3>What the record supports</h3>
<p class="small">A genuinely dangerous animal whose modern case literature flatters it,
because the people who die are the people who never became a case report.</p>
"""),

"Beaked sea snake": dict(
    kicker="Beaked sea snake &middot; case record",
    title="The sea snake that actually kills people",
    standfirst="More than half of all sea snake bites and the large majority of the deaths, "
               "almost entirely among fishermen clearing nets.",
    body="""
<h3>The share</h3>
<p class="small">This species is implicated in more than half of all sea snake bites and in the
majority of envenomings and fatalities, by some accounts up to ninety per cent of all sea snake
deaths [Wik26]. In an epidemiological study of 101 sea snake bites in north-west Malaysia
between 1957 and 1964 it was responsible for over half the bites and almost ninety per cent of
the deaths [Sri13].</p>

<h3>The counts</h3>
<p class="small">Recorded series include 166 bites in India with 91 deaths between 2012 and
2021, 101 bites in Malaysia with 11 deaths from 1957 to 1964, and three bites in Sri Lanka with
one death in 2014 [Lak26]. A survey interviewing 2,301 Indian fishermen recorded 166 bite cases
with 55.4 per cent fatalities, 2.4 per cent permanent disabilities and 41 per cent survivors; a
parallel literature review found 177 case reports from 1837 to 2021, of which 54 reported
fatalities [Sea25].</p>
<p class="small">Those two figures should not be averaged. The 55 per cent comes from fishermen
recalling events in their own communities, which selects hard for the memorable, and the
literature figure selects for whatever reached print. Both are high.</p>

<h3>Why it kills</h3>
<p class="small">The bite is frequently painless, so treatment is sought late [Mal19].
Envenoming produces neuromuscular paralysis and systemic myotoxicity complicated by acute
kidney injury [Mal19] &mdash; a syndrome that develops over days rather than the minutes a
murine endpoint allows. Average yield is about 8 to 9 mg per bite against an estimated adult
human lethal dose of around 1.5 mg [The26], a margin that is genuinely adverse, unlike those of
the other sea snakes in this chapter.</p>

<h3>What the record supports</h3>
<p class="small">That the sea snakes do not belong in one bracket. Four appear on this list
and three of them have no fatality attributed to them anywhere. This one has killed ninety-one
people in a single Indian series in nine years, and it is eleventh on the murine ranking.</p>
"""),

"Indian cobra": dict(
    kicker="Indian cobra &middot; case record",
    title="Tens of thousands of deaths, and a literature of twenty-five",
    standfirst="One of the largest causes of snakebite death in the world, with an "
               "authenticated clinical literature that would fit in a single afternoon's "
               "reading.",
    body="""
<h3>The scale</h3>
<p class="small">India records the highest snakebite mortality in the world, with estimates
between 35,000 and 50,000 deaths a year, the majority from neurotoxic envenoming by kraits and
cobras [Icu18, Baw04]. Enumerating every bite by this species is not possible and never will
be; the cases that reach a hospital and a publication are a vanishing fraction of the total.</p>

<h3>The authenticated literature</h3>
<p class="small">Which makes the next fact remarkable. Reports of authenticated Naja naja bites
remain limited: isolated case reports and a single series of twenty-five envenomings from Sri
Lanka, until a recent series extended it [Naj25]. The snake that kills more people than almost
any other has one of the thinnest verified case literatures in this book, because
identification in rural practice is usually presumptive.</p>

<h3>What the authenticated cases show</h3>
<p class="small">Severe neurotoxicity was uncommon but developed rapidly when it came, which
fits a postsynaptic mechanism; in one case the paralysis worsened to intubation and ventilation
within seven hours of the bite [Naj25]. Local tissue injury is a major part of the burden:
tender swelling, blistering and necrosis, sometimes needing surgical debridement and leading to
prolonged admission and permanent disability [Icu18].</p>
<p class="small">In a rural Indian series of thirty presumed envenomings, seven were cobra
bites. Four recovered. One patient was brought in already dead, with a bystander account of a
cobra and no visible bite marks [Baw04]. Recovery times in ventilated patients ran from
extubation on the fourth day to eighteen days in hospital after fifteen days of ventilation
[Icu18].</p>

<h3>What the record supports</h3>
<p class="small">That postsynaptic blockade is survivable with supportive care and that the
deaths cluster where that care is hours away. The murine figure of 0.565 mg/kg is not what
makes this snake the killer it is; proximity and numbers are.</p>
"""),

"King cobra": dict(
    kicker="King cobra &middot; case record",
    title="Nine clinical reports in fifty years",
    standfirst="The most famous dangerous snake on earth has one of the smallest published "
               "clinical literatures of any species in this book.",
    body="""
<h3>The size of the record</h3>
<p class="small">A review of the natural history and medical importance of Ophiophagus hannah
found only nine clinical reports in the literature published between 1971 and 2020 [Kin22]. A
Malaysian study identified thirty-two cases of king cobra bite over its study period [Kin24].
For an animal that appears on every list of the world's deadliest snakes, that is close to
nothing.</p>

<h3>Why the record is so thin</h3>
<p class="small">Not because the bites are harmless. Because they are rare. The snake is
retiring, most encounters end with it leaving, and the rearing display is a warning rather than
a prelude. Much of its range is also where clinical documentation is weakest, so the bites that
do occur frequently go unpublished.</p>

<h3>A fatal case</h3>
<p class="small">A 46-year-old woman in a mountainous town in Leyte, in the Eastern Visayas,
was bitten on the left thigh and died within two and a half hours of the bite. The species was
confirmed by a herpetologist. The authors note that no fatal king cobra envenoming from the
Philippines had previously been documented in the international medical literature, and that
the death reflects a gap in emergency medical services, specifically the absence of ventilatory
support [Phi24].</p>
<p class="small">Deaths are also recorded outside the clinical literature altogether, among
snake charmers and performers [Kin22], which is where a great deal of the real exposure to this
species occurs.</p>

<h3>What the record supports</h3>
<p class="small">That the yield rather than the potency is the dangerous quantity here. Broad
and colleagues recorded an average of 421 mg of dried venom from the animals they milked
[Wik26], against a murine figure of 1.80 mg/kg that places this species nineteenth of twenty.
And because the lethal fraction is dominated by long-chain alpha-neurotoxins, the human
receptor discount that demotes the sea snakes does not apply [Sil18].</p>
<p class="small">The Philippine case is the whole argument in one sentence: death at two and a
half hours, from a mechanism a ventilator would have held.</p>
"""),

"Rough-scaled snake": dict(
    kicker="Rough-scaled snake &middot; case record",
    title="Twenty-four confirmed cases, and a death in the first series",
    standfirst="A small snake with a modest murine figure, a full elapid syndrome in people, "
               "and a habit of being mistaken for something harmless.",
    body="""
<h3>The first series</h3>
<p class="small">Trinca's 1971 study described twelve authentic human bites with one fatality,
and concluded that the venom of the rough-scaled snake is comparable in toxicity to those of
the better-known dangerously venomous Australian snakes. He added that its pugnacity when
provoked and its unpredictable temperament make it a snake best left alone [Tri71]. Until that
paper the species was not generally regarded as dangerous to people.</p>

<h3>The modern series</h3>
<p class="small">The Australian Snakebite Project identified twenty-four confirmed cases of
envenoming between January 2004 and December 2008, nearly all in coastal country between
northern New South Wales and south-eastern Queensland [Gan09]. Confirmation was by snake
identification or venom-specific immunoassay, which matters because bite-site swabs for this
species return positive for tiger snake venom &mdash; twenty of the cases did [Gan09].</p>
<p class="small">The authors note that earlier reports had come from snake handlers and
botanists and might not represent the general population being bitten [Gan09]. Tiger snake
antivenom appears effective [Gan09].</p>

<h3>The identification problem</h3>
<p class="small">The keeled scales that give the snake its name also make it resemble the
harmless keelback, which shares its habitat [Wik26r]. Its nearest relative is the tiger snake
[Wik26r], and in both the venom assay and the clinic it behaves like one. A person who
identifies it as a keelback and does not seek treatment is in a different position from a
person who identifies it correctly, and that difference does not appear in any
LD<sub>50</sub>.</p>

<h3>What the record supports</h3>
<p class="small">That this species is dangerous out of all proportion to 1.36 mg/kg. The
coagulopathy is procoagulant and driven by a prothrombin activator, which is the mechanism
rodents resist at realistic doses [Sil22], and the myotoxic and renal components develop over
days the assay does not have.</p>
"""),

"Mulga snake": dict(
    kicker="Mulga snake &middot; case record",
    title="The largest dose, and few deaths",
    standfirst="An enormous delivered dose, severe muscle and kidney injury over days, and a "
               "modern record in which almost everyone survives.",
    body="""
<h3>The dose</h3>
<p class="small">An average bite carries about 180 mg of dried venom. One 2.5 m animal milked
by a handler gave 1,350 mg, and then 580, 920 and 780 mg at three, four and five months
afterwards [Wik26]. In a laboratory comparison this species not only injected far more venom
than the others tested but wasted almost none: 0.07 mg of a 62 mg bite remained on the skin
[Wik26].</p>
<p class="small">That last figure is the one worth dwelling on, because every other species in
this book is flattered by the gap between milking yield and delivered dose. Here the gap is
nearly closed.</p>

<h3>The syndrome</h3>
<p class="small">Myotoxicity above all. Human envenoming runs to rhabdomyolysis with creatine
kinase in the tens of thousands and acute kidney injury developing over days. The venom is
anticoagulant rather than procoagulant, so it does not produce the consumption coagulopathy
that defines brown and tiger snake envenoming, and the Australian antivenom grouping places it
with the black snakes rather than the tiger snakes [Pim16].</p>

<h3>The outcomes</h3>
<p class="small">A review of Pseudechis australis bites reported no fatalities in the series
considered [Pim16]. Australian practice manages severe systemic myotoxicity with antivenom,
fluids and renal support, and patients recover over weeks rather than hours. The deaths that
appear in the national ledger are overwhelmingly brown and tiger snake deaths, not these
[Asp20].</p>

<h3>What the record supports</h3>
<p class="small">That the murine figure of 2.38 mg/kg, which places this snake last of twenty,
is measuring the wrong thing twice over. It understates the delivered dose, which is larger and
more efficiently injected than any other species here. And it cannot score the mechanism at
all, because muscle necrosis and renal failure take days and the assay closes at
twenty-four hours.</p>
<p class="small">A snake that almost never kills anyone, for reasons that have nothing to do
with the number that ranks it last.</p>
"""),

"Common death adder": dict(
    kicker="Common death adder &middot; case record",
    title="Real paralysis, and almost no deaths",
    standfirst="A large deliverable dose, a genuine neurotoxic syndrome that antivenom does "
               "not quickly reverse, and one death in the modern Australian record.",
    body="""
<h3>The ledger</h3>
<p class="small">One death in the Australian record for 1981 to 1991 [Sut92], and none at all
in the Australian Snakebite Project series covering 2005 to 2015 [Asp20]. For a snake carrying
a yield of up to roughly 180 mg [Bri26] and a reputation embedded in its common name, that is a
striking record.</p>

<h3>The syndrome is real</h3>
<p class="small">This is not a case of a venom that does nothing. Death adder envenoming
produces neurotoxicity, and the Australian Snakebite Project found specifically that it is not
reversed by antivenom [Asp16]. Patients develop ptosis, ophthalmoplegia and descending
weakness, and recovery can take days.</p>

<h3>Why the deaths do not follow</h3>
<p class="small">Because the blockade is postsynaptic and competitive. The receptor is occupied
rather than the nerve terminal destroyed, so the patient is held on a ventilator while the
toxin dissociates and the junction recovers. The clinical problem is the length of the
admission, not the probability of dying in it.</p>
<p class="small">The contrast with the presynaptic venoms in this chapter is exact. A
many-banded krait and a death adder can both put a patient on a ventilator; only one of them
has destroyed the structure that has to regrow afterwards.</p>

<h3>The ambush problem</h3>
<p class="small">Death adders do not flee. They are sit-and-wait predators that rely on
crypsis and remain in place when approached, which is why bites happen to people who stepped
somewhere rather than to people who were chasing a snake. That raises exposure without raising
the murine figure at all.</p>

<h3>What the record supports</h3>
<p class="small">A demotion, and a careful one. The venom is potent, the dose is large and the
paralysis is real. What the ranking cannot see is that the mechanism is the recoverable kind,
and that a ventilator converts the entire syndrome into time.</p>
"""),

"Gwardar": dict(
    kicker="Gwardar &middot; case record",
    title="Counted as a brown snake, and only as a brown snake",
    standfirst="A species with a real clinical burden and no case record of its own, because "
               "Australian practice records the genus and not the animal.",
    body="""
<h3>The attribution problem</h3>
<p class="small">Australian snakebite deaths from this group are recorded against Pseudonaja,
not against Pseudonaja mengdeni. Seventeen of the twenty-three deaths between 2005 and 2015
were attributed to brown snakes [Asp20], and species-level attribution within that total is
rarely possible. Identification rests on venom-specific immunoassay, which detects the genus,
and on circumstance.</p>
<p class="small">So there is no species-level ledger to quote. What exists is the knowledge
that brown snakes kill more Australians than everything else combined, and that this is one of
the brown snakes with the widest distribution on the continent.</p>

<h3>What is known about the syndrome</h3>
<p class="small">The Pseudonaja pattern: venom-induced consumption coagulopathy as the
dominant effect, low venom yield, early collapse in a minority, and sudden cardiac arrest or
intracranial haemorrhage as the mechanisms of death [Asp20, Asp14]. Neurotoxicity is
described in the genus but is rare in people.</p>

<h3>What the record supports</h3>
<p class="small">Nothing specific to this species, and that is worth stating rather than
papering over. The murine figure of 0.473 mg/kg is a species-level measurement. The clinical
knowledge that justifies moving it up this list is genus-level. The two are not the same
resolution, and the honest position is that the adjustment here is inherited rather than
earned.</p>
<p class="small">It is the mirror image of the tiger snake problem. There, the assay resolved
four forms the clinic treats as one. Here, the clinic records one genus where the assay
resolved several species. In both cases the ranking implies a precision that the evidence
underneath it does not have.</p>
"""),

"Dugite": dict(
    kicker="Dugite &middot; case record",
    title="The commonest envenoming in Western Australia",
    standfirst="A brown snake with a real local burden, a coagulopathy-dominated syndrome, "
               "and the same genus-level attribution problem as the rest of the group.",
    body="""
<h3>The Western Australian series</h3>
<p class="small">In a Western Australian study of snakebite observation, the dugite caused most
of the envenomings recorded, most often producing coagulopathy alone. Nearly half of the
eighty-two patients with a witnessed bite were envenomed, with the remainder of envenomings
probably attributable to the tiger snake [Jam05].</p>
<p class="small">That is the clearest species-level statement available for this animal, and it
is still hedged with "probably". Western Australian practice, like the rest of the country,
identifies to genus.</p>

<h3>The syndrome</h3>
<p class="small">Procoagulant coagulopathy, usually isolated. The venom yield is low, as it is
across the brown snakes, and the deaths in the national ledger are recorded against Pseudonaja
rather than against this species [Asp20].</p>

<h3>Urban exposure</h3>
<p class="small">The dugite is the large elapid most often encountered around Perth and the
south-west, where remnant bushland runs into suburb. Exposure is high for the same reason the
eastern brown snake's is high on the other side of the continent: the snake tolerates modified
landscape and eats the rodents that come with people.</p>

<h3>What the record supports</h3>
<p class="small">A modest promotion on the same reasoning as the rest of the genus &mdash;
procoagulant mechanism, human-specific substrate, low yield that does not need to be large
&mdash; carried on genus-level evidence. Its murine rank of seventeenth of twenty is not a
statement anyone has tested on a person, and the species' own case literature is too thin to
test it.</p>
"""),

"Lowland copperhead": dict(
    kicker="Lowland copperhead &middot; case record",
    title="A thin record, and an antivenom question",
    standfirst="Uncommon envenoming, very rare deaths, and a treatment whose dosing in this "
               "genus has never been formally studied in patients.",
    body="""
<h3>The record</h3>
<p class="small">Envenoming by Austrelaps is uncommon and deaths are very rare. The snake is
placid, bites reluctantly, and lives in cool, wet country in the south-east. It does not appear
in the modern Australian death ledger [Asp20, Sut92].</p>

<h3>The antivenom gap</h3>
<p class="small">Copperheads are covered by tiger snake antivenom, along with the broad-headed
snakes and the rough-scaled snake. But confirmation of clinical efficacy and dosing
recommendations for tiger snake antivenom in copperhead envenoming have been identified as
requiring formal study in patients, and that study has not been done [Jam05].</p>
<p class="small">This is worth recording plainly. The treatment is used, it is believed to
work, and the evidence base for the dose is extrapolated from a related genus.</p>

<h3>What the record supports</h3>
<p class="small">Very little in either direction, and the entry holds its position for that
reason rather than from any positive finding. The murine figure of 0.560 mg/kg places it
fifteenth. The clinical record neither contradicts that nor supports it, because there is
almost no clinical record.</p>
<p class="small">It is the only species in this chapter where the murine rank and the thinness
of the human evidence point the same way, and the agreement is a coincidence rather than a
confirmation. A snake that rarely bites people produces few case reports whatever its venom
does.</p>
"""),

"Yellow-bellied sea snake": dict(
    kicker="Yellow-bellied sea snake &middot; case record",
    title="The most widely distributed snake on earth, and almost no bites",
    standfirst="A pelagic animal found across two oceans, fourth on the murine ranking, with "
               "no confirmed human death attributed to it.",
    body="""
<h3>The record</h3>
<p class="small">No confirmed human death is attributed to this species. Individual bites
appear in the sea snake literature &mdash; a 2005 Sri Lankan case involving this species among
others was recorded as a survival [Sea25] &mdash; but there is no series, and nothing resembling
the fishermen's casualty record that attaches to the beaked sea snake.</p>

<h3>Why, despite the range</h3>
<p class="small">It is the most widely distributed snake in the world, across the Indian and
Pacific Oceans, and it almost never meets anybody. It is pelagic, drifting in open water and at
slicks rather than living in the shallow turbid estuaries where fishermen haul nets. The
encounters that do happen are strandings on beaches after storms, where the animal is moribund
and barely able to move.</p>
<p class="small">The fangs are short and the yield very small, and like the other sea snakes it
is disinclined to bite even when handled.</p>

<h3>What the record supports</h3>
<p class="small">An absence, and the absence is informative here in a way it is not for the
Central Ranges taipan. That species has no record because nobody goes where it lives. This one
has no record despite living almost everywhere, which means the emptiness is a fact about its
behaviour and its delivery rather than about its distribution.</p>
<p class="small">Fourth of twenty on potency per milligram, and not a single attributable
death across two oceans. There is no better illustration in this book that the murine ranking
is answering a question nobody asked.</p>
"""),

"Peron's sea snake": dict(
    kicker="Peron's sea snake &middot; case record",
    title="No attributed death, and very little else",
    standfirst="A horned sea snake of Australasian waters with minimal human contact and no "
               "clinical series of its own.",
    body="""
<h3>The record</h3>
<p class="small">There is no death attributed to Hydrophis peronii and no clinical series. Such
bites as occur involve divers and trawler crews sorting bycatch, and are recorded, where they
are recorded at all, within general Australian sea snake data rather than against the
species.</p>
<p class="small">Across eighteen years of the Australian Snakebite Project no patient bitten by
an Australian sea snake developed neurotoxicity or coagulopathy; where systemic envenoming
occurred the syndrome was myotoxicity and non-specific illness [Joh22]. That is the best
evidence available, and it covers the group rather than this animal.</p>

<h3>The delivery question</h3>
<p class="small">The same constraints apply as to the other Australian sea snakes: short
fangs, a small yield, and a disinclination to bite. A diver in a wetsuit is a poor target for
an animal built to take fish in open water.</p>

<h3>What the record supports</h3>
<p class="small">Almost nothing, which is the point of including the entry rather than quietly
dropping it. Sixth of twenty on the murine ranking rests on one figure obtained from mice. The
demotion argued on this species' main page rests on ecology, on fang length and on the
group-level clinical picture, not on any observation of a person bitten by this snake.</p>
<p class="small">That is a weaker basis than this book would like, and saying so is preferable
to implying a confidence the evidence does not carry.</p>
"""),

"Black-banded sea krait": dict(
    kicker="Black-banded sea krait &middot; case record",
    title="Handled routinely, and almost never bites",
    standfirst="A sea krait whose venom is dominated by the best-characterised neurotoxin in "
               "toxinology, and which has no attributed human death.",
    body="""
<h3>The record</h3>
<p class="small">No death is attributed to Laticauda semifasciata. Sea kraits are notably
docile, and the species is handled routinely in parts of its range: in Japan the animals are
collected for food, which involves picking them up by hand in numbers, without a casualty
record to match.</p>

<h3>The pharmacological expectation</h3>
<p class="small">Its venom is dominated by erabutoxins, among the most thoroughly characterised
short-chain alpha-neurotoxins in the literature, with the binding interface mapped residue by
residue. Short-chain alpha-neurotoxins bind the rodent muscle nicotinic receptor with far
higher affinity than the human one, where long-chain toxins show no such gap [Sil18]. The
prediction from the chemistry is therefore a venom that performs much better against the assay
animal than against a person.</p>

<h3>What the record can and cannot do</h3>
<p class="small">It cannot test that prediction. There are too few envenomings to constitute
evidence either way, and an absence of deaths in a species that barely bites anyone is
consistent with any potency at all.</p>
<p class="small">This is the uncomfortable case in the chapter. The argument for demoting it is
good, mechanistic and specific, and the clinical record that would confirm or refute it does
not exist. The demotion is therefore a prediction rather than a finding, and it is entered here
as one.</p>

<h3>What the record supports</h3>
<p class="small">Nothing on its own. The page's position is carried entirely by the
receptor-orthology argument, and if that argument is wrong the rank is wrong with it.</p>
"""),
}


# --- Detailed individual case studies ----------------------------------
# One or more further pages per species, after its case record. Only
# species with a case detailed enough to fill a page appear here; shorter
# cases are carried on the case record page itself.

STUDIES = {
"Inland taipan": [dict(
    kicker="Inland taipan &middot; case study",
    title="A captive female, Florida, 2025",
    standfirst="The best-documented envenoming by the most potent venom ever measured, in a "
               "patient who went home after two days.",
    body="""
<h3>The bite</h3>
<p class="small">A 22-year-old man was bitten on the hand by a captive female inland taipan
while carrying out routine maintenance at a public educational reptile exhibit in Florida
[Wei25]. The circumstance is the usual one for this species: a professional, a captive animal,
a husbandry task.</p>

<h3>The course</h3>
<p class="small">He developed transient loss of consciousness, a profound defibrinating
coagulopathy and cranial nerve palsies [Wei25]. Each of those is a serious finding on its own.
Together they describe an envenoming that was unambiguously life-threatening, and they dispose
of any suggestion that this snake's reputation rests on the assay alone. The venom does to a
person much of what the ranking implies it should.</p>

<h3>The treatment</h3>
<p class="small">He was treated with specific antivenom that was long past its expiry date, and
it worked [Wei25]. That detail is worth more than it first appears. Antivenom is scarce,
expensive and, outside Australia, often unavailable for this species at all; a documented
response to expired product is a clinically useful observation for anyone holding old stock
against a rare event.</p>

<h3>The outcome</h3>
<p class="small">He went home after 48 hours with no lasting effects [Wei25].</p>

<h3>Why this case carries the chapter</h3>
<p class="small">Because it contains both halves of the argument without contradiction. The
venom of Oxyuranus microlepidotus is extraordinarily potent and this patient was genuinely in
danger. And the outcome was two days in hospital, because he was bitten beside a telephone, in
a country with intensive care, by an animal whose venom has a specific antidote.</p>
<p class="small">The murine LD<sub>50</sub> predicted the first half. Nothing in it could have
predicted the second, and it is the second that determines whether anybody dies.</p>
""")],

"Eastern brown snake": [dict(
    kicker="Eastern brown snake &middot; case study",
    title="A two-year-old in a yard",
    standfirst="Multiple thromboembolic strokes in a toddler, from a snake yielding a few "
               "milligrams, in a remote Australian town.",
    body="""
<h3>The bite</h3>
<p class="small">In a remote Australian town a two-year-old boy was seen by his mother to run
towards her across the yard, then begin crying, collapse and become unresponsive [Tod19]. There
was no witnessed snake and no dramatic wound. The collapse was the presentation.</p>

<h3>The course</h3>
<p class="small">He was found to have multiple thromboembolic strokes associated with eastern
brown snake envenoming [Tod19]. This is the procoagulant mechanism taken to its conclusion: a
venom that activates prothrombin generates thrombin throughout the circulation, and in a small
child the consequences can be embolic rather than simply haemorrhagic.</p>
<p class="small">It sits alongside the commoner fatal pattern in the national record, where ten
of twenty-three deaths followed out-of-hospital cardiac arrest and six followed intracranial
haemorrhage [Asp20]. Brown snake venom kills by what it does to blood, and it does it fast
enough that the first sign can be collapse.</p>

<h3>The outcome</h3>
<p class="small">He was managed conservatively with supportive treatment and made a good
recovery, with no other neurological deficits recorded [Tod19].</p>

<h3>What it demonstrates</h3>
<p class="small">The scale problem in its sharpest form. A 12 kg child receives the same delivered dose as a 70 kg adult. Body mass puts that at roughly six times the dose per kilogram; blood volume, which is the denominator that matters for a toxin acting on the circulation, puts a child of this age at about a fifth of an adult's and so at roughly five times the concentration [Zde23]. Either way it is the dilution that differs and not the blood itself: tested against adult and paediatric plasma, most venoms are equipotent on both [Zde23]. Sutherland's review of the 1981 to 1991 deaths included two infants who received
unwitnessed massive envenomations [Sut92], and unwitnessed is the operative word: a toddler
cannot report a bite, and a brown snake leaves little to see.</p>
<p class="small">An assay conducted on 18 to 21 g mice and reported in milligrams per kilogram
is, on its face, well suited to capturing a body-size effect. It is the only thing on this list
it does capture, and it still cannot tell you that the patient will be two years old.</p>
""")],

"Many-banded krait": [dict(
    kicker="Many-banded krait &middot; case study",
    title="A death from sodium",
    standfirst="A young woman who died eighteen days after a krait bite, from an electrolyte "
               "disturbance that no lethality assay could anticipate.",
    body="""
<h3>The case</h3>
<p class="small">Hojer, Tran Hung and Warrell reported the death of a young woman in Hanoi
after envenoming attributed to Bungarus multicinctus. Her serum sodium was 137 mmol/L on
admission. Within 48 hours it had fallen to 104 [Hoj10].</p>
<p class="small">She deteriorated suddenly with seizures and coma, and showed signs of severe
cerebral oedema. Her urine osmolality and urine sodium were both high, which is the
biochemical signature of inappropriate antidiuresis rather than of simple dilution. She died
eighteen days after the bite, of hyponatraemia-induced brain damage [Hoj10].</p>

<h3>Why it mattered beyond the patient</h3>
<p class="small">The authors proposed it as a new syndrome, and subsequent work bore them out:
a retrospective study and a prospective trial have since confirmed a high risk of hyponatraemia
after envenoming by this species [Hoj10]. Thai data record hyponatraemia in 17.6 per cent of
krait envenomings and hypokalaemia in 55.3 per cent, with five of the hyponatraemic patients
being children [Kra24].</p>

<h3>What it does to the ranking</h3>
<p class="small">Everything, in principle. The murine LD<sub>50</sub> for this species measures
the dose at which half a cage of mice stop breathing within twenty-four hours. This patient's
respiratory function was not what killed her, she died more than two weeks after the bite, and
the lethal mechanism was an electrolyte derangement mediated through the kidney and the brain.
There is no dose of venom per kilogram that encodes any of that.</p>
<p class="small">It is the single clearest demonstration in this book that a venom has more
than one way to kill a person, and that the assay was built to notice exactly one of them.</p>
""")],

"Coastal taipan": [dict(
    kicker="Coastal taipan &middot; case study",
    title="Budden, 1950, and Rosendale, 1949",
    standfirst="One man died to produce the antivenom. Another had survived without it the "
               "year before, and is the only person known to have done so.",
    body="""
<h3>Rosendale, 1949</h3>
<p class="small">George Rosendale, a Guugu Yimithirr man, was bitten at Hope Vale in 1949 and
survived. He is the only person known to have survived an Oxyuranus bite without antivenom
[Mur17]. There was no antivenom to give him; the product did not exist for another six
years.</p>
<p class="small">One survival is not a mortality rate, and it should not be read as one. What
it establishes is a floor: the untreated case fatality for this genus was not one hundred per
cent, and the margin between a survivable and an unsurvivable envenoming lies somewhere that a
single case cannot locate.</p>

<h3>Budden, 1950</h3>
<p class="small">The following year the amateur herpetologist Kevin Budden was among the first
people to capture a taipan alive. He was bitten in the process and died the next day
[Mur17].</p>
<p class="small">The snake survived him by a few weeks, and in that time became the first taipan
milked for venom, by David Fleay and F. C. Morgan. That venom was used to develop the taipan
antivenom released in 1955 [Mur17].</p>

<h3>What the pair establish</h3>
<p class="small">A before and an after, with a named person on each side of the line. Taipan
envenoming was reckoned very close to uniformly fatal before 1955. Two deaths appear in the
Australian record for 1981 to 1991 [Sut92] and none at all between 2005 and 2015 [Asp20].</p>
<p class="small">The venom did not change between Budden and the present. What changed was that
somebody caught the snake that killed him and turned it into the reason nobody else has to die
the same way. No property of the venom, measured in a mouse or anywhere else, contains that
fact, and yet it is the single largest determinant of whether a coastal taipan bite is fatal
today.</p>
""")],

"Beaked sea snake": [dict(
    kicker="Beaked sea snake &middot; case study",
    title="Three fishermen, Sri Lanka",
    standfirst="Two survivals with creatine kinase in the tens of thousands, and one death "
               "three days later from cardiovascular collapse.",
    body="""
<h3>The series</h3>
<p class="small">Kularatne and colleagues reported three cases of Enhydrina schistosa envenoming
from the west coast of Sri Lanka, where the species inhabits lagoons and estuaries and
fishermen and waders are at high risk. Dry bites were common in their wider experience; where
envenoming occurred it caused severe rhabdomyolysis and myoglobinuria [Kul14].</p>

<h3>Case one</h3>
<p class="small">A 26-year-old fisherman developed severe myalgia with very high creatine
kinase levels that persisted beyond seven days [Kul14]. Muscle pain on that scale, lasting that
long, is the clinical face of continuing muscle breakdown rather than a single insult.</p>

<h3>Cases one and two, quantified</h3>
<p class="small">In two of the patients the myotoxicity was both severe and rapid: peak
creatine kinase of 28,200 and 48,100 U/L, reached at 13.5 and 15.1 hours after the bite
[Kul14]. A normal value is under about 200. Both recovered, and their electromyographic
recordings showed myopathic features [Kul14].</p>

<h3>Case three</h3>
<p class="small">The third patient had severe rhabdomyolysis and died three days later from
cardiovascular collapse [Kul14].</p>

<h3>What the three together establish</h3>
<p class="small">The timing. Peak muscle injury at thirteen to fifteen hours, symptoms running
past seven days, and death at three days. A murine assay reads its result at twenty-four hours
and scores a binary outcome. Every one of these three patients was alive at twenty-four hours,
and one of them was going to die anyway.</p>
<p class="small">There is no adjustment to a potency figure that fixes this. The assay and the
syndrome are operating on different clocks, and the species that kills more people than every
other sea snake combined does it on the slower one.</p>
""")],

"Black mamba": [dict(
    kicker="Black mamba &middot; case study",
    title="Three bites, three outcomes, one variable",
    standfirst="A breeder in Switzerland, a keeper in the United States and a park official in "
               "South Africa, separated mainly by what was available to treat them.",
    body="""
<h3>Switzerland</h3>
<p class="small">A snake breeder was bitten by a black mamba and treated in a Lucerne intensive
care unit. He was discharged after four days with muscle pain as his only residual symptom
[Swi17]. The authors note that mamba bites in Europe are rare and that, without treatment, they
are frequently fatal [Swi17].</p>

<h3>United States</h3>
<p class="small">A keeper presented an hour after being bitten on the forearm with arm pain,
oral paraesthesia and breathlessness. Two mildly tender puncture wounds were visible, without
swelling or bruising. Over the next thirty minutes his breathlessness worsened and he developed
objective weakness; he was intubated and ventilated, and given atropine for bronchorrhoea. Five
vials of polyvalent antivenom were given two and a half hours after the bite and he went to
intensive care. He has been asymptomatic since discharge [Cap23].</p>
<p class="small">The detail worth keeping is the beginning. At one hour he had two small
punctures and a sore arm. At ninety minutes he needed a ventilator.</p>

<h3>South Africa</h3>
<p class="small">Danie Pienaar, later head of scientific services for South African National
Parks, survived a black mamba bite without antivenom in 1998. Hospital physicians had called
the envenoming moderate; he nonetheless lapsed into a coma at one point and his prognosis was
declared poor [Mam26].</p>

<h3>And the ones who are not case reports</h3>
<p class="small">All three men lived, and all three are published. The narrative review that
collects such cases found twenty-five of twenty-nine patients surviving, and then said plainly
what that figure is worth: many people are bitten far from any health facility, and the real
mortality is higher than the published cases suggest [Wil21].</p>
<p class="small">The older series is the corrective. Of seventy-five cases, twenty-one died, and
fifteen of the thirty-five who received the pre-1962 polyvalent antivenom died because it had
no effect on this venom [Mam26]. The venom is the same in every one of these accounts.</p>
""")],

"King cobra": [dict(
    kicker="King cobra &middot; case study",
    title="Two and a half hours, Eastern Visayas",
    standfirst="The only fatal king cobra envenoming from the Philippines in the international "
               "literature, and an explicit statement of what was missing.",
    body="""
<h3>The case</h3>
<p class="small">A 46-year-old woman from a mountainous town in Leyte was bitten on the left
thigh. She died within two and a half hours of the bite. A herpetologist confirmed that the
snake involved was a king cobra [Phi24].</p>

<h3>What the authors concluded</h3>
<p class="small">That the death reflected a gap in emergency medical services, specifically the
absence of ventilatory support [Phi24]. They also record that although a local news report had
described a king cobra fatality, no case of fatal king cobra envenoming in the Philippines had
previously been documented in the international medical literature [Phi24].</p>

<h3>Why one case is worth a page</h3>
<p class="small">Because the published clinical literature for this species amounts to nine
reports between 1971 and 2020 [Kin22], and a Malaysian study identifying thirty-two bites
[Kin24]. For the snake that appears on every popular list of the world's deadliest, that is the
entire evidence base, and a single well-attested fatality moves it appreciably.</p>
<p class="small">It also fixes the mechanism in a human being rather than a preparation. Death
at two and a half hours from a bite on the thigh is rapid descending paralysis reaching the
respiratory muscles, in a patient who could not be ventilated.</p>

<h3>The arithmetic this case constrains</h3>
<p class="small">Broad and colleagues recorded an average yield of 421 mg of dried venom
[Wik26], against a murine figure of 1.80 mg/kg that ranks this species nineteenth of twenty.
The lethal fraction is dominated by long-chain alpha-neurotoxins, which show no meaningful
human-rodent potency gap [Sil18], so unlike most of this list the species is not being
flattered by the assay animal.</p>
<p class="small">A large dose of a toxin that works as well on people as on mice, delivered by
an animal most patients will never be close to a ventilator when they meet. The rank is
nineteenth. The case took two and a half hours.</p>
""")],

"Indian cobra": [dict(
    kicker="Indian cobra &middot; case study",
    title="Brought in dead, and extubated on day four",
    standfirst="Two ends of the same envenoming, separated by whether the patient reached a "
               "ventilator.",
    body="""
<h3>The patient who did not arrive</h3>
<p class="small">In Bawaskar and Bawaskar's rural Indian series of thirty presumed envenomings,
seven were cobra bites. Four of those patients recovered. One, their case seven, was brought to
the clinic already dead. A bystander had seen the cobra; there were no visible bite marks on
the body [Baw04].</p>
<p class="small">That absence is routine rather than remarkable. Elapid fangs are short and
fine, and in a patient who dies before reaching care the bite site may show nothing at all.
Identification in rural practice is therefore usually presumptive, which is why the
authenticated clinical literature for this species is so thin: isolated case reports and a
single series of twenty-five envenomings [Naj25].</p>

<h3>The patients who did arrive</h3>
<p class="small">Where ventilation is available the same syndrome resolves. In reported Indian
intensive care cases, paralysis improved and one patient was extubated on the fourth day of
ventilation; another was weaned after fifteen days and left the ward on the eighteenth
[Icu18].</p>
<p class="small">The same series records a presentation that is worth knowing about on its own
account: combined internal and external ophthalmoplegia can mimic brain death closely enough to
create a diagnostic dilemma, and such patients recover fully on continued supportive care
[Icu18].</p>

<h3>The Sri Lankan picture</h3>
<p class="small">In authenticated Naja naja bites, severe neurotoxicity was uncommon but
developed rapidly when it occurred, consistent with postsynaptic blockade; in one patient the
paralysis worsened to intubation and ventilation within seven hours [Naj25].</p>

<h3>What these cases establish</h3>
<p class="small">That the difference between case seven and the patient extubated on day four
is not a difference in venom, dose or species. It is a difference in the distance to a
ventilator. India records 35,000 to 50,000 snakebite deaths a year [Icu18], and that figure is
a measurement of geography and health infrastructure at least as much as of toxinology.</p>
""")],
}


# --- Extension to thirty ------------------------------------------------
# The composite is carried further down, which finally brings in the Asian
# species whose omission the book has been complaining about. Their arrival
# near the bottom of the murine list is the point.

def _sp(**kw):
    kw.setdefault("extra", [])
    return kw

EXTENSION = [
_sp(rank=0, name="Russell's viper", binomial="Daboia russelii",
    region="South Asia, from Pakistan through India and Sri Lanka to Bangladesh",
    length="1.0 to 1.2 m, to 1.6 m",
    ld50=[("Subcutaneous, saline", "0.20 mg/kg (0.14 to 0.44 reported)", "Wik26"),
          ("Murine, clinical compilation", "0.1 mg/kg", "Ahm08")],
    animal=["A thick-bodied viper with chained brown blotches, found through cultivated "
            "country across South Asia, where it hunts the rodents that follow agriculture. It "
            "hisses loudly and strikes hard, and it is active at the hours farm workers are.",
            "It is one of the Big Four, and on most estimates it kills more people than any "
            "other snake in the world."],
    rep="Absent from the published murine top twenty altogether, and twelfth once the list is "
        "carried to thirty.",
    adjust=("up", ""),
    reason=["This species is the reason the book exists. A clinical compilation gives an "
            "average delivered dose of 63 mg against an estimated human fatal dose of 15 mg, "
            "with an average fatal period of three days [Ahm08]. Published work puts the first "
            "bite at 63 mg with a standard deviation of 7 mg, and each vial of Indian "
            "polyvalent antivenom neutralises 6 mg [Ahm08].",
            "Everything that kills a person here is invisible to the assay. The venom is "
            "procoagulant and nephrotoxic, producing venom-induced consumption coagulopathy, "
            "acute kidney injury and capillary leak over days. Rodents resist the procoagulant "
            "mechanism at realistic doses [Sil22], and a twenty-four-hour endpoint cannot score "
            "a death at seventy-two hours.",
            "A snake that kills on this scale, ranked twelfth of thirty on potency and omitted "
            "entirely from the list as usually published, is the strongest available "
            "demonstration that the ranking is not measuring danger."],
    points=["Average delivered dose 63 mg against an estimated human fatal dose of 15 mg "
            "[Ahm08].",
            "Kills by coagulopathy and renal failure over days, outside the assay's endpoint.",
            "Published murine figures for the species range from 0.14 to 0.44 mg/kg depending "
            "on population and source [Wik26].",
            "On most estimates the leading cause of snakebite death worldwide."]),

_sp(rank=0, name="Saw-scaled viper", binomial="Echis carinatus",
    region="South Asia, the Middle East and Central Asia",
    length="0.4 to 0.6 m",
    ld50=[("Murine, clinical compilation", "6.65 mg/kg", "Ahm08")],
    animal=["A small viper, rarely longer than half a metre, which rubs its coiled flanks "
            "together to make a rasping warning and is responsible for an enormous share of "
            "South Asian snakebite. Its size is the point: it is easy to tread on and easy to "
            "fail to notice.",
            "It is the fourth of the Big Four, and in parts of its range the commonest cause "
            "of envenoming."],
    rep="Twenty-ninth of thirty, and on some figures the least potent venom in this book.",
    adjust=("up", ""),
    reason=["The clinical compilation gives it a murine LD50 of 6.65 mg/kg, an average "
            "delivered dose of 13 to 40 mg, an estimated human fatal dose of 8 mg, and an "
            "average fatal period of forty-one days [Ahm08]. Forty-one days. The assay closes "
            "at one.",
            "That interval is not an artefact. Echis envenoming produces a consumption "
            "coagulopathy that persists for weeks, with recurrent bleeding, and death often "
            "comes from intracranial haemorrhage long after the bite [Gna12]. A case series "
            "found coagulopathy in 71 per cent of victims on the twenty-minute whole blood "
            "clotting test [Gna12].",
            "Twenty-ninth on potency, and among the top few snakes in the world for deaths "
            "caused. No single fact in this book makes the argument more plainly."],
    points=["Average fatal period of forty-one days against a twenty-four-hour assay endpoint "
            "[Ahm08].",
            "Delivered dose of 13 to 40 mg against an estimated human fatal dose of 8 mg "
            "[Ahm08].",
            "Coagulopathy in 71 per cent of a Sri Lankan series of forty-eight, and no deaths "
            "in it at all [Gna12].",
            "Small body size raises exposure: it is trodden on rather than approached."]),

_sp(rank=0, name="Common krait", binomial="Bungarus caeruleus",
    region="South Asia, from Pakistan through India to Bangladesh and Sri Lanka",
    length="0.9 m typical, to 1.75 m",
    ld50=[("Subcutaneous, saline", "0.365 mg/kg", "Wik26k"),
          ("Murine, clinical compilation", "0.09 mg/kg", "Ahm08"),
          ("Intravenous", "0.169 mg/kg", "Wik26k")],
    animal=["A glossy black snake with thin paired white crossbars, highly adapted to rural "
            "settlement, where rodents are abundant [Wik26k]. It is nocturnal and generally "
            "unaggressive, and it eats other snakes.",
            "Its medical importance rests on a behavioural accident: it enters houses at night "
            "and bites sleeping people, who often cannot say that they were bitten at all."],
    rep="Fifteenth once the list reaches thirty, and absent from it as usually published.",
    adjust=("up", ""),
    reason=["The published murine figures for this species disagree by a factor of five, from "
            "0.09 to 0.50 mg/kg subcutaneous depending on the source [Ahm08, Wik26]. That "
            "spread is larger than most of the biological differences the ranking claims to "
            "resolve, and it sits on one of the most medically important snakes alive.",
            "The clinical compilation gives an average delivered dose of 20 mg against an "
            "estimated human fatal dose of 6 mg, with an average fatal period of eighteen "
            "hours [Ahm08]. The mechanism is presynaptic, so antivenom does not reverse "
            "established paralysis and the treatment is ventilation.",
            "The bite is frequently painless and occurs during sleep, so patients present late "
            "with established paralysis, or are found dead and attributed to something else. "
            "No property measured in a mouse encodes a snake that bites you while you are "
            "unconscious."],
    points=["Average delivered dose 20 mg against an estimated fatal dose of 6 mg, fatal "
            "period eighteen hours [Ahm08].",
            "Published subcutaneous figures disagree fivefold across sources [Ahm08, Wik26].",
            "Bites sleeping people indoors at night; the bite is often painless and "
            "unnoticed.",
            "Presynaptic neurotoxicity, so antivenom does not reverse what is established."]),

_sp(rank=0, name="Monocled cobra", binomial="Naja kaouthia",
    region="Eastern India, Bangladesh, Myanmar, Thailand and Indochina",
    length="1.5 to 1.8 m, to 2.3 m",
    ld50=[("Subcutaneous, reported range", "0.28 to 0.34 mg/kg", "Wik26")],
    animal=["A large cobra of the eastern part of the Asian cobra range, named for the single "
            "O-shaped mark on the hood. It is a category one species in the World Health "
            "Organization classification, which is the highest level of medical importance.",
            "It is common in cultivated land and around settlement, and it is frequently kept "
            "and traded, which adds a second population of exposed people to the agricultural "
            "one."],
    rep="Thirteenth once the list reaches thirty.",
    adjust=("up", ""),
    reason=["A Bangladeshi series described seventy identified bites by this species, with "
            "neurotoxic envenoming requiring specific antivenom and assisted ventilation in "
            "cases of respiratory paralysis [Fai17]. A Thai retrospective cohort found "
            "neurological effects and intubation significantly more common after monocled "
            "cobra bites than after spitting cobra bites [Tan23].",
            "Local tissue injury is a major part of the burden and is entirely outside the "
            "assay. Cobra envenoming in Asia and Africa is associated with substantial soft "
            "tissue damage requiring surgical debridement, often leading to prolonged "
            "hospitalisation, scarring and permanent disability [Fai17].",
            "A twenty-four-hour lethality endpoint scores none of that, and amputation is not "
            "a category it has."],
    points=["Seventy identified bites in a single Bangladeshi series, with ventilation needed "
            "for respiratory paralysis [Fai17].",
            "Of nine deaths in 485 Thai monocled cobra cases, five were from wound infection "
            "and sepsis rather than from neurotoxicity [Tan23].",
            "Soft tissue necrosis requiring debridement, with scarring and permanent "
            "disability, none of it scored by a lethality assay [Fai17].",
            "WHO category one, the highest tier of medical importance."]),

_sp(rank=0, name="Malayan krait", binomial="Bungarus candidus",
    region="Mainland Southeast Asia, from Thailand to Java",
    length="1.0 m typical, to 1.5 m",
    ld50=[("Subcutaneous, reported", "0.10 mg/kg", "Wik26")],
    animal=["A black and white banded krait of Southeast Asia, nocturnal and, like its "
            "congeners, inclined to enter dwellings. It is a category one species in Thailand, "
            "where it causes high morbidity and mortality.",
            "Its venom carries both pre- and postsynaptic neurotoxins, and cardiovascular "
            "disturbance has been reported as a clinical feature [Wik26]."],
    rep="Eighth once the list reaches thirty, and the most potent of the Asian kraits on the "
        "figures used here.",
    adjust=("up", ""),
    reason=["The krait pattern applies with full force. Thai series record neurotoxic signs "
            "within eight hours in the large majority of envenomings and mechanical "
            "ventilation in about three quarters, with hypokalaemia in 55 per cent and "
            "hyponatraemia in nearly 18 per cent [Kra24].",
            "The electrolyte disturbances matter more than they look. The hyponatraemia "
            "syndrome described after Bungarus envenoming killed a patient eighteen days after "
            "the bite, by cerebral oedema rather than by paralysis [Hoj10], and five of the "
            "hyponatraemic patients in the Thai data were children [Kra24].",
            "Presynaptic blockade again means antivenom does not undo what has happened, and "
            "the determinant of survival is a ventilator rather than a vial."],
    points=["Neurotoxic signs within eight hours and ventilation in about three quarters of "
            "Thai envenomings [Kra24].",
            "Hypokalaemia in 55 per cent and hyponatraemia in 18 per cent [Kra24].",
            "Both pre- and postsynaptic neurotoxins, with reported cardiovascular effects "
            "[Wik26].",
            "Enters dwellings at night, like the other kraits."]),

_sp(rank=0, name="Cape cobra", binomial="Naja nivea",
    region="Southern Africa: South Africa, Namibia, Botswana and Lesotho",
    length="1.2 to 1.4 m, to 1.8 m",
    ld50=[("Subcutaneous, reported", "0.40 mg/kg", "Wik26")],
    animal=["A slender, highly variable cobra of the South African dry country, ranging from "
            "yellow through copper to almost black. It is among the most dangerous African "
            "cobras and is a frequent cause of serious envenoming in its range.",
            "It raids weaver bird colonies and enters outbuildings after rodents, which brings "
            "it into regular contact with people."],
    rep="Seventeenth once the list reaches thirty.",
    adjust=("up", ""),
    reason=["Its venom is strongly neurotoxic and the envenoming syndrome is rapid descending "
            "paralysis with respiratory failure, in a region where distance to a ventilator is "
            "the usual determining factor. It lacks the extensive local necrosis of the "
            "spitting cobras, so the killing is cleanly neurotoxic.",
            "The African clinical literature is far thinner than the Australian, and that "
            "thinness is a property of the recording rather than of the snake. What exists "
            "describes a species that reliably produces life-threatening envenoming.",
            "The modest murine figure of 0.40 mg/kg places it seventeenth, and nothing in "
            "that number carries the fact that paralysis arrives before the patient reaches "
            "help."],
    points=["Rapid descending paralysis and respiratory failure, without the necrosis of the "
            "spitting cobras.",
            "Among the most dangerous African cobras in its range.",
            "Clinical documentation is sparse compared with Australia, which flatters nothing.",
            "Raids bird colonies and outbuildings, so encounters are domestic."]),

_sp(rank=0, name="Eastern diamondback rattlesnake", binomial="Crotalus adamanteus",
    region="South-eastern United States",
    length="1.2 to 1.8 m, to 2.4 m",
    ld50=[("Subcutaneous, 0.1% BSA", "7.7 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "11.4 mg/kg", "Bro79")],
    animal=["The largest rattlesnake and the heaviest venomous snake in the Americas, of "
            "pine flatwoods and coastal scrub in the south-eastern United States. It was one "
            "of the four non-Australian species Broad and colleagues included in the 1979 "
            "series as a comparator.",
            "Average yields are very large: compilations give around 410 mg with a maximum "
            "recorded figure of 848 mg [Str26]."],
    rep="Thirtieth of thirty. The least potent venom in this book on the murine figure, and "
        "the comparator the 1979 series used to show how potent Australian elapids were.",
    adjust=("up", ""),
    reason=["It was included in 1979 precisely to be the low mark, and it served: at 11.4 "
            "mg/kg it sits below almost every Australian elapid tested [Bro79]. The conclusion "
            "drawn from that comparison, repeated ever since, is that Australian snakes are "
            "the most venomous in the world.",
            "The comparison is sound and the conclusion does not follow. This species kills "
            "people in the United States with a venom two orders of magnitude weaker per "
            "milligram than the inland taipan's, because it delivers hundreds of milligrams "
            "through long fangs into a limb, and because the resulting syndrome is "
            "haemorrhagic and necrotic rather than neurotoxic.",
            "Amputation and permanent disability are common outcomes of serious crotalid "
            "envenoming and are not deaths, so they do not appear in a lethality assay at "
            "all."],
    points=["Average yield about 410 mg, maximum recorded 848 mg [Str26].",
            "Included in the 1979 series as the comparator that made Australian elapids look "
            "extreme [Bro79].",
            "Haemorrhagic and necrotic rather than neurotoxic; tissue loss and amputation are "
            "common and invisible to the assay.",
            "Long, hinged fangs deliver venom deep into muscle, unlike the short fixed fangs "
            "of elapids."]),

_sp(rank=0, name="Red-bellied black snake", binomial="Pseudechis porphyriacus",
    region="Eastern Australia",
    length="1.2 to 1.5 m, to 2.0 m",
    ld50=[("Subcutaneous, 0.1% BSA", "2.53 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "2.52 mg/kg", "Bro79")],
    animal=["A glossy black snake with a red or pink belly, common along watercourses and in "
            "wet country through eastern Australia, and one of the most frequently encountered "
            "large elapids on the continent. It eats frogs above all.",
            "It is placid by Australian standards and bites reluctantly, which is the main "
            "reason it does not kill people."],
    rep="Twenty-eighth of thirty.",
    adjust=("up", ""),
    reason=["Envenoming is common, deaths are almost unknown, and the syndrome is myotoxicity "
            "with anticoagulant rather than procoagulant coagulopathy. Patients develop muscle "
            "pain and raised creatine kinase, and recover over days to weeks [Pim16].",
            "It is grouped with the black snakes for antivenom and shares the mulga snake's "
            "profile at smaller scale. The myotoxic mechanism develops over days that a "
            "twenty-four-hour endpoint does not have, so the murine figure understates the "
            "morbidity even though it broadly captures the mortality.",
            "A modest promotion on morbidity, not on lethality. This is a species where the "
            "assay and the clinic roughly agree about death and disagree completely about how "
            "ill the patient will be."],
    points=["Myotoxicity and anticoagulant coagulopathy rather than the consumption "
            "coagulopathy of the brown and tiger snakes.",
            "Frequently encountered and frequently bites, yet deaths are almost unknown.",
            "Recovery over days to weeks, outside the assay's endpoint.",
            "Frog-dominated diet, in a venom tested against mammals."]),

_sp(rank=0, name="Collett's snake", binomial="Pseudechis colletti",
    region="Central Queensland, Australia",
    length="1.5 to 1.8 m, to 2.1 m",
    ld50=[("Subcutaneous, saline", "2.38 mg/kg", "Bro79"),
              ("Subcutaneous, 0.1% BSA", "not determined", "Bro79")],
    animal=["A handsome black snake banded with cream and salmon, restricted to the black soil "
            "downs of central Queensland and uncommon in collections of wild bite data because "
            "few people live in its range.",
            "Most recorded envenomings are in keepers rather than in the field."],
    rep="Twenty-sixth of thirty.",
    adjust=("hold", ""),
    reason=["Another member of the black snake group, with the familiar myotoxic and "
            "anticoagulant profile and the same antivenom [Pim16]. Severe rhabdomyolysis has "
            "been recorded in captive-keeper bites.",
            "The clinical record is small because the range is small and thinly populated, "
            "which is the same structural reason the island tiger snakes and the Central "
            "Ranges taipan have empty records. An absence of cases from an absence of people "
            "is not evidence about venom.",
            "The entry holds its position because there is nothing to move it on in either "
            "direction."],
    points=["Myotoxic and anticoagulant, in the black snake antivenom group [Pim16].",
            "Restricted to the black soil downs of central Queensland.",
            "Most documented envenomings are in keepers rather than in the field.",
            "Severe rhabdomyolysis recorded, with recovery over weeks."]),

_sp(rank=0, name="Spotted black snake", binomial="Pseudechis guttatus",
    region="Northern New South Wales and southern Queensland",
    length="1.2 to 1.5 m",
    ld50=[("Subcutaneous, 0.1% BSA", "1.53 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "2.13 mg/kg", "Bro79")],
    animal=["A black or grey snake, sometimes flecked with cream, of the inland slopes and "
            "plains of northern New South Wales and southern Queensland. It is the least known "
            "of the black snakes in this book.",
            "It is a capable biter when cornered and is managed with black snake antivenom."],
    rep="Twenty-fourth of thirty.",
    adjust=("hold", ""),
    reason=["The black snake pattern again: myotoxicity, anticoagulant coagulopathy, no "
            "procoagulant consumption, and a clinical literature that amounts to very "
            "little.",
            "It appears in this book because it appears in the 1979 series, and it appears in "
            "the 1979 series because venom was available from it. That is the whole of the "
            "reason it ranks twenty-fourth in the world and the saw-scaled viper ranks "
            "twenty-ninth.",
            "No evidence supports moving it, and saying so is better than inventing a "
            "direction."],
    points=["Myotoxic and anticoagulant, like the rest of the Pseudechis group.",
            "Clinical literature is very thin; no attributed deaths.",
            "Present on the list because venom was available to a Melbourne laboratory in "
            "1979 [Bro79].",
            "Managed with black snake antivenom."]),

_sp(rank=0, name="Banded krait", binomial="Bungarus fasciatus",
    region="South and Southeast Asia, from India to Indonesia",
    length="1.8 m typical, to 2.1 m",
    ld50=[("Subcutaneous, reported", "2.40 mg/kg", "Wik26")],
    animal=["A large, unmistakable krait in broad black and yellow bands encircling the body, "
            "with a ridged spine and a blunt tail [Wik26b]. It is the largest krait and the "
            "least potent of them on murine figures.",
            "It is markedly timid, often refusing to bite even when handled roughly, and is "
            "largely nocturnal."],
    rep="Twenty-seventh of thirty, and the least potent krait in this book.",
    adjust=("up", ""),
    reason=["Its murine toxicity is lower than that of many other kraits, and its venom yield "
            "is the highest of the genus because of its size [Wik26b]. That is the trade the "
            "whole ranking fails to represent: potency per milligram down, milligrams "
            "available up.",
            "The venom carries both pre- and postsynaptic neurotoxins [Wik26b], so the "
            "presynaptic reversibility problem applies here as in the other kraits, and the "
            "Myanmar series that documented Bungarus envenoming covered this species alongside "
            "the many-banded krait [Myn97].",
            "The promotion is modest, because the timidity is real and bites are correspondingly "
            "uncommon. Yield without encounter is not danger."],
    points=["Highest venom yield of any krait, because it is the largest [Wik26b].",
            "Both pre- and postsynaptic neurotoxins [Wik26b].",
            "Markedly reluctant to bite, which suppresses the clinical burden.",
            "Covered alongside the many-banded krait in the Myanmar series [Myn97]."]),
]


# --- Case records for the extension species -----------------------------

def _c(kicker, title, standfirst, body):
    return dict(kicker=kicker, title=title, standfirst=standfirst, body=body)

CASES.update({
"Russell's viper": _c(
 "Russell's viper &middot; case record",
 "The snake that kills the most people",
 "No enumerable list is possible. The record here is epidemiological, and it is the largest "
 "in this book by orders of magnitude.",
 """
<h3>Why there is no list</h3>
<p class="small">Every other species in this chapter can be approached through named cases
because the cases are few enough to name. This one cannot. The deaths run to thousands a year
across South Asia, most of them in agricultural districts, many of them never reaching a
hospital and so never reaching a series.</p>
<p class="small">That asymmetry is itself the finding. The Australian elapids that dominate the
murine ranking are documented case by case because each one is rare; the snake that kills the
most people is documented statistically because each one is not. The ranking rewards the
species with the better paperwork.</p>

<h3>What the clinical literature gives instead</h3>
<p class="small">A compilation of emergency management figures gives an average delivered dose
of 63 mg with a standard deviation of 7 mg for the first bite, an estimated human fatal dose of
15 mg, and an average fatal period of three days [Ahm08]. Each vial of Indian polyvalent
antivenom neutralises 6 mg of this venom [Ahm08], so a typical bite requires upwards of ten
vials before any margin is allowed.</p>
<p class="small">Those three numbers do what no list of named patients could. A bite carries
roughly four lethal doses; the death arrives at three days; and the quantity of antivenom
needed to stop it is large enough that supply, not pharmacology, is often the binding
constraint.</p>

<h3>The syndrome</h3>
<p class="small">Venom-induced consumption coagulopathy, acute kidney injury, capillary leak
and, in a proportion of survivors, hypopituitarism from pituitary infarction months later. The
last of these is a permanent endocrine disability caused by a snakebite, and there is no cell
in a lethality table where it could be entered.</p>
<p class="small">The three-day fatal period is the mechanical reason the murine assay cannot
see this species properly. A twenty-four-hour endpoint closes two days before the modal
death.</p>
"""),

"Saw-scaled viper": _c(
 "Saw-scaled viper &middot; case record",
 "Forty-one days",
 "The longest average fatal period of any snake in this book, attached to the lowest venom "
 "potency in it.",
 """
<h3>The interval</h3>
<p class="small">The emergency management compilation gives this species a murine LD50 of 6.65
mg/kg, an average delivered dose of 13 to 40 mg, an estimated human fatal dose of 8 mg, and an
average fatal period of forty-one days [Ahm08].</p>
<p class="small">Forty-one days is not a rounding of three. It is a different kind of death.
The patient does not die of the bite so much as of a coagulopathy the bite started and that has
not stopped, weeks after discharge would otherwise have been considered.</p>

<h3>The same species, two different snakes</h3>
<p class="small">An authenticated series of forty-eight saw-scaled viper bites from the
Northern Province of Sri Lanka found incoagulable blood on the twenty-minute whole blood
clotting test in thirty-four patients, or 71 per cent. There were no deaths at all [Gna12].</p>
<p class="small">The authors set that against the mortality recorded in West Africa and parts
of India and concluded that the Sri Lankan population may not be the same highly venomous
subspecies, calling for genetic, morphological and venom studies to settle it [Gna12].</p>
<p class="small">This is the sharpest problem in the book for a global ranking. A single LD50
figure is published against the name <i>Echis carinatus</i>, and the clinicians who treat
<i>Echis carinatus</i> cannot agree that they are treating the same animal. Whatever number is
printed beside that name, it is true of at most one of the populations it covers.</p>

<h3>The arithmetic, inverted</h3>
<p class="small">Scaling the murine figure to seventy kilograms gives a notional human dose of
466 mg, which is more than ten times the largest delivered dose on record for the species. Read
naively, that says the saw-scaled viper cannot kill a person. It is among the leading causes of
snakebite death on earth.</p>
<p class="small">No other entry in this book falsifies the scaling argument so completely, and
it does so using the same two published numbers the scaling argument itself relies on.</p>
"""),

"Common krait": _c(
 "Common krait &middot; case record",
 "Bitten while asleep",
 "A species whose principal clinical problem is that the patient does not know a bite has "
 "happened.",
 """
<h3>The presentation</h3>
<p class="small">The characteristic common krait case is a person who goes to bed well and
wakes in the small hours with abdominal pain, or who is found in the morning unable to move or
speak. Fang marks are often absent or unremarkable, there is frequently no local pain and no
swelling, and the history of a bite may be entirely absent.</p>
<p class="small">Patients have been admitted and investigated for unexplained paralysis, and
the diagnosis made only when ptosis and ophthalmoplegia were recognised as neurotoxic.</p>

<h3>The numbers</h3>
<p class="small">The emergency compilation gives an average delivered dose of 20 mg against an
estimated human fatal dose of 6 mg, with an average fatal period of eighteen hours [Ahm08]. A
bite therefore carries about three lethal doses, and the interval is long enough that almost
every death is in principle preventable and short enough that a night of unrecognised
envenoming can consume it.</p>
<p class="small">The published murine figures for the species range from 0.09 to 0.50 mg/kg
subcutaneous depending on which source is consulted [Ahm08, Wik26]. A fivefold disagreement on
one of the most medically important snakes alive is not a detail; it is a statement about how
much the ranking's inputs can be trusted.</p>

<h3>Why antivenom is not the answer</h3>
<p class="small">The neurotoxicity is presynaptic. Once the terminal is damaged, antivenom
cannot restore it, and recovery waits on the regeneration of nerve terminals over days to
weeks. Survival is determined by whether the patient reaches mechanical ventilation, which in
rural South Asia is a question about transport rather than about pharmacology.</p>
"""),

"Monocled cobra": _c(
 "Monocled cobra &middot; case record",
 "Seventy bites, and the limbs that did not recover",
 "A series in which the deaths were preventable by ventilation and the lasting harm was tissue "
 "loss.",
 """
<h3>The series</h3>
<p class="small">A Bangladeshi study described seventy bites identified to this species by the
dead snake or by venom antigen in the patient's serum. Fifty-eight patients experienced severe
neurotoxicity. Local blistering and necrosis appeared in nineteen, twelve of whom required
debridement, and antivenom did not influence it [Fai17]. Thirty-seven had first consulted
traditional healers, most of whom made incisions around the bite [Fai17].</p>
<p class="small">A Thai retrospective cohort of cobra envenoming covering 485 monocled cobra
patients found neurological effects and intubation significantly more common after monocled
cobra bites than after spitting cobra bites [Tan23].</p>

<h3>How the deaths actually happened</h3>
<p class="small">Nine patients in the Thai cohort died, an overall mortality of 1.7 per cent,
and all nine had been bitten by monocled cobras. The recorded causes were severe wound
infection with sepsis in five, respiratory failure with hypoxia in three, and a
ventilator-related complication in one. Four of the nine had been diagnosed with necrotising
fasciitis, and three had received no antivenom [Tan23].</p>
<p class="small">Five of nine deaths were septic rather than toxic. Those patients were killed
by the wound the venom made, not by the venom's action on nerve or muscle. A lethality assay
measures the second and has no way of representing the first, and no refinement of the assay
could give it one, because the variable it would need to measure is the bacterial flora of the
patient's environment and the surgical care available to them.</p>

<h3>What the assay does not score</h3>
<p class="small">Soft tissue injury is a major component of cobra envenoming in both Asia and
Africa, frequently requiring surgical debridement and often leading to prolonged
hospitalisation, extensive scarring and permanent disability [Fai17].</p>
<p class="small">A patient who keeps their life and loses their hand is a cured mouse. There is
no column for them in a table of lethal doses, and no adjustment to the ranking can create one,
because the quantity being ranked is death and the injury in question is not death.</p>

<h3>The reading</h3>
<p class="small">Seventh of thirty on murine potency, and a WHO category one species across a
densely populated range. The promotion here is driven by exposure and by the proportion of
survivors left disabled, neither of which the assay measures.</p>
"""),

"Malayan krait": _c(
 "Malayan krait &middot; case record",
 "Ventilated, and low on sodium",
 "Thai series give unusually complete figures, and they describe a syndrome with two separate "
 "fatal routes.",
 """
<h3>The Thai data</h3>
<p class="small">Series of Malayan krait envenoming record neurotoxic signs developing within
eight hours in the large majority of cases and mechanical ventilation required in about three
quarters, with hypokalaemia in 55 per cent and hyponatraemia in nearly 18 per cent of patients
[Kra24]. Five of the hyponatraemic patients were children [Kra24].</p>

<h3>The second route</h3>
<p class="small">The hyponatraemia is not incidental. A case following Bungarus envenoming
described a patient who survived the paralysis and died eighteen days after the bite from
cerebral oedema secondary to profound hyponatraemia [Hoj10].</p>
<p class="small">That death is invisible to every element of the ranking. It occurred more than
two weeks after the bite, by an electrolyte mechanism rather than by neuromuscular blockade, in
a patient whose respiratory failure had already been successfully managed.</p>

<h3>The reading</h3>
<p class="small">Eighth on murine potency and eighth after adjustment, which looks like
agreement and is not. The murine figure happens to land near the right place for the wrong
reason: it measures a paralytic dose, and what determines the outcome here is access to a
ventilator for several days and attention to sodium for several weeks.</p>
"""),

"Cape cobra": _c(
 "Cape cobra &middot; case record",
 "A thin record, and what that is worth",
 "A species that reliably produces life-threatening envenoming, and a literature too sparse to "
 "count it.",
 """
<h3>What exists</h3>
<p class="small">The Cape cobra is regarded as among the most dangerous African cobras, with a
strongly neurotoxic venom producing descending paralysis and respiratory failure. Unlike the
spitting cobras, it does not typically cause extensive local necrosis, so the clinical picture
is cleanly neurotoxic.</p>
<p class="small">Beyond that, the published clinical record is thin. There is no African
equivalent of the Australian Snakebite Project, no national registry of identified bites, and
no series of the kind that lets the taipan or the tiger snake be discussed patient by
patient.</p>

<h3>What the thinness means</h3>
<p class="small">It means the entry cannot be bracketed, and it is listed at the lowest
confidence in the ledger for that reason. It does not mean the species is less dangerous than
one with a fuller record.</p>
<p class="small">This is worth stating plainly because the opposite inference is the one the
ranking invites. Australian elapids dominate the published list partly because Australian
venoms were systematically milked and assayed by a Melbourne laboratory in the 1970s, and
partly because Australia then documented its bites better than anywhere else. Both are facts
about research infrastructure. Neither is a fact about snakes.</p>
"""),

"Eastern diamondback rattlesnake": _c(
 "Eastern diamondback rattlesnake &middot; case record",
 "The comparator, and what it cost",
 "Included in 1979 to show how potent Australian elapids were. It kills people anyway.",
 """
<h3>The role it was given</h3>
<p class="small">Broad, Sutherland and Coulter tested this species alongside the Australian
elapids in 1979 and returned 11.4 mg/kg subcutaneous [Bro79], the weakest figure in the series
and the weakest in this book. The comparison was presented as evidence that Australian snakes
are the most venomous in the world, and it has been repeated in that form ever since.</p>

<h3>What it does to people</h3>
<p class="small">Average yields are around 410 mg, with a maximum recorded figure of 848 mg
[Str26]. The fangs are long and hinged and deliver venom deep into muscle rather than into the
subcutaneous plane. The syndrome is haemorrhagic and necrotic: swelling that can compromise a
whole limb, coagulopathy, hypotension, and tissue loss that frequently ends in debridement or
amputation.</p>
<p class="small">Deaths in the United States are now uncommon because antivenom and intensive
care are generally available within hours. Disability is not uncommon, and it is not scored
anywhere.</p>

<h3>The reading</h3>
<p class="small">Thirtieth of thirty on potency, and sixteenth once the question is what
happens to a person. The gap between those two numbers is made of three things the assay does
not weigh: delivered dose, depth of delivery, and whether the harm is death or the permanent
loss of a limb.</p>
"""),

"Red-bellied black snake": _c(
 "Red-bellied black snake &middot; case record",
 "Many bites, almost no deaths",
 "One of the most frequently encountered large elapids in Australia, and one of the least "
 "lethal.",
 """
<h3>The record</h3>
<p class="small">Bites are common in eastern Australia and deaths are almost unknown; the
species is generally reluctant to bite and often delivers little venom when it does. Envenomed
patients develop local pain and swelling, systemic symptoms, myotoxicity with raised creatine
kinase, and an anticoagulant rather than procoagulant coagulopathy [Pim16].</p>
<p class="small">Recovery typically takes days to weeks. Admissions are common, prolonged
disability is not.</p>

<h3>What the figures do and do not get right</h3>
<p class="small">At 2.52 mg/kg this is the twenty-eighth most potent venom in the book, and the
mortality record broadly agrees: this is not a snake that kills Australians. That is the only
entry in this chapter where the assay and the clinic reach the same conclusion about death.</p>
<p class="small">They disagree completely about illness. The myotoxic syndrome develops over
days that the assay does not have, and the number of people made significantly unwell by this
species each year is larger than for most snakes ranked above it.</p>
"""),

"Collett's snake": _c(
 "Collett's snake &middot; case record",
 "A small range, and an empty page",
 "Almost no field bites, because almost nobody lives there.",
 """
<h3>The record</h3>
<p class="small">Documented envenomings are few and are mostly in keepers rather than in the
field. Severe rhabdomyolysis has been recorded, consistent with the black snake group
generally, and managed with black snake antivenom [Pim16]. No deaths are attributed to the
species.</p>

<h3>Why the page is empty</h3>
<p class="small">The species is restricted to the black soil downs of central Queensland, a
region with very few people in it. An absence of recorded bites from a place with no one to
bite is not evidence about the venom, and it is the same structural emptiness that the island
tiger snakes and the Central Ranges taipan display.</p>
<p class="small">The ledger therefore lists this entry at no confidence, and the adjusted
ranking leaves it where the murine figure put it. Declining to move an entry is sometimes the
only honest thing available.</p>
"""),

"Spotted black snake": _c(
 "Spotted black snake &middot; case record",
 "On the list because the venom reached Melbourne",
 "The clearest single illustration of how species enter a world ranking.",
 """
<h3>The record</h3>
<p class="small">Very little clinical literature exists for this species. Envenoming follows
the black snake pattern of myotoxicity and anticoagulant coagulopathy, and black snake
antivenom is used. No deaths are attributed to it.</p>

<h3>How it got here</h3>
<p class="small">It appears in this book because it appears in the 1979 Melbourne series
[Bro79], and it appears in that series because venom from it was obtainable in Australia at the
time. That is the entire chain of causation between this animal and its position as the
twenty-fourth most venomous snake in the world.</p>
<p class="small">The saw-scaled viper, which kills thousands of people a year, is
twenty-ninth. The common krait is fifteenth. Russell's viper does not appear on the published
list at all. What separates them from the spotted black snake is not biology; it is which
laboratory had which venom in which decade.</p>
"""),

"Banded krait": _c(
 "Banded krait &middot; case record",
 "The biggest krait, and the one least likely to bite you",
 "Highest yield in the genus, lowest potency in it, and a temperament that cancels both.",
 """
<h3>The record</h3>
<p class="small">The banded krait is the largest member of its genus and has correspondingly
the highest venom yield, while its murine toxicity is lower than that of several other kraits
[Wik26b]. Its venom carries both pre- and postsynaptic neurotoxins [Wik26b].</p>
<p class="small">Bites are uncommon. The species is markedly reluctant to bite, often declining
to do so even when handled roughly, and it is nocturnal and retiring. The Myanmar series
documenting krait envenoming covered this species alongside the many-banded krait [Myn97].</p>

<h3>What it demonstrates</h3>
<p class="small">Three variables pull in three directions here. Potency per milligram is low,
milligrams available are high, and willingness to deliver them is very low. The published
ranking reads only the first, and arrives at twenty-seventh of thirty.</p>
<p class="small">The adjusted position moves it up modestly, on the strength of the neurotoxic
mechanism and the yield, and no further, because the temperament is real and the bites are
genuinely rare. Danger is a product of the three, and the ranking is a measurement of one.</p>
"""),
})


# --- The Central Ranges taipan, folded into the inland taipan's entry ----
# Oxyuranus temporalis no longer holds a place of its own. Its content moves
# here, onto the congener it was only ever held in place by.

_IT = CASES["Inland taipan"]
_IT["body"] = _IT["body"].rstrip() + """

<h3>The third taipan</h3>
<p class="small">A third species, the Central Ranges taipan <i>Oxyuranus temporalis</i>, was
described in 2007 from the country where the Northern Territory, South Australia and Western
Australia meet, on the basis of a very small number of specimens. A venom sample returned 0.075
mg/kg subcutaneous [Wik26], which placed it among the ten most venomous snakes in the world on
every list that has since reproduced the figure.</p>
<p class="small">No human envenoming by that species has ever been documented. Not a severe
case, not a mild one, not a dry bite. The entire basis for its ranking is one laboratory
measurement on venom from a handful of animals in a region almost nobody lives in.</p>
<p class="small">It is carried here rather than given a page of its own because everything that
could be said in its defence is a statement about its congeners: the two better-studied taipans
both carry group C prothrombin activators and presynaptic phospholipase complexes, and both
mechanisms translate to human physiology without the discount that applies to short-chain
alpha-neurotoxins [Isb10, Sil18]. That is a reasonable inference and it is not a clinical
record. A list that cannot distinguish between the two will keep producing entries like this
one.</p>
"""


# --- Filling three case records that otherwise ran short ----------------

CASES["Cape cobra"]["body"] += """
<h3>What is known, and how it is known</h3>
<p class="small">Southern Africa has no Australian Snakebite Project. Australia funds a
prospective national study that enrols envenomed patients, confirms the species by venom
assay, and publishes the outcomes; the result is that an Australian elapid bite is a
documented event with a serum venom concentration attached to it. A Cape cobra bite in
Namibia is, for research purposes, usually nothing at all.</p>
<p class="small">The consequence runs through this whole book. The twenty Australian entries
can be argued over patient by patient because Australia counted them. The African and Asian
entries, which between them account for almost all of the world's snakebite deaths, are argued
over in aggregate because nobody counted them the same way.</p>

<h3>Why that matters for a ranking</h3>
<p class="small">A ranking assembled from murine assays looks objective because every entry is
a number from the same kind of experiment. It is not. Which species got assayed at all depends
on which laboratories had venom, and the laboratory that produced the figures underpinning the
modern list was in Melbourne [Bro79].</p>
<p class="small">So the list over-represents Australian elapids twice: once because their venoms
were available to be measured, and again because their bites were documented well enough to
defend their positions. Neither mechanism has anything to do with how dangerous a snake is to
the person standing in front of it.</p>
"""

CASES["Spotted black snake"]["body"] += """
<h3>What the 1979 series actually was</h3>
<p class="small">Broad, Sutherland and Coulter measured the subcutaneous lethality of the
venoms available to them, in mice, under standardised conditions. As a piece of comparative
pharmacology it was careful work and it remains useful. It was never a survey of the world's
snakes, and it did not claim to be.</p>
<p class="small">What happened afterwards was that the table was lifted out of its paper,
sorted by potency, and republished as a ranking of the most venomous snakes on earth. Species
that were not in the original series could not appear in the derived list, and most of the
species that kill people were not in the original series.</p>

<h3>The shape of the error</h3>
<p class="small">An absence in the source became a zero in the ranking, and a zero in the
ranking became an absence from public understanding. Russell's viper, which on most estimates
kills more people than any other snake, is missing from the published top twenty entirely. The
spotted black snake, which has killed nobody, is on it.</p>
<p class="small">That is not a disagreement about toxicology. Both figures are probably correct
as measurements. It is a disagreement about what the measurements were ever capable of
meaning, and it is the reason this book carries the list to thirty rather than stopping where
the familiar version stops.</p>
"""

CASES["Black-banded sea krait"]["body"] += """
<h3>Handled, and not bitten</h3>
<p class="small">Sea kraits are among the most frequently handled venomous snakes in the
world. They come ashore to digest, rest and breed, they are collected in numbers in parts of
Southeast Asia, and fishermen routinely pick them out of nets by hand. On any reading of
venom potency, this should produce a steady supply of envenomed people.</p>
<p class="small">It does not. Bites are rare and serious envenoming rarer still, because the
animal is extremely reluctant to bite, its gape is small, and its fangs are short and fixed
at the front of a mouth adapted to seizing eels in crevices rather than defending itself
against primates.</p>

<h3>The variable the ranking cannot hold</h3>
<p class="small">Potency per milligram is the only term in the published ranking. Danger to a
person is a product of at least four: how potent the venom is, how much is delivered, how
often the animal bites, and whether the mechanism translates to human physiology at all.</p>
<p class="small">This species scores extremely high on the first and close to zero on the
third. The product is small, and the ledger moves it to twenty-eighth accordingly. A table
with one column cannot express a product of four terms, and no amount of care in measuring
that one column will fix it.</p>
"""

CASES["Spotted black snake"]["body"] += """
<p class="small">It is worth being precise about what is and is not being claimed here. The
spotted black snake is a genuinely venomous animal, its bite warrants antivenom and medical
assessment, and nobody should take the thinness of its clinical record as a reason to handle
one. The objection is to the inference, not to the snake: a position on a global list of
danger is a claim about people, and no claim about people has been tested here.</p>
"""


# --- The eastern brown, corrected ---------------------------------------
# The book had this species at eleventh on the reasoning that most of its bites
# deliver little venom. The Australian Snakebite Project figures say otherwise,
# and the correction moves it to fourth.

CASES["Eastern brown snake"]["body"] += """
<h3>The dry bite argument, and why it fails</h3>
<p class="small">The eastern brown is routinely defended on the grounds that it is a small
snake with short fangs and a small venom gland, that it bites defensively and badly, and that
most of its bites therefore deliver little or nothing. The first three are true. The
conclusion does not follow.</p>
<p class="small">Of 149 definite brown snake bites recruited to the Australian Snakebite
Project between 2004 and 2012, systemic envenoming occurred in 136, or 88 per cent; only
thirteen patients were not envenomed [Asp14]. Severe envenoming &mdash; collapse, hypotension,
seizure, cardiac arrest, major haemorrhage, thrombotic microangiopathy or death &mdash;
occurred in 51 patients, or 38 per cent [Asp14].</p>
<p class="small">That figure needs its denominator stated, because this book used it for a
while without one. A definite bite is one confirmed to species by an expert or by venom assay,
and a bite with venom in the blood is by construction a bite that delivered venom. Counted the
other way, across 4,416 Australian hospitalisations coded as contact with a brown snake, 2,008
showed envenoming: about 45 per cent [Avi25].</p>
<p class="small">The truth is bracketed rather than settled. Somewhere between two and nine of
every ten brown snake bites envenom the patient. Even the low end is not the behaviour of a
snake that usually misses, and the dry-bite defence does not survive either figure &mdash; but
88 per cent on its own overstates it.

<h3>The hour that decides it</h3>
<p class="small">Of 1,259 envenomed people recruited to the project between 2005 and 2020, 157
collapsed within twenty-four hours of the bite. Brown snakes accounted for 103 of those
collapses, or 66 per cent, and more than a quarter of all brown snake envenomings were
followed by collapse &mdash; a larger proportion than for either tiger snake or taipan
envenoming [Asp31].</p>
<p class="small">Collapse almost always occurred within sixty minutes of the bite and was
accompanied by venom-induced consumption coagulopathy in every case tested [Asp31]. Of those
who died after collapsing, thirteen of twenty-one had already collapsed before reaching
hospital, against six of twenty-one among the survivors [Asp31].</p>
<p class="small">That last comparison is the whole of the jars argument for this species. The
thing most likely to kill you happens in the first hour, before any hospital is involved, and
the treated figure of well under one per cent is earned by people who were still alive when
the ambulance arrived. Remove the ambulance, which is what a jar does, and the number that
matters is the collapse rate, not the mortality rate.</p>

<h3>What the survivors keep</h3>
<p class="small">Thrombotic microangiopathy, which appears in the severe group, damages
kidneys, and a proportion of those patients require dialysis. Counting permanent harm as well
as death, this species carries more of it than its position on any potency list would
suggest.</p>
"""

# The old sixth arrow point understated the envenoming rate; replace it.
for _s in NEW_ENTRIES:
    pass

CASES["Eastern brown snake"]["body"] += """
<h3>Seventeenth, and why</h3>
<p class="small">On the derived figures this species delivers about one human lethal dose in a
wet bite: roughly 1 mg of venom against a human lethal dose of roughly 1 mg [Asp14]. That is a
coin toss, and it places the eastern brown in the middle of the thirty rather than near the
top, below several snakes that have never killed an Australian.</p>
<p class="small">The reconciliation is that everything which makes this animal the leading
cause of snakebite death in Australia is removed by the question. It is common, it lives where
people live, it envenoms 88 per cent of those it bites, and a quarter of those collapse within
the hour [Asp14, Asp31]. Hold encounter rate at one and assume the bite is wet, and all four
of those advantages vanish, leaving only the dose.</p>
<p class="small">Two cautions belong with that number rather than buried in a method chapter.
The first is that this species anchors the correction factor for group C procoagulant venoms,
so its ratio of almost exactly one is partly an artefact of the calibration rather than an
independent result. The second is that a catalytic prothrombin activator does not obey a dose
threshold in the way the model assumes: the enzyme is not consumed as it works, so a quantity
below a nominal lethal dose can still strip the circulation of fibrinogen. For this one
species, the arithmetic is probably too kind.</p>
"""

