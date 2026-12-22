#!/usr/bin/env python3
"""Speculative human estimates, keyed by species name.

Keyed by name rather than by rank so that reordering the list cannot
silently misalign them.

  naive    the figure that circulates: murine SC LD50 x 70 kg. Not an estimate.
  yield_   typical and maximum milking yield, where the literature gives one
  record   the human clinical record for this species, in one sentence
  bracket  what the record will and will not support
  tier     "Bracketed" | "Inferred" | "No basis"
"""

HUMAN = {
    "Inland taipan": dict(
        naive="1.75 mg",
        yield_="44 mg typical, 110 mg max [Str26]",
        record="No modern Australian death is attributed to it; recorded bites are on herpetologists and keepers, and all were treated [Asp20, Sut92].",
        bracket="No ceiling: no untreated human case exists. No floor: every recorded bite was treated. The most potent venom on the list has the emptiest human record.",
        tier="No basis"),
    "Dubois' sea snake": dict(
        naive="3.08 mg",
        yield_="Very small",
        record="No documented human death; encounters are divers and trawler crews handling bycatch, and reported bites have been mild [Joh22].",
        bracket="The second most potent venom on the murine list has no human fatality attributed to it anywhere.",
        tier="No basis"),
    "Eastern brown snake": dict(
        naive="3.71 mg",
        yield_="4 to 10 mg, among the lowest here [Asp14]",
        record="Seventeen of the 23 Australian snakebite deaths, 2005 to 2015, by sudden collapse or haemorrhage rather than paralysis [Asp20].",
        bracket="Best constrained here. Deaths follow bites yielding single-figure milligrams, with median peak circulating venom of 1.6 ng/mL - a lethal delivered dose of the order of a milligram [Asp14].",
        tier="Bracketed"),
    "Yellow-bellied sea snake": dict(
        naive="4.69 mg",
        yield_="Very small",
        record="Pelagic and almost never in contact with people; no confirmed human death.",
        bracket="Nothing. Fourth on the murine list and absent from the human record entirely.",
        tier="No basis"),
    "Peron's sea snake": dict(
        naive="5.53 mg",
        yield_="Very small",
        record="Minimal human contact and no attributed death.",
        bracket="Nothing, and the demotion here rests on ecology rather than on any human evidence.",
        tier="No basis"),
    "Many-banded krait": dict(
        naive="6.30 mg",
        yield_="Not reliably reported",
        record="Respiratory failure in 87 per cent of a Vietnamese series; onset 2.5 to 6 hours and death at 12 to 30 hours in Myanmar [Kra24, Myn97].",
        bracket="Bracketed by outcome, not dose. Untreated, a large fraction are lethal; ventilated, the same envenoming is an eight-day admission [Myn97].",
        tier="Bracketed"),
    "Coastal taipan": dict(
        naive="6.93 mg",
        yield_="Large; up to several hundred mg",
        record="Two deaths in the Australian record for 1981 to 1991 and none from 2005 to 2015 [Sut92, Asp20].",
        bracket="Reckoned almost uniformly fatal before antivenom; afterwards deaths largely stopped, without the venom changing. A statement about medicine, not potency.",
        tier="Inferred"),
    "Black-banded sea krait": dict(
        naive="7.77 mg",
        yield_="Very small",
        record="Laticauda bites are rare, the animals docile, and no death is attributed to this species.",
        bracket="Nothing to bracket; the clinical record is too thin to test the pharmacology argued on this page.",
        tier="No basis"),
    "Beaked sea snake": dict(
        naive="7.88 mg",
        yield_="Small; sea snakes deliver little",
        record="Historically the sea snake most often implicated in fishermen's deaths in Asian waters, through myotoxicity rather than paralysis [Joh22].",
        bracket="The killing mechanism is rhabdomyolysis and renal failure over days, which a 24-hour murine endpoint cannot score. The murine figure understates the hazard - not on potency, but on time course.",
        tier="Inferred"),
    "Black mamba": dict(
        naive="22.4 mg",
        yield_="100 to 400 mg per bite [Azd26]",
        record="Historically very high untreated mortality with rapid onset; African series rarely report delivered dose.",
        bracket="A yield one to two orders of magnitude above the naive figure, from a snake that bites readily and repeatedly. The direction is secure; the number is not.",
        tier="Inferred"),
    "Common death adder": dict(
        naive="28.0 mg",
        yield_="Up to roughly 180 mg, high for an elapid [Bri26]",
        record="One Australian death in 1981 to 1991 and none from 2005 to 2015; the neurotoxicity is postsynaptic and not quickly reversed by antivenom [Asp16].",
        bracket="Loosely bracketed and instructive. A large deliverable dose and a real paralytic syndrome, yet almost no deaths: the block is competitive and a ventilator holds the patient until it clears.",
        tier="Bracketed"),
    "Gwardar": dict(
        naive="33.1 mg",
        yield_="Low, as in the other brown snakes",
        record="Australian deaths are attributed to Pseudonaja at genus level; species-level attribution is rarely possible [Asp20].",
        bracket="Inherits the brown snake pattern - procoagulant, low yield, sudden collapse - without a species-level death count to bracket it.",
        tier="Inferred"),
    "Lowland copperhead": dict(
        naive="39.2 mg",
        yield_="Moderate",
        record="Envenoming is uncommon and deaths are very rare; the species is placid and bites reluctantly.",
        bracket="The low murine rank and the thin human record agree for once, and neither is doing much work.",
        tier="Inferred"),
    "Indian cobra": dict(
        naive="39.6 mg",
        yield_="169 mg typical, 610 mg max [Fad26]",
        record="A leading cause of snakebite death in South Asia, by descending paralysis and respiratory failure, with antivenom broadly effective where it reaches.",
        bracket="Yield exceeds the naive figure several times over and the burden is enormous, but deaths cluster where antivenom is hours away - the ledger measures health systems as much as venom.",
        tier="Inferred"),
    "Dugite": dict(
        naive="46.2 mg",
        yield_="Low",
        record="A Western Australian brown snake, inside the Pseudonaja group total [Asp20].",
        bracket="Same pattern as the other brown snakes and the same limit: the genus has a death count, the species does not.",
        tier="Inferred"),
    "Tiger snakes": dict(
        naive="8.26 mg at the mainland figure",
        yield_="Moderate; tens of mg",
        record="Four of the 23 Australian snakebite deaths, 2005 to 2015, with cerebral haemorrhage confirmed at autopsy in three earlier cases [Asp20, Sut92].",
        bracket="Bracketed at group level, which is the only level that means anything. The four forms share an antivenom and a syndrome, and the deaths are recorded against the group, not against any one of them.",
        tier="Bracketed"),
    "Rough-scaled snake": dict(
        naive="95.2 mg",
        yield_="Small; it is a small snake",
        record="Causes the full Australian elapid syndrome - coagulopathy, neurotoxicity, myotoxicity, renal injury - and has killed, despite a modest murine figure.",
        bracket="The naive figure is absurd on its face: 95 mg of venom from a snake that cannot deliver a fraction of it, for a species that has killed people. It is the clearest demonstration here that mass-scaling the murine number produces nonsense in both directions.",
        tier="Inferred"),
    "King cobra": dict(
        naive="126 mg",
        yield_="421 mg average recorded [Wik26]",
        record="Rapid descending paralysis and respiratory failure; deaths occur, and the limiting factor is distance to a ventilator and to scarce antivenom.",
        bracket="Here the naive figure and the yield are at least the same order, and the yield is the larger - about three average bites' worth of the circulating lethal estimate. Long-chain neurotoxins mean no human receptor discount applies [Sil18], so this is one of the few entries where the arithmetic is not obviously broken.",
        tier="Inferred"),
    "Mulga snake": dict(
        naive="167 mg",
        yield_="180 mg average, 1,350 mg recorded [Wik26]",
        record="Severe systemic myotoxicity with rhabdomyolysis and acute kidney injury; Australian series report few deaths under modern management.",
        bracket="Yield and naive figure are comparable, and delivery is unusually complete - 0.07 mg of a 62 mg experimental bite stayed on the skin [Wik26]. What the assay misses is not potency but the days over which the muscle and kidney damage develops.",
        tier="Inferred"),
    "Russell's viper": dict(
        naive="14.0 mg",
        yield_="63 mg average first bite [Ahm08]",
        record="On most estimates the leading cause of snakebite death worldwide; average fatal period three days [Ahm08].",
        bracket="The only entry where a published human fatal dose exists and is usable: 15 mg estimated against 63 mg delivered [Ahm08]. A bite carries about four lethal doses, and the deaths come at three days from coagulopathy and renal failure.",
        tier="Bracketed"),
    "Saw-scaled viper": dict(
        naive="466 mg",
        yield_="13 to 40 mg per bite [Ahm08]",
        record="Among the leading causes of snakebite death in its range; average fatal period forty-one days [Ahm08].",
        bracket="The naive figure is nonsense at 466 mg, far beyond any deliverable dose, for a snake that kills thousands. Estimated human fatal dose is 8 mg against 13 to 40 mg delivered [Ahm08] - the arithmetic inverts completely once real numbers replace the scaling.",
        tier="Bracketed"),
    "Common krait": dict(
        naive="25.6 mg",
        yield_="20 mg average delivered [Ahm08]",
        record="A major cause of death across South Asia; average fatal period eighteen hours [Ahm08]; bites often occur during sleep and go unnoticed.",
        bracket="Estimated human fatal dose 6 mg against 20 mg delivered [Ahm08], so a bite carries roughly three lethal doses. Published murine figures disagree fivefold, which makes the naive column meaningless here even as arithmetic.",
        tier="Bracketed"),
    "Monocled cobra": dict(
        naive="19.6 mg",
        yield_="Large; comparable to other large cobras",
        record="Seventy identified bites in one Bangladeshi series, with ventilation for respiratory paralysis and frequent soft tissue necrosis [Fai17, Tan23].",
        bracket="Bracketed by outcome rather than dose. The deaths are ventilation-dependent and the lasting harm is often tissue loss rather than death, which no lethality figure scores.",
        tier="Inferred"),
    "Malayan krait": dict(
        naive="7.0 mg",
        yield_="Small, as in the other kraits",
        record="Neurotoxic signs within eight hours in most envenomings and ventilation in about three quarters [Kra24].",
        bracket="As for the many-banded krait: bracketed by outcome, not dose. Untreated lethality is high; ventilated, it is a long admission. Electrolyte disturbance adds a second fatal route the assay cannot see [Hoj10].",
        tier="Inferred"),
    "Cape cobra": dict(
        naive="28.0 mg",
        yield_="Moderate to large",
        record="Reliably produces life-threatening neurotoxic envenoming in southern Africa; clinical documentation is sparse.",
        bracket="No usable bracket. The African record is too thin to put bounds on a dose, and the demotion or promotion of this entry rests on mechanism and on distance to care rather than on counted outcomes.",
        tier="Inferred"),
    "Eastern diamondback rattlesnake": dict(
        naive="798 mg",
        yield_="410 mg average, 848 mg maximum [Str26]",
        record="Kills people in the United States; serious envenoming frequently causes tissue loss and amputation rather than death.",
        bracket="The naive figure of 798 mg is close to the maximum recorded yield, which makes it look survivable on paper. It is not, and the reason is that the harm is haemorrhagic and necrotic rather than lethal-by-dose. Disability, not death, is the usual bad outcome.",
        tier="Inferred"),
    "Red-bellied black snake": dict(
        naive="176 mg",
        yield_="Moderate",
        record="Frequently bites people in eastern Australia; deaths almost unknown; myotoxicity with recovery over days to weeks [Pim16].",
        bracket="A species where the assay and the clinic agree about death and disagree about illness. No bracket is needed for mortality because there is almost none; the morbidity is substantial and unscored.",
        tier="Inferred"),
    "Collett's snake": dict(
        naive="167 mg",
        yield_="Moderate",
        record="Few documented envenomings, mostly in keepers; severe rhabdomyolysis recorded; no attributed deaths.",
        bracket="Nothing. The range is small and thinly populated, so the record is empty for the same structural reason as the island tiger snakes'.",
        tier="No basis"),
    "Spotted black snake": dict(
        naive="149 mg",
        yield_="Moderate",
        record="Very little clinical literature and no attributed deaths.",
        bracket="Nothing. It is on the list because venom reached a Melbourne laboratory in 1979 [Bro79], and that is the whole of its claim to a world ranking.",
        tier="No basis"),
    "Banded krait": dict(
        naive="168 mg",
        yield_="Highest of any krait, because it is the largest [Wik26b]",
        record="Covered in the Myanmar krait series alongside the many-banded krait [Myn97]; markedly reluctant to bite.",
        bracket="Yield is the highest in the genus and encounters are the rarest, which is the trade the ranking cannot represent. No usable numeric bracket.",
        tier="Inferred"),
}
