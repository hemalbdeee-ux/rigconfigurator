"""Generation spec page: 2021-present Ford F-150 engine oil type and capacity, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Oil type and capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2021, 2024 and 2026 Ford F-150 Oil Type and Capacity by Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Oil Type and Capacity'
META = "Ford F-150 oil capacity and grade from Ford's 2021, 2024 and 2026 sheets: 6 quarts for the V6 engines, 7.75 quarts for the 5.0L V8, 5W-30 in most."

FAQ = [('How much oil does an F-150 5.0L V8 take?', "7.75 quarts in Ford's 2021, 2024 and 2026 sheets. The 2021 and 2024 sheets name 5W-30 SAE GF6 oil."),
 ('How much oil does an F-150 EcoBoost take?',
  'The 2.7L and 3.5L EcoBoost V6 engines and the PowerBoost hybrid take 6 quarts with the filter in the 2021 and 2024 sheets, and 6.0 quarts in the 2026 '
  'sheet.'),
 ('What oil does a 2021 F-150 3.3L V6 take?',
  "6 quarts with the filter of 5W-20 SAE GF6, by Ford's 2021 sheet. It is the only engine in that sheet with 5W-20."),
 ('What oil grade does a 2026 F-150 use?',
  "Ford's 2026 sheet prints the capacity only. The grade for your engine is in the owner's manual and usually on the oil filler cap.")]

PAGE = {'gen_label': '2021, 2024 and 2026',
 'answer': "A Ford F-150 takes 6 quarts of engine oil with the 2.7L and 3.5L V6 engines and 7.75 quarts with the 5.0L V8, by Ford's 2021, 2024 and 2026 "
           'specification sheets. The 2021 and 2024 sheets name 5W-30 SAE GF6 for those engines; the 2021 3.3L V6 takes 5W-20 and the 2021 diesel 6.5 quarts '
           'of 5W-30 SAE FA4.',
 'covers': 'Model years 2021, 2024 and 2026',
 'not_covered': "Model years 2022, 2023 and 2025: Ford's sheets for those years are not on this page yet. The oil grade for 2026 is not printed in Ford's 2026 "
                'sheet.',
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 oil capacity',
               'table': {'head': ['Engine', 'Oil capacity (quarts)', 'Oil capacity (liters)'],
                         'rows': [['2.7L EcoBoost V6', '6.0 qt', '5.7 L', 1],
                                  ['5.0L V8', '7.75 qt', '7.33 L', 1],
                                  ['3.5L EcoBoost V6', '6.0 qt', '5.7 L', 1],
                                  ['3.5L PowerBoost Full Hybrid V6', '6.0 qt', '5.7 L', 1],
                                  ['3.5L EcoBoost V6 High Output', '6.0 qt', '5.7 L', 1],
                                  ['5.2L supercharged V8', '11.5 qt', '10.9 L', 1]]},
               'notes': ["Ford's 2026 sheet prints no oil grade and does not say whether the figures include the filter."]},
              {'id': 'y2024',
               'h': '2024 F-150 oil capacity and grade',
               'table': {'head': ['Engine', 'Oil service fill', 'Oil grade'],
                         'rows': [['2.7L EcoBoost V6', '6 quarts with filter', '5W-30 SAE GF6', 2],
                                  ['5.0L Ti-VCT V8', '7.75 quarts', '5W-30 SAE GF6', 2],
                                  ['3.5L EcoBoost V6', '6 quarts with filter', '5W-30 SAE GF6', 2],
                                  ['3.5L PowerBoost Full Hybrid V6', '6 quarts with filter', '5W-30 SAE GF6', 2]]}},
              {'id': 'y2021',
               'h': '2021 F-150 oil capacity and grade',
               'table': {'head': ['Engine', 'Oil service fill', 'Oil grade'],
                         'rows': [['3.3L Ti-VCT V6 FFV', '6 quarts with filter', '5W-20 SAE GF6', 3],
                                  ['2.7L EcoBoost V6', '6 quarts with filter', '5W-30 SAE GF6', 3],
                                  ['5.0L Ti-VCT V8', '7.75 quarts', '5W-30 SAE GF6', 3],
                                  ['3.0L Power Stroke V6 diesel', '6.5 quarts', '5W-30 SAE FA4', 3],
                                  ['3.5L EcoBoost V6', '6 quarts with filter', '5W-30 SAE GF6', 3],
                                  ['3.5L PowerBoost Full Hybrid V6', '6 quarts with filter', '5W-30 SAE GF6', 3]]},
               'notes': ['Ford prints "with filter" for the V6 gas engines only; the 5.0L and diesel cells give the quantity without that wording.']}],
 'check': ['Pick your model year and engine. The engine is named on the window sticker.',
           "Confirm the grade and specification in the capacities and specifications section of your owner's manual before you buy oil.",
           'After an oil change, fill short of the listed quantity, run the engine briefly, wait, then top up to the upper mark on the dipstick.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['floor-mats', 'seat-covers'],
 'reviewed': '2026-12-06',
 'sources': [('Ford, 2026 F-150 Technical Specifications (v1.1, 31 Mar 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_F150_Specs.pdf'),
             ('Ford, 2024 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-F-150-Technical-Specs.pdf'),
             ('Ford, 2021 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf')]}
