"""Generation spec page: 2023-present Honda Pilot dimensions. Covers 2023 to 2026; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-17'

TITLE = '2023–2026 Honda Pilot Dimensions by Model Year'
SEO_TITLE = '2023–2026 Honda Pilot Dimensions: Length, Width, Height'
META = "2023 to 2026 Honda Pilot dimensions from Honda's spec sheets: 199.9 in long for 2023 to 2025, 200.1 in for 2026, 78.5 in wide, 113.8 in wheelbase."

FAQ = [('How long is a 2023 to 2026 Honda Pilot?',
  "199.9 in for model years 2023 to 2025 and 200.1 in for 2026, by Honda's Specifications & Features sheets. The TrailSport is 200.2 in (2023 to 2025) or 200.4 in "
  '(2026).'),
 ('How wide is it?', '78.5 in in each of the four sheets. The sheets do not say whether that figure includes the mirrors.'),
 ('How tall is it?', '71.0 in on most trims, 70.9 in on EX-L and 72.0 in on the TrailSport, in every year.'),
 ('What is the wheelbase?', '113.8 in on every trim in all four years.'),
 ('Will it fit in my garage?', 'Measure the opening and the depth and compare them with the length and height for your trim. Roof racks and cargo boxes add height.')]

PAGE = {'gen_label': '2023–2026',
 'answer': "A 2023 to 2025 Honda Pilot is 199.9 in long and a 2026 Pilot is 200.1 in long, by Honda's Specifications & Features sheet for each model year. Every year is "
           '78.5 in wide on a 113.8 in wheelbase and 70.9 to 72.0 in tall by trim.',
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Width with mirrors, turning diameter and interior dimensions: not on this page.',
 'years': {'2026': 'y2026', '2025': 'y2023_2025', '2024': 'y2023_2025', '2023': 'y2023_2025'},
 'sections': [{'id': 'y2026',
               'h': '2026 Pilot exterior dimensions',
               'table': {'head': ['Trims', 'Wheelbase', 'Length', 'Height', 'Width', 'Track (front / rear)'],
                         'rows': [['Sport, Touring, Elite, Black Edition', '113.8 in', '200.1 in', '71.0 in', '78.5 in', '67.5 in / 67.8 in', 1],
                                  ['EX-L', '113.8 in', '200.1 in', '70.9 in', '78.5 in', '67.5 in / 67.8 in', 1],
                                  ['TrailSport', '113.8 in', '200.4 in', '72.0 in', '78.5 in', '67.2 in / 67.4 in', 1]]}},
              {'id': 'y2023_2025',
               'h': '2023, 2024 and 2025 Pilot exterior dimensions',
               'table': {'head': ['Trims', 'Wheelbase', 'Length', 'Height', 'Width', 'Track (front / rear)'],
                         'rows': [['Sport, Touring, Elite; LX (2023, 2024); Black Edition (2025)',
                                   '113.8 in',
                                   '199.9 in',
                                   '71.0 in',
                                   '78.5 in',
                                   '67.5 in / 67.8 in',
                                   [2, 3, 4]],
                                  ['EX-L; EX-L (7P) (2023, 2024)', '113.8 in', '199.9 in', '70.9 in', '78.5 in', '67.5 in / 67.8 in', [2, 3, 4]],
                                  ['TrailSport', '113.8 in', '200.2 in', '72.0 in', '78.5 in', '67.2 in / 67.4 in', [2, 3, 4]]]},
               'notes': ["Honda's sheets for these three years print the same figures for each trim.",
                         'Track is taken from the all-wheel-drive row of each sheet; the TrailSport is listed with all-wheel drive only.']}],
 'check': ['Find your model year and trim first: the 2026 Pilot is 0.2 in longer, and the TrailSport is longer and taller than the other trims.',
           'Measure your garage opening and depth before relying on the sheet figures; accessories such as a hitch or a roof box add length and height.',
           'The sheets do not say whether width includes the mirrors; measure mirror to mirror if the fit is tight.'],
 'related': ['roof-racks', 'cargo-boxes', 'running-boards', 'floor-mats'],
 'sources': [('Honda Newsroom, 2026 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-14c469388b7fed5af247fc02e2009aa7-2026-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2025 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-16f7afa1eda16f08561d54be9a01e83e-2025-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2024 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-5003aaa39c009393f5d06d620f07211a-2024-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2023 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-4e58b4e0fcd795affa5685a66a1953ae-2023-honda-pilot-specifications-features')],
 'reviewed': '2026-12-13'}
