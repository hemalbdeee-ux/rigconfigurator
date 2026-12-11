"""Generation spec page: 2009-2018 Ram 1500 bed dimensions. Covers model year 2018; cargo box figures copied from the dimensions table of Ram's 2018 Ram 1500 catalog."""
KIND = "generation"
GEN = '2009-2018'
KEY = ('ram', '1500', 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2018 Ram 1500 Bed Size: 5\'7", 6\'4" and 8\' Boxes'
SEO_TITLE = '2018 Ram 1500 Bed Size: 5\'7", 6\'4" and 8\' Boxes'
META = "2018 Ram 1500 bed size from Ram's own catalog: 67.4, 76.3 or 98.3 in long, 66.4 in wide wall to wall and 51.0 in between the wheelhouses."

FAQ = [('How long is the bed on a 2018 Ram 1500?',
  'Ram\'s 2018 catalog lists a bed length of 67.4 in for the 5\'7" box, 76.3 in for the 6\'4" box and 98.3 in for the 8\' box.'),
 ('How wide is the 2018 Ram 1500 bed?', '66.4 in wall to wall and 51.0 in between the wheelhouses, for every box.'),
 ('How deep is the 2018 Ram 1500 bed?', 'Ram lists a bed height of 20.0 to 20.2 in, depending on cab and box.'),
 ('Which cab comes with which box?',
  'Ram\'s table lists the Regular Cab with the 6\'4" or 8\' box, the Quad Cab with the 6\'4" box and the Crew Cab with the 5\'7" or 6\'4" box.')]

PAGE = {'gen_label': '2018',
 'answer': 'The 2018 Ram 1500 bed is 67.4 in long with the 5\'7" box, 76.3 in with the 6\'4" box and 98.3 in with the 8\' box, by Ram\'s catalog. Every box is '
           '66.4 in wide wall to wall and 51.0 in between the wheelhouses.',
 'covers': 'Model year 2018',
 'not_covered': "2009 to 2017: Ram's documents for these years are not on this page yet. Box volume and RamBox measurements are not on this page.",
 'years': {'2018': 'y2018'},
 'sections': [{'id': 'y2018',
               'h': '2018 Ram 1500 cargo box dimensions by cab and box',
               'table': {'head': ['Measurement',
                                  'Regular Cab, 6\'4" box',
                                  "Regular Cab, 8' box",
                                  'Quad Cab, 6\'4" box',
                                  'Crew Cab, 5\'7" box',
                                  'Crew Cab, 6\'4" box'],
                         'rows': [['Bed length', '76.3 in', '98.3 in', '76.3 in', '67.4 in', '76.3 in', 1],
                                  ['Bed width, wall to wall', '66.4 in', '66.4 in', '66.4 in', '66.4 in', '66.4 in', 1],
                                  ['Bed width, between wheelhouses', '51.0 in', '51.0 in', '51.0 in', '51.0 in', '51.0 in', 1],
                                  ['Bed height', '20.1 in', '20.2 in', '20.1 in', '20.0 in', '20.1 in', 1]]}}],
 'check': ['Find your cab and box on the window sticker, then read the matching column.',
           'Measure your own bed before ordering a tonneau cover or a rack: bed liners, rail caps and the RamBox system change the usable size.',
           'Sellers of covers and racks list fit by cab and box length, so have both ready.'],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
 'sources': [('Ram, 2018 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/brochure/download-brochure/18MY%20Ram%201500%20Catalog_eBrochure.pdf')],
 'reviewed': '2026-12-09'}
