"""Generation spec page: 2019-present Ram 1500 towing capacity. Covers 2019, 2024, 2025 and 2026; maximum figures copied from Ram's 2019 catalog, the 2024 fact sheet and the 2025 and 2026 payload and towing charts. Chart cells by cab, bed and axle ratio left out: columns could not be matched with certainty."""
KIND = "generation"
GEN = '2019-present'
KEY = ('ram', '1500', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = 'Ram 1500 Towing Capacity by Year: 2019, 2024, 2025, 2026'
SEO_TITLE = 'Ram 1500 Towing Capacity by Year: 2019, 2024, 2025, 2026'
META = "Ram 1500 towing capacity from Ram's own documents: up to 12,750 lb for 2019 and 2024, 11,570 lb for 2025 and 11,610 lb for 2026, by engine."

FAQ = [('What is the towing capacity of a 2026 Ram 1500?',
  "Up to 11,610 lb. Ram's 2026 chart lists 11,610 lb for the 3.0L Hurricane, 11,320 lb for the 5.7L HEMI V8 with eTorque, 10,000 lb for the Hurricane High Output and "
  '8,130 lb for the 3.6L V6 (Quad Cab 4x2).'),
 ('What is the towing capacity of a 2025 Ram 1500?',
  "Up to 11,570 lb. Ram's 2025 chart lists 11,570 lb for the 3.0L Hurricane, 9,920 lb for the Hurricane High Output and 8,110 lb for the 3.6L V6 (Quad Cab 4x2)."),
 ('What is the towing capacity of a 2024 Ram 1500?', "Ram's 2024 fact sheet states up to 12,750 lb for the lineup and calls it the available hybrid max towing figure."),
 ('What is the towing capacity of a 2019 Ram 1500?', "Ram's 2019 catalog states up to 12,750 lb, when properly equipped."),
 ('Is this the limit for my truck?',
  'No. These are the highest figures Ram published for each engine or lineup. The limit for your truck depends on its cab, bed, axle ratio and equipment and is in its '
  "owner's manual and on its door-jamb labels.")]

PAGE = {'gen_label': '2019, 2024–2026',
 'answer': "A 2026 Ram 1500 tows up to 11,610 lb and a 2025 up to 11,570 lb, both with the 3.0L Hurricane engine, by Ram's towing charts. For 2019 and 2024 Ram states a "
           'lineup maximum of 12,750 lb.',
 'covers': 'Model years 2019, 2024, 2025 and 2026',
 'not_covered': "2020 to 2023: Ram's documents for these years are not on this page yet. Figures by cab, bed, axle ratio and 4x2 or 4x4, the Ram 1500 Classic, the TRX "
                'and the Ram 1500 REV are not on this page.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2024', '2019': 'y2019'},
 'sections': [{'id': 'y2026',
               'h': '2026 Ram 1500 maximum towing by engine',
               'table': {'head': ['Engine', 'Maximum towing', 'Condition Ram prints'],
                         'rows': [['3.0L I6 Twin Turbo Hurricane (SO)', '11,610 lb', 'None printed beside the figure', 1],
                                  ['5.7L HEMI V8 with eTorque', '11,320 lb', 'None printed beside the figure', 1],
                                  ['3.0L I6 Twin Turbo Hurricane H/O', '10,000 lb', 'None printed beside the figure', 1],
                                  ['3.6L Pentastar V6 with eTorque', '8,130 lb', 'Quad Cab 4x2', 1]]},
               'notes': ["Ram's 2026 chart is labelled Ram Tradesman 1500 (4x2/4x4) and is marked SAE J2807 compliant."]},
              {'id': 'y2025',
               'h': '2025 Ram 1500 maximum towing by engine',
               'table': {'head': ['Engine', 'Maximum towing', 'Condition Ram prints'],
                         'rows': [['3.0L I6 Twin Turbo Hurricane (SO)', '11,570 lb', 'None printed beside the figure', 2],
                                  ['3.0L I6 Twin Turbo Hurricane H/O', '9,920 lb', 'None printed beside the figure', 2],
                                  ['3.6L Pentastar V6 with eTorque', '8,110 lb', 'Quad Cab 4x2', 2]]},
               'notes': ["Ram's 2025 chart footnote says its figures are Tradesman maximum towing and payload information."]},
              {'id': 'y2024',
               'h': '2024 Ram 1500 maximum towing',
               'table': {'head': ['What Ram states', 'Figure', 'Wording'],
                         'rows': [['Maximum towing, whole lineup', 'Up to 12,750 lb', 'Described as the available hybrid max towing figure', 3]]},
               'notes': ["Ram's 2024 fact sheet gives the lineup maximum only."]},
              {'id': 'y2019',
               'h': '2019 Ram 1500 maximum towing',
               'table': {'head': ['What Ram states', 'Figure', 'Wording'], 'rows': [['Maximum towing, whole lineup', 'Up to 12,750 lb', 'When properly equipped', 4]]},
               'notes': ["The towing chart by engine and axle ratio in Ram's 2019 catalog is not copied here: its columns could not be matched to cab and bed with "
                         'certainty.']}],
 'check': ['Pick your model year above, then find your engine.',
           "Ram's conditions on the 2025 and 2026 charts: figures apply when properly equipped, trailer weight capacities include a passenger weight of 300 lb, and "
           'trailer weight and payload ratings are mutually exclusive.',
           'The same charts calculate conventional hitch tongue weight as 10%, limit tongue weight on the Class IV hitch receiver to 1,100 lb and recommend a weight '
           'distributing system for trailers over 5,000 lb.',
           "Read the labels on the driver's door jamb: Ram says GAWR, GVWR and GCWR should never be exceeded.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'tonneau-covers', 'bed-racks'],
 'sources': [('Ram, 2026 Ram 1500 payload and towing weight capacities chart',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/towing/towing-capacity-guide/brochure/26MY_Ram_1500_PayTow_2.3.pdf'),
             ('Ram, 2025 Ram 1500 payload and towing weight capacities chart',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/towing/towing-capacity-guide/brochure/25MY_Ram_1500_Customer_PayTow_2.0.pdf'),
             ('Stellantis Media, 2024 Ram 1500 Fact Sheet (7 Sep 2023)', 'https://www.media.stellantisnorthamerica.com/newsrelease.do?id=25190'),
             ('Ram, 2019 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/global/pdf/brochure/19MY%20Ram%201500%20DT%20eBrochure.pdf')],
 'reviewed': '2026-12-10'}
