"""Generation spec page: 2016-2022 Honda Pilot ground clearance. Covers 2016 to 2022; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2016-2022'
KEY = ('honda', 'pilot', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2016–2022 Honda Pilot Ground Clearance by Model Year'
SEO_TITLE = '2016–2022 Honda Pilot Ground Clearance: 7.3 in'
META = "2016 to 2022 Honda Pilot ground clearance from Honda's spec sheets: 7.3 in unladen on every trim; the 2022 TrailSport is listed at 7.9 in."

FAQ = [('What is the ground clearance of a 2016 to 2022 Honda Pilot?',
  "7.3 in unladen on every trim, by Honda's Specifications & Features sheet for each year. The one exception is the 2022 TrailSport at 7.9 in."),
 ('How much ground clearance does the 2022 Pilot TrailSport have?', "7.9 in unladen, by Honda's 2022 sheet."),
 ('Is the figure different for AWD?', "Honda's 2016 to 2022 sheets print one ground clearance figure per trim, not separate 2WD and AWD figures."),
 ('What does unladen mean?', 'Without passengers or cargo. A loaded Pilot sits lower.'),
 ('Does a lift kit or bigger tire change it?', 'Yes. The figure applies to the vehicle as Honda built it; this page does not cover modified vehicles.')]

PAGE = {'gen_label': '2016–2022',
 'answer': "A 2016 to 2022 Honda Pilot has 7.3 in of ground clearance, unladen, on every trim, by Honda's Specifications & Features sheet for each model year. The 2022 "
           'TrailSport is the exception at 7.9 in.',
 'covers': 'Model years 2016, 2017, 2018, 2019, 2020, 2021 and 2022',
 'not_covered': 'Approach, departure and breakover angles: not on this page.',
 'years': {'2022': 'y2022', '2021': 'y2016_2021', '2020': 'y2016_2021', '2019': 'y2016_2021', '2018': 'y2016_2021', '2017': 'y2016_2021', '2016': 'y2016_2021'},
 'sections': [{'id': 'y2022',
               'h': '2022 Pilot ground clearance (unladen)',
               'table': {'head': ['Trims', 'Ground clearance (unladen)'],
                         'rows': [['Sport, EX-L, Special Edition, Touring, Elite, Black Edition', '7.3 in', 1], ['TrailSport', '7.9 in', 1]]}},
              {'id': 'y2016_2021',
               'h': '2016 to 2021 Pilot ground clearance (unladen)',
               'table': {'head': ['Model year', 'Trims', 'Ground clearance (unladen)'],
                         'rows': [['2021', 'Every trim', '7.3 in', 2],
                                  ['2020', 'Every trim', '7.3 in', 3],
                                  ['2019', 'Every trim', '7.3 in', 4],
                                  ['2018', 'Every trim', '7.3 in', 5],
                                  ['2017', 'Every trim', '7.3 in', 6],
                                  ['2016', 'Every trim', '7.3 in', 7]]},
               'notes': ['Unladen means without passengers or cargo; a loaded Pilot sits lower.']}],
 'check': ['Check your trim badge: only the 2022 TrailSport has the 7.9 in figure.',
           'Measure your own vehicle on level ground at the lowest point under the body if you need an exact number.',
           'A different tire size or a lift kit changes the figure.'],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Honda Newsroom, 2022 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-f8bfb43dd94cc82c09a8314c0b1422af-2022-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2021 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-6c8f365baeb2f83cfe863e5284001b4f-2021-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2020 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-84197a508e1244bda90703a9fe913733-2020-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2019 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-c864618c65814fffb89c0e642fcddac7-2019-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2018 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-6ba8946164644879a545e796b38d248c-2018-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2017 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-33a3dcae78d04dd8a569ed625806fa9f-2017-pilot-specifications-features'),
             ('Honda Newsroom, 2016 Honda Pilot Specifications and Features',
              'https://hondanews.com/en-US/releases/release-15b0c1766f454753a1f02db004937d1f-2016-honda-pilot-specifications-and-features')],
 'reviewed': '2026-12-12'}
