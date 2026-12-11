"""Generation spec page: 2024-present Ford Ranger oil capacity, model year by model year. Figures copied from Ford's 2026 technical specification sheet."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Oil capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2026 Ford Ranger Oil Capacity by Engine'
SEO_TITLE = '2026 Ford Ranger Oil Capacity by Engine'
META = "Ford Ranger engine oil capacity from Ford's 2026 spec sheet: 5.6 quarts for the 2.3L, 6.0 quarts for the 2.7L V6 and 7.0 quarts for the Raptor's 3.0L V6."

FAQ = [('How much oil does a 2026 Ranger 2.3L take?', "5.6 quarts (5.3 liters) including the filter, by Ford's 2026 sheet."),
 ('How much oil does a 2026 Ranger 2.7L V6 take?', '6.0 quarts (5.7 liters) including the filter.'),
 ('How much oil does a 2026 Ranger Raptor take?', '7.0 quarts (6.6 liters) including the filter.'),
 ('What about the 2024 and 2025 Ranger?',
  "Ford's 2024 and 2025 sheets do not print an oil capacity or grade. Use the capacities section of the owner's manual for those years.")]

PAGE = {'gen_label': '2026',
 'answer': "The 2026 Ford Ranger takes 5.6 quarts of engine oil with the 2.3L EcoBoost, 6.0 quarts with the 2.7L EcoBoost V6 and 7.0 quarts with the Raptor's "
           "3.0L V6, filter included, by Ford's specification sheet. The sheet does not print the oil grade.",
 'covers': 'Model year 2026',
 'not_covered': "Model years 2024 and 2025: Ford's sheets for those years print no oil capacity. The oil grade is not printed for any year.",
 'years': {'2026': 'y2026'},
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger oil capacity, including filter',
               'table': {'head': ['Engine', 'Oil capacity (quarts)', 'Oil capacity (liters)'],
                         'rows': [['2.3L EcoBoost I-4', '5.6 qt', '5.3 L', 1],
                                  ['2.7L EcoBoost V6', '6.0 qt', '5.7 L', 1],
                                  ['3.0L EcoBoost V6 (Raptor)', '7.0 qt', '6.6 L', 1]]},
               'notes': ["Ford's row is headed oil capacity, including filter."]}],
 'check': ["Look up the oil grade and specification in the capacities and specifications section of your owner's manual before you buy oil.",
           'After an oil change, fill short of the listed capacity, run the engine briefly, wait, then top up to the upper mark on the dipstick.',
           'Your engine is named on the window sticker.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['floor-mats', 'seat-covers'],
 'reviewed': '2026-12-06',
 'sources': [('Ford, 2026 Ranger Technical Specifications (v1.0, 13 Jan 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_Ranger%20Technical_Specs.pdf')]}
