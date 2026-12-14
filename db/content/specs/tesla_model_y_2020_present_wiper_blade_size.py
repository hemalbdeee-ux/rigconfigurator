"""Generation spec page: Tesla Model Y wiper blade size, 2020 to present. Figures copied from the Windshield Wiper Blades, Jets and Fluid page of both editions of Tesla's Model Y Owner's Manual (2020-2024 and 2025+), each read twice."""
KIND = "generation"
GEN = '2020-present'
KEY = ('tesla', 'model-y', 'wiper-blade-size')
MAKE, MODEL, TOPIC_LABEL = 'Tesla', 'Model Y', 'Wiper blade size'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2020–2026 Tesla Model Y Wiper Blade Size'
SEO_TITLE = '2020–2026 Tesla Model Y Wiper Blade Size: 26 in and 20 in'
META = "Tesla Model Y wiper blade sizes from Tesla's owner's manuals: 26 in (650 mm) on the driver's side and 20 in (500 mm) on the passenger's side."

FAQ = [('What size wiper blades does a Tesla Model Y use?',
  "26 in (650 mm) on the driver's side and 20 in (500 mm) on the passenger's side, in both editions of Tesla's Model Y owner's manual."),
 ('Are the sizes the same for 2020 to 2024 and for 2025 and later?', "Yes. Tesla's 2020-2024 manual and its 2025+ manual print the same two lengths."),
 ('How often should the blades be replaced?', 'Tesla says to replace the wiper blades at least once a year for optimum performance.'),
 ('Can I fit any 26 in and 20 in blades?', 'Tesla says to install only replacement blades that are identical to the original blades; the connector must match too.'),
 ('What size is the rear wiper blade?', "Tesla's page gives lengths for the driver's and passenger's blades only and prints no rear blade size.")]

PAGE = {'gen_label': '2020–2026',
 'answer': "A Tesla Model Y uses a 26 in (650 mm) wiper blade on the driver's side and a 20 in (500 mm) blade on the passenger's side, according to both editions of "
           "Tesla's owner's manual (2020-2024 and 2025+).",
 'covers': "Model years 2020 to 2024, and 2025 and 2026 (the two editions of Tesla's Model Y owner's manual: 2020-2024 and 2025+)",
 'not_covered': "Blade part numbers and the connector type: Tesla's page prints neither.",
 'years': {'2020': 'blades', '2021': 'blades', '2022': 'blades', '2023': 'blades', '2024': 'blades', '2025': 'blades', '2026': 'blades'},
 'sections': [{'id': 'blades',
               'h': 'Model Y windshield wiper blade lengths',
               'table': {'head': ['Blade', 'Length'], 'rows': [["Driver's side", '26 in (650 mm)', [1, 2]], ["Passenger's side", '20 in (500 mm)', [1, 2]]]},
               'notes': ['Source 1 is the 2025+ edition of the manual and source 2 the 2020-2024 edition; both print the same lengths.',
                         'Tesla: only install replacement blades that are identical to the original blades.',
                         'Tesla: replace the wiper blades at least once a year for optimum performance.']}],
 'check': ['Measure the blades on your own vehicle before ordering, in case a previous owner fitted another size.',
           'Check that the connector of the new blade matches the original.',
           "Follow the replacement steps in your owner's manual."],
 'related': ['floor-mats', 'dash-cams', 'seat-covers'],
 'sources': [("Tesla, Model Y Owner's Manual (2025+ edition, North America), Windshield Wiper Blades, Jets and Fluid",
              'https://www.tesla.com/ownersmanual/modely/en_us/GUID-197C481B-B4D4-4973-9772-2AF488442CE1.html'),
             ("Tesla, Model Y Owner's Manual (2020-2024 edition, North America), Windshield Wiper Blades, Jets and Fluid",
              'https://www.tesla.com/ownersmanual/2020_2024_modely/en_us/GUID-197C481B-B4D4-4973-9772-2AF488442CE1.html')],
 'reviewed': '2026-12-12'}
