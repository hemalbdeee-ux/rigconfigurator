"""Generation spec page: 2015-2019 Subaru Outback towing capacity. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2015–2019 Subaru Outback Towing Capacity by Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Towing Capacity by Year'
META = "2015 to 2019 Subaru Outback towing capacity from Subaru's spec comparisons: 2,700 lb for every trim, 3,000 lb for the 2015 and 2016 3.6R Limited."

FAQ = [('What is the towing capacity of a 2019 Subaru Outback?', "2,700 lb for all six trims, 2.5i and 3.6R alike, by Subaru's 2019 Compare Specs document."),
 ('What is the towing capacity of a 2017 or 2018 Outback?', 'Subaru lists a maximum towing capacity of 2,700 lb for every 2017 and 2018 trim.'),
 ('What is the towing capacity of a 2015 or 2016 Outback?', 'Subaru lists 2,700 lb for the 2.5i, 2.5i Premium and 2.5i Limited and 3,000 lb for the 3.6R Limited.'),
 ('Does the 3.6R tow more than the 2.5i?',
  "Only in 2015 and 2016, where Subaru's documents list 3,000 lb for the 3.6R Limited. For 2017 to 2019 they list 2,700 lb for the 3.6R trims too."),
 ('What is the tongue weight limit?', "This page does not give one. Read the trailer towing section of your owner's manual for the tongue weight limit of your Outback."),
 ('Is this the limit for my Outback?',
  "It is the figure Subaru published for that trim and year. The limit for your own vehicle is in its owner's manual and on its labels.")]

PAGE = {'gen_label': '2015–2019',
 'answer': "A 2015 to 2019 Subaru Outback tows up to 2,700 lb in every trim, by Subaru's Compare Specs documents. The one exception is the 3.6R Limited of 2015 and "
           '2016, which Subaru lists at 3,000 lb.',
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': 'Tongue weight and the requirements for trailer brakes: not on this page.',
 'years': {'2019': 'y2017_2019', '2018': 'y2017_2019', '2017': 'y2017_2019', '2016': 'y2015_2016', '2015': 'y2015_2016'},
 'sections': [{'id': 'y2017_2019',
               'h': '2017, 2018 and 2019 Outback towing capacity',
               'intro': "Subaru's documents for these three years list the same maximum towing capacity for all six trims.",
               'table': {'head': ['Model year', 'Trims', 'Maximum towing capacity'],
                         'rows': [['2019', '2.5i, 2.5i Premium, 2.5i Limited, 2.5i Touring, 3.6R Limited, 3.6R Touring', '2,700 lb', 1],
                                  ['2018', '2.5i, 2.5i Premium, 2.5i Limited, 2.5i Touring, 3.6R Limited, 3.6R Touring', '2,700 lb', 2],
                                  ['2017', '2.5i, 2.5i Premium, 2.5i Limited, 2.5i Touring, 3.6R Limited, 3.6R Touring', '2,700 lb', 3]]}},
              {'id': 'y2015_2016',
               'h': '2015 and 2016 Outback towing capacity',
               'intro': "Subaru's documents for these two years list a higher figure for the six-cylinder 3.6R Limited.",
               'table': {'head': ['Model year', 'Trims', 'Maximum towing capacity'],
                         'rows': [['2016', '2.5i, 2.5i Premium, 2.5i Limited', '2,700 lb', 4],
                                  ['2016', '3.6R Limited', '3,000 lb', 4],
                                  ['2015', '2.5i, 2.5i Premium, 2.5i Limited', '2,700 lb', 5],
                                  ['2015', '3.6R Limited', '3,000 lb', 5]]}}],
 'check': ['Pick your model year above, then find your trim.',
           "Read the trailer towing section of your owner's manual for the tongue weight limit and for when trailer brakes are required.",
           'Match the hitch, ball mount and ball to the trailer weight; the lowest rating of the three is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'bike-racks', 'cargo-boxes'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK')],
 'reviewed': '2026-12-11'}
