"""Generation spec page: 2010-2024 Toyota 4Runner ground clearance. Covers 2021, 2022 and 2024, one section per year; figures copied from the specifications table of Toyota's eBrochure for each year. Limited and TRD Off-Road Premium left out for 2022 and 2024: column order of those two grades was not certain."""
KIND = "generation"
GEN = '2010-2024'
KEY = ('toyota', '4runner', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2021, 2022 and 2024 Toyota 4Runner Ground Clearance by Grade'
SEO_TITLE = '2021, 2022, 2024 Toyota 4Runner Ground Clearance by Grade'
META = "Toyota 4Runner ground clearance for 2021, 2022 and 2024 from Toyota's own brochures: 9 in for SR5 grades, 9.6 in for TRD Off-Road and TRD Pro."

FAQ = [('What is the ground clearance of a 2024 Toyota 4Runner?',
  "9 in for the SR5, TRD Sport and SR5 Premium and 9.6 in for the TRD Off-Road and TRD Pro, by Toyota's 2024 specification table."),
 ('What is the ground clearance of a 2021 or 2022 4Runner?', 'The same two figures: 9 in for the SR5 and SR5 Premium and 9.6 in for the TRD Off-Road and TRD Pro.'),
 ('What are the approach and departure angles?', 'Toyota lists 30/26 degrees with the 9 in clearance and 33/26 degrees with the 9.6 in clearance.'),
 ('What about the Limited and TRD Off-Road Premium?',
  'For 2021 Toyota lists 9 in for the Limited and 9.6 in for the TRD Off-Road Premium. For 2022 and 2024 these two grades are not on this page.'),
 ('How do I check my own 4Runner?', 'Park on level ground at normal load and measure from the ground to the lowest fixed point under the vehicle.')]

PAGE = {'gen_label': '2021, 2022, 2024',
 'answer': 'The Toyota 4Runner has 9 in of ground clearance as an SR5 or SR5 Premium and 9.6 in as a TRD Off-Road or TRD Pro in model years 2021, 2022 and 2024, by '
           "Toyota's specification tables. Approach and departure angles are 30/26 or 33/26 degrees.",
 'covers': 'Model years 2021, 2022 and 2024',
 'not_covered': "2010 to 2020 and 2023: Toyota's documents for these years are not on this page yet. The Limited and TRD Off-Road Premium for 2022 and 2024: Toyota's "
                'table prints 9 in for one and 9.6 in for the other, and the two columns could not be matched to the grades with certainty. Breakover angle is not '
                'printed.',
 'years': {'2024': 'y2024', '2022': 'y2022', '2021': 'y2021'},
 'sections': [{'id': 'y2024',
               'h': '2024 4Runner ground clearance by grade',
               'table': {'head': ['Grade', 'Ground clearance', 'Approach/departure angle'],
                         'rows': [['SR5', '9 in', '30/26 degrees', 1],
                                  ['TRD Sport', '9 in', '30/26 degrees', 1],
                                  ['SR5 Premium', '9 in', '30/26 degrees', 1],
                                  ['TRD Off-Road', '9.6 in', '33/26 degrees', 1],
                                  ['TRD Pro', '9.6 in', '33/26 degrees', 1]]}},
              {'id': 'y2022',
               'h': '2022 4Runner ground clearance by grade',
               'table': {'head': ['Grade', 'Ground clearance', 'Approach/departure angle'],
                         'rows': [['SR5', '9 in', '30/26 degrees', 2],
                                  ['Trail Special Edition', '9 in', '30/26 degrees', 2],
                                  ['TRD Sport', '9 in', '30/26 degrees', 2],
                                  ['SR5 Premium', '9 in', '30/26 degrees', 2],
                                  ['TRD Off-Road', '9.6 in', '33/26 degrees', 2],
                                  ['TRD Pro', '9.6 in', '33/26 degrees', 2]]}},
              {'id': 'y2021',
               'h': '2021 4Runner ground clearance by grade',
               'table': {'head': ['Grade', 'Ground clearance', 'Approach/departure angle'],
                         'rows': [['SR5', '9 in', '30/26 degrees', 3],
                                  ['Trail Special Edition', '9 in', '30/26 degrees', 3],
                                  ['SR5 Premium', '9 in', '30/26 degrees', 3],
                                  ['TRD Off-Road', '9.6 in', '33/26 degrees', 3],
                                  ['TRD Off-Road Premium', '9.6 in', '33/26 degrees', 3],
                                  ['Venture Special Edition', '9.6 in', '33/26 degrees', 3],
                                  ['Limited', '9 in', '30/26 degrees', 3],
                                  ['Nightshade Special Edition', '9 in', '30/26 degrees', 3],
                                  ['TRD Pro', '9.6 in', '33/26 degrees', 3]]}}],
 'check': ['Pick your model year above, then find your grade.',
           'Other tires, a lift or levelling kit, running boards and a hitch change the clearance of your own vehicle.',
           'Measure on level ground with the load you normally carry.'],
 'related': ['lift-kits', 'running-boards', 'hitches'],
 'sources': [('Toyota, 2024 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/4runner_ebrochure.pdf'),
             ('Toyota, 2022 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2022/4runner_ebrochure.pdf'),
             ('Toyota, 2021 4Runner eBrochure, specifications and features tables',
              'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/4runner_ebrochure.pdf')],
 'reviewed': '2026-12-10'}
