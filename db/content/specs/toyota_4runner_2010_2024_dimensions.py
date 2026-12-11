"""Generation spec page: 2010-2024 Toyota 4Runner exterior dimensions. Covers 2021, 2022 and 2024, one section per year; figures copied from the specifications table of Toyota's eBrochure for each year. Limited and TRD Off-Road Premium left out for 2022 and 2024 (column order not certain); overall height left out for 2021."""
KIND = "generation"
GEN = '2010-2024'
KEY = ('toyota', '4runner', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2021, 2022 and 2024 Toyota 4Runner Dimensions by Grade'
SEO_TITLE = '2021, 2022, 2024 Toyota 4Runner Dimensions by Grade'
META = "Toyota 4Runner dimensions for 2021, 2022 and 2024 from Toyota's own brochures: 190.2 to 191.3 in long, 75.8 in wide, wheelbase 109.8 in."

FAQ = [('How long is a 2024 Toyota 4Runner?', "190.2 in as an SR5, TRD Sport or SR5 Premium and 191.3 in as a TRD Off-Road or TRD Pro, by Toyota's 2024 specification table."),
 ('How wide is a 4Runner?', 'Toyota lists an overall width of 75.8 in for every grade in model years 2021, 2022 and 2024.'),
 ('How tall is a 4Runner?',
  "For 2022 and 2024 Toyota lists 71.5 in, and 72 in for the TRD Pro. Toyota's row says the height does not include roof rails or a roof rack."),
 ('What is the wheelbase of a 4Runner?', '109.8 in for every grade in model years 2021, 2022 and 2024.'),
 ('Will it fit in my garage?',
  'Compare the overall length for your grade with the depth of the garage, and measure the door opening against the height of your own vehicle with its roof rack and '
  'anything carried on it.')]

PAGE = {'gen_label': '2021, 2022, 2024',
 'answer': "The Toyota 4Runner is 190.2 to 191.3 in long and 75.8 in wide on a 109.8 in wheelbase in model years 2021, 2022 and 2024, by Toyota's specification tables. "
           'For 2022 and 2024 Toyota lists a height of 71.5 in, or 72 in for the TRD Pro, without roof rails or a roof rack.',
 'covers': 'Model years 2021, 2022 and 2024',
 'not_covered': "2010 to 2020 and 2023: Toyota's documents for these years are not on this page yet. The Limited and TRD Off-Road Premium for 2022 and 2024: their two "
                'columns could not be matched to the grades with certainty. Overall height for 2021, width with mirrors and interior dimensions are not on this page.',
 'years': {'2024': 'y2024', '2022': 'y2022', '2021': 'y2021'},
 'sections': [{'id': 'y2024',
               'h': '2024 4Runner exterior dimensions by grade',
               'table': {'head': ['Grade', 'Overall length', 'Overall width', 'Overall height', 'Wheelbase'],
                         'rows': [['SR5', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 1],
                                  ['TRD Sport', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 1],
                                  ['SR5 Premium', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 1],
                                  ['TRD Off-Road', '191.3 in', '75.8 in', '71.5 in', '109.8 in', 1],
                                  ['TRD Pro', '191.3 in', '75.8 in', '72 in', '109.8 in', 1]]},
               'notes': ["Toyota's height row says it does not include roof rails or a roof rack."]},
              {'id': 'y2022',
               'h': '2022 4Runner exterior dimensions by grade',
               'table': {'head': ['Grade', 'Overall length', 'Overall width', 'Overall height', 'Wheelbase'],
                         'rows': [['SR5', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 2],
                                  ['Trail Special Edition', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 2],
                                  ['TRD Sport', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 2],
                                  ['SR5 Premium', '190.2 in', '75.8 in', '71.5 in', '109.8 in', 2],
                                  ['TRD Off-Road', '191.3 in', '75.8 in', '71.5 in', '109.8 in', 2],
                                  ['TRD Pro', '191.3 in', '75.8 in', '72 in', '109.8 in', 2]]},
               'notes': ["Toyota's height row says it does not include roof rails or a roof rack."]},
              {'id': 'y2021',
               'h': '2021 4Runner exterior dimensions by grade',
               'table': {'head': ['Grade', 'Overall length', 'Overall width', 'Wheelbase'],
                         'rows': [['SR5', '190.2 in', '75.8 in', '109.8 in', 3],
                                  ['Trail Special Edition', '190.2 in', '75.8 in', '109.8 in', 3],
                                  ['SR5 Premium', '190.2 in', '75.8 in', '109.8 in', 3],
                                  ['TRD Off-Road', '191.3 in', '75.8 in', '109.8 in', 3],
                                  ['TRD Off-Road Premium', '191.3 in', '75.8 in', '109.8 in', 3],
                                  ['Venture Special Edition', '191.3 in', '75.8 in', '109.8 in', 3],
                                  ['Limited', '190.7 in', '75.8 in', '109.8 in', 3],
                                  ['Nightshade Special Edition', '190.7 in', '75.8 in', '109.8 in', 3],
                                  ['TRD Pro', '191.3 in', '75.8 in', '109.8 in', 3]]}}],
 'check': ['Pick your model year above, then find your grade.',
           'Measure your own vehicle before a tight garage or a car wash: a roof rack, cargo box, antenna, other tires and a lift change the real size.',
           'A hitch-mounted carrier or a ball mount adds to the overall length.'],
 'related': ['roof-racks', 'cargo-boxes', 'running-boards'],
 'sources': [('Toyota, 2024 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/4runner_ebrochure.pdf'),
             ('Toyota, 2022 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2022/4runner_ebrochure.pdf'),
             ('Toyota, 2021 4Runner eBrochure, specifications and features tables',
              'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/4runner_ebrochure.pdf')],
 'reviewed': '2026-12-10'}
