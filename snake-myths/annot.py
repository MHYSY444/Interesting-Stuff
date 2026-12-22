#!/usr/bin/env python3
"""Per-species annotations for the standard list.

A paragraph each, set full width under the entry, saying what the murine
position captures, what it misses, and why the species moves once delivered
dose and human mechanism are admitted. Keyed by species name.
"""

ANNOT = {
"Inland taipan":
 "The one entry the published list and this one agree about, and the agreement is partly luck. The murine figure is the lowest ever recorded for any snake, and correcting it for mechanism makes it lower still: a group C prothrombin activator converts human prothrombin without needing the patient's factor V, and rodents resist that mechanism at realistic doses [Sil22], so the assay understates what this venom does to a person rather than overstating it. Against a derived human lethal dose near half a milligram, a wet bite of about fourteen carries roughly thirty lethal doses. What the murine position cannot tell you is that the species has never killed anybody, because almost nobody meets one. That is a fact about the Channel Country, not about the venom.",

"Dubois' sea snake":
 'Second most venomous snake in the world on every published list, and the position rests on a single number with nothing behind it. No human envenoming by this species has ever been documented, so the clinical column is empty and will probably stay empty. What moves it down fourteen places is not doubt about the potency but the delivery: sea snakes have short fixed fangs, a small gape and small venom glands, and the nearest measured figure for a congener is about one milligram per bite [Tan15]. A venom needing under a milligram to kill, delivered in quantities under a milligram, produces a bite near the threshold rather than far above it. That is exactly the distinction a potency ranking is built to conceal.',

"Eastern brown snake":
 "The most uncomfortable row in the table, and the place where this book's method is least convincing. Third on potency, the leading cause of snakebite death in Australia, systemic envenoming in 88 per cent of definite bites and 45 per cent of all coded hospitalisations [Avi25], and collapse within the hour in more than a quarter of those envenomed [Asp14, Asp31]. It still falls fourteen places, because a wet bite delivers around a milligram against a human lethal dose of around a milligram. Two cautions belong on the row rather than in a footnote. This species anchors the correction factor for its own mechanism, so a ratio of one is partly circular. And a catalytic prothrombin activator is not consumed as it works, so a dose below a nominal threshold can still strip the circulation of fibrinogen. The derived figure is probably too kind here.",

"Yellow-bellied sea snake":
 'The most widely distributed snake on earth, wholly pelagic, and almost never recorded biting anybody. The murine figure is genuinely high and the venom is myotoxic as well as neurotoxic, which in a person would mean muscle breakdown and kidney injury rather than a clean paralysis. The fall is entirely an argument about delivery: a small snake with a small gape, hunting fish in open ocean, has neither the apparatus nor the occasion to inject much into a mammal. With no documented human envenoming anywhere, the row is inference from beginning to end, and it is marked at no confidence for that reason.',

"Peron's sea snake":
 "Fifth in the world on potency and essentially absent from the medical literature. Everything said of the other sea snakes applies: a potent, myotoxic venom in an animal that delivers a fraction of a milligram through short fangs. The drop of seventeen places is the largest anywhere in the published top ten, and it is made entirely of venom that never arrives. It is worth being plain that this is inference rather than evidence. If somebody published a series of Peron's sea snake envenomings tomorrow, this is the first row that would move.",

"Many-banded krait":
 "One of the few places where finding a sourced yield figure changed the answer sharply. The venom is presynaptic and the blockade it produces is not reversed by antivenom, so untreated mortality is high and the treatment is a ventilator rather than a vial. But the mean quantity extracted by milking is about 4.4 mg, roughly a fifth of the common krait's [Wik26m], so a wet bite carries about one lethal dose rather than the three its potency alone implies. This species kills people. It does so with very little venom, and the margin is a good deal thinner than sixth place suggests.",

"Coastal taipan":
 'The clearest case in the table of the published list understating a snake. Seventh on potency, but with a mean milking yield of 120 mg [She93] and a venom carrying a group C prothrombin activator, a presynaptic phospholipase complex and a myotoxin at the same time. Before antivenom arrived in 1955, a properly envenomed bite was very close to uniformly fatal, which is the strongest untreated-mortality evidence this book has for any species. About forty milligrams delivered against a derived human lethal dose under two gives roughly twenty lethal doses in a single bite.',

"Malayan krait":
 "Holds roughly its position, and for once the murine figure and the clinical picture point the same way. Thai series record neurotoxic signs within eight hours in most envenomings and mechanical ventilation in about three quarters of them, with hypokalaemia in 55 per cent [Kra24]. The yield is larger than the many-banded krait's, which is what separates two species with nearly identical murine figures. A second fatal route sits outside the assay entirely: the hyponatraemia described after Bungarus envenoming killed a patient eighteen days after the bite, by cerebral oedema rather than by paralysis [Hoj10].",

"Black-banded sea krait":
 'Ninth in the world on potency, and handled routinely by fishermen who pull them out of nets by hand without consequence. The venom is potent. The animal has a small gape, short fixed fangs, and a mouth adapted to seizing eels in crevices rather than to defending itself against primates. Even granting a wet bite by construction, the quantity delivered is a fraction of a milligram. A fifteen-place fall is what happens when a ranking that measures only milligram-for-milligram toxicity meets an animal that cannot deliver milligrams.',

"Beaked sea snake":
 'The sea snake that actually kills people, and the only one here with both a measured yield and a published human lethal dose. Induced-biting experiments give 6.1 plus or minus 3.7 mg per bite [Tan15], and the human lethal dose has been put at 1.5 mg [Wik26h], with an older estimate of 3.5 mg surviving from the 1900s. It holds its position almost exactly, which is the point: where real human data exist, the murine ranking turns out to be roughly right. It causes the large majority of sea snake deaths, and the reason is yield and temperament rather than potency. Several species ranked above it are more toxic and harmless in practice.',

"Tiger snakes":
 'The only species of the thirty to hold its exact position, and nothing about that was engineered. The murine figure sits in the middle of the list, the yield is a middling 35 mg [Sut01], and the venom is procoagulant, presynaptic and myotoxic without being outstanding at any of the three. It was the snake that prompted the first Australian antivenom programme, so the pre-antivenom mortality was high enough to justify a national effort. Where the murine position does mislead is in what it conceals: the four forms grouped here have published figures ranging over nearly threefold, and the island populations are not the mainland animal.',

"Russell's viper":
 'Absent from most published versions of the list altogether, and twelfth when it is carried to thirty, for a snake that on most estimates kills more people than any other. The WHO guidelines give an average of 63 mg injected at a strike against an estimated human fatal dose of 15 mg [Who16, Ahm08]: about four lethal doses, and one of only six species where the human figure is published rather than derived. It is also the species where naive scaling happens to be right, 0.20 mg/kg by seventy giving fourteen milligrams against a published fifteen. The assay fails it on time course instead. Death arrives at three days, and survivors can lose kidney function permanently or develop pituitary failure months later.',

"Monocled cobra":
 "The largest rise in the top half of the list, and the one resting on the weakest evidence. A large cobra delivers a great deal of venom and the derived human lethal dose is near six milligrams, which puts about eleven lethal doses into a wet bite. The yield figure behind that is the least well sourced in this table and should be read as provisional. What is well documented is the shape of the harm: in a Thai cohort of 485 monocled cobra patients, nine died, and five of those deaths were wound infection and sepsis rather than the venom's action on nerve or muscle [Tan23]. A lethality assay has no way of representing a death caused by the hole the venom made.",

"Black mamba":
 'Fourteenth on potency and third once volume is counted, which is the trade this book exists to make visible. The venom is not exceptional by Australian standards. The quantity is: around 100 mg delivered [Azd26] against a derived human lethal dose under seven, so between ten and thirty lethal doses depending on the bite. Dendrotoxins and fasciculins produce rapid respiratory failure rather than a slow coagulopathy, and untreated survival is the exception. Southern Africa has no equivalent of the Australian Snakebite Project, so the clinical column here is thinner than the species warrants, and that thinness is a fact about research funding rather than about the snake.',

"Common krait":
 'Rises slightly, and the modest movement conceals how badly the murine list serves this species in the world. Twenty milligrams delivered against a published human lethal dose of six [Ahm08] gives about three lethal doses: dangerous, but unremarkable on this list. What makes it one of the great killers of South Asia is behaviour the ranking cannot encode. It enters houses at night and bites sleeping people, who often feel nothing, report nothing, and reach hospital paralysed or not at all. The published murine figures for this species also disagree with one another by a factor of five depending on which source is consulted.',

"Common death adder":
 'Rises on yield. The venom is postsynaptic, so the blockade is competitive and reversible, antivenom works well, and the treated figure is close to zero. Untreated, it was historically around one in two. The murine position understates the species because death adders are ambush predators built around a large venom gland and a very fast strike, and the delivered dose is high for an elapid [Bri26]. This is one of the few entries where the gap between the treated and untreated columns is almost entirely pharmacology rather than logistics.',

"Cape cobra":
 'Rises twelve places on cobra mechanism and cobra yield, and the yield is an estimate rather than a sourced figure, which should be held against the position. The venom is strongly neurotoxic and, unlike the spitting cobras, does not produce the extensive local necrosis that announces a serious bite early and sends people to hospital. Descending paralysis and respiratory failure arrive quickly, in a region where distance to a ventilator is usually the determining variable. The African clinical literature is far thinner than the Australian, and no part of that difference is a fact about the snakes.',

"Gwardar":
 'Falls seven places, for the reason that drags every brown snake down this list: the venom is respectable and there is almost none of it. A mean milking near 6.5 mg [Mir84] leaves a delivered dose around two, well below a lethal dose on the derived figures. In the clinical record gwardar bites are rarely separated from eastern brown bites at all, being counted and treated as brown snake envenoming, so the species has no independent outcome data with which to argue its case either way.',

"Lowland copperhead":
 'Nineteenth on potency and twenty-third here, a modest fall for a snake with a reputation out of proportion to its record. The venom is moderately toxic, the delivered dose is moderate, and the clinical picture is of people who become unwell and then recover. There is no mechanism here that the murine assay badly misrepresents and no hidden time course; there is simply not very much of anything. It appears on world lists because Australian species were measured early and thoroughly, not because it threatens anybody.',

"Indian cobra":
 'Twentieth on potency and seventh once the dose is admitted, and one of the six species with a published human lethal dose. The WHO guidelines give about 60 mg injected at a strike against an estimated fatal dose of 12 mg [Who16, Ahm08], so five lethal doses per bite. The correction factor derived from that pair is 0.30, meaning a person is roughly three times more susceptible than scaling the mouse figure suggests. The assay misses something else as well. Cobra envenoming in Asia produces substantial local necrosis requiring debridement [Fai17], and the patients who keep their lives and lose their hands are scored as survivors by every lethality measure ever devised.',

"Dugite":
 "As the gwardar, and for the same reason. A brown snake with a brown snake's venom gland delivers around two milligrams, which is not enough to carry a venom of this potency past a lethal threshold on the derived figures. Western Australian bites are attributed to this species more often than to its congeners mostly because of where they happen, and the outcome data are pooled across the genus, so it has no independent clinical record of its own.",

"Rough-scaled snake":
 'Falls seven places to twenty-ninth, the largest fall in the bottom half of the list. The murine figure of 1.36 mg/kg was never the problem. The animal is small, the yield is small, and the derived human lethal dose near forty milligrams is far above anything a bite delivers. It has killed at least one person, in 1971 [Tri71], so the venom is not harmless. But a ranking built on what one bite does puts it close to the bottom, and the small confirmed series that exist support that rather than contradict it.',

"King cobra":
 'Among the weakest elapid venoms in this book milligram for milligram, and tenth once the milligrams are counted. A mean recorded yield of 421 mg [Wik26] puts around 139 mg into a wet bite against a derived human lethal dose near 38, so about three and a half lethal doses delivered by an animal large enough to hold on. This is the cleanest demonstration available that the published ranking uses the wrong column: nothing about 1.8 mg/kg suggests a snake that can kill an elephant, and the quantity is what does it.',

"Spotted black snake":
 'Falls four places and belongs near the bottom on every measure available: weak venom, a modest yield, no attributed deaths and almost no clinical literature. Its place on a world ranking of the most venomous snakes is an artefact of which venoms a Melbourne laboratory could obtain in 1979 [Bro79]. It is in this book for exactly that reason. It is the clearest single illustration of how membership of the standard list was actually decided, which was not by asking which snakes hurt people.',

"Mulga snake":
 'Rises five places on the largest delivered dose in the book. A mean yield of 180 mg [She93] with a recorded maximum near 600, and an unusually efficient delivery: in one laboratory comparison 0.07 mg of a 62 mg bite remained on the skin. Against that, the venom is one of the weakest here at 2.38 mg/kg, so even 62 mg delivered falls short of a lethal dose on the derived figures. What the murine position and the derived position both miss is the morbidity: rhabdomyolysis with creatine kinase in the tens of thousands, and renal injury developing over days.',

"Collett's snake":
 'Falls to last. Thirty milligrams [Wik26c] of a venom needing far more than thirty to kill a person is, on the arithmetic this chapter uses, the least dangerous single bite in the thirty. That conclusion rests on very little: a restricted range in central Queensland, few people in it, and a clinical record consisting mostly of keepers. Severe rhabdomyolysis has been recorded. Last place here means that the derived figures put it last, not that anybody has established it.',

"Banded krait":
 'Rises eight places, and the movement is pure volume. The largest krait carries the most venom of any member of the genus while having the lowest potency among them [Wik26b], which is precisely the trade a one-column ranking cannot show. The venom carries both pre- and postsynaptic neurotoxins. What keeps it from rising further in the world is temperament, since it is famously reluctant to bite and often declines even when handled roughly, but the jars question removes that defence by assuming the bite has already happened.',

"Red-bellied black snake":
 'Barely moves, and for once the murine ranking, the derived ranking and the clinical record all agree. It is a weak venom in a snake that bites a great many Australians and kills almost none of them. Envenoming produces myotoxicity and an anticoagulant rather than a procoagulant coagulopathy, with recovery over days to weeks [Pim16]. The agreement is worth noting because it is rare: where a venom is genuinely weak and the delivered dose genuinely modest, a potency ranking gets the answer right.',

"Saw-scaled viper":
 'Twenty-ninth of thirty on potency, and among the leading causes of snakebite death on earth. The two facts are reconciled by the calibration rather than by the dose. A published human fatal dose of 8 mg against a murine figure of 6.65 mg/kg gives a correction factor of 0.017, meaning a person is roughly sixty times more susceptible than scaling predicts [Ahm08]. The reason is time: the average fatal period is forty-one days, and a twenty-four-hour assay closes forty days before the death. Even so it rises only to fifteenth here, because a strike delivers about 13 mg [Who16] against that 8 mg, which is real danger with none of the margin the cobras carry. A Sri Lankan series of forty-eight authenticated bites recorded no deaths at all [Gna12].',

"Eastern diamondback rattlesnake":
 "Last of thirty on potency, fourteenth here, the largest rise in the book, and all of it volume. It was included in the 1979 Melbourne series precisely to be the low mark against which Australian elapids would look extreme [Bro79], and it served. It also kills people, with a venom two orders of magnitude weaker per milligram than the inland taipan's, because it delivers around 135 mg [Str26] through long hinged fangs driven deep into muscle. The syndrome is haemorrhagic and necrotic rather than neurotoxic, and the characteristic bad outcome is not death but the permanent loss of tissue or a limb, which is a category no lethality assay contains.",

}
