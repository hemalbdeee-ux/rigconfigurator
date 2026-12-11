"""Generation spec page: 2022-present Toyota Tundra tire sizes. Covers 2023 and 2024; tire lines copied from Toyota's 2023 and 2024 brochure tables, which print the same sizes. Grades are named only where the line itself names a grade or package."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2023–2024 Toyota Tundra Tire Size: 245/75R18 to 265/50R22'
SEO_TITLE = '2023–2024 Toyota Tundra Tire Size: All Factory Sizes'
META = "2023 and 2024 Toyota Tundra tire sizes from Toyota's own tables: 245/75R18, 265/70R18, 265/60R20, 265/50R22 and 285/65R18 on the TRD Pro."

FAQ = [('What size tires are on a 2024 Toyota Tundra?',
  "Toyota's 2024 table lists 245/75R18, 265/70R18, 265/60R20 and 265/50R22 all-season tires, 265/70R18 and 265/60R20 all-terrain tires with the TRD Off-Road "
  'Package and 285/65R18 all-terrain tires on the TRD Pro.'),
 ('Are the 2023 Tundra tire sizes the same?', "Yes. Toyota's 2023 table prints the same tire lines."),
 ('What size tires does the Tundra TRD Pro have?', "285/65R18 Falken WILDPEAK all-terrain tires. Toyota's TRD Pro grade page prints the size as P285/65R18."),
 ('Does the Tundra have a full-size spare?', 'Yes. Toyota lists a full-size spare mounted under the body, standard in all seven grade columns.'),
 ('Which tire size is on my grade?',
  "Read the tire and loading label on the driver's door jamb. For most lines Toyota's table does not name the grade on the line, so this page does not assign "
  'those sizes to grades.')]

PAGE = {'gen_label': '2023–2024',
 'answer': "The 2023 and 2024 Toyota Tundra comes on 245/75R18, 265/70R18, 265/60R20 or 265/50R22 all-season tires, by Toyota's tables. The TRD Off-Road "
           'Package brings 265/70R18 or 265/60R20 all-terrain tires and the TRD Pro has 285/65R18 all-terrain tires.',
 'covers': 'Model years 2023 and 2024',
 'not_covered': '2022, 2025 and 2026: the Toyota documents read for those years print no tire size. Tire pressures and load ratings. For most lines the grade '
                "is not named: the marks in Toyota's table could not be matched to its grade columns with certainty.",
 'years': {'2024': 'tires', '2023': 'tires'},
 'sections': [{'id': 'tires',
               'h': "2023 and 2024 Tundra tire lines in Toyota's table",
               'intro': "Toyota's 2023 and 2024 brochure tables print the same tire lines, so one table serves both model years.",
               'table': {'head': ['Tire, as Toyota prints it', 'What Toyota ties it to'],
                         'rows': [['245/75R18 all-season', 'Listed with the 18-in. styled-steel wheels', [1, 2]],
                                  ['265/70R18 all-season', 'Not stated on the line', [1, 2]],
                                  ['265/60R20 all-season', 'Not stated on the line', [1, 2]],
                                  ['265/50R22 all-season', 'Not stated on the line', [1, 2]],
                                  ['265/70R18 Michelin LTX Trail all-terrain', 'TRD Off-Road Package', [1, 2]],
                                  ['265/60R20 Falken WILDPEAK all-terrain', 'TRD Off-Road Package', [1, 2]],
                                  ['285/65R18 Falken WILDPEAK all-terrain', 'TRD Pro', [1, 2]],
                                  ['Spare', 'Full-size, mounted under body; standard in all seven grade columns', [1, 2]]]},
               'notes': ['Toyota prints the first size as P245/75R18 on its wheel line and 245/75R18 on its tire line, and the TRD Pro size as P285/65R18 on '
                         'the grade page and 285/65R18 in the table.']}],
 'check': ["Read the tire and loading label on the driver's door jamb: it gives the original tire size and the cold inflation pressure for your own truck.",
           'The size is also moulded into the sidewall of the tires on the truck now, which may not be the original ones.',
           "Before changing size, check the load index and speed rating on the label and in your owner's manual."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-09'}
