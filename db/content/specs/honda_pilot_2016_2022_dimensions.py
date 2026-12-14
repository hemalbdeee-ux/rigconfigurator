"""Generation spec page: 2016-2022 Honda Pilot dimensions. Covers 2016 to 2022; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2016-2022'
KEY = ('honda', 'pilot', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2016–2022 Honda Pilot Dimensions by Model Year'
SEO_TITLE = '2016–2022 Honda Pilot Dimensions: Length, Width, Height'
META = "2016 to 2022 Honda Pilot dimensions from Honda's spec sheets: 194.5 in long for 2016 to 2018, 196.5 in for 2019 to 2022, 78.6 in wide, 111.0 in wheelbase."

FAQ = [('How long is a 2016 to 2022 Honda Pilot?',
  "194.5 in for model years 2016 to 2018 and 196.5 in for 2019 to 2022, by Honda's Specifications & Features sheet for each year."),
 ('How wide is it?', '78.6 in in every one of the seven sheets. The sheets do not say whether that figure includes the mirrors.'),
 ('How tall is it?', 'For 2016 to 2018, 69.8 in on LX, EX and EX-L and 70.4 in on Touring and Elite. For 2019 to 2022, 70.6 in; the 2022 TrailSport is listed at 71.2.'),
 ('What is the wheelbase?', '111.0 in in every year. The 2022 TrailSport is listed at 110.9 in.'),
 ('Will it fit in my garage?',
  'Measure the opening and the depth and compare them with the length and height for your model year. Roof racks and cargo boxes add height.')]

PAGE = {'gen_label': '2016–2022',
 'answer': "A 2016 to 2018 Honda Pilot is 194.5 in long and a 2019 to 2022 Pilot is 196.5 in long, by Honda's Specifications & Features sheet for each model year. Every "
           'year is 78.6 in wide on a 111.0 in wheelbase; height runs from 69.8 in to 70.6 in by year and trim.',
 'covers': 'Model years 2016, 2017, 2018, 2019, 2020, 2021 and 2022',
 'not_covered': 'Width with mirrors, turning diameter and interior dimensions: not on this page.',
 'years': {'2022': 'y2022', '2021': 'y2019_2021', '2020': 'y2019_2021', '2019': 'y2019_2021', '2018': 'y2016_2018', '2017': 'y2016_2018', '2016': 'y2016_2018'},
 'sections': [{'id': 'y2022',
               'h': '2022 Pilot exterior dimensions',
               'table': {'head': ['Trims', 'Wheelbase', 'Length', 'Height', 'Width', 'Track (front / rear)'],
                         'rows': [['Sport, EX-L, Special Edition, Touring, Elite, Black Edition', '111.0 in', '196.5 in', '70.6 in', '78.6 in', '66.3 in / 66.3 in', 1],
                                  ['TrailSport', '110.9 in', '196.5 in', '71.2', '78.6 in', '66.1 in / 66.0 in', 1]]},
               'notes': ["Honda's 2022 sheet prints the TrailSport height as 71.2 with no unit; every other cell in that row is in inches."]},
              {'id': 'y2019_2021',
               'h': '2019, 2020 and 2021 Pilot exterior dimensions',
               'table': {'head': ['Model year', 'Trims', 'Wheelbase', 'Length', 'Height', 'Width', 'Track (front / rear)'],
                         'rows': [['2021', 'Every trim', '111.0 in', '196.5 in', '70.6 in', '78.6 in', '66.3 in / 66.3 in', 2],
                                  ['2020', 'Every trim', '111.0 in', '196.5 in', '70.6 in', '78.6 in', '66.3 in / 66.3 in', 3],
                                  ['2019', 'Every trim', '111.0 in', '196.5 in', '70.6 in', '78.6 in', '66.3 in / 66.3 in', 4]]}},
              {'id': 'y2016_2018',
               'h': '2016, 2017 and 2018 Pilot exterior dimensions',
               'table': {'head': ['Trims', 'Wheelbase', 'Length', 'Height', 'Width', 'Track (front / rear)'],
                         'rows': [['LX, EX, EX-L', '111.0 in', '194.5 in', '69.8 in', '78.6 in', '66.3 in / 66.3 in', [5, 6, 7]],
                                  ['Touring, Elite', '111.0 in', '194.5 in', '70.4 in', '78.6 in', '66.3 in / 66.3 in', [5, 6, 7]]]},
               'notes': ["Honda's sheets for these three years print the same figures."]}],
 'check': ['Find your model year first: the Pilot grew 2.0 in in length from the 2019 model year.',
           'Measure your garage opening and depth before relying on the sheet figures; accessories such as a hitch or a roof box add length and height.',
           'The sheets do not say whether width includes the mirrors; measure mirror to mirror if the fit is tight.'],
 'related': ['roof-racks', 'cargo-boxes', 'running-boards', 'floor-mats'],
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
 'reviewed': '2026-12-13'}
