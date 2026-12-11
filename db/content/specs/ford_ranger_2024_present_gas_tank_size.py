"""Generation spec page: 2024-present Ford Ranger gas tank size, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2024–2026 Ford Ranger Gas Tank Size by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Gas Tank Size by Year'
META = "Ford Ranger fuel tank size from Ford's 2024, 2025 and 2026 spec sheets: 18.7 gallons (printed as 18 for 2025) and 20.3 gallons for the 2026 Raptor."

FAQ = [('How big is the gas tank on a 2024 Ford Ranger?', "18.7 gallons with either engine, by Ford's 2024 sheet."),
 ('How big is the gas tank on a 2025 Ford Ranger?', "Ford's 2025 sheet prints 18 gallons for both engines. The 2024 and 2026 sheets print 18.7 gallons."),
 ('How big is the gas tank on a 2026 Ford Ranger?', '18.7 gallons with the 2.3L or the 2.7L, and 20.3 gallons as a Ranger Raptor.'),
 ('What fuel does the Ranger take?', 'The 2024 and 2025 sheets print 87 octane as the recommended fuel for the 2.3L and the 2.7L.')]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024 to 2026 Ford Ranger holds 18.7 gallons of fuel with the 2.3L or 2.7L EcoBoost, by Ford's 2024 and 2026 specification sheets; the 2025 sheet "
           'prints 18 gallons. The 2026 Ranger Raptor holds 20.3 gallons.',
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger fuel tank capacity',
               'table': {'head': ['Engine', 'Fuel tank capacity'],
                         'rows': [['2.3L EcoBoost I-4 and 2.7L EcoBoost V6', '18.7 gal', 1], ['3.0L V6 (Raptor only)', '20.3 gal', 1]]}},
              {'id': 'y2025',
               'h': '2025 Ranger fuel tank capacity',
               'table': {'head': ['Engine', 'Fuel capacity'],
                         'rows': [['2.3-liter EcoBoost I-4', '18 gallons', 2], ['2.7-liter EcoBoost V6', '18 gallons', 2]]},
               'notes': ["Ford's 2025 sheet prints a whole number; the sheets for the years before and after print 18.7 gallons for the same engines."]},
              {'id': 'y2024',
               'h': '2024 Ranger fuel tank capacity',
               'table': {'head': ['Engine', 'Fuel capacity'],
                         'rows': [['2.3-liter EcoBoost I-4', '18.7 gallons', 3], ['2.7-liter EcoBoost V6', '18.7 gallons', 3]]}}],
 'check': ['Confirm the engine on your window sticker: the Raptor is the only version with the larger tank.',
           "The capacities section of your owner's manual gives the tank size for your year.",
           'A fill from the low-fuel warning takes less than the full capacity because some fuel remains in the tank.',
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
