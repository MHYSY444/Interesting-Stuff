#!/usr/bin/env python3
"""Deriving a human lethal dose, and a ranking from it.

The circulating "human LD50" figures are murine mg/kg multiplied by 70. That
assumes a person is a large mouse. This module does the arithmetic differently:

  1. Where the literature gives a human lethal dose directly, use it.
  2. Otherwise take the murine subcutaneous figure, scale it to 70 kg, and
     multiply by a mechanism correction factor k.

k is not asserted. It is CALIBRATED on the six species for which both a murine
figure and a published human lethal dose exist, by k = HLD_published / (murine
x 70). Each unanchored class then borrows the k of the anchored class whose
mechanism it shares, and is marked as borrowed.

The ranking quantity is lethal doses per bite:

      LD/bite = delivered dose / human lethal dose

Delivered dose is used where it has been measured in people or by induced
biting. Where only a milking yield exists, delivered dose is taken as
DELIVERY_FRACTION of it, because a defensive bite is not a milking.
"""

DELIVERY_FRACTION = 0.33
BODY_KG = 70.0

# class -> (k, anchor species, anchor ref). k is None until calibrated.
CLASSES = {
    "procoag_C":    dict(anchor="Eastern brown snake",
                         desc="Group C prothrombin activator; needs no human factor V"),
    "presyn_krait": dict(anchor="Common krait",
                         desc="Presynaptic phospholipase; irreversible once bound"),
    "cobra":        dict(anchor="Indian cobra",
                         desc="Postsynaptic alpha-neurotoxin with cytotoxins"),
    "seasnake":     dict(anchor="Beaked sea snake",
                         desc="Postsynaptic neurotoxin with myotoxin"),
    "viper_fast":   dict(anchor="Russell's viper",
                         desc="Viper procoagulant; death in days"),
    "viper_slow":   dict(anchor="Saw-scaled viper",
                         desc="Viper haemorrhagin; death over weeks"),
    # borrowed, with the class each borrows from
    "elapid_triple": dict(borrows="procoag_C",
                          desc="Group C activator, presynaptic block and myotoxin together"),
    "procoag_D":     dict(borrows="procoag_C", factor=1.5,
                          desc="Group D activator; requires human factor Va first"),
    "mamba":         dict(borrows="cobra",
                          desc="Dendrotoxins and fasciculins; rapid respiratory failure"),
    "crotalid":      dict(borrows="viper_slow", factor=6.0,
                          desc="Crotalid haemorrhagin; tissue loss more than death"),
    "myotoxic":      dict(borrows="seasnake", factor=2.6,
                          desc="Myotoxin without procoagulant; renal death over days"),
    "postsyn":       dict(borrows="cobra", factor=1.3,
                          desc="Postsynaptic block alone; reversible, no cytotoxicity"),
}

# name: murine_sc mg/kg, milking mg, delivered mg or None, class,
#       published human lethal dose mg or None, source note
SP = {
"Coastal taipan":      (0.099, 120,  None, "elapid_triple", None, "She93"),
"Black mamba":         (0.320, 300,  100,  "mamba",         None, "Azd26"),
"Inland taipan":       (0.025,  44,  None, "elapid_triple", None, "Str26"),
"Eastern brown snake": (0.053,   4,  1.0,  "procoag_C",     1.0,  "Asp14"),
"King cobra":          (1.800, 421,  None, "cobra",         None, "Wik26"),
"Many-banded krait":   (0.090,   4.4, None, "presyn_krait", None, "Wik26m"),
"Malayan krait":       (0.100,  25,  None, "presyn_krait",  None, "est"),
"Common krait":        (0.365,  22.7, 20.0, "presyn_krait", 6.0,  "Ahm08"),
"Tiger snakes":        (0.118,  35,  None, "procoag_D",     None, "Sut01"),
"Cape cobra":          (0.400, 150,  None, "cobra",         None, "est"),
"Russell's viper":     (0.200, 150,  63.0, "viper_fast",    15.0, "Who16"),
"Indian cobra":        (0.565, 136,  60.0, "cobra",         12.0, "Who16"),
"Beaked sea snake":    (0.164,  8.5, 6.1,  "seasnake",      1.5,  "Bro79"),
"Monocled cobra":      (0.280, 200,  None, "cobra",         None, "est"),
"Common death adder":  (0.400, 100,  None, "postsyn",       None, "Bri26"),
"Dubois' sea snake":   (0.044,   2,  None, "seasnake",      None, "est"),
"Eastern diamondback rattlesnake":
                       (11.40, 410,  None, "crotalid",      None, "Str26"),
"Saw-scaled viper":    (6.650,  60,  13.0, "viper_slow",    8.0,  "Who16"),
"Peron's sea snake":   (0.079,   2,  None, "seasnake",      None, "est"),
"Black-banded sea krait":
                       (0.111,   2,  None, "seasnake",      None, "est"),
"Yellow-bellied sea snake":
                       (0.067,   2,  None, "seasnake",      None, "est"),
"Mulga snake":         (2.380, 180,  62.0, "myotoxic",      None, "She93"),
"Rough-scaled snake":  (1.360,  15,  None, "procoag_D",     None, "Mir06"),
"Gwardar":             (0.473,   6.5, None, "procoag_C",    None, "Mir84"),
"Dugite":              (0.660,   6.5, None, "procoag_C",    None, "Mir84"),
"Banded krait":        (2.400, 110,  None, "presyn_krait",  None, "Wik26b"),
"Collett's snake":     (2.380,  30,  None, "myotoxic",      None, "Wik26c"),
"Spotted black snake": (2.130,  30,  None, "myotoxic",      None, "Mir06"),
"Red-bellied black snake":
                       (2.520,  37,  None, "myotoxic",      None, "Mir06"),
"Lowland copperhead":  (0.560,  25,  None, "postsyn",       None, "Mir06"),
}


def calibrate():
    """k for each anchored class, from the species with a published human dose."""
    k = {}
    for cls, meta in CLASSES.items():
        a = meta.get("anchor")
        if not a:
            continue
        murine, _milk, _dl, _c, hld, _src = SP[a]
        k[cls] = hld / (murine * BODY_KG)
    for cls, meta in CLASSES.items():
        if "borrows" in meta:
            k[cls] = k[meta["borrows"]] * meta.get("factor", 1.0)
    return k


K = calibrate()


def derive():
    out = {}
    for name, (murine, milk, dl, cls, hld_pub, src) in SP.items():
        naive = murine * BODY_KG
        hld = hld_pub if hld_pub is not None else naive * K[cls]
        delivered = dl if dl is not None else milk * DELIVERY_FRACTION
        out[name] = dict(
            murine=murine, milk=milk, delivered=delivered, cls=cls,
            naive=naive, hld=hld, k=K[cls], ratio=delivered / hld,
            anchored=hld_pub is not None, src=src,
            borrowed="borrows" in CLASSES[cls])
    return out


DERIVED = derive()
