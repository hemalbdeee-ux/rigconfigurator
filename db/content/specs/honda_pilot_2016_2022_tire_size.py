"""Generation spec page: 2016-2022 Honda Pilot tire size. Covers 2016 to 2022; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2016-2022'
KEY = ('honda', 'pilot', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2016–2022 Honda Pilot Tire Size by Model Year and Trim'
SEO_TITLE = '2016–2022 Honda Pilot Tire Size: 245/60 R18 or 245/50 R20'
META = "2016 to 2022 Honda Pilot tire size from Honda's spec sheets: 245/60 R18 on 18 in wheels, 245/50 R20 on 20 in wheels, listed by model year and trim."

FAQ = [('What size tires are on a 2016 to 2022 Honda Pilot?',
  "245/60 R18 on trims with 18 in wheels and 245/50 R20 on trims with 20 in wheels, by Honda's Specifications & Features sheets. Which trims have which wheel changes by "
  'model year; the tables list them.'),
 ('What tire size is on the 2022 Pilot TrailSport?', "245/60R18 105H, which Honda's 2022 sheet marks as Rugged Terrain, on 18 in wheels."),
 ('What is the spare tire size?', "A compact spare, T165/80 D17, in every one of Honda's seven sheets for 2016 to 2022."),
 ('Why does this page give no 20 in tire size for 2020 and 2021?',
  "Honda's 2020 and 2021 sheets print the 18 in size in every trim column, including the trims they list with 20 in wheels. That size cannot be right for a 20 in wheel, "
  "so it is left out; read the label on the driver's doorjamb."),
 ('What tire pressure should I use?', "Honda's specification sheets do not print tire pressures. The tire information label on the driver's doorjamb does.")]

PAGE = {'gen_label': '2016–2022',
 'answer': "A 2016 to 2022 Honda Pilot uses 245/60 R18 tires on 18 in wheels and 245/50 R20 tires on 20 in wheels, by Honda's Specifications & Features sheet for each "
           'model year. The compact spare is T165/80 D17 in every year.',
 'covers': 'Model years 2016, 2017, 2018, 2019, 2020, 2021 and 2022',
 'not_covered': 'The tire size of 2020 and 2021 trims with 20 in wheels (Touring, Elite, Black Edition), tire pressures and the wheel bolt pattern: see the notes.',
 'years': {'2022': 'y2022', '2021': 'y2020_2021', '2020': 'y2020_2021', '2019': 'y2019', '2018': 'y2016_2018', '2017': 'y2016_2018', '2016': 'y2016_2018'},
 'sections': [{'id': 'y2022',
               'h': '2022 Pilot tire size by trim',
               'table': {'head': ['Trim', 'Tire size', 'Wheel', 'Compact spare'],
                         'rows': [['Sport', '245/50 R20 102H', '20 in Pewter Gray alloy', 'T165/80 D17 104M', 1],
                                  ['EX-L', '245/60 R18 105H', '18 in machine-finished alloy', 'T165/80 D17 104M', 1],
                                  ['Special Edition', '245/50 R20 102H', '20 in Gloss Black alloy', 'T165/80 D17 104M', 1],
                                  ['TrailSport', '245/60R18 105H (Rugged Terrain)', '18 in Gloss Black alloy', 'T165/80 D17 104M', 1],
                                  ['Touring, Elite', '245/50 R20 102H', '20 in machine-finished alloy', 'T165/80 D17 104M', 1],
                                  ['Black Edition', '245/50 R20 102H', '20 in Gloss Black alloy', 'T165/80 D17 104M', 1]]}},
              {'id': 'y2020_2021',
               'h': '2020 and 2021 Pilot tire size by trim',
               'table': {'head': ['Model year', 'Trims', 'Wheel', 'Tire size', 'Compact spare'],
                         'rows': [['2021', 'LX, EX, EX-L, Special Edition', '18 in alloy', '245/60 R18 105H', 'T165/80 D17 104M', 2],
                                  ['2021', 'Touring, Elite, Black Edition', '20 in alloy', 'Left out (see note)', 'T165/80 D17 104M', 2],
                                  ['2020', 'LX, EX, EX-L, EX-L Navi/RES', '18 in alloy', '245/60 R18 105H', 'T165/80 D17 104M', 3],
                                  ['2020', 'Touring, Elite, Black Edition', '20 in alloy', 'Left out (see note)', 'T165/80 D17 104M', 3]]},
               'notes': ["Honda's 2020 and 2021 sheets print 245/60 R18 105H in every trim column, including Touring, Elite and Black Edition, which the same sheets "
                         'list with 20 in wheels. An 18 in tire does not fit a 20 in wheel, so this page gives no tire size for those trims in these two years.',
                         "Honda's 2019 and 2022 sheets list 245/50 R20 for the trims with 20 in wheels. For a 2020 or 2021 Pilot on 20 in wheels, read the size on the "
                         "driver's doorjamb label."]},
              {'id': 'y2019',
               'h': '2019 Pilot tire size by trim',
               'table': {'head': ['Trims', 'Wheel', 'Tire size', 'Compact spare'],
                         'rows': [['LX, EX, EX-L, EX-L Navi/RES', '18 in alloy', '245/60 R18', 'T165/80 D17', 4],
                                  ['Touring, Elite', '20 in machine-finished alloy', '245/50 R20', 'T165/80 D17', 4]]}},
              {'id': 'y2016_2018',
               'h': '2016, 2017 and 2018 Pilot tire size by trim',
               'table': {'head': ['Trims', 'Tire size', 'Compact spare'],
                         'rows': [['LX, EX, EX-L', '245/60 R18 105H', 'T165/80 D17 104M', [5, 6, 7]],
                                  ['Touring, Elite', '245/50 R20 102H', 'T165/80 D17 104M', [5, 6, 7]]]},
               'notes': ["Honda's 2016 and 2018 sheets list 18 in alloy wheels on LX, EX and EX-L and 20 in alloy wheels on Touring and Elite."]}],
 'check': ["Read the tire information label on the driver's doorjamb: it names the original size and pressure for your vehicle.",
           'Compare it with the size on your tire sidewall; a previous owner may have changed it.',
           'Keep the load index and speed symbol at or above the original when you replace tires.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'floor-mats', 'running-boards'],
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
