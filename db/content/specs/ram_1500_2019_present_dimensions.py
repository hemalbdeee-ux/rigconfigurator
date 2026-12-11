"""Generation spec page: 2019-present Ram 1500 exterior dimensions. Covers model year 2019; figures copied from the exterior dimensions table of Ram's 2019 Ram 1500 catalog. Height given as the range across the table's columns: 2WD and 4WD columns could not be matched with certainty."""
KIND = "generation"
GEN = '2019-present'
KEY = ('ram', '1500', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2019 Ram 1500 Dimensions: Length, Width, Height, Wheelbase'
SEO_TITLE = '2019 Ram 1500 Dimensions: Length, Width, Height, Wheelbase'
META = "2019 Ram 1500 dimensions from Ram's own catalog: 228.9 to 241.8 in long, 82.1 in wide, 77.4 to 77.7 in high, wheelbase 140.5 to 153.5 in."

FAQ = [('How long is a 2019 Ram 1500?',
  'Between 228.9 and 241.8 in. Ram\'s 2019 catalog lists 228.9 in for the Quad Cab, 232.9 in for the Crew Cab with the 5\'7" box and 241.8 in for the Crew Cab with the '
  '6\'4" box.'),
 ('How wide is a 2019 Ram 1500?', 'Ram lists an overall width of 82.1 in in every column of its table.'),
 ('How tall is a 2019 Ram 1500?', "Between 77.4 and 77.7 in across the cab, box and drivetrain columns of Ram's table, which is printed for 275/55R20 tires."),
 ('What is the wheelbase of a 2019 Ram 1500?', '140.5 in, 144.6 in or 153.5 in, depending on cab and box.'),
 ('Will it fit in my garage?',
  'Compare the overall length for your cab and box with the depth of the garage, and measure the door opening against the height and width of your own truck, including '
  'mirrors and any rack.')]

PAGE = {'gen_label': '2019',
 'answer': "The 2019 Ram 1500 is 228.9 to 241.8 in long, 82.1 in wide and 77.4 to 77.7 in high, by Ram's catalog. The wheelbase is 140.5, 144.6 or 153.5 in, depending "
           'on cab and box.',
 'covers': 'Model year 2019',
 'not_covered': "2020 to 2026: Ram's documents for these years are not on this page yet. Height by 2WD or 4WD, width with mirrors and interior dimensions are not on "
                'this page.',
 'years': {'2019': 'y2019'},
 'sections': [{'id': 'y2019',
               'h': '2019 Ram 1500 exterior dimensions by cab and box',
               'intro': "Ram's table is printed for Quad Cab and Crew Cab pickups on 275/55R20 tires, in inches with millimetres in brackets.",
               'table': {'head': ['Measurement', 'Quad Cab', 'Crew Cab, 5\'7" box', 'Crew Cab, 6\'4" box'],
                         'rows': [['Wheelbase', '140.5 in', '144.6 in', '153.5 in', 1],
                                  ['Overall length', '228.9 in', '232.9 in', '241.8 in', 1],
                                  ['Overall width', '82.1 in', '82.1 in', '82.1 in', 1],
                                  ['Track, front', '68.5 in', '68.5 in', '68.5 in', 1],
                                  ['Track, rear', '68.1 in', '68.1 in', '68.1 in', 1]]},
               'notes': ['Overall height: Ram prints 77.4 to 77.7 in across the six cab, box and drivetrain columns of the table.']}],
 'check': ['Find your cab and box on the window sticker, then read the matching column.',
           'Measure your own truck before a tight garage or a car wash: mirrors, racks, antennas, other tires and a lift change the real size.',
           'A hitch-mounted carrier or a ball mount adds to the overall length.'],
 'related': ['running-boards', 'tonneau-covers', 'bed-racks'],
 'sources': [('Ram, 2019 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/global/pdf/brochure/19MY%20Ram%201500%20DT%20eBrochure.pdf')],
 'reviewed': '2026-12-10'}
