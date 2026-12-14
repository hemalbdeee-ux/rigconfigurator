"""Generation spec page: 2016-2022 Honda Pilot towing capacity. Covers 2016 to 2022; figures copied from Honda's Specifications & Features sheet for each model year (each read twice)."""
KIND = "generation"
GEN = '2016-2022'
KEY = ('honda', 'pilot', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2016–2022 Honda Pilot Towing Capacity by Model Year'
SEO_TITLE = '2016–2022 Honda Pilot Towing Capacity: 3,500 or 5,000 lb'
META = "2016 to 2022 Honda Pilot towing capacity from Honda's spec sheets: 3,500 lb with 2WD and 5,000 lb with AWD in every model year, listed by trim."

FAQ = [('How much can a 2016 to 2022 Honda Pilot tow?',
  "3,500 lb with two-wheel drive and 5,000 lb with all-wheel drive, by Honda's Specifications & Features sheet for each of the seven model years."),
 ('Which trims tow 5,000 lb?', 'Any trim with all-wheel drive. The Elite, the Black Edition (2020 to 2022) and the 2022 TrailSport are listed with an AWD figure only.'),
 ('Does a Pilot need extra equipment to tow?',
  "Honda's footnote in the 2016, 2017 and 2018 sheets says towing requires the Honda accessory towing kit, trailer harness and hitch ball."),
 ('Did the towing capacity change between 2016 and 2022?', "No. Honda's sheets print the same two figures in every year."),
 ('What is the tongue weight limit?', "Honda's specification sheets do not print one. Read the towing section of your owner's manual.")]

PAGE = {'gen_label': '2016–2022',
 'answer': "A 2016 to 2022 Honda Pilot tows up to 5,000 lb with all-wheel drive and 3,500 lb with two-wheel drive, by Honda's Specifications & Features sheet for each "
           'model year. The figures did not change during the generation.',
 'covers': 'Model years 2016, 2017, 2018, 2019, 2020, 2021 and 2022',
 'not_covered': "Tongue weight, gross combined weight and trailer brake requirements: Honda's specification sheets print none of these.",
 'years': {'2022': 'y2022', '2021': 'y2021', '2020': 'y2020', '2019': 'y2019', '2018': 'y2016_2018', '2017': 'y2016_2018', '2016': 'y2016_2018'},
 'sections': [{'id': 'y2022',
               'h': '2022 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['Sport, EX-L, Special Edition, Touring', '3,500 lb', '5,000 lb', 1], ['TrailSport, Elite, Black Edition', 'NA', '5,000 lb', 1]]}},
              {'id': 'y2021',
               'h': '2021 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['LX, EX, EX-L, Special Edition, Touring', '3,500 lb', '5,000 lb', 2], ['Elite, Black Edition', 'NA', '5,000 lb', 2]]}},
              {'id': 'y2020',
               'h': '2020 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['LX, EX, EX-L, EX-L Navi/RES, Touring', '3,500 lb', '5,000 lb', 3], ['Elite, Black Edition', 'NA', '5,000 lb', 3]]}},
              {'id': 'y2019',
               'h': '2019 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['LX, EX, EX-L, EX-L Navi/RES, Touring', '3,500 lb', '5,000 lb', 4], ['Elite', 'NA', '5,000 lb', 4]]}},
              {'id': 'y2016_2018',
               'h': '2016, 2017 and 2018 Pilot towing capacity by trim',
               'table': {'head': ['Trims', 'Towing capacity, 2WD', 'Towing capacity, AWD'],
                         'rows': [['LX, EX, EX-L, Touring', '3,500 lb', '5,000 lb', [5, 6, 7]], ['Elite', 'NA', '5,000 lb', [5, 6, 7]]]},
               'notes': ["Honda's footnote in these three sheets: maximum towing capacity for AWD models is 5,000 lbs; maximum towing capacity for 2WD models is 3,500 "
                         'lbs. It adds that towing requires the Honda accessory towing kit, trailer harness and hitch ball.',
                         '"NA" is how Honda marks the 2WD figure of a trim it lists with all-wheel drive only.']}],
 'check': ['Confirm whether your Pilot is 2WD or AWD; the two ratings differ by 1,500 lb.',
           "Read the towing section of your owner's manual for the tongue weight limit and the equipment Honda requires.",
           'Match the hitch, ball mount and ball to the trailer weight; the lowest rating of the three is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'bike-racks', 'cargo-boxes'],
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
