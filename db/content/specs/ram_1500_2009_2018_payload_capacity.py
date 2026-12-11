"""Generation spec page: 2009-2018 Ram 1500 payload capacity. Covers model year 2018; maximum payload figures by engine, cab and box copied from Ram's 2018 Ram 1500 catalog."""
KIND = "generation"
GEN = '2009-2018'
KEY = ('ram', '1500', 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2018 Ram 1500 Payload Capacity by Engine, Cab and Box'
SEO_TITLE = '2018 Ram 1500 Payload Capacity by Engine, Cab and Box'
META = "2018 Ram 1500 payload from Ram's own catalog: up to 1,880 lb with the 3.6L V6, 1,760 lb with the 5.7L HEMI V8 and 1,600 lb with the EcoDiesel."

FAQ = [('What is the payload capacity of a 2018 Ram 1500?',
  'Up to 1,880 lb when properly equipped. Ram\'s 2018 catalog prints that figure for the 3.6L Pentastar V6 Quad Cab with the 6\'4" box.'),
 ('What is the payload of a 2018 Ram 1500 with the 5.7L HEMI?', 'Ram lists a maximum of 1,590 to 1,760 lb for the 5.7L HEMI V8, depending on cab and box.'),
 ('What is the payload of a 2018 Ram 1500 EcoDiesel?', 'Ram lists a maximum of 1,270 to 1,600 lb for the 3.0L EcoDiesel V6, depending on cab and box.'),
 ('Is this the limit for my truck?',
  'No. These are the highest figures Ram prints for each engine, cab and box. The limit for your own truck is on the tire and loading label on its door jamb.')]

PAGE = {'gen_label': '2018',
 'answer': 'A 2018 Ram 1500 carries up to 1,880 lb when properly equipped, a figure Ram\'s catalog prints for the 3.6L Pentastar V6 Quad Cab with the 6\'4" '
           'box. Ram lists a maximum of 1,760 lb for the 5.7L HEMI V8 and 1,600 lb for the 3.0L EcoDiesel V6.',
 'covers': 'Model year 2018',
 'not_covered': "2009 to 2017: Ram's documents for these years are not on this page yet. Figures by axle ratio, GVWR and 4x2 or 4x4: the columns of the "
                "catalog's full payload table could not be matched with certainty, so this page gives the maximum Ram prints for each engine, cab and box.",
 'years': {'2018': 'y2018'},
 'sections': [{'id': 'y2018',
               'h': '2018 Ram 1500 maximum payload by engine, cab and box',
               'intro': 'Ram prints each figure as a maximum, when properly equipped. A dash means the catalog prints no figure for that combination.',
               'table': {'head': ['Cab and box', '3.6L Pentastar V6', '5.7L HEMI V8', '3.0L EcoDiesel V6'],
                         'rows': [["Regular Cab, 8' box", '1,870 lb', '1,660 lb', '1,500 lb', 1],
                                  ['Regular Cab, 6\'4" box', '1,550 lb', '1,590 lb', '—', 1],
                                  ['Quad Cab, 6\'4" box', '1,880 lb', '1,760 lb', '1,600 lb', 1],
                                  ['Crew Cab, 5\'7" box', '1,820 lb', '1,680 lb', '1,540 lb', 1],
                                  ['Crew Cab, 6\'4" box', '—', '1,630 lb', '1,270 lb', 1]]},
               'notes': ["Ram's catalog adds that payload and trailer weight ratings are mutually exclusive."]}],
 'check': ['Find your engine, cab and box on the window sticker, then read the matching cell.',
           "Read the tire and loading label on the driver's door jamb: it gives the combined weight of occupants and cargo your own truck can carry.",
           'Subtract passengers, accessories and trailer tongue weight from that figure before loading the bed.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
 'sources': [('Ram, 2018 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/brochure/download-brochure/18MY%20Ram%201500%20Catalog_eBrochure.pdf')],
 'reviewed': '2026-12-09'}
