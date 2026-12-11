"""Generation spec page: 2021-present Ford F-150 ground clearance, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2021, 2024 and 2026 Ford F-150 Ground Clearance by Model Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Ground Clearance'
META = "Ford F-150 ground clearance by cab, box and drivetrain from Ford's 2021, 2024 and 2026 sheets: 8.2 to 8.7 in as a 4x2, 8.7 to 9.8 in as a 4x4."

FAQ = [('What is the ground clearance of a 2021 F-150?',
  '8.2 to 8.7 inches as a 4x2 and 8.7 to 9.4 inches as a 4x4, depending on cab and box. The 2021 Tremor is listed at 9.4 inches.'),
 ('What is the ground clearance of a 2024 F-150?',
  "Ford's 2024 sheet lists 8.2 or 8.3 inches for the Regular Cab and SuperCab 4x2 and 9.8 inches for the 4x4."),
 ('What is the ground clearance of a 2026 F-150?', '8.2 to 8.5 inches as a 4x2 and 8.8 to 9.8 inches as a 4x4. The Tremor has 10.7 inches.'),
 ('Why is the 2024 SuperCrew missing?', 'The 2024 sheet prints a zero in one SuperCrew cell, so that row could not be read with certainty and was left out.')]

PAGE = {'answer': "A Ford F-150 has 8.2 to 8.7 inches of ground clearance as a 4x2 and 8.7 to 9.8 inches as a 4x4, by Ford's 2021, 2024 and 2026 specification "
           'sheets. The figure depends on model year, cab and box.',
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'not_covered': "Model years 2022, 2023 and 2025, and the 2024 SuperCrew: Ford's 2024 sheet prints a zero in one cell of that row, so the row is left out.",
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 ground clearance',
               'table': {'head': ['Configuration', 'Ground clearance'],
                         'rows': [['SuperCrew 5.5-ft box, 4x2', '8.2 in', 1],
                                  ['SuperCrew 5.5-ft box, 4x4', '9.8 in', 1],
                                  ['SuperCrew 6.5-ft box, 4x2', '8.5 in', 1],
                                  ['SuperCrew 6.5-ft box, 4x4', '8.8 in', 1],
                                  ['Tremor 5.5-ft box, 4x4', '10.7 in', 1],
                                  ['Raptor 5.5-ft box, 4x4 (35"/37" tire)', '11.9/13.1 in', 1],
                                  ['SuperCab 6.5-ft box, 4x2', '8.2 in', 1],
                                  ['SuperCab 6.5-ft box, 4x4', '9.8 in', 1],
                                  ['Regular Cab 6.5-ft box, 4x2', '8.3 in', 1],
                                  ['Regular Cab 6.5-ft box, 4x4', '9.8 in', 1],
                                  ['Regular Cab 8-ft box, 4x2', '8.2 in', 1],
                                  ['Regular Cab 8-ft box, 4x4', '9.8 in', 1]]},
               'notes': ["The Raptor cell holds two values, printed with a slash under Ford's heading for 35-inch and 37-inch tires."]},
              {'id': 'y2024',
               'h': '2024 F-150 ground clearance',
               'table': {'head': ['Configuration', 'Ground clearance'],
                         'rows': [['Regular Cab 6.5-ft box, 4x2', '8.3 in', 2],
                                  ['Regular Cab 6.5-ft box, 4x4', '9.8 in', 2],
                                  ['Regular Cab 8-ft box, 4x2', '8.2 in', 2],
                                  ['Regular Cab 8-ft box, 4x4', '9.8 in', 2],
                                  ['SuperCab 6.5-ft box, 4x2', '8.2 in', 2],
                                  ['SuperCab 6.5-ft box, 4x4', '9.8 in', 2]]}},
              {'id': 'y2021',
               'h': '2021 F-150 ground clearance',
               'table': {'head': ['Configuration', 'Ground clearance'],
                         'rows': [['Regular Cab 6.5-ft box, 4x2', '8.7 in', 3],
                                  ['Regular Cab 6.5-ft box, 4x4', '9.4 in', 3],
                                  ['Regular Cab 8-ft box, 4x2', '8.3 in', 3],
                                  ['Regular Cab 8-ft box, 4x4', '9.4 in', 3],
                                  ['SuperCab 6.5-ft box, 4x2', '8.4 in', 3],
                                  ['SuperCab 6.5-ft box, 4x4', '9.4 in', 3],
                                  ['SuperCab 8-ft box, 4x2', '8.2 in', 3],
                                  ['SuperCab 8-ft box, 4x4', '8.7 in', 3],
                                  ['SuperCrew 5.5-ft box, 4x2', '8.5 in', 3],
                                  ['SuperCrew 5.5-ft box, 4x4', '9.4 in', 3],
                                  ['Tremor 5.5-ft box, 4x4', '9.4 in', 3],
                                  ['SuperCrew 6.5-ft box, 4x2', '8.2 in', 3],
                                  ['SuperCrew 6.5-ft box, 4x4', '8.8 in', 3]]}}],
 'check': ['Pick your model year, then your cab, box and drivetrain.',
           'Clearance changes with tire size, load and accessories such as running boards.',
           'Measure your own truck on level ground at its lowest point if you need the exact figure.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards', 'hitches'],
 'gen_label': '2021, 2024 and 2026',
 'reviewed': '2026-12-05',
 'covers': 'Model years 2021, 2024 and 2026',
 'sources': [('Ford, 2026 F-150 Technical Specifications (v1.1, 31 Mar 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_F150_Specs.pdf'),
             ('Ford, 2024 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-F-150-Technical-Specs.pdf'),
             ('Ford, 2021 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf')]}
