"""Generation spec page: 2024-present Ford Ranger bed dimensions, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2024–2026 Ford Ranger Bed Size by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Bed Size by Model Year'
META = "Ford Ranger bed size from Ford's 2024, 2025 and 2026 spec sheets: 59.6 in long at the floor, 48.2 in between the wheelhouses, 43.5 cu ft."

FAQ = [('How long is the bed on a 2024 to 2026 Ford Ranger?', "59.6 inches at the floor in all three of Ford's sheets. The 2026 sheet calls it the 4.97-foot box."),
 ('How wide is the Ranger bed between the wheel wells?', '48.2 inches, with a maximum inside width of 62.4 inches.'),
 ('How deep is the Ranger bed?', "20.8 inches at the molding, by Ford's 2026 sheet. The 2024 and 2025 sheets do not print a depth."),
 ('Did the bed change between 2024 and 2026?', "Not in Ford's sheets: length, width and the 43.5 cu ft volume are the same in all three.")]

PAGE = {'gen_label': '2024–2026',
 'answer': 'The 2024 to 2026 Ford Ranger bed is 59.6 inches long at the floor, 48.2 inches wide between the wheelhouses and 62.4 inches at its widest, with '
           "43.5 cu ft of volume, by Ford's specification sheets for each year. Every one of these trucks is a SuperCrew with this one box.",
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger bed dimensions',
               'table': {'head': ['Measurement', '4.97-ft box'],
                         'rows': [['Inside length at the floor', '59.6 in', 1],
                                  ['Length at the top', '57.9 in', 1],
                                  ['Width between the wheelhouses', '48.2 in', 1],
                                  ['Opening width at the floor', '53.7 in', 1],
                                  ['Opening width at the top', '55.6 in', 1],
                                  ['Maximum inside width', '62.4 in', 1],
                                  ['Inside height at the molding', '20.8 in', 1],
                                  ['Cargo box volume', '43.5 cu ft', 1],
                                  ['Open tailgate to ground, empty', '34.7 in (Raptor 36.1 in)', 1]]}},
              {'id': 'y2025',
               'h': '2025 Ranger bed dimensions',
               'table': {'head': ['Measurement', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Lift-in height', '34.0 in', '34.7 in', 2],
                                  ['Length at the floor', '59.6 in', '59.6 in', 2],
                                  ['Width at the wheelhouse', '48.2 in', '48.2 in', 2],
                                  ['Maximum width inside the box', '62.4 in', '62.4 in', 2],
                                  ['Cargo capacity', '43.5 cu ft', '43.5 cu ft', 2]]}},
              {'id': 'y2024',
               'h': '2024 Ranger bed dimensions',
               'table': {'head': ['Measurement', 'SuperCrew 4x2', 'SuperCrew 4x4'],
                         'rows': [['Lift-in height', '34.7 in', '34.7 in', 3],
                                  ['Length at the floor', '59.6 in', '59.6 in', 3],
                                  ['Width at the wheelhouse', '48.2 in', '48.2 in', 3],
                                  ['Maximum width inside the box', '62.4 in', '62.4 in', 3],
                                  ['Cargo capacity', '43.5 cu ft', '43.5 cu ft', 3]]}}],
 'check': ['Measure the floor from the bulkhead to the inside of the closed tailgate. It should read about 60 in.',
           'Order a tonneau cover or bed rack by model year and the 5 ft box. Covers for the 2019 to 2023 Ranger are a different fit.',
           'A bed liner or tie-down rails take a little off the inside widths.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks'],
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
