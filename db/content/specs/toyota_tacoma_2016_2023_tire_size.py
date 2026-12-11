"""Generation spec page: 2016-2023 Toyota Tacoma tire size, model year by model year. Covers 2021 and 2023; tire lines copied from Toyota's 2021 and 2023 brochure features tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'tire-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2021 and 2023 Toyota Tacoma Tire Sizes by Model Year'
SEO_TITLE = '2021 & 2023 Toyota Tacoma Tire Sizes by Year'
META = "2021 and 2023 Toyota Tacoma tire sizes from Toyota's own tables: P245/75R16, P265/70R16, P265/65R17 and P265/60R18, by wheel."

FAQ = [('What size tires are on a 2023 Toyota Tacoma?',
  "Toyota's 2023 table lists P245/75R16 on the 16-inch steel, black alloy and dark gray alloy wheels, P265/70R16 on the other 16-inch wheels, P265/65R17 on "
  'the 17-inch wheels and P265/60R18 on the 18-inch wheels.'),
 ('What size tires are on a 2021 Toyota Tacoma?', "The same four sizes, by wheel, in Toyota's 2021 table."),
 ('What size tires are on a Tacoma TRD Pro?', "P265/70R16 All-Terrain tires on 16-inch TRD Pro black alloy wheels, in both years' tables."),
 ('What tires are on the 2023 Trail Special Edition?', 'P265/70R16 Goodyear Kevlar All-Terrain tires on 16-inch bronze-finished wheels.'),
 ('Is the spare full-size?', 'Yes. Both tables mark a full-size spare as standard on every grade; they do not print its size.')]

PAGE = {'gen_label': '2021 and 2023',
 'answer': "The 2021 and 2023 Toyota Tacoma comes on P245/75R16, P265/70R16, P265/65R17 or P265/60R18 tires, depending on the wheel, by Toyota's features "
           'table for each year. The TRD Pro wears P265/70R16 All-Terrain tires.',
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet. Tire pressures and load ratings are not covered.",
 'years': {'2023': 'y2023', '2021': 'y2021'},
 'sections': [{'id': 'y2023',
               'h': '2023 Tacoma tire sizes',
               'table': {'head': ['Tire', "Wheel line in Toyota's brochure"],
                         'rows': [['P245/75R16', '16-in. styled-steel wheels (4-cyl. only)', 2],
                                  ['P245/75R16', '16-in. black alloy wheels (V6 only)', 2],
                                  ['P245/75R16', '16-in. dark gray alloy wheels', 2],
                                  ['P265/70R16 Goodyear Kevlar All-Terrain',
                                   '16-in. bronze-finished wheels with heritage-inspired TOYOTA center cap (Trail Special Edition)',
                                   2],
                                  ['P265/65R17', '17-in. machined alloy wheels', 2],
                                  ['P265/70R16', '16-in. machined contrast alloy wheels', 2],
                                  ['P265/70R16 All-Terrain', '16-in. TRD Pro black alloy wheels', 2],
                                  ['P265/70R16', '16-in. dark gray alloy wheels', 2],
                                  ['P265/60R18', '18-in. chrome-finished alloy wheels', 2],
                                  ['P265/60R18', '18-in. dark smoke alloy wheels', 2]]},
               'notes': ["The lines are copied from Toyota's features table. Toyota marks each line standard or optional per grade, but the grade columns "
                         "could not be read with certainty, so a grade is given only where the wheel's own name states it."]},
              {'id': 'y2021',
               'h': '2021 Tacoma tire sizes',
               'table': {'head': ['Tire', "Wheel line in Toyota's brochure"],
                         'rows': [['P245/75R16', '16-in. styled steel wheels (4-cyl. only)', 1],
                                  ['P245/75R16', '16-in. black alloy wheels (V6 only)', 1],
                                  ['P245/75R16', '16-in. dark gray alloy wheels', 1],
                                  ['P265/65R17', '17-in. machined alloy wheels', 1],
                                  ['P265/70R16', '16-in. machined contrast alloy wheels', 1],
                                  ['P265/70R16 All-Terrain', '16-in. TRD Pro black alloy wheels', 1],
                                  ['P265/70R16', '16-in. dark gray alloy wheels', 1],
                                  ['P265/60R18', '18-in. polished alloy wheels', 1],
                                  ['P265/60R18', '18-in. dark smoke alloy wheels', 1]]},
               'notes': ["The lines are copied from Toyota's features table. Toyota marks each line standard or optional per grade, but the grade columns "
                         "could not be read with certainty, so a grade is given only where the wheel's own name states it."]}],
 'check': ['Read the size molded into the sidewall of the tires on your truck: wheels and tires are often changed after purchase.',
           "The Tire and Loading Information label on the driver's door jamb gives the original tire size and cold inflation pressure for your truck.",
           "When you replace tires, match the load index and speed rating on that label or in the owner's manual, especially if you tow.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['lift-kits', 'running-boards', 'floor-mats']}
