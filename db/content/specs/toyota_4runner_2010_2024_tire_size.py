"""Generation spec page: 2010-2024 Toyota 4Runner tire size. Covers 2021, 2022 and 2024, one section per year; wheel and tire lines copied from the grade pages of Toyota's eBrochure for each year. Grades without a printed tire size on their own grade page are left out."""
KIND = "generation"
GEN = '2010-2024'
KEY = ('toyota', '4runner', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2021, 2022 and 2024 Toyota 4Runner Tire Size by Grade'
SEO_TITLE = '2021, 2022, 2024 Toyota 4Runner Tire Size by Grade'
META = "Toyota 4Runner tire size for 2021, 2022 and 2024 from Toyota's own brochures: P265/70R17 on 17-inch wheels, P245/60R20 on the Limited's 20-inch."

FAQ = [('What size tires are on a 2024 Toyota 4Runner?', "P265/70R17 on the SR5, TRD Off-Road and TRD Pro and P245/60R20 on the Limited, by Toyota's 2024 brochure."),
 ('What size tires are on a 2021 or 2022 4Runner?',
  'The same two sizes: P265/70R17 with the 17-inch wheels and P245/60R20 with the Limited 20-inch wheels. For 2021 Toyota also lists P245/60R20 on the Nightshade '
  'Special Edition.'),
 ('What tires does the TRD Pro have?', 'Toyota lists P265/70R17 A/T tires on TRD 17-inch matte-black alloy wheels in all three years.'),
 ('What about the TRD Sport, SR5 Premium and TRD Off-Road Premium?', "They are not on this page: Toyota's grade pages for them print no tire size of their own."),
 ('Where is the tire size for my own vehicle?', "On the Tire and Loading Information label on the driver's door jamb, with the cold tire pressures.")]

PAGE = {'gen_label': '2021, 2022, 2024',
 'answer': "The Toyota 4Runner comes on P265/70R17 tires with its 17-inch wheels and P245/60R20 tires with the Limited's 20-inch wheels in model years 2021, 2022 and "
           "2024, by Toyota's brochures. The TRD Pro is listed with P265/70R17 A/T tires.",
 'covers': 'Model years 2021, 2022 and 2024',
 'not_covered': "2010 to 2020 and 2023: Toyota's documents for these years are not on this page yet. Tire pressures and load ratings. The TRD Sport, SR5 Premium and TRD "
                "Off-Road Premium are left out: Toyota's grade pages give no tire size of their own for them.",
 'years': {'2024': 'y2024', '2022': 'y2022', '2021': 'y2021'},
 'sections': [{'id': 'y2024',
               'h': '2024 4Runner wheels and tires, as Toyota lists them',
               'table': {'head': ['Grade page', 'Wheel', 'Tire'],
                         'rows': [['SR5', '17-in. 6-spoke alloy wheels', 'P265/70R17', 1],
                                  ['TRD Off-Road', '17-in. 7-spoke alloy wheels with black-painted accents', 'P265/70R17', 1],
                                  ['Limited', '20-in. split 6-spoke alloy wheels', 'P245/60R20', 1],
                                  ['TRD Pro', 'TRD 17-in. matte-black alloy wheels', 'P265/70R17 A/T', 1]]}},
              {'id': 'y2022',
               'h': '2022 4Runner wheels and tires, as Toyota lists them',
               'table': {'head': ['Grade page', 'Wheel', 'Tire'],
                         'rows': [['SR5', '17-in. 6-spoke alloy wheels', 'P265/70R17', 2],
                                  ['Trail Special Edition', '17-in. dark gray alloy wheels', 'P265/70R17', 2],
                                  ['TRD Off-Road', '17-in. 7-spoke alloy wheels with black-painted accents', 'P265/70R17', 2],
                                  ['Limited', '20-in. split 6-spoke alloy wheels', 'P245/60R20', 2],
                                  ['TRD Pro', 'TRD 17-in. matte-black alloy wheels', 'P265/70R17 A/T', 2]]}},
              {'id': 'y2021',
               'h': '2021 4Runner wheels and tires, as Toyota lists them',
               'table': {'head': ['Grade page', 'Wheel', 'Tire'],
                         'rows': [['SR5', '17-in. 6-spoke alloy wheels', 'P265/70R17', 3],
                                  ['Trail Special Edition', '17-in. dark gray alloy wheels', 'P265/70R17', 3],
                                  ['TRD Off-Road', '17-in. 7-spoke alloy wheels with black-painted accents', 'P265/70R17', 3],
                                  ['Venture Special Edition', '17-in. matte-black TRD alloy wheels', 'P265/70R17', 3],
                                  ['Limited', '20-in. split 6-spoke alloy wheels', 'P245/60R20', 3],
                                  ['Nightshade Special Edition', '20-in. split 6-spoke alloy wheels in black', 'P245/60R20', 3],
                                  ['TRD Pro', 'TRD 17-in. matte-black alloy wheels', 'P265/70R17 A/T', 3]]}}],
 'check': ["Read the Tire and Loading Information label on the driver's door jamb: it gives the tire size and cold pressures for your own vehicle.",
           'The size is also moulded into the sidewall of the tires fitted now, which may differ from the factory size.',
           'Before fitting a larger tire, check clearance at full steering lock and the spare tire location.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Toyota, 2024 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/4runner_ebrochure.pdf'),
             ('Toyota, 2022 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2022/4runner_ebrochure.pdf'),
             ('Toyota, 2021 4Runner eBrochure, specifications and features tables',
              'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/4runner_ebrochure.pdf')],
 'reviewed': '2026-12-10'}
