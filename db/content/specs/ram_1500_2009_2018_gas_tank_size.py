"""Generation spec page: 2009-2018 Ram 1500 fuel tank size. Covers model year 2018; tank sizes and the boxes and engine Ram ties them to copied from Ram's 2018 Ram 1500 catalog. Trim-level marks left out: two reads did not agree on them."""
KIND = "generation"
GEN = '2009-2018'
KEY = ('ram', '1500', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2018 Ram 1500 Gas Tank Size: 26 or 32 Gallons'
SEO_TITLE = '2018 Ram 1500 Gas Tank Size: 26 or 32 Gallons'
META = '2018 Ram 1500 fuel tank size from Ram\'s own catalog: 26 gallons with the 5\'7" and 6\'4" beds and the EcoDiesel, 32 gallons with the 8\' bed.'

FAQ = [('How big is the gas tank on a 2018 Ram 1500?', "Ram's 2018 catalog lists two tanks: 26 gallons and 32 gallons."),
 ('Which 2018 Ram 1500 has the 32-gallon tank?',
  'Ram lists the 32-gallon tank with the 8\' bed on non-EcoDiesel trucks, and as an option with the 5\'7" and 6\'4" beds on non-EcoDiesel trucks.'),
 ('What size tank does the 2018 Ram 1500 EcoDiesel have?', "26 gallons. Ram's catalog lists the 26-gallon tank as included with the EcoDiesel V6."),
 ('How do I know which tank my truck has?', "The fuel tank capacity is in the specifications section of your owner's manual.")]

PAGE = {'gen_label': '2018',
 'answer': 'The 2018 Ram 1500 has either a 26-gallon or a 32-gallon fuel tank, by Ram\'s catalog. The 26-gallon tank comes with the 5\'7" and 6\'4" beds and '
           "with the EcoDiesel V6; the 32-gallon tank comes with the 8' bed and is optional with the shorter beds, on non-EcoDiesel trucks.",
 'covers': 'Model year 2018',
 'not_covered': "2009 to 2017: Ram's documents for these years are not on this page yet. Which trims have the 32-gallon tank as standard is not on this page.",
 'years': {'2018': 'y2018'},
 'sections': [{'id': 'y2018',
               'h': '2018 Ram 1500 fuel tank sizes',
               'table': {'head': ['Fuel tank', 'What Ram ties it to'],
                         'rows': [['26 gal', '5\'7" and 6\'4" beds; included with the EcoDiesel V6', 1],
                                  ['32 gal', '8\' bed (non-EcoDiesel); optional on 5\'7" and 6\'4" beds (non-EcoDiesel)', 1]]}}],
 'check': ["The specifications section of your owner's manual gives the fuel tank capacity for your own truck.",
           "The fuel type is printed inside the fuel filler door and in the owner's manual.",
           'Range depends on load, speed and towing: a trailer cuts it sharply.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks'],
 'sources': [('Ram, 2018 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/brochure/download-brochure/18MY%20Ram%201500%20Catalog_eBrochure.pdf')],
 'reviewed': '2026-12-09'}
