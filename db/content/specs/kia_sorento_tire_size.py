"""Spec page: Kia Sorento tire size. Figures copied from Kia America's 2022 Sorento brochure."""
KEY = ('kia', 'sorento', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Kia', 'Sorento', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Kia Sorento Tire Size by Trim (2022)'
SEO_TITLE = 'Kia Sorento Tire Size by Trim (2022)'
META = "Kia Sorento tire sizes from Kia's 2022 brochure: 235/65R17, 235/60R18, 235/55R19 and 255/45R20, with the trims Kia lists for each size."

FAQ = [('What size tires are on a 2022 Kia Sorento?',
  "Kia's 2022 brochure lists four sizes: 235/65R17, 235/60R18, 235/55R19 and 255/45R20. The size depends on the trim and, on some trims, on front- or "
  'all-wheel drive.'),
 ('What tire size does the Sorento SX have?', '255/45R20. Kia lists that size for the 2022 SX, SX Prestige and EX AWD.'),
 ('What tire size does the Sorento plug-in hybrid use?', '235/55R19 on the 2022 PHEV SX and PHEV SX Prestige.'),
 ('How do I confirm the size on my own Sorento?',
  "Read the tire and loading label on the driver's door jamb. It gives the original size and the cold inflation pressure for your vehicle.")]

PAGE = {'answer': 'The 2022 Kia Sorento comes on 235/65R17, 235/60R18, 235/55R19 or 255/45R20 tires, depending on the trim. Kia prints the sizes in one line of its '
           '2022 brochure, each followed by the trims it fits.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2022',
 'not_covered': 'Model years 2023 to 2027, and 2021 and earlier. The brochure names no size for the S AWD, and it does not say whether the 19-inch tire on the '
                'hybrid EX is for front- or all-wheel drive.',
 'sections': [{'id': 'y2022',
               'h': 'Tire sizes by trim (2022)',
               'intro': 'The trim names are written the way Kia prints them.',
               'table': {'head': ['Tire size', 'Trims Kia lists'],
                         'rows': [['235/65R17', 'LX, Hybrid S, Hybrid EX FWD', 1],
                                  ['235/60R18', 'S, EX FWD', 1],
                                  ['235/55R19', 'HEV EX, PHEV SX, PHEV SX Prestige', 1],
                                  ['255/45R20', 'EX AWD, SX, SX Prestige', 1]]},
               'notes': ["Kia's brochure gives the sizes without load index or speed rating. Those are on the tire sidewall and on the door-jamb label."]}],
 'check': ["Read the size on the sidewall of the tires fitted now, then compare it with the tire and loading label on the driver's door jamb.",
           'If the two differ, a previous owner changed the wheels or tires; the label shows the original size.',
           'Keep the load index and speed rating at or above the original when you replace tires.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['roof-racks', 'floor-mats', 'cargo-boxes'],
 'sources': [('Kia America, 2022 Sorento brochure (kia.com PDF, read 5 Dec 2026)',
              'https://www.kia.com/content/dam/kia/us/brochures/brochure_sorento_2022.pdf')]}
