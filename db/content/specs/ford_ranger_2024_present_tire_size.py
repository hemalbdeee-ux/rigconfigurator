"""Generation spec page: 2024-present Ford Ranger tire size, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2024–2026 Ford Ranger Tire Size by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Tire Size by Model Year'
META = "Ford Ranger tire sizes from Ford's 2024, 2025 and 2026 spec sheets: 255/70R17 on XL and XLT, 255/65R18 on Lariat, LT285/70R17 on the 2026 Raptor."

FAQ = [('What size tires are on a Ford Ranger XL or XLT?', "255/70R17 all-terrain, standard in Ford's 2024 and 2026 sheets."),
 ('What size tires are on a Ford Ranger Lariat?', "255/65R18 all-terrain, standard in Ford's 2024 and 2026 sheets."),
 ('What size tires are on a 2026 Ranger Raptor?', 'LT285/70R17 all-terrain.'),
 ('What does the FX4 package change?',
  'In the 2026 sheet, an XLT with the FX4 Off-Road Package can have LT255/70R17 all-terrain OWL tires.')]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024 to 2026 Ford Ranger has 255/70R17 all-terrain tires as an XL or XLT and 255/65R18 as a Lariat, by Ford's specification sheets. The 2026 "
           'Ranger Raptor has LT285/70R17 tires.',
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger tire sizes',
               'table': {'head': ['Fitment', 'Tire', 'Series'],
                         'rows': [['Standard', '255/70R17 all-terrain', 'XL, XLT', 1],
                                  ['Standard', '255/65R18 all-terrain', 'Lariat', 1],
                                  ['Standard', 'LT285/70R17 all-terrain', 'Raptor', 1],
                                  ['Optional', 'LT255/70R17 all-terrain OWL', 'XLT with FX4 Off-Road Package only', 1]]}},
              {'id': 'y2025',
               'h': '2025 Ranger tire sizes',
               'table': {'head': ['Fitment', 'Tire', 'Series'],
                         'rows': [['Standard', '255/70R17 A/T BSW', 'Not printed', 2],
                                  ['Optional', '255/70R17 A/T BSW', 'Not printed', 2],
                                  ['Optional', '255/65R18 A/T BSW', 'Not printed', 2]]},
               'notes': ["Ford's 2025 sheet lists the tires without series names; its optional wheels are a 17-inch alloy and two 18-inch alloys."]},
              {'id': 'y2024',
               'h': '2024 Ranger tire sizes',
               'table': {'head': ['Fitment', 'Tire', 'Series'],
                         'rows': [['Standard', '255/70R17 A/T BSW', 'XL', 3],
                                  ['Standard', '255/70R17 A/T BSW', 'XLT', 3],
                                  ['Standard', '255/65R18 A/T BSW', 'Lariat', 3]]},
               'notes': ["The optional tire lines of Ford's 2024 sheet are left out: they could not be matched to their wheels with certainty.",
                         'A/T is all-terrain. Ford does not define BSW and OWL in these sheets.']}],
 'check': ["Read the size on the sidewall of the tires on the truck and on the Tire and Loading Information label on the driver's door jamb.",
           'Replace tires with the size, load index and speed rating on that label unless a tire professional advises otherwise.',
           'The door-jamb label also gives the cold inflation pressure.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards'],
 'covers': 'Model years 2024, 2025 and 2026',
 'not_covered': 'The 2024 and 2025 Ranger Raptor: Ford publishes separate Raptor sheets for those years, which are not on this page yet.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2024'},
 'reviewed': '2026-12-06',
 'sources': [('Ford, 2026 Ranger Technical Specifications (v1.0, 13 Jan 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_Ranger%20Technical_Specs.pdf'),
             ('Ford, 2025 Ranger Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025_Ford_Ranger_Technical_Specifications.pdf'),
             ('Ford, 2024 Ranger Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-Ranger-Technical-Specs.pdf')]}
