"""Generation spec page: 2023-present Honda Pilot ground clearance. Covers 2023 to 2026; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2023–2026 Honda Pilot Ground Clearance by Model Year'
SEO_TITLE = '2023–2026 Honda Pilot Ground Clearance: 7.3 or 8.3 in'
META = "2023 to 2026 Honda Pilot ground clearance from Honda's spec sheets: 7.3 in unladen with 2WD or AWD; the TrailSport is listed at 8.3 in."

FAQ = [('What is the ground clearance of a 2023 to 2026 Honda Pilot?',
  "7.3 in unladen, with two-wheel or all-wheel drive, by Honda's Specifications & Features sheet for each year. The TrailSport is 8.3 in."),
 ('How much ground clearance does the Pilot TrailSport have?',
  '8.3 in unladen in each of the 2023, 2024, 2025 and 2026 sheets. The TrailSport is listed with all-wheel drive only.'),
 ('Is the figure different for AWD?', 'No. Honda prints the row as 2WD / AWD, and where a trim has both the two figures are the same, 7.3 in.'),
 ('What does unladen mean?', 'Without passengers or cargo. A loaded Pilot sits lower.'),
 ('Does a lift kit or bigger tire change it?', 'Yes. The figure applies to the vehicle as Honda built it; this page does not cover modified vehicles.')]

PAGE = {'gen_label': '2023–2026',
 'answer': "A 2023 to 2026 Honda Pilot has 7.3 in of ground clearance, unladen, with two-wheel or all-wheel drive, by Honda's Specifications & Features sheet for each "
           'model year. The TrailSport is listed at 8.3 in.',
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Approach, departure and breakover angles: not on this page.',
 'years': {'2026': 'all', '2025': 'all', '2024': 'all', '2023': 'all'},
 'sections': [{'id': 'all',
               'h': '2023 to 2026 Pilot ground clearance (unladen)',
               'table': {'head': ['Model year', 'Trims', 'Ground clearance, 2WD / AWD'],
                         'rows': [['2026', 'Sport, EX-L', '7.3 in / 7.3 in', 1],
                                  ['2026', 'Touring, Elite, Black Edition', 'NA / 7.3 in', 1],
                                  ['2026', 'TrailSport', 'NA / 8.3 in', 1],
                                  ['2025', 'Sport, EX-L, Touring', '7.3 in / 7.3 in', 2],
                                  ['2025', 'Elite, Black Edition', 'NA / 7.3 in', 2],
                                  ['2025', 'TrailSport', 'NA / 8.3 in', 2],
                                  ['2024', 'LX, Sport, EX-L, EX-L (7P), Touring', '7.3 in / 7.3 in', 3],
                                  ['2024', 'Elite', 'NA / 7.3 in', 3],
                                  ['2024', 'TrailSport', 'NA / 8.3 in', 3],
                                  ['2023', 'LX, Sport, EX-L, EX-L (7P), Touring', '7.3 in / 7.3 in', 4],
                                  ['2023', 'Elite', 'NA / 7.3 in', 4],
                                  ['2023', 'TrailSport', 'NA / 8.3 in', 4]]},
               'notes': ['"NA" is how Honda marks the 2WD figure of a trim it lists with all-wheel drive only.',
                         'Unladen means without passengers or cargo; a loaded Pilot sits lower.']}],
 'check': ['Check your trim badge: only the TrailSport has the 8.3 in figure.',
           'Measure your own vehicle on level ground at the lowest point under the body if you need an exact number.',
           'A different tire size or a lift kit changes the figure.'],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Honda Newsroom, 2026 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-14c469388b7fed5af247fc02e2009aa7-2026-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2025 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-16f7afa1eda16f08561d54be9a01e83e-2025-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2024 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-5003aaa39c009393f5d06d620f07211a-2024-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2023 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-4e58b4e0fcd795affa5685a66a1953ae-2023-honda-pilot-specifications-features')],
 'reviewed': '2026-12-13'}
