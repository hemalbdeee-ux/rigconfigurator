"""Generation spec page: 2016-2022 Honda Pilot cargo space. Covers 2016 to 2022; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2016-2022'
KEY = ('honda', 'pilot', 'cargo-space')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Cargo space'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2016–2022 Honda Pilot Cargo Space by Model Year'
SEO_TITLE = '2016–2022 Honda Pilot Cargo Space by Model Year and Trim'
META = "2016 to 2022 Honda Pilot cargo space from Honda's spec sheets: 16.5 cu ft behind the third row, 46.8 behind the second, up to 83.9 behind the first."

FAQ = [('How much cargo space does a 2016 to 2022 Honda Pilot have?',
  "On most trims 16.5 cu ft behind the third row, 46.8 cu ft behind the second row and 83.8 or 83.9 cu ft behind the first row, by Honda's sheet for each year. Honda "
  'also prints a larger second figure for each row.'),
 ('Why are there two figures for each row?',
  "By the footnotes of Honda's 2016, 2017 and 2018 sheets, the first is based on the SAE J1100 cargo volume measurement standard; the second adds the floor space "
  'between the first and second seats with the front seats moved forward.'),
 ('Does the Elite have less cargo space?',
  'Yes, slightly. Honda lists the Elite at 16.0 cu ft behind the third row, 46.0 cu ft behind the second and 82.1 cu ft behind the first.'),
 ('Did cargo space change between 2016 and 2022?',
  'The main figures are the same in all seven sheets. The trim names changed, and a few trims differ by a tenth or two behind the first row.'),
 ('Does the figure include a roof box?', 'No. It is the volume inside the vehicle. A roof box or basket adds its own volume on top.')]

PAGE = {'gen_label': '2016–2022',
 'answer': 'A 2016 to 2022 Honda Pilot has 16.5 cu ft of cargo volume behind the third row, 46.8 cu ft behind the second row and 83.8 to 83.9 cu ft behind the first row '
           "on most trims, by Honda's Specifications & Features sheet for each model year. The Elite is listed at 16.0, 46.0 and 82.1 cu ft.",
 'covers': 'Model years 2016, 2017, 2018, 2019, 2020, 2021 and 2022',
 'not_covered': 'Cargo floor length, opening width and liftover height: not on this page.',
 'years': {'2022': 'y2022', '2021': 'y2021', '2020': 'y2020', '2019': 'y2016_2018_2019', '2018': 'y2016_2018_2019', '2017': 'y2017', '2016': 'y2016_2018_2019'},
 'sections': [{'id': 'y2022',
               'h': '2022 Pilot cargo volume by trim',
               'intro': 'Honda prints two figures in each cell; every table shows them in the order of the sheet, first / second.',
               'table': {'head': ['Trims', 'Behind third row', 'Behind second row', 'Behind first row'],
                         'rows': [['Sport', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.9 / 109.0 cu ft', 1],
                                  ['EX-L, Special Edition, TrailSport, Touring', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.8 / 109.2 cu ft', 1],
                                  ['Elite, Black Edition', '16.0 / 18.0 cu ft', '46.0 / 55.0 cu ft', '82.1 / 108.5 cu ft', 1]]}},
              {'id': 'y2021',
               'h': '2021 Pilot cargo volume by trim',
               'table': {'head': ['Trims', 'Behind third row', 'Behind second row', 'Behind first row'],
                         'rows': [['LX', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.9 / 109.0 cu ft', 2],
                                  ['EX, EX-L, Special Edition, Touring', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.8 / 109.2 cu ft', 2],
                                  ['Elite', '16.0 / 18.0 cu ft', '46.0 / 55.0 cu ft', '82.1 / 108.5 cu ft', 2],
                                  ['Black Edition', '16.5 / 18.5 cu ft', '46.0 / 55.0 cu ft', '82.1 / 108.5 cu ft', 2]]},
               'notes': ["Honda's 2021 sheet prints 16.5 / 18.5 cu ft behind the third row for the Black Edition, unlike the Elite beside it; the row above copies the "
                         'sheet.']},
              {'id': 'y2020',
               'h': '2020 Pilot cargo volume by trim',
               'table': {'head': ['Trims', 'Behind third row', 'Behind second row', 'Behind first row'],
                         'rows': [['LX', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.9 / 109.0 cu ft', 3],
                                  ['EX, EX-L, EX-L Navi/RES, Touring', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.8 / 109.2 cu ft', 3],
                                  ['Elite, Black Edition', '16.0 / 18.0 cu ft', '46.0 / 55.0 cu ft', '82.1 / 108.5 cu ft', 3]]}},
              {'id': 'y2016_2018_2019',
               'h': '2016, 2018 and 2019 Pilot cargo volume by trim',
               'table': {'head': ['Trims', 'Behind third row', 'Behind second row', 'Behind first row'],
                         'rows': [['LX', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.9 / 109.0 cu ft', [4, 5, 7]],
                                  ['EX, EX-L, Touring (and EX-L Navi/RES in 2019)', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.8 / 109.2 cu ft', [4, 5, 7]],
                                  ['Elite', '16.0 / 18.0 cu ft', '46.0 / 55.0 cu ft', '82.1 / 108.5 cu ft', [4, 5, 7]]]}},
              {'id': 'y2017',
               'h': '2017 Pilot cargo volume by trim',
               'table': {'head': ['Trims', 'Behind third row', 'Behind second row', 'Behind first row'],
                         'rows': [['LX, EX, EX-L, Touring', '16.5 / 18.5 cu ft', '46.8 / 55.9 cu ft', '83.9 / 109.0 cu ft', 6],
                                  ['Elite', '16.0 / 18.0 cu ft', '46.0 / 55.0 cu ft', '82.1 / 108.5 cu ft', 6]]},
               'notes': ["Honda's footnotes in the 2016, 2017 and 2018 sheets: the first figure is based on the SAE J1100 cargo volume measurement standard; the second "
                         'on the same standard plus the floor space between the first and second seats, with the front seats moved forward.',
                         'The 2019 to 2022 sheets mark the cells the same way, but their footnote text could not be read for this page.']}],
 'check': ['Pick your model year above, then find your trim.',
           'The larger figures need seats folded or moved forward; with every seat in use you have the third-row figure.',
           'Measure the cargo floor of your own vehicle before buying a cargo liner, crate or drawer system: this page gives volume only.',
           'Keep the total of passengers and cargo under the figure on the door jamb label.'],
 'related': ['cargo-boxes', 'roof-racks', 'floor-mats'],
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
