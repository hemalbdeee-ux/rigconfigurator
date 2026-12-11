"""Generation spec page: 2021-present Ford Bronco roof load limit. Figures copied from Ford's 2026 technical specification sheet."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'bronco', 'roof-load-limit')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Bronco', 'Roof load limit'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2026 Ford Bronco Roof Load Limit'
SEO_TITLE = '2026 Ford Bronco Roof Load Limit: Dynamic and Static'
META = "Ford Bronco roof load from Ford's 2026 spec sheet: 110 lb with the vehicle in motion and 450 lb static for hard-top models. No rating for the soft top."

FAQ = [('How much weight can a Ford Bronco roof hold?',
  "Ford's 2026 sheet prints 110 lb with the vehicle in motion and 450 lb static, for the 2-door and 4-door hard top."),
 ('Can I put a roof top tent on a Bronco?',
  'The static figure, 450 lb on the hard top, is the one that applies when parked; the tent and rack must also stay within 110 lb while driving. Ford prints '
  'no rating for the soft top.'),
 ('Does tire size change the roof rating?',
  'Yes. Ford notes that the 450 lb static rating of the 4-door hard top is not available when the truck has the 35-inch (315/70R17) tire.'),
 ('Does the weight of the rack count?',
  'A roof load is normally the rack plus what is on it, and the rack has its own rating. Use the lowest of the figures, and check the loading section of your '
  "owner's manual.")]

PAGE = {'gen_label': '2026',
 'answer': "The 2026 Ford Bronco hard top has a roof load of 110 lb with the vehicle in motion and 450 lb static, on both the 2-door and the 4-door, by Ford's "
           'specification sheet. Ford prints no roof load for the 4-door soft top.',
 'covers': 'Model year 2026',
 'not_covered': "Model years 2021 to 2025 are not on this page yet. Ford's 2022 sheet prints no roof load.",
 'years': {'2026': 'y2026'},
 'sections': [{'id': 'y2026',
               'h': '2026 Bronco roof load',
               'intro': 'Ford prints these figures in pounds under Roof Load in the interior dimensions table.',
               'table': {'head': ['Rating', '2-door hard top', '4-door hard top', '4-door soft top'],
                         'rows': [['Dynamic (vehicle in motion)', '110 lb', '110 lb', '—', 1],
                                  ['Static', '450 lb', '450 lb (not available with the 35-inch, 315/70R17 tire)', '—', 1]]},
               'notes': ['A dash is what Ford prints for the soft top.',
                         "Ford's footnote on the 4-door static figure: this rating is not available when equipped with the 35-inch (315/70R17) tire."]}],
 'check': ['Confirm whether your Bronco has the hard top or the soft top, and which tire it has.',
           'Add the weight of the rack, the mounts and the cargo, and keep the total under the dynamic figure when driving.',
           'A roof rack or roof top tent has its own rating; use the lowest figure.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['roof-racks', 'cargo-boxes', 'bike-racks'],
 'reviewed': '2026-12-06',
 'sources': [('Ford, 2026 Bronco Technical Specifications (v1.0, 18 Feb 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_Bronco_Technical_Specifications.pdf')]}
