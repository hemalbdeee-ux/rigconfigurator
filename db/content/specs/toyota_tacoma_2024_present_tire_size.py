"""Generation spec page: 2024-present Toyota Tacoma tire sizes, model year by model year. Covers 2024, 2025 and 2026; tire lines copied from Toyota's 2024 brochure features table and Toyota's 2025 and 2026 press releases."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'tire-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024–2026 Toyota Tacoma Tire Sizes by Model Year'
SEO_TITLE = '2024–2026 Toyota Tacoma Tire Sizes by Year'
META = "2024 to 2026 Toyota Tacoma tire sizes from Toyota's own documents: 245/70R17, 265/70R17, 265/65R18, 265/70R18 and 33-inch tires, by wheel."

FAQ = [('What size tires are on a 2024 Toyota Tacoma?',
  "Toyota's 2024 features table lists 245/70R17, 265/70R17, 265/65R18 and 265/70R18 tires, by wheel, and 33-inch Goodyear Territory R/T tires on the "
  'Trailhunter and TRD Pro wheels.'),
 ('What tires are on the Tacoma TRD Pro and Trailhunter?',
  "33-inch Goodyear tires on 18-inch wheels in Toyota's documents for 2024, 2025 and 2026. Toyota does not print a metric size for them."),
 ('What size tires are on a 2025 or 2026 Tacoma?',
  "Toyota's 2025 and 2026 releases name only the 33-inch tires of the Trailhunter, the TRD Pro and the i-FORCE MAX TRD Off-Road. Sizes for the other grades "
  'are not on this page.'),
 ('Is the spare full-size?', "Toyota's 2024 specification table has a full-size spare row. The size of the spare is not printed.")]

PAGE = {'gen_label': '2024–2026',
 'answer': "The 2024 Toyota Tacoma comes on 245/70R17, 265/70R17, 265/65R18 or 265/70R18 tires, depending on the wheel, by Toyota's features table. The "
           'Trailhunter and TRD Pro wear 33-inch Goodyear tires on 18-inch wheels in 2024, 2025 and 2026.',
 'covers': 'Model years 2024, 2025 and 2026',
 'not_covered': "Metric tire sizes for 2025 and 2026, and for the 33-inch tires in any year: Toyota's documents read for this page do not print them. Tire "
                'pressures and load ratings are not covered.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2024'},
 'sections': [{'id': 'y2026',
               'h': '2026 Tacoma tires named by Toyota',
               'table': {'head': ['Grade', 'Tire and wheel, as Toyota states it'],
                         'rows': [['Trailhunter', '33-inch Goodyear Rugged-Terrain tires on 18-inch bronze colored wheels', 3],
                                  ['TRD Pro', '33-inch Goodyear tires on black 18-inch alloy wheels', 3],
                                  ['TRD Off-Road i-FORCE MAX', '33-inch FALKEN WildPeak all-terrain tires and 18-inch alloy wheels', 3]]},
               'notes': ["Copied from Toyota's release, which gives the tire by diameter and name, not as a metric size.",
                         'The release gives two different tire diameters for the TRD Off-Road i-FORCE Premium Package, so that package is left out.']},
              {'id': 'y2025',
               'h': '2025 Tacoma tires named by Toyota',
               'table': {'head': ['Grade', 'Tire and wheel, as Toyota states it'],
                         'rows': [['Trailhunter', '33-inch Goodyear Rugged-Terrain tires with 18-in bronze-finished wheels', 2],
                                  ['TRD Pro', '33-inch Goodyear tires with 18-in black alloy wheels', 2],
                                  ['TRD Off-Road i-FORCE MAX', '33-inch FALKEN WildPeak all-terrain tires and 18-inch alloy wheels', 2]]},
               'notes': ["Copied from Toyota's release, which gives the tire by diameter and name, not as a metric size."]},
              {'id': 'y2024',
               'h': '2024 Tacoma tire sizes',
               'intro': "Each line is copied from Toyota's 2024 features table: the wheel as Toyota names it, with the tire printed on the same line.",
               'table': {'head': ['Tire', "Wheel line in Toyota's brochure"],
                         'rows': [['245/70R17', '17-in. steel wheels', 1],
                                  ['245/70R17', '17-in. styled alloy wheels', 1],
                                  ['265/70R17 all-terrain', '17-in. TRD PreRunner alloy wheels', 1],
                                  ['265/65R18 all-terrain', '17-in. TRD Sport alloy wheels', 1],
                                  ['265/70R17', '18-in. TRD Off-Road alloy wheels', 1],
                                  ['265/70R18 all-terrain', '18-in. TRD Off-Road alloy wheels', 1],
                                  ['265/65R18', '18-in. Limited chrome-finished alloy wheels', 1],
                                  ['33-in. Goodyear Territory R/T', '18-in. Trailhunter bronze-finished alloy wheels', 1],
                                  ['33-in. Goodyear Territory R/T', '18-in. TRD Pro black alloy wheels', 1]]},
               'notes': ['On two lines the wheel diameter Toyota prints does not match the rim size in the tire (the TRD Sport line and the first TRD Off-Road '
                         'line). They are copied as printed; read the sidewall of your own tires.',
                         'Toyota marks each line standard or available per grade, but the grade columns could not be read with certainty, so a grade is given '
                         "only where the wheel's own name states it."]}],
 'check': ['Read the size molded into the sidewall of the tires on your truck: wheels and tires are often changed after purchase.',
           "The Tire and Loading Information label on the driver's door jamb gives the original tire size and cold inflation pressure for your truck.",
           "When you replace tires, match the load index and speed rating on that label or in the owner's manual, especially if you tow.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, features table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf'),
             ('Toyota Newsroom, The 2025 Toyota Tacoma is Ready for Adventure (17 Dec 2024)',
              'https://pressroom.toyota.com/the-2025-toyota-tacoma-is-ready-for-adventure/'),
             ('Toyota Newsroom, The 2026 Toyota Tacoma: Adventure Awaits (13 Nov 2025)',
              'https://pressroom.toyota.com/the-2026-toyota-tacoma-adventure-awaits/')],
 'reviewed': '2026-12-08'}
