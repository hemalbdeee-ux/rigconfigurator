"""Generation spec page: 2024-present Ford Ranger payload capacity, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2024–2026 Ford Ranger Payload Capacity by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Payload Capacity by Year'
META = "Ford Ranger payload from Ford's 2024, 2025 and 2026 spec sheets: up to 1,805 lb for 2024, 1,788 lb for 2025 and 1,763 lb as a 2026 4x4."

FAQ = [('What is the payload of a 2024 Ford Ranger?', "Up to 1,805 lb as a 4x2 and 1,711 lb as a 4x4, by Ford's 2024 sheet."),
 ('What is the payload of a 2025 Ford Ranger?', "Up to 1,788 lb as a 4x2 and 1,684 lb as a 4x4, by Ford's 2025 sheet."),
 ('What is the payload of a 2026 Ford Ranger?', 'Up to 1,763 lb as a 4x4 with the 2.3L, 1,513 lb with the 2.7L V6 and 1,373 lb as a Raptor.'),
 ('Where is the payload of my own truck?',
  "On the Tire and Loading Information label on the driver's door jamb. It is lower than the maximum once options are counted.")]

PAGE = {'gen_label': '2024–2026',
 'answer': "A Ford Ranger carries up to 1,805 lb of payload for 2024, 1,788 lb for 2025 and 1,763 lb as a 2026 4x4, by Ford's specification sheets. The figure "
           'depends on drive, engine and options.',
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger payload',
               'intro': "Ford's 2026 engine table gives the available maximum 4x4 payload by engine.",
               'table': {'head': ['Engine', 'Available maximum 4x4 payload'],
                         'rows': [['2.3L EcoBoost I-4', '1,763 lb', 1], ['2.7L EcoBoost V6', '1,513 lb', 1], ['3.0L EcoBoost V6 (Raptor)', '1,373 lb', 1]]},
               'notes': ["Ford's footnote: maximum payload varies and is based on accessories and vehicle configuration; see the label on the door jamb for "
                         'the carrying capacity of a specific vehicle.',
                         'A 2026 4x2 figure is not given here: the columns of the weights table in the 2026 sheet could not be matched to engines with '
                         'certainty.']},
              {'id': 'y2025',
               'h': '2025 Ranger payload',
               'table': {'head': ['Rating', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Maximum payload', '1,788 lb', '1,684 lb', 2], ['GVWR (2.3-liter)', '6,050 lb', '6,170 lb', 2]]}},
              {'id': 'y2024',
               'h': '2024 Ranger payload',
               'table': {'head': ['Rating', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Maximum payload', '1,805 lb', '1,711 lb', 3], ['GVWR (2.3-liter)', '6,050 lb', '6,170 lb', 3]]},
               'notes': ["Ford's 2024 and 2025 sheets print one maximum per drive type, without an engine split."]}],
 'check': ["Read the Tire and Loading Information label on the driver's door jamb. It gives the combined weight of occupants and cargo your truck should never "
           'exceed.',
           'Add up passengers, cargo, accessories fitted after the truck was built and any trailer tongue weight, and keep the total under that label figure.',
           'A tonneau cover, bed rack or hitch counts against payload once it is on the truck.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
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
