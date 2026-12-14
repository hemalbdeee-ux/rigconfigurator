"""Generation spec page: 2016-2022 Honda Pilot gas tank size. Covers 2016 to 2022; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2016-2022'
KEY = ('honda', 'pilot', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2016–2022 Honda Pilot Gas Tank Size by Model Year'
SEO_TITLE = '2016–2022 Honda Pilot Gas Tank Size: 19.5 Gallons'
META = "2016 to 2022 Honda Pilot gas tank size from Honda's spec sheets: 19.5 gallons on every trim in every model year, with regular unleaded fuel."

FAQ = [('How big is the gas tank on a 2016 to 2022 Honda Pilot?', "19.5 gallons on every trim, by Honda's Specifications & Features sheet for each of the seven model years."),
 ('What fuel does it take?', 'Honda lists the required fuel as regular unleaded on every trim.'),
 ('Is the tank the same on 2WD and AWD Pilots?', "Honda's sheets print one fuel tank capacity per trim, 19.5 gallons, with no separate 2WD and AWD figures."),
 ('Is the 2023 and later Pilot the same?', "No, that is a different generation and is not covered here. Honda's 2026 sheet, for example, lists 18.5 gallons."),
 ('How far can a Pilot go on a tank?', 'This page does not give a range. It depends on the fuel economy of your drivetrain and how you drive.')]

PAGE = {'gen_label': '2016–2022',
 'answer': "Every 2016 to 2022 Honda Pilot has a 19.5-gallon fuel tank, by Honda's Specifications & Features sheet for each model year. Honda lists regular unleaded as "
           'the required fuel.',
 'covers': 'Model years 2016, 2017, 2018, 2019, 2020, 2021 and 2022',
 'not_covered': 'The fuel reserve when the low fuel light comes on, and driving range: not on this page.',
 'years': {'2022': 'y2016_2022', '2021': 'y2016_2022', '2020': 'y2016_2022', '2019': 'y2016_2022', '2018': 'y2016_2022', '2017': 'y2016_2022', '2016': 'y2016_2022'},
 'sections': [{'id': 'y2016_2022',
               'h': '2016 to 2022 Pilot fuel tank capacity',
               'table': {'head': ['Model year', 'Fuel tank capacity', 'Required fuel', 'Applies to'],
                         'rows': [['2022', '19.5 gal', 'Regular unleaded', 'Every trim', 1],
                                  ['2021', '19.5 gal', 'Regular unleaded', 'Every trim', 2],
                                  ['2020', '19.5 gal', 'Regular unleaded', 'Every trim', 3],
                                  ['2019', '19.5 gal', 'Regular unleaded', 'Every trim', 4],
                                  ['2018', '19.5 gal', 'Regular unleaded', 'Every trim', 5],
                                  ['2017', '19.5 gal', 'Regular unleaded', 'Every trim', 6],
                                  ['2016', '19.5 gal', 'Regular unleaded', 'Every trim', 7]]}}],
 'check': ['The figure is the total tank capacity; a fill-up from the low fuel light takes less than that.',
           "The fuel grade is also printed inside the fuel door and in your owner's manual.",
           'When towing, plan for shorter distances between fill-ups.'],
 'related': ['cargo-boxes', 'roof-racks', 'hitches'],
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
