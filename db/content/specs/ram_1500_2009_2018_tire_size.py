"""Generation spec page: 2009-2018 Ram 1500 tire sizes. Covers model year 2018; tire lines copied from Ram's 2018 Ram 1500 catalog. A trim is named only where two reads of the catalog agreed on it."""
KIND = "generation"
GEN = '2009-2018'
KEY = ('ram', '1500', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2018 Ram 1500 Tire Size: P265/70R17 to P285/45R22'
SEO_TITLE = '2018 Ram 1500 Tire Size: P265/70R17 to P285/45R22'
META = "2018 Ram 1500 tire sizes from Ram's own catalog: P265/70R17, P275/60R20 and P285/45R22 all-season, LT265/70R17E and LT285/70R17E all-terrain."

FAQ = [('What size tires are on a 2018 Ram 1500?',
  "Ram's 2018 catalog lists P265/70R17, P275/60R20 and P285/45R22 all-season tires and LT265/70R17E and LT285/70R17E all-terrain tires."),
 ('What size tires does the 2018 Ram Rebel have?', 'LT285/70R17E all-terrain tires. Ram names them Toyo Open Country and describes them as 33-inch tires.'),
 ('What size tires does the 2018 Ram 1500 Tradesman have?', 'Ram lists P265/70R17 BSW all-season tires for the Tradesman.'),
 ('Which tire size is on my truck?',
  "Read the tire and loading label on the driver's door jamb. It gives the original tire size and inflation pressure for your own truck.")]

PAGE = {'gen_label': '2018',
 'answer': "The 2018 Ram 1500 comes on P265/70R17, P275/60R20 or P285/45R22 all-season tires, by Ram's catalog. The Rebel has LT285/70R17E all-terrain tires "
           'and an LT265/70R17E all-terrain tire is optional.',
 'covers': 'Model year 2018',
 'not_covered': "2009 to 2017: Ram's documents for these years are not on this page yet. Tire pressures and load ratings. The trims tied to the 20-inch tire "
                'lines and to the optional all-terrain tire are not on this page: they could not be read from the catalog with certainty.',
 'years': {'2018': 'y2018'},
 'sections': [{'id': 'y2018',
               'h': "2018 Ram 1500 tire lines in Ram's catalog",
               'table': {'head': ['Tire, as Ram prints it', 'What Ram ties it to'],
                         'rows': [['P265/70R17 BSW All-Season', 'Tradesman', 1],
                                  ['LT265/70R17E BSW All-Terrain', 'Optional', 1],
                                  ['LT285/70R17E BSW All-Terrain, Toyo Open Country', 'Rebel', 1],
                                  ['P275/60R20 BSW All-Season', '20-inch wheels', 1],
                                  ['P275/60R20 OWL All-Season', '20-inch wheels', 1],
                                  ['P285/45R22 BSW All-Season', '22-inch wheel', 1]]},
               'notes': ["BSW and OWL are Ram's abbreviations on the tire lines."]}],
 'check': ["Read the tire and loading label on the driver's door jamb: it gives the original tire size and the cold inflation pressure for your own truck.",
           'The size is also moulded into the sidewall of the tires on the truck now, which may not be the original ones.',
           "Before changing size, check the load index and speed rating on the label and in your owner's manual."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Ram, 2018 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/brochure/download-brochure/18MY%20Ram%201500%20Catalog_eBrochure.pdf')],
 'reviewed': '2026-12-09'}
