"""Generation spec page: 2024-present Ford Ranger dimensions, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2024–2026 Ford Ranger Dimensions by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Dimensions by Model Year'
META = "Ford Ranger length, width, height and wheelbase from Ford's 2024, 2025 and 2026 spec sheets: 210.6 in long, 75.5 in wide without mirrors."

FAQ = [('How long is a 2024 to 2026 Ford Ranger?', '210.6 inches on a 128.7-inch wheelbase. The 2026 Ranger Raptor is 210.9 inches.'),
 ('How wide is a Ford Ranger?',
  '75.5 inches without mirrors, 79.0 inches with the mirrors folded and 86.7 inches across the mirrors. The 2026 Raptor is 79.8 inches wide without mirrors.'),
 ('How tall is a Ford Ranger?', '74.4 inches, with one exception: the 2025 sheet prints 73.9 inches for the 4x2. The 2026 Raptor is 75.9 inches.'),
 ('Will a Ranger fit in a garage?',
  'Compare your door opening and depth with 210.6 inches of length and 79.0 inches across the folded mirrors. Roof and bed accessories add height.')]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024 to 2026 Ford Ranger is 210.6 inches long on a 128.7-inch wheelbase, 75.5 inches wide without mirrors and 74.4 inches tall, by Ford's "
           'specification sheets for each year. The 2026 Ranger Raptor is 210.9 inches long, 79.8 inches wide and 75.9 inches tall.',
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger exterior dimensions',
               'table': {'head': ['Measurement', '4x2', '4x4', 'Raptor 4x4'],
                         'rows': [['Wheelbase', '128.7 in', '128.7 in', '128.7 in', 1],
                                  ['Overall length', '210.6 in', '210.6 in', '210.9 in', 1],
                                  ['Vehicle height, maximum', '74.4 in', '74.4 in', '75.9 in', 1],
                                  ['Width excluding mirrors', '75.5 in', '75.5 in', '79.8 in', 1],
                                  ['Width including mirrors', '86.7 in', '86.7 in', '86.7 in', 1],
                                  ['Width, mirrors folded', '79.0 in', '79.0 in', '79.0 in', 1],
                                  ['Front track', '63.8 in', '63.8 in', '67.3 in', 1],
                                  ['Rear track', '63.8 in', '63.8 in', '67.3 in', 1],
                                  ['Front overhang', '34.1 in', '34.1 in', '33.9 in', 1],
                                  ['Rear overhang', '47.8 in', '47.8 in', '48.2 in', 1],
                                  ['Front bumper to back of cab', '143.2 in', '143.2 in', '143.2 in', 1]]}},
              {'id': 'y2025',
               'h': '2025 Ranger exterior dimensions',
               'table': {'head': ['Measurement', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Wheelbase', '128.7 in', '128.7 in', 2],
                                  ['Overall length', '210.6 in', '210.6 in', 2],
                                  ['Overall width', '86.7 in', '86.7 in', 2],
                                  ['Width with mirrors folded', '79.0 in', '79.0 in', 2],
                                  ['Width excluding mirrors', '75.5 in', '75.5 in', 2],
                                  ['Overall height', '73.9 in', '74.4 in', 2],
                                  ['Front track', '63.8 in', '63.8 in', 2],
                                  ['Rear track', '63.8 in', '63.8 in', 2],
                                  ['Front overhang', '34.1 in', '34.1 in', 2],
                                  ['Rear overhang', '47.8 in', '47.8 in', 2]]},
               'notes': ["Ford's 2025 sheet prints 73.9 in of height for the 4x2; the 2024 and 2026 sheets print 74.4 in."]},
              {'id': 'y2024',
               'h': '2024 Ranger exterior dimensions',
               'table': {'head': ['Measurement', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Wheelbase', '128.7 in', '128.7 in', 3],
                                  ['Overall length', '210.6 in', '210.6 in', 3],
                                  ['Overall width', '86.7 in', '86.7 in', 3],
                                  ['Width with mirrors folded', '79.0 in', '79.0 in', 3],
                                  ['Width excluding mirrors', '75.5 in', '75.5 in', 3],
                                  ['Overall height', '74.4 in', '74.4 in', 3],
                                  ['Front track', '63.8 in', '63.8 in', 3],
                                  ['Rear track', '63.8 in', '63.8 in', 3],
                                  ['Front overhang', '34.1 in', '34.1 in', 3],
                                  ['Rear overhang', '47.8 in', '47.8 in', 3]]}}],
 'check': ['Pick your model year and the column for your truck.',
           'For a garage, measure the door opening as well as the floor: the width across the folded mirrors is the figure that matters at the door.',
           'A roof rack, bed rack, lift kit or larger tires add to the height on this page; measure with the accessory fitted.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'running-boards', 'roof-racks'],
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
