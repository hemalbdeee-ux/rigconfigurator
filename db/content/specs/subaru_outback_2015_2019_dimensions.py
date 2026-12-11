"""Generation spec page: 2015-2019 Subaru Outback dimensions. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2015–2019 Subaru Outback Dimensions by Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Dimensions by Model Year'
META = "2015 to 2019 Subaru Outback length, width, height and wheelbase from Subaru's spec comparisons: 189.6 in long for 2015 to 2017, 189.9 in for 2018 and 2019."

FAQ = [('How long is a 2019 Subaru Outback?', "189.9 inches, by Subaru's 2019 Compare Specs document. The 2018 document prints the same length."),
 ('How long is a 2015, 2016 or 2017 Outback?', "189.6 inches in each of those three model years, by Subaru's documents."),
 ('How wide is a 2015 to 2019 Outback?', "72.4 inches in all five model years. Subaru's documents do not say on this line whether mirrors are included."),
 ('How tall is it?', '66.1 inches with roof rails, or 65.2 inches for the 2017 to 2019 Touring trims, which have low-profile roof rails.'),
 ('What is the wheelbase?', '108.1 inches in all five model years.'),
 ('Will it fit in my garage?',
  'Compare these figures with your garage opening, and add the height of anything on the roof: crossbars, a cargo box or bikes are not included.')]

PAGE = {'gen_label': '2015–2019',
 'answer': "A 2015 to 2017 Subaru Outback is 189.6 in long and a 2018 or 2019 Outback 189.9 in long, by Subaru's Compare Specs documents. All five years are 72.4 in "
           'wide and 66.1 in high with roof rails (Touring 65.2 in), on a 108.1 in wheelbase.',
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': 'Width with mirrors, track, curb weight and interior dimensions: not on this page.',
 'years': {'2019': 'y2018_2019', '2018': 'y2018_2019', '2017': 'y2017', '2016': 'y2015_2016', '2015': 'y2015_2016'},
 'sections': [{'id': 'y2018_2019',
               'h': '2018 and 2019 Outback exterior dimensions',
               'table': {'head': ['Trims', 'Length', 'Width', 'Height (with roof rails)', 'Wheelbase'],
                         'rows': [['2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited', '189.9 in', '72.4 in', '66.1 in', '108.1 in', [1, 2]],
                                  ['2.5i Touring, 3.6R Touring', '189.9 in', '72.4 in', '65.2 in', '108.1 in', [1, 2]]]}},
              {'id': 'y2017',
               'h': '2017 Outback exterior dimensions',
               'table': {'head': ['Trims', 'Length', 'Width', 'Height (with roof rails)', 'Wheelbase'],
                         'rows': [['2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited', '189.6 in', '72.4 in', '66.1 in', '108.1 in', 3],
                                  ['2.5i Touring, 3.6R Touring', '189.6 in', '72.4 in', '65.2 in', '108.1 in', 3]]}},
              {'id': 'y2015_2016',
               'h': '2015 and 2016 Outback exterior dimensions',
               'table': {'head': ['Trims', 'Length', 'Width', 'Height (with roof rails)', 'Wheelbase'],
                         'rows': [['2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited', '189.6 in', '72.4 in', '66.1 in', '108.1 in', [4, 5]]]}}],
 'check': ['Pick your model year above, then find your trim.',
           'Subaru prints the height with roof rails. Crossbars in use, a cargo box, bikes or an antenna add to it.',
           'Measure your own vehicle with its mirrors and accessories before relying on a tight garage or carport clearance.'],
 'related': ['roof-racks', 'cargo-boxes', 'bike-racks'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK')],
 'reviewed': '2026-12-11'}
