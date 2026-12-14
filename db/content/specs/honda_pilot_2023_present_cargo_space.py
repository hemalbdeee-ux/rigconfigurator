"""Generation spec page: 2023-present Honda Pilot cargo space. Covers 2023 to 2026; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'cargo-space')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Cargo space'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2023–2026 Honda Pilot Cargo Space by Model Year and Trim'
SEO_TITLE = '2023–2026 Honda Pilot Cargo Space: 18.6 to 114.3 cu ft'
META = "2023 to 2026 Honda Pilot cargo space from Honda's spec sheets: 18.6 cu ft behind the third row, 48.5 behind the second, up to 87.0 behind the first."

FAQ = [('How much cargo space does a 2023 to 2026 Honda Pilot have?',
  "By Honda's sheets, 18.6 cu ft behind the third row, 48.5 cu ft behind the second row and 87.0 cu ft behind the first row as the standard figures (86.5 on Elite and "
  'Black Edition).'),
 ('What are the "max" figures?',
  'Honda prints a second, larger figure in each row under the label Standard / Max: 21.8 or 22.4 cu ft behind the third row, 59.5 or 60.1 behind the second and 111.8 to '
  '114.3 behind the first, by trim.'),
 ('Which trim has the most cargo space?', 'By the max figure behind the first row, the 2023 and 2024 EX-L (7P) at 114.3 cu ft, then the TrailSport at 113.7 cu ft.'),
 ('Did cargo space change between 2023 and 2026?', "No. The figures for a given trim are the same in each of Honda's four sheets."),
 ('How is the volume measured?', "Honda's 2026 sheet marks the cargo rows as based on the SAE J1100 cargo volume measurement standard.")]

PAGE = {'gen_label': '2023–2026',
 'answer': 'A 2023 to 2026 Honda Pilot has 18.6 cu ft of cargo space behind the third row, 48.5 cu ft behind the second row and 87.0 cu ft behind the first row (86.5 on '
           "Elite and Black Edition), by Honda's Specifications & Features sheet for each model year. Honda also prints a larger max figure for each row, up to 114.3 cu "
           'ft.',
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Cargo floor length and width, liftgate opening size and underfloor storage volume: not on this page.',
 'years': {'2026': 'y2025_2026', '2025': 'y2025_2026', '2024': 'y2023_2024', '2023': 'y2023_2024'},
 'sections': [{'id': 'y2025_2026',
               'h': '2025 and 2026 Pilot cargo volume by trim (cu ft)',
               'table': {'head': ['Trims', 'Behind third row (standard / max)', 'Behind second row (standard / max)', 'Behind first row (standard / max)'],
                         'rows': [['Sport', '18.6 / 21.8', '48.5 / 59.5', '87.0 / 111.8', [1, 2]],
                                  ['EX-L, Touring', '18.6 / 22.4', '48.5 / 60.1', '87.0 / 112.4', [1, 2]],
                                  ['TrailSport', '18.6 / 21.8', '48.5 / 59.5', '87.0 / 113.7', [1, 2]],
                                  ['Elite, Black Edition', '18.6 / 22.4', '48.5 / 60.1', '86.5 / 112.1', [1, 2]]]},
               'notes': ["Honda's 2025 and 2026 sheets print the same cargo figures for the same six trims."]},
              {'id': 'y2023_2024',
               'h': '2023 and 2024 Pilot cargo volume by trim (cu ft)',
               'table': {'head': ['Trims', 'Behind third row (standard / max)', 'Behind second row (standard / max)', 'Behind first row (standard / max)'],
                         'rows': [['LX, Sport', '18.6 / 21.8', '48.5 / 59.5', '87.0 / 111.8', [3, 4]],
                                  ['EX-L, Touring', '18.6 / 22.4', '48.5 / 60.1', '87.0 / 112.4', [3, 4]],
                                  ['EX-L (7P)', '18.6 / 22.4', '48.5 / 60.1', '87.0 / 114.3', [3, 4]],
                                  ['TrailSport', '18.6 / 21.8', '48.5 / 59.5', '87.0 / 113.7', [3, 4]],
                                  ['Elite', '18.6 / 22.4', '48.5 / 60.1', '86.5 / 112.1', [3, 4]]]},
               'notes': ['Each cell is printed by Honda as Standard / Max. The footnote that defines the two figures was not read for this page, so no definition is '
                         'given here.',
                         "Honda's 2023 and 2024 sheets print the same cargo figures for the same seven trims."]}],
 'check': ['Find your trim: the max figures differ by trim, the standard figures only on Elite and Black Edition.',
           'Cargo volume is a measurement standard, not a packing guide; measure the floor and the opening for a specific item.',
           "Check the payload figure on the tire and loading label on the driver's doorjamb before loading heavy cargo."],
 'related': ['cargo-boxes', 'roof-racks', 'floor-mats', 'seat-covers'],
 'sources': [('Honda Newsroom, 2026 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-14c469388b7fed5af247fc02e2009aa7-2026-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2025 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-16f7afa1eda16f08561d54be9a01e83e-2025-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2024 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-5003aaa39c009393f5d06d620f07211a-2024-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2023 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-4e58b4e0fcd795affa5685a66a1953ae-2023-honda-pilot-specifications-features')],
 'reviewed': '2026-12-13'}
