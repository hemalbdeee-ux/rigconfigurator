"""Generation spec page: 2007-2021 Toyota Tundra tire sizes. Covers model year 2021; tire lines copied from the wheels page of Toyota's 2021 brochure."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'tire-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2021 Toyota Tundra Tire Sizes'
SEO_TITLE = '2021 Toyota Tundra Tire Sizes by Wheel'
META = "2021 Toyota Tundra tire sizes from Toyota's own brochure: P255/70R18, P275/65R18 and P275/55R20, depending on the wheel."

FAQ = [('What size tires are on a 2021 Toyota Tundra?',
  "P255/70R18, P275/65R18 or P275/55R20, depending on the wheel, by the wheels page of Toyota's 2021 brochure."),
 ('What size tires are on a 2021 Tundra TRD Pro?',
  "Toyota's TRD Pro feature list names 18-in. BBS forged-aluminum TRD Pro wheels with Michelin P275/65R18 tires."),
 ('What tires come with the TRD Off-Road Package?', 'P275/65R18 tires on 18-in. split 5-spoke TRD Off-Road Package alloy wheels.'),
 ('Is the spare full-size?', "Yes. Toyota's table marks a full-size spare, mounted under the body, standard on every grade. It does not print its size.")]

PAGE = {'gen_label': '2021',
 'answer': "The 2021 Toyota Tundra comes on P255/70R18, P275/65R18 or P275/55R20 tires, depending on the wheel, by Toyota's brochure. The 20-inch wheels all "
           'carry P275/55R20 tires.',
 'covers': 'Model year 2021',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet. Tire pressures and load ratings are not covered.",
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra tire sizes',
               'intro': "Each line is copied from the wheels page of Toyota's 2021 brochure: the wheel as Toyota names it, with the tire printed in the same "
                        'caption.',
               'table': {'head': ['Tire', "Wheel caption in Toyota's brochure"],
                         'rows': [['P255/70R18', '18-in. styled steel wheels', 1],
                                  ['P255/70R18', '18-in. split 5-spoke Trail Special Edition alloy wheels with dark gray finish', 1],
                                  ['P255/70R18', '18-in. split 5-spoke SX Package black alloy wheels', 1],
                                  ['P275/65R18', '18-in. 5-spoke alloy wheels', 1],
                                  ['P275/65R18', '18-in. split 5-spoke TRD Off-Road Package alloy wheels', 1],
                                  ['P275/65R18', '18-in. BBS forged-aluminum 5-spoke black alloy wheels', 1],
                                  ['P275/55R20', '20-in. 6-spoke TRD Sport Package wheels', 1],
                                  ['P275/55R20', '20-in. 6-spoke chrome-clad alloy wheels', 1],
                                  ['P275/55R20', '20-in. split 5-spoke Nightshade Special Edition black alloy wheels', 1],
                                  ['P275/55R20', '20-in. 6-spoke wheels', 1],
                                  ['P275/55R20', '20-in. Limited grade split 5-spoke wheels', 1]]},
               'notes': ["The captions do not say which grade each wheel is standard on, so a grade is given only where the wheel's own name states it."]}],
 'check': ['Read the size molded into the sidewall of the tires on your truck: wheels and tires are often changed after purchase.',
           "The Tire and Loading Information label on the driver's door jamb gives the original tire size and cold inflation pressure for your truck.",
           "When you replace tires, match the load index and speed rating on that label or in the owner's manual, especially if you tow.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Toyota, 2021 Tundra eBrochure, wheels page', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
