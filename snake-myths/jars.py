#!/usr/bin/env python3
"""One or two sentences per species saying why it holds the jar it holds.

The jars question holds encounter rate at one, so burden drops out and only the
bite is left. Where a species moves a long way between the burden ordering and
this one, the note says so: that disagreement is the chapter's argument.
"""

JARS_NOTE = {
"Coastal taipan":
 "Before antivenom, a properly envenomed bite was very close to uniformly fatal. It is "
 "procoagulant, presynaptic and myotoxic at once, delivered in quantity through the longest "
 "fangs of any Australian elapid. Nothing else in the thirty does all three.",
"Black mamba":
 "Delivers something between ten and thirty times a human lethal dose, and delivers it fast. "
 "Untreated, survival is the exception, and death can arrive inside a working day.",
"Inland taipan":
 "Fourteenth when the question was how many people die, because almost nobody meets one. In a "
 "jar that defence disappears. What is left is the most potent venom on the list, carrying a "
 "group C prothrombin activator and a presynaptic complex, and not one untreated case to "
 "reassure anybody.",
"King cobra":
 "The largest venom delivery of any elapid, 350 to 600 mg against a human lethal dose in the "
 "tens of milligrams. Respiratory failure can arrive within the hour.",
"Many-banded krait":
 "Presynaptic, so antivenom does not undo what has happened and the ventilator is the "
 "treatment. It falls a long way here on volume alone: the mean milking is about 4.4 mg "
 "[Wik26m], a fifth of the common krait's, so a wet bite carries about one lethal dose rather "
 "than the three its potency alone would suggest.",
"Malayan krait":
 "The krait pattern, with a second route out: the hyponatraemia described after Bungarus "
 "envenoming killed a patient eighteen days after the bite, long after the paralysis had been "
 "managed.",
"Common krait":
 "Third in the world for deaths caused and twelfth here, because the jar removes its deadliest "
 "property, which is biting people who are asleep and cannot report it. The bite itself is "
 "unchanged: about 20 mg delivered against a human lethal dose near 6 mg [Ahm08], so a little "
 "over three lethal doses, blocking transmission presynaptically where antivenom cannot "
 "follow.",
"Tiger snakes":
 "Procoagulant, presynaptic and myotoxic together. The pre-antivenom mortality was bad enough "
 "to justify the first Australian antivenom programme, and it was this snake that prompted it.",
"Cape cobra":
 "Rapid descending paralysis, and without the local necrosis that slows a spitting cobra bite "
 "down and announces it. Untreated, something close to half.",
"Russell's viper":
 "First in the world for deaths caused and eighth here, and the gap is the whole argument. It "
 "leads on burden because it meets more people, not because its bite is the worst available. "
 "A strike delivers about 63 mg against an estimated human lethal dose of 15 mg [Who16, "
 "Ahm08], so roughly four lethal doses, and the survivors keep dialysis and pituitary "
 "failure.",
"Eastern brown snake":
 "The most awkward entry in the book. It kills more Australians than anything else and "
 "envenoms between 45 and 88 per cent of those it bites depending on how they are "
 "counted [Asp14, Avi25]. It still ranks seventeenth, because a wet "
 "bite delivers about 1 mg against a human lethal dose of about 1 mg. One lethal dose, no "
 "margin either way. What makes it Australia's leading killer is encounter and envenoming "
 "rate, and the jar removes both by construction. See its case record.",
"Indian cobra":
 "Twenty to thirty per cent untreated, and the survivors are the reason it sits this high: "
 "necrosis, debridement, and limbs that do not come back.",
"Beaked sea snake":
 "The only sea snake with a substantial human record, and it earns the place. Myotoxic and "
 "neurotoxic together, with renal failure following the muscle breakdown.",
"Monocled cobra":
 "Fourth, and the rise is dose. A large cobra delivers of the order of 66 mg against a derived "
 "human lethal dose near 6 mg, about eleven lethal doses in one wet bite. Five of the nine "
 "deaths in the largest cohort were sepsis arising from the wound rather than the venom's "
 "action on nerve or muscle [Tan23], so the bite goes on harming you after the toxin has "
 "cleared. The yield figure is the least well sourced on this page.",
"Common death adder":
 "Postsynaptic, so antivenom works well and the treated figure is close to zero. Untreated it "
 "was historically around one in two, which is where the jar puts it.",
"Dubois' sea snake":
 "The second most potent venom in the book and not one documented human bite anywhere on "
 "earth. Ranked here on mechanism alone, and the only things arguing it down are a small yield "
 "and a small mouth.",
"Eastern diamondback rattlesnake":
 "Last of the thirty on potency and fourteenth here, and the whole of that rise is volume. It "
 "delivers of the order of 135 mg where the eastern brown delivers one [Str26, Asp14]. This is "
 "the clearest case in the book of weak venom made dangerous by the sheer quantity of it, "
 "which is the trade the published list cannot represent.",
"Saw-scaled viper":
 "Fourth in the world for deaths caused and fifteenth here. A strike delivers about 13 mg "
 "against an estimated human lethal dose of 8 mg [Who16, Ahm08]: dangerous, and nothing like "
 "the margin the cobras carry. An authenticated Sri Lankan series of forty-eight bites "
 "recorded no deaths at all [Gna12]. What this bite usually costs is weeks of bleeding rather "
 "than a life.",
"Peron's sea snake":
 "Inferred, not observed. High potency and a myotoxic mechanism, with no clinical record to "
 "confirm it or rule it out.",
"Black-banded sea krait":
 "Handled constantly by fishermen and almost never biting anybody. In a jar it does bite, "
 "which is precisely why it cannot sit near the bottom on a record of never having done so.",
"Yellow-bellied sea snake":
 "Myotoxic, distributed across more ocean than any other snake, and almost unrecorded in "
 "people. The ranking here is inference from venom composition.",
"Mulga snake":
 "Delivers more venom than anything else in the thirty and wastes almost none of it. Muscle "
 "breakdown and kidneys, developing over days rather than hours.",
"Rough-scaled snake":
 "Procoagulant and myotoxic, with one documented death and a small confirmed series behind it.",
"Gwardar":
 "Consumption coagulopathy, with the same mechanism as the eastern brown and a smaller "
 "delivered dose. Counted as a brown snake and rarely separated from one in the records.",
"Dugite":
 "As for the gwardar: a brown snake coagulopathy, with the clinical record pooled into the "
 "genus and almost no deaths attributable to this species alone.",
"Banded krait":
 "Neurotoxic, with the highest venom yield of any krait and the lowest potency among them. "
 "Reluctance to bite is what keeps it low in the world, and reluctance is exactly what a jar "
 "takes away, so it holds its place rather than falling further.",
"Collett's snake":
 "Rhabdomyolysis, no attributed deaths, and a clinical record too small to say anything more "
 "confident than that.",
"Spotted black snake":
 "Myotoxic, with almost no clinical literature and no attributed deaths. It is on the list at "
 "all because a Melbourne laboratory had its venom in 1979.",
"Red-bellied black snake":
 "Bites a great many Australians, kills almost none of them, and leaves the ones it envenoms "
 "sore for weeks.",
"Lowland copperhead":
 "Nineteenth on murine potency and twenty-third here. A modest delivered dose of a venom that "
 "is only moderately toxic to a person, and a clinical record of people who get very unwell "
 "and recover.",
}
