"""Generation spec page: 2023-present Honda Pilot towing capacity. Covers 2023 to 2026; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2023–2026 Honda Pilot Towing Capacity by Model Year'
SEO_TITLE = '2023–2026 Honda Pilot Towing Capacity: 3,500 or 5,000 lb'
META = "2023 to 2026 Honda Pilot towing capacity from Honda's spec sheets: 3,500 lb with 2WD and 5,000 lb with AWD in every model year, listed by trim."

FAQ = [('How much can a 2023 to 2026 Honda Pilot tow?',
  "5,000 lb with all-wheel drive and 3,500 lb with two-wheel drive, by Honda's Specifications & Features sheet for each of the four model years."),
 ('Which trims tow 5,000 lb?',
  'Any trim with all-wheel drive. The TrailSport and Elite are listed with an AWD figure only in every year, as are the Black Edition (2025, 2026) and the 2026 '
  'Touring.'),
 ('Did the towing capacity change between 2023 and 2026?', "No. Honda's four sheets print the same two figures."),
 ('What is the tongue weight limit?', "The rows of Honda's specification sheets read for this page do not print one. Read the towing section of your owner's manual."),
 ('Does the TrailSport tow more than other trims?', 'No. Honda lists the TrailSport at 5,000 lb, the same as every other all-wheel-drive Pilot.')]

PAGE = {'gen_label': '2023–2026',
 'answer': "A 2023 to 2026 Honda Pilot tows up to 5,000 lb with all-wheel drive and 3,500 lb with two-wheel drive, by Honda's Specifications & Features sheet for each "
           'model year. The figures are the same in all four years.',
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Tongue weight, gross combined weight, trailer brake requirements and the towing equipment Honda requires: not on this page.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2023_2024', '2023': 'y2023_2024'},
 'sections': [{'id': 'y2026',
               'h': '2026 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['Sport, EX-L', '3,500 lb', '5,000 lb', 1], ['TrailSport, Touring, Elite, Black Edition', '-', '5,000 lb', 1]]}},
              {'id': 'y2025',
               'h': '2025 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['Sport, EX-L, Touring', '3,500 lb', '5,000 lb', 2], ['TrailSport, Elite, Black Edition', '-', '5,000 lb', 2]]}},
              {'id': 'y2023_2024',
               'h': '2023 and 2024 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['LX, Sport, EX-L, EX-L (7P), Touring', '3,500 lb', '5,000 lb', [3, 4]], ['TrailSport, Elite', '-', '5,000 lb', [3, 4]]]},
               'notes': ['"-" is how Honda marks the 2WD figure of a trim it lists with all-wheel drive only.',
                         "Honda's 2023 and 2024 sheets print the same towing figures for the same seven trims."]}],
 'check': ['Confirm whether your Pilot is 2WD or AWD; the two ratings differ by 1,500 lb.',
           "Read the towing section of your owner's manual for the tongue weight limit and the equipment Honda requires.",
           'Match the hitch, ball mount and ball to the trailer weight; the lowest rating of the three is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'bike-racks', 'cargo-boxes'],
 'sources': [('Honda Newsroom, 2026 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-14c469388b7fed5af247fc02e2009aa7-2026-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2025 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-16f7afa1eda16f08561d54be9a01e83e-2025-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2024 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-5003aaa39c009393f5d06d620f07211a-2024-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2023 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-4e58b4e0fcd795affa5685a66a1953ae-2023-honda-pilot-specifications-features')],
 'reviewed': '2026-12-13'}
