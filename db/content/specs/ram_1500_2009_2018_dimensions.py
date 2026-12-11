"""Generation spec page: 2009-2018 Ram 1500 exterior dimensions. Covers model year 2018; figures copied from the dimensions table of Ram's 2018 Ram 1500 catalog."""
KIND = "generation"
GEN = '2009-2018'
KEY = ('ram', '1500', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2018 Ram 1500 Dimensions: Length, Width, Height, Wheelbase'
SEO_TITLE = '2018 Ram 1500 Dimensions: Length, Width, Height, Wheelbase'
META = "2018 Ram 1500 dimensions from Ram's own catalog: 209.0 to 237.9 in long, 79.4 in wide, 74.4 to 77.7 in high, wheelbase 120.5 to 149.4 in."

FAQ = [('How long is a 2018 Ram 1500?',
  'Between 209.0 and 237.9 in. Ram\'s 2018 catalog lists 209.0 in for the Regular Cab with the 6\'4" box, 229.0 in for the Quad Cab and for the Crew Cab with '
  'the 5\'7" box, 231.0 in for the Regular Cab with the 8\' box and 237.9 in for the Crew Cab with the 6\'4" box.'),
 ('How wide is a 2018 Ram 1500?', 'Ram lists an overall body width of 79.4 in for every cab and box.'),
 ('How tall is a 2018 Ram 1500?',
  'Between 74.4 and 77.7 in, depending on cab, box and drivetrain. Ram prints a higher figure for 4x4 than for 4x2 in every column.'),
 ('What is the wheelbase of a 2018 Ram 1500?', '120.5 in, 140.5 in or 149.4 in, depending on cab and box.'),
 ('Will it fit in my garage?',
  'Compare the overall length for your cab and box with the depth of the garage, and measure the door opening against the height and width of your own truck, '
  'including mirrors and any rack.')]

PAGE = {'gen_label': '2018',
 'answer': "The 2018 Ram 1500 is 209.0 to 237.9 in long, 79.4 in wide and 74.4 to 77.7 in high, by Ram's catalog. The wheelbase is 120.5, 140.5 or 149.4 in, "
           'depending on cab and box.',
 'covers': 'Model year 2018',
 'not_covered': "2009 to 2017: Ram's documents for these years are not on this page yet. Width with mirrors and interior dimensions are not on this page.",
 'years': {'2018': 'y2018'},
 'sections': [{'id': 'y2018',
               'h': '2018 Ram 1500 exterior dimensions by cab and box',
               'table': {'head': ['Measurement',
                                  'Regular Cab, 6\'4" box',
                                  "Regular Cab, 8' box",
                                  'Quad Cab, 6\'4" box',
                                  'Crew Cab, 5\'7" box',
                                  'Crew Cab, 6\'4" box'],
                         'rows': [['Overall length', '209.0 in', '231.0 in', '229.0 in', '229.0 in', '237.9 in', 1],
                                  ['Overall body width', '79.4 in', '79.4 in', '79.4 in', '79.4 in', '79.4 in', 1],
                                  ['Overall height, 4x2', '74.6 in', '74.4 in', '77.2 in', '76.9 in', '76.8 in', 1],
                                  ['Overall height, 4x4', '75.2 in', '75.0 in', '77.7 in', '77.5 in', '77.4 in', 1],
                                  ['Wheelbase', '120.5 in', '140.5 in', '140.5 in', '140.5 in', '149.4 in', 1]]}}],
 'check': ['Find your cab, box and drivetrain on the window sticker, then read the matching column.',
           'Measure your own truck before a tight garage or a car wash: mirrors, racks, antennas and a lift change the real size.',
           'A hitch-mounted carrier or a ball mount adds to the overall length.'],
 'related': ['running-boards', 'tonneau-covers', 'bed-racks'],
 'sources': [('Ram, 2018 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/brochure/download-brochure/18MY%20Ram%201500%20Catalog_eBrochure.pdf')],
 'reviewed': '2026-12-09'}
