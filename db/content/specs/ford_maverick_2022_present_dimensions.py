"""Generation spec page: 2022-present Ford Maverick exterior dimensions, model year by model year. Figures copied from Ford's 2022, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2022-present'
KEY = ('ford', 'maverick', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Maverick', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = '2022, 2025 and 2026 Ford Maverick Dimensions by Model Year'
SEO_TITLE = '2022, 2025 and 2026 Ford Maverick Dimensions by Year'
META = "Ford Maverick length, width, height and wheelbase from Ford's 2022, 2025 and 2026 spec sheets: 199.7 to 200.9 in long, 83.5 in wide with mirrors."

FAQ = [('How long is a Ford Maverick?', '199.7 inches for 2022 and 199.8 inches for 2025 and 2026. The Tremor is 200.6 inches and the Lobo 200.9 inches.'),
 ('How wide is a Ford Maverick with mirrors?', "83.5 inches including the mirrors and 77.9 inches with them folded, in all three of Ford's sheets."),
 ('Will a Maverick fit in a garage?',
  'Compare your door opening and depth with the figures for your version: up to 200.9 inches long, 83.5 inches across the mirrors and up to 69.4 inches tall '
  'as a Tremor. Roof accessories add height.'),
 ("Did the Maverick's size change after 2022?",
  "Only slightly in Ford's sheets: the 2022 sheet prints 199.7 inches long and 68.7 inches tall, the 2025 and 2026 sheets 199.8 inches long and 67.7 to 69.4 "
  'inches tall by version. The wheelbase is 121.1 inches in all three.')]

PAGE = {'gen_label': '2022, 2025 and 2026',
 'answer': 'A Ford Maverick is 199.7 to 200.9 inches long, 83.5 inches wide including the mirrors and 67.7 to 69.4 inches tall, on a 121.1-inch wheelbase, by '
           "Ford's 2022, 2025 and 2026 specification sheets. The Tremor is the tallest version and the Lobo the lowest and longest.",
 'reviewed': '2026-12-05',
 'covers': 'Model years 2022, 2025 and 2026',
 'not_covered': "Model years 2023 and 2024: Ford's sheets for those years are not on this page yet.",
 'years': {'2026': 'y2026', '2025': 'y2025', '2022': 'y2022'},
 'sections': [{'id': 'y2026',
               'h': '2026 Maverick exterior dimensions',
               'table': {'head': ['Measurement', '2.5L Hybrid FWD', '2.5L Hybrid AWD', '2.0L EcoBoost FWD', '2.0L EcoBoost AWD', 'Tremor AWD', 'Lobo AWD'],
                         'rows': [['Wheelbase', '121.1 in', '121.1 in', '121.1 in', '121.1 in', '121.1 in', '121.1 in', 1],
                                  ['Overall length', '199.8 in', '199.8 in', '199.8 in', '199.8 in', '200.6 in', '200.9 in', 1],
                                  ['Height, maximum', '68.8 in', '68.3 in', '68.9 in', '68.5 in', '69.4 in', '67.7 in', 1],
                                  ['Width at the door handles', '72.6 in', '72.6 in', '72.6 in', '72.6 in', '72.6 in', '72.6 in', 1],
                                  ['Body width, maximum', '72.4 in', '72.4 in', '72.4 in', '72.4 in', '72.4 in', '72.4 in', 1],
                                  ['Width including mirrors', '83.5 in', '83.5 in', '83.5 in', '83.5 in', '83.5 in', '83.5 in', 1],
                                  ['Width, mirrors folded', '77.9 in', '77.9 in', '77.9 in', '77.9 in', '77.9 in', '77.9 in', 1],
                                  ['Front track', '63.6 in', '63.7 in', '63.4 in', '63.5 in', '63.1 in', '63.7 in', 1],
                                  ['Rear track', '63.0 in', '62.7 in', '62.7 in', '62.6 in', '62.4 in', '63.1 in', 1],
                                  ['Front overhang', '34.2 in', '34.2 in', '34.2 in', '34.2 in', '34.4 in', '34.7 in', 1],
                                  ['Rear overhang', '44.5 in', '44.5 in', '44.5 in', '44.5 in', '45.1 in', '45.0 in', 1]]}},
              {'id': 'y2025',
               'h': '2025 Maverick exterior dimensions',
               'intro': "Ford's 2025 sheet has four columns.",
               'table': {'head': ['Measurement', '2.5L hybrid FWD', '2.0L AWD', 'Tremor AWD', 'Lobo AWD'],
                         'rows': [['Wheelbase', '121.1 in', '121.1 in', '121.1 in', '121.1 in', 2],
                                  ['Overall length', '199.8 in', '199.8 in', '200.6 in', '200.9 in', 2],
                                  ['Height, maximum', '68.8 in', '68.5 in', '69.4 in', '67.7 in', 2],
                                  ['Width at the door handles', '72.6 in', '72.6 in', '72.6 in', '72.6 in', 2],
                                  ['Body width, maximum', '72.4 in', '72.4 in', '72.4 in', '72.4 in', 2],
                                  ['Width including mirrors', '83.5 in', '83.5 in', '83.5 in', '83.5 in', 2],
                                  ['Width, mirrors folded', '77.9 in', '77.9 in', '77.9 in', '77.9 in', 2],
                                  ['Front track', '63.6 in', '63.5 in', '63.1 in', '63.7 in', 2],
                                  ['Rear track', '63.0 in', '62.6 in', '62.4 in', '63.1 in', 2],
                                  ['Front overhang', '34.2 in', '34.2 in', '34.4 in', '34.7 in', 2],
                                  ['Rear overhang', '44.5 in', '44.5 in', '45.1 in', '45.0 in', 2]]}},
              {'id': 'y2022',
               'h': '2022 Maverick exterior dimensions',
               'intro': "Ford's 2022 sheet prints one figure per measurement for the XL, XLT and Lariat.",
               'table': {'head': ['Measurement', 'Figure'],
                         'rows': [['Wheelbase', '121.1 in', 3],
                                  ['Overall length', '199.7 in', 3],
                                  ['Height, maximum', '68.7 in', 3],
                                  ['Vehicle width', '72.6 in', 3],
                                  ['Body width, maximum', '72.4 in', 3],
                                  ['Width including mirrors', '83.5 in', 3],
                                  ['Width, mirrors folded', '77.9 in', 3],
                                  ['Front track', '63.4 in', 3],
                                  ['Rear track', '62.8 in', 3],
                                  ['Front overhang', '34.1 in', 3],
                                  ['Rear overhang', '44.5 in', 3]]}}],
 'check': ['Pick your model year, then the column for your powertrain or trim.',
           'For a garage, measure the door opening as well as the floor: the width across the mirrors is the figure that matters at the door.',
           'A roof rack, cargo box or bed rack adds to the height on this page; measure with the accessory fitted.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['roof-racks', 'bed-racks', 'tonneau-covers', 'running-boards'],
 'sources': [('Ford, 2026 Maverick Technical Specifications (v1.2)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_Maverick_Specs.pdf'),
             ('Ford, 2025 Maverick and Lobo Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Maverick-and-Lobo-Technical-Specs.pdf'),
             ('Ford, 2022 Maverick Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2022/specs/2022-Ford-Maverick-Technical-Specifications.pdf')]}
