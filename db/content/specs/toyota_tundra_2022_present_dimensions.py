"""Generation spec page: 2022-present Toyota Tundra exterior dimensions. Covers 2023 and 2024; figures copied from Toyota's 2023 and 2024 brochure specification tables, which print the same figures."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2023–2024 Toyota Tundra Dimensions: Length, Width, Height'
SEO_TITLE = '2023–2024 Toyota Tundra Dimensions: Length, Width, Height'
META = "2023 and 2024 Toyota Tundra dimensions from Toyota's own tables: 233.6 to 252.5 in long, 80.2 in wide, 78.0 in high, wheelbase 145.7 to 164.6 in."

FAQ = [('How long is a 2024 Toyota Tundra?',
  "Toyota's 2024 table lists 233.6 in for the Double Cab with the 6.5-ft bed and the CrewMax with the 5.5-ft bed, 245.6 in for the CrewMax with the 6.5-ft bed "
  'and 252.5 in for the Double Cab with the 8.1-ft bed.'),
 ('How wide is a Toyota Tundra?', "80.2 in overall, by Toyota's 2023 and 2024 tables. Toyota prints 81.6 in for the TRD Pro."),
 ('How tall is a Toyota Tundra?', "Toyota's 2023 and 2024 tables print an overall height of 78.0 in for all four cab and bed combinations."),
 ('Are the 2023 and 2024 dimensions the same?', "Yes. Toyota's 2023 and 2024 brochure tables print the same exterior dimensions."),
 ('Will a Tundra fit in my garage?',
  'Compare the overall length for your cab and bed with the depth of the garage, and measure the door opening against the height and width of your own truck, '
  'including mirrors and any rack.')]

PAGE = {'gen_label': '2023–2024',
 'answer': "The 2023 and 2024 Toyota Tundra is 233.6 to 252.5 in long, 80.2 in wide and 78.0 in high, by Toyota's specification tables. The wheelbase is "
           '145.7, 157.7 or 164.6 in, depending on cab and bed.',
 'covers': 'Model years 2023 and 2024',
 'not_covered': '2022, 2025 and 2026: the Toyota documents read for those years print no exterior dimensions. Width with mirrors and interior dimensions are '
                'not on this page.',
 'years': {'2024': 'ext', '2023': 'ext'},
 'sections': [{'id': 'ext',
               'h': '2023 and 2024 Tundra exterior dimensions by cab and bed',
               'intro': "Toyota's 2023 and 2024 brochure tables print the same figures, so one table serves both model years.",
               'table': {'head': ['Measurement', 'Double Cab, 6.5-ft bed', 'Double Cab, 8.1-ft bed', 'CrewMax, 5.5-ft bed', 'CrewMax, 6.5-ft bed'],
                         'rows': [['Overall length', '233.6 in', '252.5 in', '233.6 in', '245.6 in', [1, 2]],
                                  ['Overall width', '80.2 in', '80.2 in', '80.2 in', '80.2 in', [1, 2]],
                                  ['Overall height', '78.0 in', '78.0 in', '78.0 in', '78.0 in', [1, 2]],
                                  ['Wheelbase', '145.7 in', '164.6 in', '145.7 in', '157.7 in', [1, 2]]]}},
              {'id': 'trdpro',
               'h': '2023 and 2024 Tundra TRD Pro width',
               'table': {'head': ['Measurement', 'Figure', 'Applies to'], 'rows': [['Overall width', '81.6 in', 'TRD Pro', [1, 2]]]}}],
 'check': ['Find your cab and bed on the window sticker, then read the matching column.',
           'Measure your own truck before a tight garage or a car wash: mirrors, racks, antennas and a lift change the real size.',
           'A hitch-mounted carrier or a ball mount adds to the overall length.'],
 'related': ['running-boards', 'tonneau-covers', 'bed-racks'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-09'}
