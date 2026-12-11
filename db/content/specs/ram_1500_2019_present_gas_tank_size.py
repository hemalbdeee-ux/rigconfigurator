"""Generation spec page: 2019-present Ram 1500 fuel tank size. Covers model year 2019; tank sizes and the conditions Ram ties them to copied from the equipment table of Ram's 2019 Ram 1500 catalog. Trim-column marks left out: columns could not be matched with certainty."""
KIND = "generation"
GEN = '2019-present'
KEY = ('ram', '1500', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2019 Ram 1500 Gas Tank Size: 23, 26 or 33 Gallons'
SEO_TITLE = '2019 Ram 1500 Gas Tank Size: 23, 26 or 33 Gallons'
META = "2019 Ram 1500 fuel tank size from Ram's own catalog: 23 or 26 gallons depending on engine, cab and trim, with a 33-gallon tank as an option."

FAQ = [('How big is the gas tank on a 2019 Ram 1500?', "Ram's 2019 catalog lists three tanks: 23 gallons, 26 gallons and 33 gallons."),
 ('Which 2019 Ram 1500 has the 23-gallon tank?',
  'Ram lists it as included with HFE models, standard with the 3.6L Quad Cab, and included with the 5.7L V8 eTorque 4x4 Crew Cab short box on Tradesman, Big Horn, Rebel '
  'and Laramie. It is not available with the 3.6L V6 Crew Cab.'),
 ('How do I get the 33-gallon tank?', 'Ram lists the 33-gallon tank as optional with the H1, H2, X1, X2, P1 and P2 Equipment Packages.'),
 ('How do I know which tank my truck has?', "The fuel tank capacity is in the specifications section of your owner's manual.")]

PAGE = {'gen_label': '2019',
 'answer': "The 2019 Ram 1500 has a 23-gallon or a 26-gallon fuel tank depending on engine, cab and trim, by Ram's catalog, and a 33-gallon tank is optional with "
           'certain equipment packages.',
 'covers': 'Model year 2019',
 'not_covered': "2020 to 2026: Ram's documents for these years are not on this page yet. Which trims have the 26-gallon tank as standard is not on this page.",
 'years': {'2019': 'y2019'},
 'sections': [{'id': 'y2019',
               'h': '2019 Ram 1500 fuel tank sizes',
               'table': {'head': ['Fuel tank', 'What Ram ties it to'],
                         'rows': [['23 gal',
                                   'Included with HFE models; standard with 3.6L Quad Cab; not available with 3.6L V6 Crew Cab; included with 5.7L V8 eTorque 4x4 Crew '
                                   'Cab short box on Tradesman, Big Horn, Rebel and Laramie',
                                   1],
                                  ['26 gal',
                                   'Standard or part of a package, by trim; can be added as an option with H2, X2 and P2 Equipment Packages on the 5.7L V8 eTorque 4x4 '
                                   'Crew Cab short box on Big Horn, Rebel and Laramie',
                                   1],
                                  ['33 gal', 'Optional with H1, H2, X1, X2, P1 and P2 Equipment Packages', 1]]},
               'notes': ["The catalog's 33-gallon line also says it is included with 8-foot-box models, a box the 2019 catalog's dimension tables do not list.",
                         'Ram marks the 26-gallon tank standard or packaged trim by trim; those marks are not copied here because the trim columns could not be matched '
                         'with certainty.']}],
 'check': ["The specifications section of your owner's manual gives the fuel tank capacity for your own truck.",
           "The fuel type is printed inside the fuel filler door and in the owner's manual.",
           'Range depends on load, speed and towing: a trailer cuts it sharply.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks'],
 'sources': [('Ram, 2019 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/global/pdf/brochure/19MY%20Ram%201500%20DT%20eBrochure.pdf')],
 'reviewed': '2026-12-10'}
