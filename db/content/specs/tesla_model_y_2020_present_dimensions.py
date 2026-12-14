"""Generation spec page: Tesla Model Y dimensions, 2020 to present. Figures copied from the Dimensions page of both editions of Tesla's Model Y Owner's Manual (2020-2024 and 2025+), each read twice."""
KIND = "generation"
GEN = '2020-present'
KEY = ('tesla', 'model-y', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Tesla', 'Model Y', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2026 Tesla Model Y Dimensions by Model Year'
SEO_TITLE = '2020–2026 Tesla Model Y Dimensions: Length, Width, Height'
META = "Tesla Model Y dimensions from Tesla's owner's manuals: 187 in long for 2020 to 2024; 188.6 to 188.8 in for 2025 and later, 195.6 in for the Model Y L."

FAQ = [('How long is a Tesla Model Y?',
  '187 in (4,751 mm) for 2020 to 2024. In the 2025+ manual: 188.7 in for the Model Y, 188.6 in for the Premium, 188.8 in for the Performance and 195.6 in for the 6-seat '
  'Model Y L.'),
 ('How wide is a Model Y with mirrors?', '83.8 in (2,129 mm) including mirrors in both manuals. Excluding mirrors it is 75.6 in.'),
 ('How wide is it with the mirrors folded?', '77.9 in (1,978 mm) in the 2020-2024 manual and 78.0 in (1,982 mm) in the 2025+ manual.'),
 ('How tall is a Model Y?', '64 in (1,624 mm) for 2020 to 2024. In the 2025+ manual the height runs from 63.4 in (Performance) to 65.5 in (Model Y L).'),
 ('How high does the liftgate open?',
  "Tesla's 2025+ manual says the liftgate can open up to approximately 8 ft (2.4 m) high, depending on configuration. Set a lower opening height if your ceiling is low.")]

PAGE = {'gen_label': '2020–2026',
 'answer': "A 2020 to 2024 Tesla Model Y is 187 in long, 75.6 in wide without mirrors (83.8 in with them) and 64 in high, by Tesla's owner's manual. The 2025 and later "
           'Model Y is 188.6 to 188.8 in long depending on version, and the 6-seat Model Y L is 195.6 in long.',
 'covers': "Model years 2020 to 2024, and 2025 and 2026 (the two editions of Tesla's Model Y owner's manual: 2020-2024 and 2025+)",
 'not_covered': 'Interior dimensions, cargo volume and weights: not on this page. Tesla calls every figure approximate.',
 'years': {'2026': 'y2025', '2025': 'y2025', '2024': 'y2020_2024', '2023': 'y2020_2024', '2022': 'y2020_2024', '2021': 'y2020_2024', '2020': 'y2020_2024'},
 'sections': [{'id': 'y2025',
               'h': '2025 and later Model Y exterior dimensions',
               'table': {'head': ['Measure', 'Model Y', 'Model Y Premium (5-seater, 7-seater)', 'Model Y Performance', 'Model Y L (6-seater)'],
                         'rows': [['Overall length (excluding license plate bracket)',
                                   '188.7 in (4,794 mm)',
                                   '188.6 in (4,790 mm)',
                                   '188.8 in (4,796 mm)',
                                   '195.6 in (4,969 mm)',
                                   1],
                                  ['Overall width, including mirrors', '83.8 in (2,129 mm)', '83.8 in (2,129 mm)', '83.8 in (2,129 mm)', '83.8 in (2,129 mm)', 1],
                                  ['Overall width, folded mirrors', '78.0 in (1,982 mm)', '78.0 in (1,982 mm)', '78.0 in (1,982 mm)', '78.0 in (1,982 mm)', 1],
                                  ['Overall width, excluding mirrors', '75.6 in (1,920 mm)', '75.6 in (1,920 mm)', '75.6 in (1,920 mm)', '75.6 in (1,920 mm)', 1],
                                  ['Overall height', '63.8 in (1,621 mm)', '64.0 in (1,624 mm)', '63.4 in (1,611 mm)', '65.5 in (1,664 mm)', 1],
                                  ['Wheelbase', '113.8 in (2,890 mm)', '113.8 in (2,890 mm)', '113.8 in (2,890 mm)', '119.7 in (3,040 mm)', 1],
                                  ['Overhang, front (excluding license plate bracket)',
                                   '35.1 in (893 mm)',
                                   '35.0 in (889 mm)',
                                   '35.2 in (895 mm)',
                                   '35.0 in (889 mm)',
                                   1],
                                  ['Overhang, rear', '39.8 in (1,011 mm)', '39.8 in (1,011 mm)', '39.8 in (1,011 mm)', '40.9 in (1,040 mm)', 1],
                                  ['Ground clearance, laden', '4.7 in (119 mm)', '4.8 in (122 mm)', '4.6 in (117 mm)', '4.6 in (118 mm)', 1],
                                  ['Ground clearance, unladen', '6.4 in (164 mm)', '6.6 in (167 mm)', '6.0 in (151 mm)', '6.5 in (166 mm)', 1],
                                  ['Track, front', '65.2 in (1,655 mm)', '64.4 in (1,636 mm)', '64.4 in (1,636 mm)', '64.4 in (1,636 mm)', 1],
                                  ['Track, rear', '65.2 in (1,655 mm)', '64.4 in (1,636 mm)', '63.9 in (1,622 mm)', '63.9 in (1,624 mm)', 1]]},
               'notes': ["Tesla: values are approximate; dimensions can vary depending on a vehicle's options and various other factors, and adding accessories can "
                         'change dimensions.',
                         'Tesla: the track is based on measurements at the wheel center.',
                         'Tesla: depending on configuration, the liftgate can open up to approximately 8 feet (2.4 meters) high.']},
              {'id': 'y2020_2024',
               'h': '2020 to 2024 Model Y exterior dimensions',
               'table': {'head': ['Measure', 'Figure'],
                         'rows': [['Overall length', '187 in (4,751 mm)', 2],
                                  ['Overall width, including mirrors', '83.8 in (2,129 mm)', 2],
                                  ['Overall width, including folded mirrors', '77.9 in (1,978 mm)', 2],
                                  ['Overall width, excluding mirrors', '75.6 in (1,921 mm)', 2],
                                  ['Overall height', '64 in (1,624 mm)', 2],
                                  ['Wheelbase', '113.8 in (2,890 mm)', 2],
                                  ['Overhang, front', '34.4 in (875 mm)', 2],
                                  ['Overhang, rear', '38.8 in (986 mm)', 2],
                                  ['Ground clearance (with 2 passengers), Performance', '6.2 in (157 mm)', 2],
                                  ['Ground clearance (with 2 passengers), non-Performance', '6.8 in (172 mm)', 2],
                                  ['Track, non-21 in wheels, front / rear', '64.4 in (1,636 mm) / 64.4 in (1,636 mm)', 2],
                                  ['Track, 21 in wheels, front / rear', '64.8 in (1,646 mm) / 64.2 in (1,630 mm)', 2]]},
               'notes': ["Tesla: values are approximate; dimensions can vary depending on a vehicle's options and various other factors.",
                         'Tesla: the track is based on measurements at the wheel center.']}],
 'check': ['Find which manual covers your vehicle: Tesla publishes one for 2020 to 2024 and one for 2025 and later.',
           'For a garage, compare the width including mirrors and add room to open the doors and the liftgate.',
           'Set the liftgate opening height in the vehicle if the ceiling is low.',
           'A roof rack and its load add to the height: measure the loaded vehicle.'],
 'related': ['roof-racks', 'cargo-boxes', 'floor-mats'],
 'sources': [("Tesla, Model Y Owner's Manual (2025+ edition, North America), Dimensions",
              'https://www.tesla.com/ownersmanual/modely/en_us/GUID-1E76B638-7B12-4D9A-8767-94B7F1E92A0E.html'),
             ("Tesla, Model Y Owner's Manual (2020-2024 edition, North America), Dimensions",
              'https://www.tesla.com/ownersmanual/2020_2024_modely/en_us/GUID-E47C4A6D-528E-419C-8C57-FD3864644C34.html')],
 'reviewed': '2026-12-12'}
