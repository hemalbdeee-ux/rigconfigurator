"""Generation spec page: 2024-present Ford Ranger towing capacity, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2024–2026 Ford Ranger Towing Capacity by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Towing Capacity by Year'
META = "Ford Ranger towing from Ford's 2024, 2025 and 2026 spec sheets: 7,500 lb maximum in all three years, and 5,510 lb for the 2026 Ranger Raptor."

FAQ = [('How much can a 2024 Ford Ranger tow?', "Up to 7,500 lb, with 4x2 or 4x4, by Ford's 2024 specification sheet."),
 ('How much can a 2025 Ford Ranger tow?', "Up to 7,500 lb, with 4x2 or 4x4, by Ford's 2025 specification sheet."),
 ('How much can a 2026 Ford Ranger tow?', 'Up to 7,500 lb with the 2.3L or the 2.7L EcoBoost, and up to 5,510 lb as a Ranger Raptor.'),
 ('Does the engine change the Ranger tow rating?',
  'Not between the 2.3L and 2.7L in the 2026 sheet: both are listed at 7,500 lb. The 2024 and 2025 sheets print one maximum without an engine split.')]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024, 2025 or 2026 Ford Ranger tows up to 7,500 lb, by Ford's specification sheets for each year. The 2026 Ranger Raptor is listed at 5,510 lb. "
           'These are maximums for a properly equipped truck.',
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger towing capacity',
               'table': {'head': ['Engine', 'Available maximum conventional towing'],
                         'rows': [['2.3L EcoBoost I-4', '7,500 lb', 1], ['2.7L EcoBoost V6', '7,500 lb', 1], ['3.0L EcoBoost V6 (Raptor)', '5,510 lb', 1]]},
               'notes': ["Ford's footnote: when properly equipped; maximum towing varies based on cargo, vehicle configuration, accessories and number of "
                         'passengers.']},
              {'id': 'y2025',
               'h': '2025 Ranger towing capacity',
               'table': {'head': ['Rating', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Max towing', '7,500 lb', '7,500 lb', 2], ['GCWR (2.3-liter)', '12,370 lb', '12,590 lb', 2]]}},
              {'id': 'y2024',
               'h': '2024 Ranger towing capacity',
               'table': {'head': ['Rating', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Max towing', '7,500 lb', '7,500 lb', 3], ['GCWR (2.3-liter)', '12,370 lb', '12,590 lb', 3]]},
               'notes': ["Ford's 2024 and 2025 sheets print the maximum without a footnote and give the gross combination weight rating for the 2.3-liter "
                         'only.']}],
 'check': ["Check in your owner's manual what towing equipment the maximum figure needs for your year.",
           'The gross combination weight rating is the limit for the loaded truck and loaded trailer together.',
           'Tongue weight counts against payload, and the hitch receiver has its own rating; use the lowest figure.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'tonneau-covers', 'bed-racks'],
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
