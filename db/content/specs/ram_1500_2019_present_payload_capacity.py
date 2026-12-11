"""Generation spec page: 2019-present Ram 1500 payload capacity. Covers 2019, 2024, 2025 and 2026; maximum figures copied from Ram's 2019 catalog, the 2024 fact sheet and the 2025 and 2026 payload and towing charts. Chart cells by cab, bed and GVWR left out: columns could not be matched with certainty."""
KIND = "generation"
GEN = '2019-present'
KEY = ('ram', '1500', 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = 'Ram 1500 Payload Capacity by Year: 2019, 2024, 2025, 2026'
SEO_TITLE = 'Ram 1500 Payload Capacity by Year: 2019, 2024, 2025, 2026'
META = "Ram 1500 payload capacity from Ram's own documents: up to 2,300 lb for 2019 and 2024, 2,370 lb for 2025 and 2,360 lb for 2026, by engine."

FAQ = [('What is the payload capacity of a 2026 Ram 1500?',
  "Up to 2,360 lb. Ram's 2026 chart lists 2,360 lb for the 3.6L V6 (Quad Cab 4x2), 1,930 lb for the 3.0L Hurricane, 1,650 lb for the 5.7L HEMI V8 with eTorque and 1,490 "
  'lb for the Hurricane High Output.'),
 ('What is the payload capacity of a 2025 Ram 1500?',
  "Up to 2,370 lb. Ram's 2025 chart lists 2,370 lb for the 3.6L V6 (Quad Cab 4x2), 1,980 lb for the 3.0L Hurricane and 1,520 lb for the Hurricane High Output."),
 ('What is the payload capacity of a 2024 Ram 1500?', "Ram's 2024 fact sheet states up to 2,300 lb for the lineup."),
 ('What is the payload capacity of a 2019 Ram 1500?', "Ram's 2019 catalog states a maximum payload of up to 2,300 lb, when properly equipped."),
 ('Where is the payload of my own truck?',
  "On the yellow Tire and Loading Information label on the driver's door jamb. It is lower than the published maximum on most trucks, because options add weight.")]

PAGE = {'gen_label': '2019, 2024–2026',
 'answer': 'A 2026 Ram 1500 carries up to 2,360 lb and a 2025 up to 2,370 lb, both figures Ram prints for the 3.6L V6 Quad Cab 4x2. For 2019 and 2024 Ram states a '
           'lineup maximum of 2,300 lb.',
 'covers': 'Model years 2019, 2024, 2025 and 2026',
 'not_covered': "2020 to 2023: Ram's documents for these years are not on this page yet. Figures by cab, bed, GVWR and 4x2 or 4x4, the Ram 1500 Classic, the TRX and the "
                'Ram 1500 REV are not on this page.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2024', '2019': 'y2019'},
 'sections': [{'id': 'y2026',
               'h': '2026 Ram 1500 maximum payload by engine',
               'table': {'head': ['Engine', 'Maximum payload', 'Condition Ram prints'],
                         'rows': [['3.6L Pentastar V6 with eTorque', '2,360 lb', 'Quad Cab 4x2', 1],
                                  ['3.0L I6 Twin Turbo Hurricane (SO)', '1,930 lb', 'None printed beside the figure', 1],
                                  ['5.7L HEMI V8 with eTorque', '1,650 lb', 'None printed beside the figure', 1],
                                  ['3.0L I6 Twin Turbo Hurricane H/O', '1,490 lb', 'None printed beside the figure', 1]]},
               'notes': ["Ram's 2026 chart is labelled Ram Tradesman 1500 (4x2/4x4)."]},
              {'id': 'y2025',
               'h': '2025 Ram 1500 maximum payload by engine',
               'table': {'head': ['Engine', 'Maximum payload', 'Condition Ram prints'],
                         'rows': [['3.6L Pentastar V6 with eTorque', '2,370 lb', 'Quad Cab 4x2', 2],
                                  ['3.0L I6 Twin Turbo Hurricane (SO)', '1,980 lb', 'None printed beside the figure', 2],
                                  ['3.0L I6 Twin Turbo Hurricane H/O', '1,520 lb', 'None printed beside the figure', 2]]},
               'notes': ["Ram's 2025 chart footnote says its figures are Tradesman maximum towing and payload information."]},
              {'id': 'y2024',
               'h': '2024 Ram 1500 maximum payload',
               'table': {'head': ['What Ram states', 'Figure'], 'rows': [['Maximum payload, whole lineup', 'Up to 2,300 lb', 3]]},
               'notes': ["Ram's 2024 fact sheet gives the lineup maximum only."]},
              {'id': 'y2019',
               'h': '2019 Ram 1500 maximum payload',
               'table': {'head': ['What Ram states', 'Figure', 'Wording'], 'rows': [['Maximum payload, whole lineup', 'Up to 2,300 lb', 'When properly equipped', 4]]}}],
 'check': ["Read the yellow Tire and Loading Information label on the driver's door jamb. It gives the combined weight of occupants and cargo your truck should never "
           'exceed.',
           'Add up passengers, cargo, accessories fitted after the truck was built and any trailer tongue weight, and keep the total under that label figure.',
           "Ram's 2025 and 2026 charts say figures apply when properly equipped and that trailer weight and payload ratings are mutually exclusive.",
           'A tonneau cover, bed rack or hitch counts against payload once it is on the truck.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
 'sources': [('Ram, 2026 Ram 1500 payload and towing weight capacities chart',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/towing/towing-capacity-guide/brochure/26MY_Ram_1500_PayTow_2.3.pdf'),
             ('Ram, 2025 Ram 1500 payload and towing weight capacities chart',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/towing/towing-capacity-guide/brochure/25MY_Ram_1500_Customer_PayTow_2.0.pdf'),
             ('Stellantis Media, 2024 Ram 1500 Fact Sheet (7 Sep 2023)', 'https://www.media.stellantisnorthamerica.com/newsrelease.do?id=25190'),
             ('Ram, 2019 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/global/pdf/brochure/19MY%20Ram%201500%20DT%20eBrochure.pdf')],
 'reviewed': '2026-12-10'}
