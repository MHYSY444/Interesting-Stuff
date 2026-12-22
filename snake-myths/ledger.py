#!/usr/bin/env python3
"""The headline ledger.

Keyed by species name. Fields:

  bites    estimated bites per year, or the total ever documented
  deaths   estimated deaths per year, or the total ever documented
  untx     speculative probability of death if untreated
  tx6      speculative probability of death if treated within six hours
  harm     what the survivors are left with
  conf     how much weight the row will bear

Every figure is speculative and most are order-of-magnitude.
"""

LEDGER = {
 "Coastal taipan":        ("10-20", "0-1", "80-90%", "<1%",
                           "Bleeding, paralysis, muscle", "Good"),
 "Black mamba":           ("hundreds", "tens", "70-100%", "5-15%",
                           "Few survive untreated", "Moderate"),
 "Inland taipan":         ("~12 ever", "0 ever", "unknown", "0 of 12",
                           "Weeks in hospital", "None"),
 "King cobra":            ("tens", "a few", "50-75%", "2-5%",
                           "Necrosis at the bite", "Weak"),
 "Many-banded krait":     ("hundreds", "tens", "50-80%", "5-10%",
                           "Weeks ventilated", "Moderate"),
 "Malayan krait":         ("hundreds", "tens", "50-70%", "5%",
                           "Weeks ventilated; late sodium", "Weak"),
 "Common krait":          ("thousands", "100s+", "50-70%", "5-10%",
                           "Weeks ventilated", "Moderate"),
 "Tiger snakes":          ("100-200", "0-1", "30-40%", "<1%",
                           "Muscle and kidney", "Good"),
 "Cape cobra":            ("10s-100s", "tens", "40-60%", "5%",
                           "Respiratory failure", "Weak"),
 "Russell's viper":       ("10,000s+", "thousands", "15-25%", "1-3%",
                           "Dialysis; pituitary failure", "Moderate"),
 "Eastern brown snake":   ("500-1,000", "1-2", "30-50%", "<0.5%",
                           "Dialysis, from microangiopathy", "Good"),
 "Indian cobra":          ("10,000s+", "thousands", "20-30%", "2-5%",
                           "Amputation; debridement", "Moderate"),
 "Beaked sea snake":      ("hundreds", "tens", "30-50%", "5-10%",
                           "Kidney, from muscle breakdown", "Moderate"),
 "Monocled cobra":        ("thousands", "10s-100s", "20-30%", "2-5%",
                           "Amputation; sepsis", "Moderate"),
 "Common death adder":    ("10-20", "0", "30-50%", "~0",
                           "Usually full recovery", "Good"),
 "Dubois' sea snake":     ("very few", "0 ever", "unknown", "~0",
                           "Inferred, not observed", "None"),
 "Eastern diamondback rattlesnake":
                          ("~100", "0-1", "10-20%", "<1%",
                           "Tissue loss; amputation", "Good"),
 "Saw-scaled viper":      ("10,000s+", "thousands", "10-20%", "1-5%",
                           "Weeks of bleeding", "Moderate"),
 "Peron's sea snake":     ("very few", "0 ever", "unknown", "~0",
                           "Inferred, not observed", "None"),
 "Black-banded sea krait":("very few", "0 ever", "unknown", "~0",
                           "Inferred, not observed", "None"),
 "Yellow-bellied sea snake":
                          ("very few", "0 ever", "unknown", "~0",
                           "Inferred, not observed", "None"),
 "Mulga snake":           ("tens", "0", "5-10%", "<1%",
                           "Kidney, from muscle breakdown", "Moderate"),
 "Rough-scaled snake":    ("5-10", "0", "10-20%", "<1%",
                           "Muscle and bleeding", "Moderate"),
 "Gwardar":               ("see browns", "see browns", "10%", "<0.5%",
                           "Kidney", "Weak"),
 "Dugite":                ("tens", "0-1", "10%", "<0.5%",
                           "Kidney", "Moderate"),
 "Banded krait":          ("a few", "0-1", "20-30%", "2%",
                           "Days ventilated", "Weak"),
 "Collett's snake":       ("<5", "0 ever", "unknown", "~0",
                           "Muscle breakdown", "None"),
 "Spotted black snake":   ("a few", "0 ever", "unknown", "~0",
                           "Muscle breakdown", "None"),
 "Red-bellied black snake":("~100", "0", "1-2%", "~0",
                           "Weeks of muscle pain", "Moderate"),
 "Lowland copperhead":    ("a few", "0", "~1%", "~0",
                           "Usually full recovery", "Weak"),
}
