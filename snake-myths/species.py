#!/usr/bin/env python3
"""Species data for the venom LD50 atlas.

Each entry is one A4 page. Fields:
  rank      position on the composite murine ranking
  name      common name (page title)
  binomial  scientific name
  region    distribution, short
  ld50      list of (label, value, refkey) rows for the data strip
  length    adult size
  animal    2-3 short paragraphs: what the snake is and how it lives
  rep       the toxicity reputation as the popular lists carry it
  adjust    ("up"|"down"|"hold", "rank shift text")
  reason    paragraphs of the human-biochemistry argument
  points    arrow points: concrete statements about the venom
"""

SPECIES = [
    dict(
        rank=1,
        name="Inland taipan",
        binomial="Oxyuranus microlepidotus",
        region="Channel Country, inland Queensland and South Australia",
        length="1.8 m typical, to 2.5 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.01 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.025 mg/kg", "Bro79")],
        animal=[
            "A dark-headed, finely scaled elapid of the cracking clay downs where "
            "Queensland, South Australia and the Northern Territory meet. It lives almost "
            "entirely on the long-haired rat and other native rodents, hunting them inside "
            "the deep soil fissures that give the Channel Country its name, and its "
            "population rises and crashes with theirs.",
            "It is a mammal specialist in the strictest sense. Where most elapids take a "
            "mixed diet of lizards, frogs and birds, this snake has narrowed onto warm "
            "blooded prey held in a confined space, where a bite must be decisive and the "
            "snake cannot afford a struggle with an animal that bites back.",
            "For all that, it is retiring and rarely encountered. Recorded bites are few, "
            "all on herpetologists and snake keepers, and all have been treated.",
        ],
        rep="The most venomous snake in the world. The figure of 0.025 mg/kg has carried "
            "that claim for nearly fifty years, and the species is rarely described without it.",
        adjust=("hold", "Rank 1 unchanged"),
        reason=[
            "This is the one headline figure that survives the correction intact, and it "
            "survives for a reason that the ranking itself cannot show. The venom carries a "
            "group C prothrombin activator, a complex that mimics the human factor Xa-Va "
            "prothrombinase and converts prothrombin to thrombin without needing the "
            "victim's own factor V [Isb10]. That is not a toxin tuned to rodent haemostasis "
            "that happens to work on people; it is a toxin that works on the human "
            "coagulation cascade directly.",
            "The correction, if anything, runs in the species' favour. Rodents are "
            "comparatively resistant to the procoagulant effects that produce venom-induced "
            "consumption coagulopathy in humans, and reproducing that syndrome in a mouse "
            "requires doses far above a realistic bite [Sil22]. The murine assay therefore "
            "scores this venom almost entirely on its neurotoxic and myotoxic fractions, and "
            "still places it first. The coagulopathic component, which is what would "
            "actually kill an untreated human, is close to invisible to the test.",
            "The absence of recorded deaths is an artefact of range and temperament, not of "
            "potency. The snake lives where almost nobody does.",
        ],
        points=[
            "Carries taipoxin, a presynaptic phospholipase complex that destroys the motor "
            "nerve terminal rather than blocking it.",
            "Its group C prothrombin activator needs neither calcium-dependent cofactor "
            "assembly nor human factor Va to generate thrombin.",
            "Adds myotoxic phospholipases, so an untreated bite would present as paralysis, "
            "incoagulable blood and rhabdomyolysis at once.",
            "Prey is a single genus of native rodent, which is exactly the animal the assay "
            "uses as its test subject.",
        ],
    ),
    dict(
        rank=2,
        name="Dubois' sea snake",
        binomial="Aipysurus duboisii",
        region="Coral, Arafura and Timor Seas; northern Australian reefs",
        length="0.8-1.5 m",
        ld50=[("Subcutaneous, saline", "0.044 mg/kg", "Wik26")],
        animal=[
            "A stout, banded reef snake of shallow coral and sand flats across the top of "
            "Australia, usually found in water under 25 m. It is fully marine, bearing live "
            "young at sea, and comes ashore not at all.",
            "It hunts eels and small bottom-dwelling fish, pushing its head into crevices "
            "and holes in the reef matrix. Prey taken this way must be stopped within a "
            "second or two, because a fish that bolts into open water is lost, and a snake "
            "that follows it has to surface to breathe.",
            "Encounters with people are almost entirely limited to divers and trawler crews "
            "handling bycatch.",
        ],
        rep="The most venomous sea snake, and on most published rankings the second or "
            "third most venomous snake of any kind.",
        adjust=("down", "Rank 2 falls to roughly 14"),
        reason=[
            "This is the largest single correction on the list, and it rests on the toxin "
            "class the venom actually uses. Proteomic work on the congeneric olive sea snake "
            "found three-finger toxins at 25.3% of the venom, essentially all short-chain "
            "neurotoxin isoforms &mdash; 22.89% short against 3.44% long &mdash; and scored the "
            "short neurotoxins as the most lethal components present [Cal15]. The human muscle "
            "nicotinic receptor binds that subclass far more weakly than the rodent receptor "
            "does. The difference is structural: at the two loop C positions shaping the toxin "
            "binding pocket, the rodent alpha-1 subunit carries tryptophan and phenylalanine "
            "where the human carries serine and threonine [Sil18].",
            "The functional consequence has been measured. In oocytes expressing rat or "
            "human muscle-type receptors, short-chain neurotoxin inhibition showed marked "
            "species dependence, with substantially higher IC50 values at the human receptor; "
            "long-chain neurotoxins showed no comparable gap [Sil18]. A venom whose lethality "
            "rests on the short-chain subclass is therefore being scored against the more "
            "sensitive of the two receptors.",
            "The clinical record agrees. Across eighteen years of the Australian Snakebite "
            "Project, no patient bitten by an Australian sea snake developed neurotoxicity or "
            "coagulopathy; the syndrome was myotoxicity and non-specific systemic illness "
            "[Joh22]. The species keeps a place in the twenty on the strength of that "
            "myotoxicity, which is severe and does translate. It loses twelve places on the "
            "neurotoxic fraction, which does not. The discount is earned here by proteome and "
            "diet, not by the animal being marine.",
        ],
        points=[
            "In the congeneric olive sea snake, short-chain neurotoxins outweigh long-chain "
            "by roughly seven to one and score as the most lethal components [Cal15].",
            "Carries myotoxic phospholipases that produce rhabdomyolysis in humans, with peak "
            "creatine kinase measured in the tens of thousands of units per litre [Joh22].",
            "Prey is eels and small reef fish, not mammals, so nothing in the venom was "
            "selected against a primate neuromuscular junction.",
        ],
    ),
    dict(
        rank=3,
        name="Eastern brown snake",
        binomial="Pseudonaja textilis",
        region="Eastern and central Australia, Papua New Guinea, Indonesia",
        length="1.5-1.8 m, to 2.4 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.041 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.053 mg/kg", "Bro79")],
        animal=[
            "A fast, slender, highly variable snake of open country, farmland and the edges "
            "of towns across the eastern half of the continent. Colour runs from pale tan "
            "through orange to near black, which makes field identification unreliable.",
            "It is the snake that most often bites Australians, because it thrives in "
            "exactly the places people have cleared and because introduced house mice have "
            "given it an abundant food supply. It is nervous rather than aggressive, and "
            "most bites occur when it is trodden on or cornered.",
            "Venom yield is small, a few milligrams against the hundreds a large viper "
            "injects.",
        ],
        rep="Third most venomous in the world, and routinely described as responsible for "
            "more Australian snakebite deaths than any other species.",
        adjust=("up", "Rank 3 rises to 2"),
        reason=[
            "The brown snake gains sharply on correction for mechanism, and loses it again on "
            "volume. Its venom carries a group C prothrombin "
            "activator closely resembling the human factor Xa-Va complex, which converts "
            "prothrombin to thrombin without requiring the patient's factor V; the onset of "
            "consumption coagulopathy is correspondingly faster than with the group D "
            "activators of the tiger snake group, which do require human factor Va to be "
            "formed first [Isb10].",
            "Because rodents resist venom-induced consumption coagulopathy at realistic "
            "doses [Sil22], almost none of that mechanism is reflected in the 0.053 mg/kg "
            "figure. The number is built on the venom's other fractions, and the clinically "
            "dominant one is simply absent from it.",
            "A second asymmetry runs the other way: in vitro the venom has presynaptic activity "
            "comparable with the taipans', yet human envenoming produces an isolated "
            "coagulopathy and neurotoxicity is rare, the brown snake paradox [Bar12]. The "
            "venom is underrated on the mechanism that matters and overrated on one that "
            "does not.",
        ],
        points=[
            "Its group C prothrombin activator works on human prothrombin without the "
            "victim's factor V, so coagulopathy begins faster than with tiger snake venom "
            "[Isb10].",
            "Consumption coagulopathy depletes fibrinogen and factors II, V and VIII within "
            "the hour; presynaptic neurotoxins are active in vitro but paralysis is rare in "
            "envenomed people [Bar12].",
            "Low venom yield matters less here than for any other snake on the list, because "
            "the procoagulant acts catalytically.",
        ],
    ),
    dict(
        rank=4,
        name="Yellow-bellied sea snake",
        binomial="Hydrophis platurus",
        region="Indo-Pacific and tropical eastern Pacific, pelagic",
        length="0.7-1.0 m",
        ld50=[("Subcutaneous, saline", "0.067 mg/kg", "Wik26")],
        animal=[
            "The most widely distributed snake on earth and the only fully pelagic one. "
            "Black above, yellow below, with a paddle tail, it spends its whole life in open "
            "ocean and is carried by currents from East Africa to the coast of Central "
            "America.",
            "It hunts at drift lines, hanging motionless at the surface among floating debris "
            "and taking small fish that shelter there by a sideways strike. It cannot move "
            "well on land, and animals washed ashore are usually dying.",
            "Bites are vanishingly rare and almost always involve someone picking up a "
            "stranded specimen.",
        ],
        rep="Fourth on the standard murine ranking, and frequently listed among the ten most "
            "venomous snakes in the world.",
        adjust=("down", "Rank 4 falls to roughly 17"),
        reason=[
            "The correction here is real but it is not the receptor argument, and this is "
            "where the genus has to be taken apart rather than treated as a block. No "
            "quantitative proteome of Hydrophis platurus is cited here, and the congeners that "
            "have been sequenced disagree: H. cyanocinctus is long-chain dominated [Cal12], "
            "and H. curtus has been reported both ways, varying with season, age and "
            "population [Tan19, Nea17]. A blanket claim that sea snake "
            "lethality rests on short-chain neurotoxins is not supportable, and is not made "
            "here.",
            "What does carry the demotion is delivery and ecology. The fangs are a few "
            "millimetres long, the gland is small, and the quantity available for a defensive "
            "bite on a large mammal is correspondingly limited &mdash; a consideration the assay "
            "removes entirely by expressing everything per kilogram of recipient. The prey is "
            "30 g surface fish taken by a lateral snap, so nothing in the venom was selected "
            "against a primate neuromuscular junction, whichever neurotoxin class predominates.",
            "A potency ranking that places an animal almost no human will ever touch, whose "
            "venom is tuned to 30 g reef fish, above the cobras and kraits that account for "
            "tens of thousands of deaths a year, is not reporting a fact about danger. It is "
            "reporting a fact about mice.",
        ],
        points=[
            "Prey is small surface fish taken by a lateral snap, so the venom was selected for "
            "speed against a gram-scale ectotherm.",
            "No quantitative venom proteome is cited for this species; the demotion rests on "
            "delivery and diet rather than on toxin class.",
            "Short fangs and a small gland cap the deliverable dose, which the per-kilogram "
            "figure conceals.",
            "No confirmed human fatality is well documented despite the species' enormous "
            "range.",
            "Myotoxic activity is weaker than in the reef-dwelling Aipysurus and Hydrophis "
            "species, removing the one mechanism that rescued their ranking.",
        ],
    ),
    dict(
        rank=5,
        name="Central Ranges taipan",
        binomial="Oxyuranus temporalis",
        region="Central Ranges, Western Australia and South Australia",
        length="Around 1.5 m",
        ld50=[("Subcutaneous, saline", "0.075 mg/kg", "Wik26")],
        animal=[
            "The most recently described taipan, recognised as a species only in 2007 from a "
            "handful of specimens taken in the remote desert ranges of the Western Desert "
            "bioregion. Fewer than a dozen have been examined.",
            "Little is known of its ecology beyond what the genus and the habitat imply: arid "
            "spinifex and rocky range country, and a diet presumed to centre on small native "
            "mammals.",
            "There is no meaningful clinical record. One envenoming of a herpetologist has "
            "been described.",
        ],
        rep="Fifth on the murine ranking, and the least known animal on it by a wide margin.",
        adjust=("hold", "Rank 5 holds, provisionally"),
        reason=[
            "The position is inherited rather than earned. What justifies holding it is "
            "congenerity: the two better-studied taipans both carry group C prothrombin "
            "activators and presynaptic phospholipase complexes, and both of those mechanisms "
            "translate to human physiology without the discount that applies to short-chain "
            "alpha-neurotoxins [Isb10, Sil18].",
            "The honest statement is that this page rests on inference from relatives. If the "
            "venom proves to follow the Oxyuranus pattern, the ranking stands and the human-"
            "adjusted figure would move up rather than down, for the same reason the inland "
            "taipan's does. If it has diverged toward reptile or bird prey, it would fall "
            "sharply.",
            "It is worth noting how much of the published ranking has this character. Several "
            "entries rest on one assay of venom pooled from a handful of animals, then "
            "repeated for decades. A figure quoted to three decimal places carries an "
            "authority its provenance does not support.",
            "What can be said is narrow. A short-chain postsynaptic neurotoxin accounting for "
            "about thirty per cent of this venom has been isolated and closely resembles the "
            "other taipans' [Bar16]. On the correction applied throughout these pages that "
            "fraction would be discounted against a human receptor, which taken alone argues "
            "for a fall rather than a hold. The hold stands only because the genus-typical "
            "procoagulant and presynaptic components are expected to outweigh it, and that "
            "expectation is untested in this species.",
        ],
        points=[
            "Venom composition has not been characterised in the detail available for the "
            "other two taipans.",
            "Geographic isolation in the Central Ranges suggests a prey base of desert rodents "
            "and small dasyurids.",
            "The species was unknown to science until 2007, which is a useful corrective to "
            "the idea that these rankings are settled.",
            "A short-chain postsynaptic neurotoxin, alpha-elapitoxin-Ot1a, makes up about "
            "thirty per cent of the venom and closely resembles the other taipans' [Bar16].",
            "That toxin is pseudo-irreversible in nerve-muscle preparations and was not "
            "reversed by washing [Bar16], so postsynaptic does not automatically mean "
            "recoverable.",
            "Any adjustment here is a prediction, not a reading of evidence.",
        ],
    ),
    dict(
        rank=6,
        name="Peron's sea snake",
        binomial="Hydrophis peronii",
        region="Gulf of Thailand, Taiwan Strait, Coral Sea, northern Australia",
        length="0.9-1.2 m",
        ld50=[("Subcutaneous, saline", "0.079 mg/kg", "Wik26")],
        animal=[
            "The horned sea snake, named for the spines projecting above its eyes - unique "
            "among sea snakes and of unknown function, though abrasion against the substrate "
            "while foraging is the usual suggestion.",
            "It lives over sandy bottoms in moderately shallow water and takes small "
            "bottom-dwelling fish, especially gobies. Like other Hydrophis species it is "
            "frequently taken as prawn-trawl bycatch, which is where most human contact "
            "occurs.",
            "Documented envenomings are few and poorly characterised.",
        ],
        rep="Sixth on the murine ranking and a fixture of the published top ten.",
        adjust=("down", "Rank 6 falls to roughly 18"),
        reason=[
            "A third sea snake, and the place to state the limit of the argument. Four of the "
            "top ten positions on the standard ranking are held by marine elapids whose venoms "
            "are optimised for immobilising small ectothermic prey in water, where a struggle "
            "of even a few seconds loses the meal. That shared selection pressure is real. What "
            "does not follow, and what an earlier draft of these pages wrongly asserted, is "
            "that it produces a shared toxin profile.",
            "The proteomes say otherwise. Short-chain neurotoxins dominate in Aipysurus laevis "
            "and in the sea krait Laticauda semifasciata; long-chain neurotoxins dominate in "
            "Laticauda colubrina and Hydrophis cyanocinctus, and the ratio in Hydrophis curtus "
            "shifts with season and age [Cal15, Tam72, Tan17, Cal12, Nea17]. Only the "
            "short-chain-dominated venoms take the human-receptor discount [Sil18]. The group "
            "is overranked, but species by species and for more than one reason, not as a block.",
            "What is common to all of them is the prey. When venoms are screened for binding "
            "across nicotinic receptor subtypes, the pattern tracks diet: fish-eating Aipysurus "
            "is selective for fish receptors, the snake-eating king cobra for snake [Zde19]. "
            "The receptor the assay happens to use decides the answer, and the assay uses a "
            "rodent.",
        ],
        points=[
            "Diet is dominated by gobies and other small benthic fish.",
            "The supraocular spines are a genuine morphological oddity with no accepted "
            "function.",
            "Most contact with humans comes through trawl nets rather than in the water.",
            "No quantitative proteome is cited for this species, and the clinical literature "
            "is too thin to establish an untreated case fatality rate either way.",
        ],
    ),
    dict(
        rank=7,
        name="Many-banded krait",
        binomial="Bungarus multicinctus",
        region="Southern China, Taiwan, northern Vietnam, Laos, Myanmar",
        length="1.0-1.5 m",
        ld50=[("Subcutaneous, saline", "0.090 mg/kg", "Wik26"),
              ("Intravenous", "0.061-0.113 mg/kg", "Wik26")],
        animal=[
            "A glossy black snake crossed with clean white bands, with a distinct vertebral "
            "ridge and a triangular body section. It lives near water in agricultural lowlands "
            "and is strictly nocturnal.",
            "It eats other snakes, including its own species, along with eels, fish and small "
            "rodents. By day it is sluggish and reluctant to bite; its reputation for docility "
            "has killed people who handled it in daylight.",
            "The characteristic bite happens at night, often indoors, often to someone asleep "
            "on a floor. The bite itself may be almost painless and leave no significant local "
            "signs, so the first indication is ptosis several hours later.",
        ],
        rep="Seventh on the murine ranking. Alpha-bungarotoxin, isolated from this species, is "
            "among the most heavily used molecules in neuroscience.",
        adjust=("up", "Rank 7 rises to 3"),
        reason=[
            "The krait is the clearest promotion on the list, and it is promoted on a property "
            "the LD50 cannot express at all: irreversibility. Beta-bungarotoxin is a "
            "presynaptic phospholipase that degrades the motor nerve terminal itself. Recovery "
            "does not wait on the toxin dissociating, because there is nothing left to "
            "dissociate from; it waits on the terminal regenerating, over days to weeks "
            "[Pra05].",
            "This is what makes the clinical course so unforgiving. In authenticated common "
            "krait bites, antivenom cleared circulating venom effectively but neither prevented "
            "the paralysis worsening nor reversed it once established; patients still required "
            "intubation and ventilation, and subclinical neuromuscular dysfunction persisted "
            "for weeks [Sil16a]. Against the postsynaptic blockade of a cobra, antivenom and "
            "supportive ventilation are curative. Against this, support is all there is.",
            "Nothing of that distinction appears in a figure of 0.090 mg/kg. A mouse given a "
            "lethal dose of either venom dies; the assay has no way to record that one death "
            "was preventable and the other was not.",
        ],
        points=[
            "Beta-bungarotoxin destroys the presynaptic terminal, so antivenom cannot reverse "
            "established paralysis [Pra05, Sil16a].",
            "Presynaptic phospholipase action is not subject to the receptor-orthology discount "
            "that penalises the sea snakes - it acts on the nerve, not the receptor.",
            "Bites are frequently nocturnal, indoors, and nearly painless, so presentation is "
            "often delayed past the point where antivenom could help.",
            "Alpha-bungarotoxin from the same venom is the standard laboratory ligand for the "
            "muscle nicotinic receptor, which is why the genus is so well characterised.",
        ],
    ),
    dict(
        rank=8,
        name="Coastal taipan",
        binomial="Oxyuranus scutellatus",
        region="Coastal northern and eastern Australia, southern New Guinea",
        length="2.0 m typical, to 2.9 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.064 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.099 mg/kg", "Bro79")],
        animal=[
            "Australia's longest venomous snake: a light brown to near-black animal with a "
            "pale, angular face and a notably large eye. It occupies sugarcane country, "
            "monsoon woodland and coastal grassland from north-western Australia around to "
            "northern New South Wales.",
            "It hunts bandicoots and rats by sight, and unlike most elapids it strikes several "
            "times in quick succession and releases, letting the prey run and die rather than "
            "holding it. This is a strategy for subduing animals large enough to injure the "
            "snake.",
            "Before a specific antivenom became available in 1955, a bite was very often fatal. "
            "It remains among the most serious envenomings a clinician in the region will see.",
        ],
        rep="Eighth on the murine ranking, and widely described as the most dangerous snake in "
            "Australia once yield and temperament are taken into account.",
        adjust=("up", "Rank 8 rises to 6"),
        reason=[
            "The coastal taipan moves up for the same structural reason as the brown snake and "
            "for one of its own. Its venom carries a group C prothrombin activator that "
            "catalyses human prothrombin conversion without the victim's factor V [Isb10], a "
            "mechanism the murine assay substantially discounts [Sil22].",
            "What it adds is taipoxin, a presynaptic phospholipase complex that, like "
            "beta-bungarotoxin, damages the nerve terminal rather than occupying the receptor. "
            "Unlike the brown snake, the taipan actually delivers this clinically: neurotoxicity "
            "is a frequent feature of human taipan envenoming, where it is rare in brown snake "
            "envenoming despite comparable in vitro activity [Bar12].",
            "So this is a venom with two human-translating mechanisms running at once, "
            "delivered in far larger quantity than a brown snake delivers, by a much larger "
            "animal. On its contribution to an untreated human death it belongs above every sea "
            "snake and above the tiger snakes.",
        ],
        points=[
            "Taipoxin is one of the most potent presynaptic neurotoxins known; its intravenous "
            "murine LD50 as a purified toxin is about 0.002 mg/kg [Wik26].",
            "Delivers both consumption coagulopathy and progressive descending paralysis in the "
            "same envenoming.",
            "Venom yield is large by elapid standards, and the strike-and-release habit can "
            "deliver several doses.",
            "Human neurotoxicity is common here and rare in Pseudonaja, which is the sharpest "
            "available demonstration that in vitro potency does not predict clinical syndrome "
            "[Bar12].",
        ],
    ),
    dict(
        rank=9,
        name="Black-banded sea krait",
        binomial="Laticauda semifasciata",
        region="Ryukyu Islands, Taiwan, Philippines, eastern Malay Peninsula",
        length="1.0-1.5 m",
        ld50=[("Subcutaneous, saline", "0.111 mg/kg", "Wik26")],
        animal=[
            "The erabu of Japanese and Okinawan usage: a banded, amphibious elapid that hunts "
            "in the sea and returns to land to rest, digest, slough and lay eggs. It retains "
            "the enlarged ventral scales that true sea snakes have lost, and can move "
            "competently on rock.",
            "It is an eel specialist, working reef crevices at depth, and famously mild. "
            "Okinawan and Filipino fishers collect the animals by hand, and the species is "
            "eaten: irabu-jiru is made from smoked erabu.",
        ],
        rep="Ninth on the murine ranking, and routinely presented in popular accounts as one "
            "of the most venomous animals alive.",
        adjust=("down", ""),
        reason=[
            "This is where the receptor-orthology argument was first visible, and it remains "
            "the cleanest case &mdash; for this species, not for its genus. Its lethality is "
            "carried by the erabutoxins, short-chain alpha-neurotoxins accounting for over "
            "ninety per cent of the venom's lethal activity [Tam72], and among the most "
            "studied three-finger toxins precisely because they bind the rodent receptor so "
            "tightly.",
            "That affinity does not carry across, and the gap has been measured. In oocytes "
            "expressing rat or human muscle-type receptors, short-chain neurotoxins were six "
            "to nineteen times less potent at the human receptor, while long-chain neurotoxins "
            "were equipotent; short-chain blockade also reversed completely on human receptors "
            "within six minutes, against slowly or incompletely on rat [Sil18].",
            "The venom does contain a long-chain neurotoxin, LsIII, and it is the weak one: "
            "its intramuscular LD50 of 1.24 micrograms per gram is roughly eight times the "
            "erabutoxins' [Mae74]. The fraction humans resist does the killing; the fraction "
            "humans are fully sensitive to barely kills anything.",
            "The prediction is a reduced ceiling, not a safe snake. A fatal envenoming off "
            "northern Australia ran from a bite on the hand through ptosis and blurred vision "
            "to convulsions and death by respiratory failure, with creatine kinase and "
            "myoglobin both raised and no antivenom available [Tie21]. No clinical series "
            "exists for any Laticauda, so the denominator is unknown.",
            "That case cautions about this page rather than against it. It is reported as a "
            "bite by the black-banded sea snake but names the animal Laticauda colubrina "
            "[Tie21], and those are two species: the black-banded is L. semifasciata. If it "
            "was L. colubrina, the death fits everything argued here, that species being "
            "long-chain dominated and taking no discount [Tan17]. If it was erabu, this page "
            "needs qualifying. The report does not let us tell.",
        ],
        points=[
            "The erabutoxins are short-chain alpha-neurotoxins and carry over ninety per cent "
            "of the venom's lethal activity [Tam72].",
            "Its long-chain neurotoxin LsIII is weak and reversible, about eight times less "
            "toxic than the erabutoxins [Mae74].",
            "The yellow-lipped sea krait is long-chain dominated and takes no discount "
            "[Tan17]: this argument is species-level.",

        ],
    ),
    dict(
        rank=10,
        name="Mainland tiger snake",
        binomial="Notechis scutatus scutatus",
        region="South-eastern Australia, including Tasmania",
        length="1.2 m typical, to 2.1 m",
        ld50=[("Subcutaneous, saline", "0.118 mg/kg", "Bro79"),
              ("Subcutaneous, 0.1% BSA", "0.118 mg/kg", "Bro79"),
              ("Intravenous", "0.014 mg/kg", "Wik26")],
        animal=[
            "A heavy-bodied, usually banded snake of wetlands, creek margins and irrigated "
            "farmland through the cooler south-east. Banding varies from strong to absent and "
            "ground colour from yellow-olive to black, so the common name is a poor guide.",
            "It eats frogs above all, with rodents, lizards and birds as opportunity allows - "
            "a broader prey base than the taipans, and a cooler, wetter range. When threatened "
            "it flattens its neck and holds its ground, which accounts for a fair share of "
            "bites.",
            "It is the reference species for Australian clinical toxinology: tiger snake "
            "antivenom was the first produced in Australia, in 1930, and still covers several "
            "other genera.",
        ],
        rep="Tenth on the murine ranking, with a long-standing reputation as one of the most "
            "lethal snakes in the world.",
        adjust=("hold", "Rank 10 slips to 8 on the shortened list"),
        reason=[
            "The tiger snake holds its ground on correction, but for a more qualified reason "
            "than the taipans. Its procoagulant is a group D prothrombin activator, which "
            "unlike the group C enzymes of the taipans and brown snakes requires the patient's "
            "own factor Va to be generated before it can work efficiently. The consequence is "
            "clinical: onset of consumption coagulopathy is slower than with brown snake "
            "envenoming [Isb10].",
            "Slower is materially better for an envenomed human. It widens the window in which "
            "antivenom can be given before the clotting factors are consumed, and tiger snake "
            "envenoming is correspondingly responsive to treatment. The murine assay, with its "
            "fixed endpoint, cannot distinguish a mechanism that acts in twenty minutes from "
            "one that acts in two hours.",
            "Against that, the venom is genuinely multi-modal - procoagulant, presynaptically "
            "neurotoxic and myotoxic - and all three mechanisms are clinically established in "
            "humans rather than inferred. It is the absence of any single overwhelming "
            "human-specific mechanism, not any weakness, that keeps it from rising.",
        ],
        points=[
            "Its group D prothrombin activator needs human factor Va to be formed first, "
            "delaying the coagulopathy relative to brown snake venom [Isb10].",
            "Produces notexin, a well-characterised myotoxic phospholipase used as a standard "
            "tool for inducing experimental muscle necrosis.",
            "All three of its major mechanisms are documented in envenomed people, which is "
            "unusual on this list.",
            "Frog-dominated diet means the venom was not selected primarily against mammals, "
            "yet it performs strongly in a mammalian assay.",
        ],
    ),
    dict(
        rank=11,
        name="Beaked sea snake",
        binomial="Hydrophis schistosus",
        region="Tropical Indo-Pacific, from the Persian Gulf to northern Australia",
        length="1.2-1.5 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.173 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.164 mg/kg", "Bro79")],
        animal=[
            "A grey-green sea snake with a distinctive downturned rostral projection, "
            "abundant in turbid estuarine and coastal water across the tropical Indo-Pacific. "
            "It tolerates brackish conditions and river mouths better than most sea snakes.",
            "It is the sea snake that actually bites people in numbers. Fishers hauling nets "
            "in muddy water account for most envenomings, and the largest clinical series - "
            "from Penang in the 1950s and 1960s - was built almost entirely on this species.",
            "The Australian population has since been separated as Hydrophis zweifeli, which "
            "makes older venom figures attributed to Enhydrina schistosa harder to assign "
            "[Joh22].",
        ],
        rep="Long carried the title of most venomous sea snake, and in older popular accounts "
            "the most venomous snake of any kind.",
        adjust=("down", "Rank 11 falls to 12, a smaller drop than the other sea snakes"),
        reason=[
            "This species falls less far than its relatives, and the reason is instructive. "
            "Its clinical syndrome is dominated not by neurotoxicity but by systemic "
            "myotoxicity: muscle pain and tenderness, stiffness, weakness, myoglobinuria, "
            "grossly elevated creatine kinase and myonecrosis on biopsy. That mechanism is "
            "phospholipase-mediated damage to skeletal muscle fibres, and it translates to "
            "humans without any receptor-orthology discount.",
            "It also translates with a cruel asymmetry in the human's disfavour. Rhabdomyolysis "
            "at scale produces hyperkalaemia and myoglobinuric renal failure, and those are "
            "delayed, multi-day processes that a 24-hour murine endpoint in a 20 g animal "
            "cannot capture. For this one mechanism, the mouse assay arguably understates the "
            "human hazard.",
            "Whether its neurotoxic fraction takes the standard discount is less certain than "
            "this page would once have claimed: Hydrophis proteomes are mixed, with "
            "H. cyanocinctus long-chain dominated [Cal12] and H. curtus reported both ways "
            "across seasons and age classes [Tan19, Nea17]. The modest demotion therefore rests "
            "on the clinical record rather than on toxin class. The species keeps a legitimate "
            "position in the twenty on its myotoxicity, and it is the only sea snake here with "
            "a substantial human clinical literature behind it.",
        ],
        points=[
            "Systemic myotoxicity, not paralysis, is the dominant clinical syndrome in "
            "envenomed people.",
            "Myoglobinuric acute kidney injury and hyperkalaemia are delayed consequences that "
            "a short-endpoint rodent assay cannot register.",
            "Responsible for the majority of documented sea snake envenomings worldwide, "
            "mostly among net fishers.",
            "Taxonomic revision has split the Australian population off as H. zweifeli, "
            "unsettling the provenance of older venom data [Joh22].",
        ],
    ),
    dict(
        rank=12,
        name="Reevesby Island tiger snake",
        binomial="Notechis ater niger",
        region="Islands of the Sir Joseph Banks Group, South Australia",
        length="0.9-1.2 m",
        ld50=[("Subcutaneous, saline", "0.131 mg/kg", "Bro79"),
              ("Subcutaneous, 0.1% BSA", "0.099 mg/kg", "Bro79")],
        animal=[
            "A melanistic island form of the tiger snake complex, confined to a small group of "
            "islands in Spencer Gulf. Rising sea levels isolated these populations after the "
            "last glacial maximum, and they have diverged in size, colour and diet since.",
            "The Reevesby Island animals are smaller than the mainland form and nearly black, "
            "which on cool, exposed islands is a thermoregulatory advantage. Prey is restricted "
            "to what a small island supports: skinks, nesting birds and, seasonally, chicks.",
            "There is essentially no clinical record. These snakes bite almost nobody, because "
            "almost nobody goes there.",
        ],
        rep="Twelfth on the composite murine ranking, with the lowest bovine-serum-albumin "
            "figure of any tiger snake tested [Bro79].",
        adjust=("hold", "Rank 12 holds at 11 on the shortened list"),
        reason=[
            "The island tiger snakes are worth a page not for their position but for what they "
            "demonstrate about the assay. Three Notechis forms appear in the top fifteen with "
            "different LD50 values - 0.118, 0.131 and 0.338 mg/kg subcutaneous - and those "
            "differences track island isolation and prey base, not anything a bitten human "
            "would notice.",
            "Clinically the forms are treated as one. Tiger snake antivenom covers the complex, "
            "the envenoming syndrome is the same group D procoagulant coagulopathy with "
            "myotoxicity and presynaptic neurotoxicity, and no clinician distinguishes them at "
            "the bedside. A ranking that spends three of its top fifteen places resolving "
            "subspecific variation in one Australian genus, while omitting Russell's viper and "
            "the saw-scaled viper entirely, has a resolution problem.",
            "The correction here is therefore not a biochemical one. It is that the "
            "granularity of the list reflects which venoms Australian researchers had access to "
            "in 1979.",
        ],
        points=[
            "Melanism and reduced body size are island adaptations, not venom-related traits.",
            "Diet has narrowed to skinks and nesting seabirds, which differs from the "
            "frog-dominated mainland diet.",
            "Clinical management is identical to mainland tiger snake envenoming; the "
            "subspecies distinction has no bedside consequence.",
            "Its presence in the top fifteen is an artefact of which venoms were available to "
            "the 1979 study [Bro79].",
        ],
    ),
    dict(
        rank=13,
        name="Western tiger snake",
        binomial="Notechis scutatus occidentalis",
        region="South-western Western Australia",
        length="1.2-1.6 m",
        ld50=[("Subcutaneous, saline", "0.194 mg/kg", "Bro79"),
              ("Subcutaneous, 0.1% BSA", "0.124 mg/kg", "Bro79")],
        animal=[
            "The south-western form of the tiger snake, found in the wetter corner of Western "
            "Australia from Perth south to Albany and inland along permanent water. It is "
            "typically dark with narrow pale bands, and is the large elapid most often "
            "encountered in Perth's wetland reserves.",
            "Its habitat has been heavily fragmented by drainage and urban expansion, which "
            "concentrates both snakes and people around the remaining swamps.",
            "Bites are regularly reported and well managed; deaths are rare.",
        ],
        rep="Thirteenth on the composite ranking, and the least potent tiger snake form in the "
            "1979 series on the saline figure.",
        adjust=("hold", "Rank 13 holds at 13"),
        reason=[
            "This page exists to make one methodological point that the whole ranking depends "
            "on, and this species states it most plainly. Its two LD50 figures differ by more "
            "than fifty per cent: 0.194 mg/kg in saline against 0.124 mg/kg when 0.1% bovine "
            "serum albumin is added to the diluent [Bro79]. The animal has not changed. Only "
            "the carrier protein in the syringe has.",
            "Albumin reduces adsorption of venom protein onto glass and plastic, so more of the "
            "nominal dose reaches the mouse. Published rankings mix the two columns freely, "
            "and species move several places depending on which is quoted. Route matters more "
            "still: intravenous figures for the same venom can be an order of magnitude lower "
            "than subcutaneous, and for some viperids the gap exceeds a hundredfold.",
            "Before any human correction is applied, then, the list already carries a spread "
            "from laboratory technique that is comparable in size to the biological differences "
            "it claims to be measuring. The human adjustment does not introduce uncertainty "
            "into a precise ranking; it is applied to one that was never precise.",
        ],
        points=[
            "Saline and albumin figures for this one subspecies differ by over fifty per cent "
            "[Bro79].",
            "Rankings that quote whichever column is lower will systematically flatter certain "
            "species.",
            "Subcutaneous is the route most like a real bite, which is why it is preferred "
            "here, but it is also the noisiest.",
            "Clinically it is managed as a tiger snake, like every other form in the complex.",
        ],
    ),
    dict(
        rank=14,
        name="Black mamba",
        binomial="Dendroaspis polylepis",
        region="Eastern, southern and parts of western sub-Saharan Africa",
        length="2.5 m typical, to 4.3 m",
        ld50=[("Subcutaneous, saline", "0.32 mg/kg", "Bro79")],
        animal=[
            "A long, slender, grey to olive-brown snake named for the black lining of its "
            "mouth rather than its skin. It is diurnal, alert, exceptionally fast over short "
            "distances, and uses a fixed home refuge - a termite mound, a hollow tree, a roof "
            "cavity - which it defends.",
            "It takes hyrax, bushbabies, rodents and birds, striking repeatedly and releasing. "
            "It will climb readily. Its reputation for aggression is overstated, but a snake "
            "that is cornered between a person and its own refuge behaves in a way that looks "
            "very much like it.",
            "It is among the most feared animals in sub-Saharan Africa, and the folklore "
            "around it is correspondingly unreliable.",
        ],
        rep="Usually described as having a bite that is almost invariably fatal without "
            "antivenom, yet it sits only fourteenth on the murine ranking - an apparent "
            "mismatch that the popular literature resolves by ignoring the LD50.",
        adjust=("up", "Rank 14 rises to 5"),
        reason=[
            "The mamba is the largest promotion on the list, and the murine figure understates "
            "it on three counts at once. Its neurotoxins include long-chain alpha-neurotoxins, "
            "the subclass that binds the human receptor with high affinity and takes no "
            "orthology discount [Sil18]. It adds dendrotoxins, which block presynaptic "
            "potassium channels and cause transmitter release to run away - the sweating, "
            "fasciculation and salivation that make the clinical picture distinctive. And it "
            "delivers all of it in large volume from a very large snake.",
            "The clinical course is fast. In the best available review of documented cases, "
            "onset of symptoms usually occurred within sixty minutes, and the commonest "
            "features were reduced respiratory function, sweating and paralysis [Aal21]. A "
            "species that can arrest a 70 kg adult's breathing within the hour is not well "
            "described by a per-kilogram figure three times the inland taipan's.",
            "One correction runs the other way, and it is worth stating plainly. The claim of "
            "near-certain death without antivenom is not well supported: in that same review, "
            "twenty-five of twenty-nine reported patients survived, though twenty-six received "
            "antivenom [Aal21]. The selection bias in published case reports is obvious. The "
            "honest position is that the mamba is badly underranked by the assay and somewhat "
            "overranked by its folklore.",
        ],
        points=[
            "Long-chain alpha-neurotoxins bind the human muscle receptor with high affinity, "
            "unlike the short-chain toxins of the sea snakes [Sil18].",
            "Dendrotoxins block presynaptic potassium channels, producing autonomic features "
            "that no other snake on this list generates.",
            "Reported onset is typically within an hour of the bite [Aal21].",
            "Venom yield and striking reach are both far greater than for any Australian elapid "
            "above it on the list.",
        ],
    ),
    dict(
        rank=15,
        name="Chappell Island tiger snake",
        binomial="Notechis ater serventyi",
        region="Chappell Island, Furneaux Group, Bass Strait",
        length="To 2.0 m, the largest tiger snake form",
        ld50=[("Subcutaneous, saline", "0.338 mg/kg", "Bro79")],
        animal=[
            "A giant island form restricted to one small island in Bass Strait, and the "
            "clearest case of diet-driven evolution among Australian elapids. Chappell Island "
            "supports an enormous breeding colony of short-tailed shearwaters, and the snakes "
            "live on the chicks.",
            "The chicks are available for only a few weeks each summer. The snakes gorge during "
            "that window and fast for the remainder of the year, and selection for the gape to "
            "swallow a large chick has produced the biggest tiger snakes in existence - roughly "
            "double the mass of mainland animals.",
            "Human contact is limited to researchers and occasional visitors. There is no "
            "clinical series.",
        ],
        rep="Fifteenth on the composite ranking, and the least potent of the tiger snake forms "
            "tested in 1979 [Bro79].",
        adjust=("down", "Rank 15 falls to 16"),
        reason=[
            "This snake is the most elegant natural experiment on the list. Its venom is a "
            "third less potent in mice than the mainland tiger snake's, and the reason is not "
            "mysterious: for twelve thousand years its prey has been a seabird chick, taken in "
            "a burrow, which neither fights back nor runs away. The selection pressure that "
            "maintains mammal-potent venom was simply lifted.",
            "That is the whole argument of this volume, visible in a single genus. Venom "
            "potency against mice tracks how recently and how hard a lineage has been selected "
            "to kill mice. Where the prey shifts, the number moves - within one species "
            "complex, over an evolutionary instant, with no change in the clinical syndrome a "
            "bitten human would experience.",
            "The modest downward adjustment reflects that avian-adapted neurotoxins have no "
            "particular claim on human receptors, and that the procoagulant component is the "
            "slower group D type. But the ranking position was never the interesting thing "
            "about this animal.",
        ],
        points=[
            "Feeds almost exclusively on short-tailed shearwater chicks during a brief summer "
            "window, then fasts.",
            "Gape selection for large chicks has produced the largest-bodied tiger snakes "
            "known.",
            "Its reduced murine potency correlates with the loss of mammalian prey, which is "
            "the central thesis of this volume stated as a controlled comparison.",
            "Retains the group D procoagulant and myotoxic components of the complex.",
        ],
    ),
    dict(
        rank=16,
        name="Common death adder",
        binomial="Acanthophis antarcticus",
        region="Eastern, southern and western Australia",
        length="0.7-1.0 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.338 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.4 mg/kg", "Bro79")],
        animal=[
            "An elapid that has converged completely on viper morphology: short, thick-bodied, "
            "broad triangular head, vertical pupil, and a thin tail tip used as a lure. It "
            "lies buried in leaf litter or sand with only the head and caudal lure exposed and "
            "waits, twitching the tail to draw a lizard or bird within reach.",
            "The strike is the fastest of any Australian snake. Unlike the active foragers "
            "above it on this list, it does not flee when approached - its entire strategy is "
            "to remain unseen - which is why a high proportion of bites are to people who stood "
            "on or beside one.",
            "Diet is dominated by lizards, with birds and small mammals taken as available.",
        ],
        rep="Sixteenth on the murine ranking, and consistently listed among the world's most "
            "venomous snakes on the strength of the 0.4 mg/kg figure.",
        adjust=("down", "Rank 16 falls to 19"),
        reason=[
            "The death adder is the clearest rodent-bias case among the Australian elapids, and "
            "it falls for the same reason the sea snakes do. Its venom is almost purely "
            "neurotoxic, with no procoagulant and little myotoxic activity, and the lethal "
            "fraction is postsynaptic alpha-neurotoxin acting at the muscle nicotinic receptor.",
            "Postsynaptic blockade is competitive and reversible. Antivenom displaces the toxin, "
            "and even in its absence the block decays provided ventilation is maintained - which "
            "is the opposite of the krait's position seven places above. Death adder paralysis "
            "is clinically established in humans and genuinely dangerous, but it is the form of "
            "paralysis that modern supportive care handles best.",
            "Fry and colleagues screened Acanthophis antarcticus venom across human nicotinic "
            "receptor subtypes and found no bias toward any particular prey lineage [Zde19], "
            "consistent with its generalist diet. The animal is dangerous because of where it "
            "sits and how well it is hidden, not because the venom is exceptional against a "
            "primate.",
        ],
        points=[
            "Venom is dominated by reversible postsynaptic alpha-neurotoxins, with no "
            "procoagulant component.",
            "Paralysis responds to antivenom and to supportive ventilation, unlike presynaptic "
            "krait or taipan envenoming.",
            "Ambush habit and refusal to flee make it disproportionately likely to be trodden "
            "on.",
            "Receptor screening shows no prey-lineage bias, matching a generalist lizard and "
            "bird diet [Zde19].",
        ],
    ),
    dict(
        rank=17,
        name="Gwardar",
        binomial="Pseudonaja nuchalis",
        region="Arid and semi-arid Australia, most of the continental interior",
        length="1.2-1.5 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.338 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.473 mg/kg", "Bro79")],
        animal=[
            "The western or northern brown snake of the arid interior, and the most widely "
            "distributed large elapid in Australia. It is extremely variable in colour and "
            "pattern - banded, plain, orange, grey, black-headed - and the name has historically "
            "covered what are now recognised as several species.",
            "Like its eastern congener it is fast, nervous and a rodent specialist, and it has "
            "benefited from introduced mice and from pastoral development. It is nocturnal in "
            "the hottest months.",
            "It accounts for a substantial share of serious envenomings across remote Australia, "
            "where the distance to antivenom is the dominant clinical variable.",
        ],
        rep="Seventeenth on the murine ranking, and usually presented as a lesser relative of "
            "the eastern brown snake on a figure nearly ten times higher.",
        adjust=("up", "Rank 17 rises to 10"),
        reason=[
            "The gwardar rises for exactly the reason the eastern brown does, and the size of "
            "the gap between them in mice is itself the evidence. Pseudonaja venoms carry group "
            "C prothrombin activators, the enzymes that act on human prothrombin without "
            "requiring the victim's factor V [Isb10], and rodents are poor reporters of that "
            "mechanism at realistic doses [Sil22].",
            "Human gwardar envenoming produces venom-induced consumption coagulopathy that is "
            "clinically indistinguishable in kind from eastern brown snake envenoming, even "
            "though the murine figures differ by a factor of nine. The assay is scoring these "
            "two venoms on their non-procoagulant fractions, which differ considerably, while "
            "being blind to the fraction that puts people in intensive care, which does not.",
            "Recent work has found comparable divergence within Pseudonaja textilis itself, with "
            "Queensland populations forming rapid but weak clots in human plasma where "
            "south-eastern populations form strong ones [Zde25]. The implication is that the "
            "genus cannot be ranked meaningfully on a single number from a single venom pool.",
        ],
        points=[
            "Carries the same group C prothrombin activator class as the eastern brown snake "
            "[Isb10].",
            "Produces full consumption coagulopathy in humans despite a murine figure nine "
            "times higher than its congener's.",
            "Procoagulant strength varies between populations within the genus, so a single "
            "pooled figure misrepresents all of them [Zde25].",
            "Remoteness, not venom potency, is the main determinant of outcome across its "
            "range.",
        ],
    ),
    dict(
        rank=18,
        name="Lowland copperhead",
        binomial="Austrelaps superbus",
        region="Tasmania, Victoria, south-eastern South Australia",
        length="1.2-1.5 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.5 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.56 mg/kg", "Bro79")],
        animal=[
            "A moderately built elapid of cold, wet country - the species that remains active "
            "at lower temperatures than any other Australian snake, and the one most likely to "
            "be found abroad on an overcast Tasmanian morning. Colour ranges from coppery "
            "through olive to black, with pale-edged lateral scales.",
            "It eats frogs and lizards, including other snakes, and hunts in marshland, tussock "
            "and the margins of irrigation channels. It is reluctant to bite and tends to "
            "retreat into cover rather than stand.",
            "Bites are uncommon and rarely severe, though it is fully capable of lethal "
            "envenoming.",
        ],
        rep="Eighteenth on the murine ranking, and the species whose popular billing least "
            "matches its clinical record.",
        adjust=("hold", "Rank 18 holds at 18"),
        reason=[
            "The copperhead is included on these lists because it was in the 1979 series, and "
            "its position illustrates the tail of the distribution rather than anything about "
            "the animal. Its venom has presynaptic neurotoxic activity and anticoagulant rather "
            "than procoagulant effects, with some myotoxicity.",
            "Neither direction of correction applies strongly. There is no group C procoagulant "
            "to be underrated, and no short-chain neurotoxin dominance to be discounted. What "
            "there is instead is a thin clinical evidence base: the species bites few people, "
            "those bites are mostly managed without incident, and the pharmacology of human "
            "envenoming has never been characterised in the way the taipans and tiger snakes "
            "have.",
            "That is worth saying explicitly rather than inventing a direction of travel. For "
            "perhaps a third of the species on any murine ranking, the right human-adjusted "
            "answer is that nobody knows, and the apparent precision of the LD50 is doing work "
            "that no clinical evidence supports.",
        ],
        points=[
            "Venom is anticoagulant rather than procoagulant, so the group C and D distinction "
            "does not apply.",
            "Remains active at lower ambient temperatures than any other Australian snake.",
            "Takes other snakes as prey, which may bear on the composition of its neurotoxic "
            "fraction.",
            "Human envenoming is too infrequent and too well managed to support a confident "
            "adjustment either way.",
        ],
    ),
    dict(
        rank=19,
        name="Indian cobra",
        binomial="Naja naja",
        region="India, Pakistan, Sri Lanka, Bangladesh, Nepal",
        length="1.0-1.5 m, to 2.2 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.5 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.565 mg/kg", "Bro79")],
        animal=[
            "The spectacled cobra: one of the four species that account for most Indian "
            "snakebite mortality, and the most culturally embedded snake in the world. It "
            "hoods when threatened, holding a vertical posture that is both display and threat, "
            "and it occupies rice fields, village margins, granaries and termite mounds.",
            "It is a generalist, taking rodents, frogs, birds and other snakes, and it does "
            "well in human-modified landscapes for the same reason the brown snakes do. Most "
            "bites occur on agricultural land or inside dwellings, frequently to people with no "
            "footwear.",
            "Unlike the kraits, it produces severe local effects: pain, swelling, blistering "
            "and often extensive necrosis requiring debridement or amputation.",
        ],
        rep="Nineteenth on the murine ranking - near the bottom of the list - while killing "
            "more people than any species above it except possibly the krait.",
        adjust=("up", "Rank 19 rises to 7"),
        reason=[
            "The cobra's position is the single most distorted on the ranking, and the "
            "correction is pharmacologically specific rather than epidemiological. Naja naja "
            "venom is rich in long-chain alpha-neurotoxins, and it is precisely this subclass "
            "whose affinity for the human muscle receptor is preserved: the human-rodent gap "
            "documented for short-chain toxins does not extend to the long-chain ones [Sil18].",
            "So a venom that performs only moderately in a mouse carries the toxin class best "
            "placed to paralyse a human. Add a large gland, a long strike and a bite that "
            "frequently delivers a full dose into a barefoot agricultural worker hours from a "
            "hospital, and the figure of 0.565 mg/kg becomes actively misleading.",
            "The necrotic component compounds it. Cytotoxic three-finger toxins and "
            "phospholipases destroy tissue around the bite site, producing a morbidity burden - "
            "amputation, chronic ulceration, loss of livelihood - that the LD50 does not even "
            "attempt to measure, because its only endpoint is death.",
        ],
        points=[
            "Long-chain alpha-neurotoxins retain high affinity at the human muscle nicotinic "
            "receptor, unlike the short-chain class [Sil18].",
            "Paralysis is postsynaptic and therefore reversible with antivenom and ventilation, "
            "which is the one factor arguing against promotion.",
            "Cytotoxins produce severe local necrosis, a major source of permanent disability "
            "invisible to a lethality assay.",
            "Shares its habitat with barefoot agricultural workers, which converts moderate "
            "potency into very large absolute mortality.",
        ],
    ),
    dict(
        rank=20,
        name="Dugite",
        binomial="Pseudonaja affinis",
        region="South-western Western Australia and offshore islands",
        length="1.5-2.0 m",
        ld50=[("Subcutaneous, 0.1% BSA", "0.56 mg/kg", "Bro79"),
              ("Subcutaneous, saline", "0.66 mg/kg", "Bro79")],
        animal=[
            "The brown snake of the Perth coastal plain and the south-west, typically olive to "
            "grey-brown with scattered dark scales and a darker head. It is abundant in "
            "suburban Perth, where it lives on introduced house mice in gardens, verges and "
            "vacant lots.",
            "Like the other Pseudonaja it is fast, alert and inclined to flee, and like them it "
            "has prospered from European settlement. Island populations in the Recherche "
            "Archipelago show the dwarfing and dietary narrowing familiar from the tiger "
            "snakes.",
            "It accounts for a large share of Western Australian snakebite presentations.",
        ],
        rep="Twentieth and last on the composite ranking, with a figure twelve times the "
            "eastern brown snake's.",
        adjust=("up", "Rank 20 rises to 15"),
        reason=[
            "The dugite closes the list where it opened a theme: a Pseudonaja ranked low on a "
            "mouse assay while carrying the procoagulant machinery that the assay cannot see. "
            "It produces venom-induced consumption coagulopathy in humans through the same "
            "group C prothrombin activator class as its congeners [Isb10], and the murine "
            "figure of 0.660 mg/kg reflects the fractions that are not doing the clinical work.",
            "It also makes a point about where these snakes live. The three brown snakes on "
            "this list are the three species here with the greatest overlap with dense human "
            "settlement, and all three are ranked by the assay well below sea snakes that "
            "almost nobody will ever meet. Rank seventeen and rank twenty on a list of "
            "dangerous snakes are, between them, bitten by more people than every marine "
            "species above them combined.",
            "That is the finding this volume keeps arriving at from different directions. The "
            "murine LD50 is a real measurement, carefully made, of a real property. It is simply "
            "not a measurement of the thing its popular rankings claim to report.",
        ],
        points=[
            "Carries the group C prothrombin activator class common to the genus [Isb10].",
            "Thrives on introduced house mice in suburban Perth, placing it in constant contact "
            "with people.",
            "Island populations show the same dwarfing and prey narrowing as the island tiger "
            "snakes.",
            "Ranked last here while contributing more envenomings than most species above it.",
        ],
    ),
]

REFERENCES = [
    ("Cov81", "Covacevich J, McDowell SB, Tanner C, Mengden GA. The relationship of the "
              "taipan, Oxyuranus scutellatus, and the small-scaled snake, Oxyuranus "
              "microlepidotus (Serpentes: Elapidae). In: Banks CB, Martin AA, editors. "
              "Proceedings of the Melbourne Herpetological Symposium. Melbourne: "
              "Zoological Board of Victoria; 1981. p. 160\u2013168."),
    ("Bro79b", "Broad AJ, Sutherland SK, Tanner C, Covacevich J. Electrophoretic, enzyme, "
               "and preliminary toxicity studies of the venom of the small-scaled snake, "
               "Parademansia microlepidota (Serpentes: Elapidae), with additional data on "
               "its distribution. Mem Queensl Mus. 1979;19:319\u2013329."),
    ("Sut83", "Sutherland SK. Australian Animal Toxins: the creatures, their toxins and care "
              "of the poisoned patient. Melbourne: Oxford University Press; 1983."),
    ("Bar14", "Barber CM, Madaras F, Turnbull RK, Morley T, Dunstan N, Allen L, Kuchel T, "
              "Mirtschin P, Hodgson WC. Comparative studies of the venom of a new taipan "
              "species, Oxyuranus temporalis, with other members of its genus. Toxins. "
              "2014;6(7):1979\u20131995."),
    ("Ham80", "Hamilton RC, Broad AJ, Sutherland SK. Effects of Australian eastern brown "
              "snake (Pseudonaja textilis) venom on the ultrastructure of nerve terminals "
              "on the rat diaphragm. Aust J Exp Biol Med Sci. 1980;58(5):491\u2013500."),
    ("Avi25", "Afroz A, Jackson TNW, Watt AD. Trends in injury hospitalisations due to contact "
              "with snakes in Australia, 2002 to 2020: a registry data analysis for the "
              "Australian Venomous Injuries Project (AVIP). PLoS Negl Trop Dis. "
              "2025;19(12):e0013763."),
    ("Asp20", "Johnston CI, Ryan NM, Page CB, Buckley NA, Brown SGA, O'Leary MA, Isbister GK. "
              "The Australian Snakebite Project, 2005&ndash;2015 (ASP-20). Med J Aust. "
              "2017;207(3):119&ndash;125."),
    ("Gol02", "Gold BS, Dart RC, Barish RA. Bites of venomous snakes. N Engl J Med. "
              "2002;347(5):347&ndash;356. Dry-bite proportions as cited in the Toxicon review "
              "of dry bites."),
    ("Who16", "World Health Organization Regional Office for South-East Asia. Guidelines for "
              "the management of snakebites. 2nd ed. New Delhi: WHO; 2016."),
    ("Mir06", "Mirtschin PJ, Dunstan N, Hough B, et al. Venom yields from Australian and some "
              "other species of snakes. Ecotoxicology. 2006;15(6):531&ndash;538."),
    ("Wik26m", "Many-banded krait. Wikipedia. Accessed 2026."),
    ("Wik26c", "Collett's snake. Wikipedia. Accessed 2026."),
    ("She93", "Shea G, Shine R, et al. Family Elapidae. In: Fauna of Australia, Volume 2A: "
              "Amphibia and Reptilia. Canberra: Australian Government Publishing Service; "
              "1993. p. 35."),
    ("Sut01", "Sutherland SK, Tibballs J. Australian animal toxins. 2nd ed. Melbourne: Oxford "
              "University Press; 2001."),
    ("Tan15", "Tan CH, Tan NH, Tan KY, Kwong KO. Antivenom cross-neutralization of the venoms "
              "of Hydrophis schistosus and Hydrophis curtus, two common sea snakes in "
              "Malaysian waters. Toxins. 2015;7(2):572."),
    ("Wik26h", "Hydrophis schistosus. Wikipedia. Accessed 2026."),
    ("Asp31", "Isbister GK, Chiew AL, Noonan P, Buckley NA, Brown SGA. Early cardiovascular "
              "collapse after envenoming by snakes in Australia, 2005&ndash;2020: an "
              "observational study (ASP-31). Med J Aust. 2025;222(6):295&ndash;302."),
    ("Ahm08", "Ahmed SM, Ahmed M, Nadeem A, Mahajan J, Choudhary A, Pal J. Emergency "
              "treatment of a snake bite: pearls from literature. J Emerg Trauma Shock. "
              "2008;1(2):97&ndash;105."),
    ("Gna12", "Gnanathasan A, Rodrigo C, Peranantharajah T, Coonghe A. Saw-scaled viper bites "
              "in Sri Lanka: is it a different subspecies? Clinical evidence from an "
              "authenticated case series. Am J Trop Med Hyg. 2012;86(2):254&ndash;257."),
    ("Fai17", "Faiz MA, Ahsan MF, Ghose A, Rahman MR, Amin R, Hossain M, et al. Bites by the "
              "monocled cobra, Naja kaouthia, in Chittagong Division, Bangladesh: "
              "epidemiology, clinical features of envenoming and management of 70 identified "
              "cases. Am J Trop Med Hyg. 2017;96(4):876&ndash;884."),
    ("Tan23", "Tansuwannarat P, Tongpoo A, Phongsawad S, Sriapha C, Wananukul W, "
              "Trakulsrichai S. A retrospective cohort study of cobra envenomation: clinical "
              "characteristics, treatments, and outcomes. Toxins. 2023;15(7):468."),
    ("Wik26k", "Common krait. Wikipedia. Accessed 2026."),
    ("Wik26b", "Banded krait. Wikipedia. Accessed 2026."),
    ("Aal21",
     "Aalten M, Bakhuis CFJ, Asaggau I, Wulfse M, van Binsbergen MF, Arntz ERAN, et al. "
     "The clinical course and treatment of black mamba (Dendroaspis polylepis) envenomations: "
     "a narrative review. Clin Toxicol. 2021;59(10):860-8."),
    ("Bar12",
     "Barber CM, Isbister GK, Hodgson WC. Solving the 'brown snake paradox': in vitro "
     "characterisation of Australasian snake presynaptic neurotoxin activity. Toxicol Lett. "
     "2012;210(3):318-23."),
    ("Cal12",
     "Calvete JJ, et al. Snake venomics of two poorly known Hydrophiinae: comparative "
     "proteomics of the venoms of terrestrial Toxicocalamus longissimus and marine Hydrophis "
     "cyanocinctus. J Proteomics. 2012;75(13):4091-101. PMID 22643073."),
    ("Cal15",
     "Laustsen AH, et al. Danger in the reef: proteome, toxicity, and neutralization of the "
     "venom of the olive sea snake, Aipysurus laevis. Toxicon. 2015;107(Pt B):187-96. "
     "PMID 26169672."),
    ("Mae74",
     "Maeda N, Tamiya N. The primary structure of the toxin Laticauda semifasciata III, a weak "
     "and reversibly acting neurotoxin from the venom of a sea snake, Laticauda semifasciata. "
     "Biochem J. 1974;141(2):389-400."),
    ("Nea17",
     "Neale V, Sotillo J, Seymour JE, Wilson D. The venom of the spine-bellied sea snake "
     "(Hydrophis curtus): proteome, toxin diversity and intraspecific variation. Int J Mol "
     "Sci. 2017;18(12):2695."),
    ("Tam72",
     "Tamiya N, et al. The isolation, properties and amino acid sequence of erabutoxin c, a "
     "minor neurotoxic component of the venom of a sea snake Laticauda semifasciata. Biochem "
     "J. 1972;130(2):547-55."),
    ("Tan17",
     "Tan CH, Wong KY, Tan KY, Tan NH. Venom proteome of the yellow-lipped sea krait, "
     "Laticauda colubrina from Bali: insights into subvenomic diversity, venom antigenicity "
     "and cross-neutralization by antivenom. J Proteomics. 2017;166:48-58."),
    ("Tan19",
     "Tan CH, et al. Venom proteome of spine-bellied sea snake (Hydrophis curtus) from Penang, "
     "Malaysia: toxicity correlation, immunoprofiling and cross-neutralization by sea snake "
     "antivenom. Toxins. 2019;11(1):3."),
    ("Bar13",
     "Barber CM, Isbister GK, Hodgson WC. Alpha neurotoxins. Toxicon. 2013;66:47-58."),
    ("Bro79",
     "Broad AJ, Sutherland SK, Coulter AR. The lethality in mice of dangerous Australian and "
     "other snake venom. Toxicon. 1979;17(6):661-4."),
    ("Eru18",
     "Erulu VE, Okumu MO, Ochola FO, Gikunju JK. Revered but poorly understood: a case report "
     "of Dendroaspis polylepis (black mamba) envenomation in Watamu, Malindi Kenya, and a "
     "review of the literature. Trop Med Infect Dis. 2018;3(3):104."),
    ("Bar16",
     "Barber CM, Ahmad Rusmili MR, Hodgson WC. Isolation and pharmacological characterization "
     "of alpha-elapitoxin-Ot1a, a short-chain postsynaptic neurotoxin from the venom of the "
     "western desert taipan, Oxyuranus temporalis. Toxins. 2016;8(3):58."),
    ("Isb10",
     "Isbister GK, et al. Factor deficiencies in venom-induced consumption coagulopathy "
     "resulting from Australian elapid envenomation: Australian Snakebite Project (ASP-10). "
     "J Thromb Haemost. 2010;8(11). PMID 20831619."),
    ("Isb15",
     "Isbister GK, Maduwage K, Scorgie FE, Shahmy S, Mohamed F, Abeysinghe C, et al. Venom "
     "concentrations and clotting factor levels in a prospective cohort of Russell's viper "
     "bites with coagulopathy. PLoS Negl Trop Dis. 2015;9(8):e0003968."),
    ("Joh22",
     "Johnston CI, Tasoulis T, Isbister GK. Australian sea snake envenoming causes myotoxicity "
     "and non-specific systemic symptoms - Australian Snakebite Project (ASP-24). Front "
     "Pharmacol. 2022;13:816795."),
    ("Pra05",
     "Prasarnpun S, Walsh J, Awad SS, Harris JB. Envenoming bites by kraits: the biological "
     "basis of treatment-resistant neuromuscular paralysis. Brain. 2005;128(Pt 12):2987-96."),
    ("Wei25",
     "Weinstein SA, et al. Envenoming by a captive inland taipan, Oxyuranus microlepidotus "
     "(McCoy, 1879), Elapidae. A case report, observations on clinical efficacy of expired "
     "antivenom and review of O. microlepidotus envenoming. Toxicon. 2025. Reviews the eleven "
     "to twelve formally documented cases. Author list beyond the first unverified."),
    ("Mir84",
     "Mirtschin P. Envenomation by the inland taipan, Oxyuranus microlepidotus. Med J Aust. "
     "1984;141(12-13):850-1."),
    ("Hoj10",
     "Hojer J, Tran Hung H, Warrell D. Life-threatening hyponatremia after krait bite "
     "envenoming - a new syndrome. Clin Toxicol (Phila). 2010;48(9):956-8."),
    ("Kul14",
     "Kularatne SAM, Hettiarachchi R, Dalpathadu J, Mendis ASV, Appuhamy PDSAN, Zoysa HDJ, "
     "Maduwage K, Weerasinghe VS, de Silva A. Enhydrina schistosa (Elapidae: Hydrophiinae), "
     "the most dangerous sea snake in Sri Lanka: three case studies of severe envenoming. "
     "Toxicon. 2014;77:78-86."),
    ("Tod19",
     "Multiple thromboembolic strokes in a toddler associated with Australian eastern brown "
     "snake envenomation. 2019. Author list unverified."),
    ("Mur17",
     "Murray BJ. Venom: the heroic search for Australia's deadliest snake. Sydney: Echo "
     "Publishing; 2017. Source for the Budden and Rosendale cases."),
    ("Gan09",
     "Gan M, O'Leary MA, Brown SGA, Jacoby T, Spain D, Tankel A, et al. Envenoming by the "
     "rough-scaled snake (Tropidechis carinatus): a series of confirmed cases. Med J Aust. "
     "2009;191(3):183-6."),
    ("Tri71",
     "Trinca GF, et al. The rough-scaled snake (Tropidechis carinatus): a dangerously venomous "
     "Australian snake. Med J Aust. 1971. Twelve authentic human bites with one fatality. "
     "Author list beyond the first unverified."),
    ("Wil21",
     "The clinical course and treatment of black mamba (Dendroaspis polylepis) envenomations: "
     "a narrative review. Clin Toxicol (Phila). 2021. Author list unverified."),
    ("Mam26",
     "Dendroaspis polylepis [Internet]. Wikipedia; cited 2026 Dec 21. Summarises the historical "
     "series of 75 cases with 21 deaths, the 1962 introduction of mamba-specific antivenom, and "
     "the Pienaar survival without antivenom in 1998."),
    ("Swi17",
     "An unexpected case of black mamba (Dendroaspis polylepis) bite in Switzerland. Case Rep "
     "Crit Care. 2017. Author list unverified."),
    ("Cap23",
     "Captive black mamba (Dendroaspis polylepis) bite leading to respiratory failure. 2023. "
     "Author list unverified."),
    ("Sea25",
     "Conflict between sea snakes and humans on the coast of West Bengal and Odisha, India: "
     "perception, attitudes and incidents. Trans R Soc Trop Med Hyg. 2025;119(6):671-8. "
     "Author list unverified."),
    ("Sri13",
     "Enhydrina schistosa (Elapidae: Hydrophiinae), the most dangerous sea snake in Sri Lanka: "
     "three case studies of severe envenoming. Toxicon. 2013. Author list unverified."),
    ("Lak26",
     "Venom in isolation: extreme potency of the world's only lake-dwelling sea snake "
     "(Hydrophis semperi). J Venom Anim Toxins Incl Trop Dis. 2026. Collates the Indian, "
     "Malaysian and Sri Lankan sea snake case counts. Author list unverified."),
    ("Mal19",
     "Antivenom cross-neutralisation and clinical features of sea snake envenoming in Malaysian "
     "waters. 2019. Author list unverified."),
    ("The26",
     "Beaked sea snake: Hydrophis schistosus venom and facts [Internet]. thesea.org; cited "
     "2026 Dec 21. Gives average yields of 8 to 9 mg against an estimated adult human lethal "
     "dose of about 1.5 mg."),
    ("Naj25",
     "Neuromuscular and cytotoxic effects of common cobra (Naja naja) bites in rural Sri Lanka. "
     "2025. Author list unverified."),
    ("Baw04",
     "Bawaskar HS, Bawaskar PH. Envenoming by the common krait (Bungarus caeruleus) and Asian "
     "cobra (Naja naja): clinical manifestations and their management in a rural setting. "
     "Wilderness Environ Med. 2004;15(4):257-66."),
    ("Icu18",
     "Ophthalmoplegia and prolonged ventilation in neurotoxic snake envenoming. Indian J Crit "
     "Care Med. 2018. Author list unverified."),
    ("Kin22",
     "King cobra and snakebite envenomation: on the natural history, human-snake relationship "
     "and medical importance of Ophiophagus hannah. 2022. Records nine clinical reports between "
     "1971 and 2020. Author list unverified."),
    ("Kin24",
     "Frequency, geographical distribution, clinical characteristics, antivenom utilisation and "
     "outcomes of king cobra (Ophiophagus hannah) bites in Malaysia. PLoS Negl Trop Dis. 2024. "
     "Author list unverified."),
    ("Phi24",
     "A fatal snakebite envenomation due to king cobra (Ophiophagus hannah) in the Eastern "
     "Visayas, Philippines. Toxicon. 2024. Author list unverified."),
    ("Jam05",
     "Observation of snakebite victims: is twelve hours still necessary? Western Australian "
     "series; dugite as the commonest cause of envenoming. 2005. Author list unverified."),
    ("Pim16",
     "A venomous snakebite case in Australia supports the efficacy of Sutherland's original "
     "1979 pressure immobilisation first aid. 2016. Reports a Pseudechis australis series "
     "without fatalities. Author list unverified."),
    ("Wik26r",
     "Rough-scaled snake [Internet]. Wikipedia; cited 2026 Dec 21. Resemblance to the keelback; "
     "2016 genetic analysis placing Notechis as closest relative."),
    ("Asp16",
     "Johnston CI, O'Leary MA, Brown SGA, Currie BJ, Halkidis L, Whitaker R, et al. Death adder "
     "envenoming causes neurotoxicity not reversed by antivenom - Australian Snakebite Project "
     "(ASP-16). PLoS Negl Trop Dis. 2012;6(9):e1841."),
    ("Azd26",
     "The 10 most venomous snakes in the world [Internet]. a-z-animals.com; cited 2026 Dec 21. "
     "Gives black mamba venom yield as 100 to 400 mg per bite."),
    ("Bri26",
     "LD50 test: venom yields and lethal doses [Internet]. University of Bristol school of "
     "chemistry web project; cited 2026 Dec 21. Gives death adder yields up to 180 mg and the "
     "inland taipan maximum recorded yield of 110 mg."),
    ("Asp20",
     "Johnston CI, Ryan NM, Page CB, Buckley NA, Brown SGA, O'Leary MA, et al. The Australian "
     "Snakebite Project, 2005-2015 (ASP-20). Med J Aust. 2017;207(3):119-25."),
    ("Asp14",
     "Allen GE, Brown SGA, Buckley NA, O'Leary MA, Page CB, Currie BJ, et al. Clinical effects "
     "and antivenom dosing in brown snake (Pseudonaja spp.) envenoming - Australian Snakebite "
     "Project (ASP-14). PLoS One. 2012;7(12):e53188."),
    ("Sut92",
     "Sutherland SK. Deaths from snake bite in Australia, 1981-1991. Med J Aust. "
     "1992;157(11-12):740-6."),
    ("Myn97",
     "Envenoming by Chinese krait (Bungarus multicinctus) and banded krait (B. fasciatus) in "
     "Myanmar. Trans R Soc Trop Med Hyg. 1997;91(6):686-8. Author list unverified."),
    ("Kra24",
     "Urgent administration of antivenom following proven krait bites in Southeast Asia "
     "irrespective of neurotoxic symptoms. PLoS Negl Trop Dis. 2024;18:e0012079. "
     "Author list unverified."),
    ("Str26",
     "Inland taipan: habitat, behaviour and bite risk; most venomous snakes ranked by LD50 "
     "[Internet]. strangeanimals.info; cited 2026 Dec 21. Quotes a 70 kg extrapolated lethal "
     "dose of 1.75 mg alongside a 12 mg figure and both 100- and 200-person yield claims."),
    ("Str26b",
     "Ranking the most venomous snakes by toxicity [Internet]. strangeanimals.info; cited "
     "2026 Dec 21. Gives the estimated human lethal dose as 12 mg dry weight."),
    ("Fad26",
     "Taipans: species, venom, bites, characteristics, behavior [Internet]. "
     "ioa.factsanddetails.com; cited 2026 Dec 21. Gives an estimated human lethal dose of 3 mg."),
    ("Rou24",
     "Oukkache N, Chgoury F, Lalaoui M, Ghalim N, Ejouaoudi R. Evaluation of the lethal "
     "potency of scorpion and snake venoms and comparison between intraperitoneal and "
     "intravenous injection routes. Toxins. 2014;6(6):1873-81. Confirms the ordering "
     "intracerebral < intravenous < intraperitoneal < intramuscular < subcutaneous."),
    ("Lod24",
     "List of dangerous snakes. Wikipedia, cited 2026 Dec 21. Tabulates subcutaneous, "
     "intravenous and other murine LD50 columns from Broad et al. 1979 and later compilations, "
     "and states the convention that the subcutaneous figure is the one most applicable to "
     "actual bites."),
    ("Ran13",
     "Ranawaka UK, Lalloo DG, de Silva HJ. Neurotoxicity in snakebite - the limits of our "
     "knowledge. PLoS Negl Trop Dis. 2013;7(10):e2302."),
    ("Sil16a",
     "Silva A, Maduwage K, Sedgwick M, Pilapitiya S, Weerawansa P, Dahanayaka NJ, et al. "
     "Neuromuscular effects of common krait (Bungarus caeruleus) envenoming in Sri Lanka. "
     "PLoS Negl Trop Dis. 2016;10(2):e0004368."),
    ("Sil16b",
     "Silva A, Johnston C, Kuruppu S, Kneisz D, Maduwage K, Kleifeld O, et al. Clinical and "
     "pharmacological investigation of myotoxicity in Sri Lankan Russell's viper (Daboia "
     "russelii) envenoming. PLoS Negl Trop Dis. 2016;10(12):e0005172."),
    ("Sil17",
     "Silva A, Hodgson WC, Isbister GK. Antivenom for neuromuscular paralysis resulting from "
     "snake envenoming. Toxins. 2017;9(4):143."),
    ("Sil18",
     "Silva A, Hodgson WC, Isbister GK. Defining the role of post-synaptic alpha-neurotoxins "
     "in paralysis due to snake envenoming in humans. Cell Mol Life Sci. 2018;75(23):4465-78."),
    ("Sil22",
     "Silva A, Hodgson WC, Tasoulis T, Isbister GK. Rodent lethality models are problematic "
     "for evaluating antivenoms for human envenoming. Front Pharmacol. 2022;13:830384."),
    ("Wik26",
     "Wikipedia contributors. List of dangerous snakes: world's most venomous snakes "
     "[Internet]. Wikimedia Foundation; cited 2026 Dec 20. Compiled from Broad et al. 1979, "
     "the Australian Venom Research Unit, and Fry's LD50 compilation sorted by route of "
     "injection."),
    ("Tie21",
     "Tiemensma M, Byard RW. Fatal sea snake envenomation. Am J Forensic Med Pathol. "
     "2021;42(4):401-4."),
    ("Zde19",
     "Zdenek CN, Harris RJ, Kuruppu S, Youngman NJ, Dobson JS, Debono J, et al. A taxon-specific "
     "and high-throughput method for measuring ligand binding to nicotinic acetylcholine "
     "receptors. Toxins. 2019;11(10):600. doi:10.3390/toxins11100600."),
    ("Zde25",
     "Zdenek CN, et al. X marks the clot: evolutionary and clinical implications of divergences "
     "in procoagulant Australian elapid snake venoms. 2025. PMC12390032."),
    ("Jon25", "Jones L, Lay M, Seneci L, Hodgson WC, Koludarov I, Senoner T, Soria R, Fry BG. "
              "Neurotoxic sleight of fang: differential antivenom efficacy against mamba "
              "(Dendroaspis spp.) venom spastic-paralysis presynaptic/synaptic vs. "
              "flaccid-paralysis postsynaptic effects. Toxins. 2025;17(10):481."),
    ("Mor25", "Morecroft H, Zdenek CN, Chowdhury A, Dunstan N, Hay C, Fry BG. X marks the "
              "clot: evolutionary and clinical implications of divergences in procoagulant "
              "Australian elapid snake venoms. Toxins. 2025;17(8):417."),
    ("You22", "Youngman NJ, Llinas J, Haworth M, Gillett A, Jones L, Walker AA, Fry BG. "
              "Untangling interactions between Bitis vipers and their prey using "
              "coagulotoxicity against diverse vertebrate plasmas. Toxicon. 2022."),
    ("Zde23", "Zdenek CN, Rodrigues CFB, Bourke LA, Tanaka-Azevedo AM, Monagle P, Fry BG. "
              "Children and snakebite: snake venom effects on adult and paediatric plasma. "
              "Toxins. 2023;15(2):158."),
    ("Uq25",  "University of Queensland. Some snake venoms behave very differently in humans. "
              "UQ News, 15 October 2025. Reports a thromboelastography study of Asian pit "
              "viper thrombin-like enzymes across human, rodent, avian and amphibian plasmas; "
              "the primary paper has not been read. See Open questions."),
    ("Uku13", "Ukuwela KDB, de Silva A, Mumpuni, Fry BG, Lee MSY, Sanders KL. Molecular "
              "evidence that the deadliest sea snake Enhydrina schistosa (Elapidae: "
              "Hydrophiinae) consists of two convergent species. Mol Phylogenet Evol. "
              "2013;66(1):262\u2013269."),
    ("Rog17", "Rogalski A, Soerensen C, op den Brouw B, Lister C, Dashevsky D, Arbuckle K, "
              "Gloria A, Zdenek CN, Casewell NR, Gutierrez JM, Wuster W, Ali SA, Masci P, "
              "Rowley P, Frank N, Fry BG. Differential procoagulant effects of saw-scaled "
              "viper (Serpentes: Viperidae: Echis) snake venoms on human plasma and the "
              "narrow taxonomic ranges of antivenom efficacies. Toxicol Lett. 2017;280:159\u2013170."),
    ("Har21a", "Harris RJ, Fry BG. Electrostatic resistance to alpha-neurotoxins conferred "
               "by charge reversal mutations in nicotinic acetylcholine receptors. Proc R Soc "
               "B. 2021;288(1942):20202703."),
    ("Har21b", "Harris RJ, Nekaris KAI, Fry BG. Monkeying around with venom: an increased "
               "resistance to alpha-neurotoxins supports an evolutionary arms race between "
               "Afro-Asian primates and sympatric cobras. BMC Biol. 2021;19(1):253."),
    ("Kha20", "Khan MA, Dashevsky D, Kerkkamp H, Kordis D, de Bakker MAG, Wouters R, van "
              "Thiel J, op den Brouw B, Vonk FJ, Kini RM, Nazir J, Fry BG, Richardson MK. "
              "Widespread evolution of molecular resistance to snake venom alpha-neurotoxins "
              "in vertebrates. Toxins. 2020;12(10):638."),
    ("Gla25", "Glanville J, Bellin M, Pletnev S, Zhang B, Andrade JC, Kim S, Tsao D, "
              "Verardi R, Bedi R, Liao S, Newland R, Bayless NL, Youssef S, Tully ES, "
              "Bylund T, Kim S, Hirou H, Liu T, Kwong PD. Snake venom protection by a "
              "cocktail of varespladib and broadly neutralizing human antibodies. Cell. "
              "2025. doi:10.1016/j.cell.2025.03.050."),
    ("Bus95", "Bush B. Australia\u2019s venomous snakes: the modern myth, or are you a man "
              "or a mouse? Monitor. 1995;7(1):12\u201318. Updated September 2004; read on the "
              "author\u2019s site, wa-snakes.com."),
]
