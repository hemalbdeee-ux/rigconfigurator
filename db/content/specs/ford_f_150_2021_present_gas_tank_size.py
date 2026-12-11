"""Generation spec page: 2021-present Ford F-150 gas tank size, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2021, 2024 and 2026 Ford F-150 Gas Tank Size by Model Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Gas Tank Size by Year'
META = "Ford F-150 fuel tank sizes from Ford's 2021, 2024 and 2026 sheets: 23, 26 or 36 gallons with the gas engines and 30.6 gallons as a PowerBoost hybrid."

FAQ = [('How big is the gas tank on a 2021 F-150?',
  '23, 26 or 36 gallons with the gas engines, depending on cab and box. The diesel has 26 gallons and the PowerBoost hybrid 30.6 gallons.'),
 ('How big is the gas tank on a 2024 F-150?',
  "Ford's 2024 sheet lists 36 gallons for the 2.7L, 3.5L EcoBoost and 5.0L, marked as not available with the 122-inch wheelbase, and 30.6 gallons for the "
  'hybrid.'),
 ('How big is the gas tank on a 2026 F-150?', '36 gallons on most trucks, 23 gallons on the short-wheelbase 2.7L and 5.0L, and 30.6 gallons on the hybrid.'),
 ('How do I know which tank my truck has?',
  "The window sticker lists the extended-range tank when fitted, and the capacities section of the owner's manual gives the tank sizes for your year.")]

PAGE = {'answer': "A Ford F-150 has a fuel tank of 23, 26 or 36 gallons with the gas engines and 30.6 gallons as a PowerBoost hybrid, by Ford's 2021, 2024 and 2026 "
           'specification sheets. The size depends on model year, cab and box.',
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 fuel tank capacity',
               'table': {'head': ['Engine', 'Fuel tank capacity'],
                         'rows': [['2.7L EcoBoost V6', '23.0 gal (122.5 in wheelbase); 36 gal (all others)', 1],
                                  ['5.0L V8', '23.0 gal (122.5 in wheelbase); 36 gal (all others)', 1],
                                  ['3.5L EcoBoost V6', '36.0 gal', 1],
                                  ['3.5L PowerBoost Full Hybrid V6', '30.6 gal', 1],
                                  ['3.5L EcoBoost V6 High Output', '36.0 gal', 1],
                                  ['5.2L supercharged V8', '36.0 gal', 1]]},
               'notes': ["Ford's 2026 fuel table prints the short wheelbase as 122.5 in."]},
              {'id': 'y2024',
               'h': '2024 F-150 fuel tank capacity',
               'table': {'head': ['Engine', 'Fuel tank capacity'],
                         'rows': [['2.7L EcoBoost V6', '36 gal (not available with the 122 in wheelbase)', 2],
                                  ['3.5L EcoBoost V6', '36 gal (not available with the 122 in wheelbase)', 2],
                                  ['5.0L V8', '36 gal (not available with the 122 in wheelbase)', 2],
                                  ['3.5L PowerBoost Full Hybrid V6', '30.6 gal', 2]]},
               'notes': ["Ford's 2024 sheet does not print the tank size of the 122-inch-wheelbase truck."]},
              {'id': 'y2021',
               'h': '2021 F-150 fuel tank capacity',
               'table': {'head': ['Engine', 'Fuel tank capacity'],
                         'rows': [['3.3L Ti-VCT V6', '23, 26 or 36 gal', 3],
                                  ['2.7L EcoBoost V6', '23, 26 or 36 gal', 3],
                                  ['3.5L EcoBoost V6', '23, 26 or 36 gal', 3],
                                  ['5.0L V8', '23, 26 or 36 gal', 3],
                                  ['3.0L Power Stroke V6 diesel', '26 gal', 3],
                                  ['3.5L PowerBoost Full Hybrid V6', '30.6 gal', 3]]},
               'notes': ["Ford's 2021 sheet says the tank depends on cab and box configuration, without saying which cab has which tank. The 36-gallon tank is "
                         'marked as not available with the 122-inch wheelbase.']}],
 'check': ['Pick your model year and engine.',
           "The capacities section of your owner's manual gives the tank size for your cab and box.",
           'A fill from the low-fuel warning takes less than the full capacity because some fuel remains in the tank.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'tonneau-covers'],
 'gen_label': '2021, 2024 and 2026',
 'reviewed': '2026-12-05',
 'covers': 'Model years 2021, 2024 and 2026',
 'sources': [('Ford, 2026 F-150 Technical Specifications (v1.1, 31 Mar 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_F150_Specs.pdf'),
             ('Ford, 2024 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-F-150-Technical-Specs.pdf'),
             ('Ford, 2021 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf')],
 'not_covered': "Model years 2022, 2023 and 2025: Ford's sheets for those years are not on this page yet. F-150 Lightning and, for 2021 and 2024, the Raptor "
                'are not in these sheets.'}
