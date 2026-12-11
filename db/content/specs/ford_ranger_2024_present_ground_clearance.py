"""Generation spec page: 2024-present Ford Ranger ground clearance, model year by model year. Figures copied from Ford's 2024, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2024-present'
KEY = ('ford', 'ranger', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Ranger', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2024–2026 Ford Ranger Ground Clearance by Model Year'
SEO_TITLE = '2024–2026 Ford Ranger Ground Clearance by Year'
META = "Ford Ranger ground clearance from Ford's 2024, 2025 and 2026 spec sheets: 9.3 in on most trucks, 8.8 in as a 2025 4x2, 10.7 in as a 2026 Raptor."

FAQ = [('What is the ground clearance of a 2024 Ford Ranger?', "9.3 inches with 4x2 or 4x4, by Ford's 2024 sheet."),
 ('What is the ground clearance of a 2025 Ford Ranger?', "8.8 inches as a 4x2 and 9.3 inches as a 4x4, by Ford's 2025 sheet."),
 ('What is the ground clearance of a 2026 Ford Ranger?', '9.3 inches with 4x2 or 4x4, and 10.7 inches as a Ranger Raptor.'),
 ('Why is the 2025 4x2 figure lower?',
  "Ford's 2025 sheet prints 8.8 inches and lower angles for the 4x2; the 2024 and 2026 sheets print the same figures for 4x2 and 4x4. The sheets do not give a "
  'reason.')]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024 to 2026 Ford Ranger has 9.3 inches of ground clearance in most versions, by Ford's specification sheets. The 2025 sheet lists 8.8 inches "
           'for the 4x2, and the 2026 Ranger Raptor has 10.7 inches.',
 'sections': [{'id': 'y2026',
               'h': '2026 Ranger ground clearance and angles',
               'table': {'head': ['Version', 'Ground clearance', 'Approach angle', 'Ramp breakover angle', 'Departure angle'],
                         'rows': [['4x2', '9.3 in', '30.2°', '23.0°', '25.8°', 1],
                                  ['4x4', '9.3 in', '30.2°', '23.0°', '25.8°', 1],
                                  ['Raptor 4x4', '10.7 in', '33.0°', '24.2°', '26.4°', 1]]}},
              {'id': 'y2025',
               'h': '2025 Ranger ground clearance and angles',
               'intro': 'Ford labels the 2024 and 2025 figure minimum running ground clearance.',
               'table': {'head': ['Version', 'Ground clearance', 'Approach angle', 'Ramp breakover angle', 'Departure angle'],
                         'rows': [['SuperCrew 4x2', '8.8 in', '29.2°', '21.8°', '25.1°', 2], ['SuperCrew 4x4', '9.3 in', '30.2°', '23.0°', '25.8°', 2]]}},
              {'id': 'y2024',
               'h': '2024 Ranger ground clearance and angles',
               'table': {'head': ['Version', 'Ground clearance', 'Approach angle', 'Ramp breakover angle', 'Departure angle'],
                         'rows': [['SuperCrew 4x2', '9.3 in', '30.2°', '23.0°', '25.8°', 3], ['SuperCrew 4x4', '9.3 in', '30.2°', '23.0°', '25.8°', 3]]}}],
 'check': ['Pick your model year and whether the truck is 4x2, 4x4 or a Raptor.',
           'The figures are for an unmodified truck. Running boards, a hitch or a lower air dam can sit lower than the listed clearance point.',
           'To measure your own truck, park on level ground and measure from the ground to the lowest fixed point under the truck.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards', 'hitches'],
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
