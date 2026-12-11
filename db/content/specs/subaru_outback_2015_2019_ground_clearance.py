"""Generation spec page: 2015-2019 Subaru Outback ground clearance. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2015–2019 Subaru Outback Ground Clearance by Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Ground Clearance by Year'
META = "2015 to 2019 Subaru Outback ground clearance from Subaru's spec comparisons: 8.7 inches for every trim in each of the five model years."

FAQ = [('What is the ground clearance of a 2019 Subaru Outback?', "8.7 inches for all six trims, by Subaru's 2019 Compare Specs document."),
 ('Is it the same for 2015 to 2018?', "Yes. Subaru's document for each of those years lists 8.7 inches for every trim."),
 ('Do the 3.6R trims sit lower or higher?', 'No. Subaru lists 8.7 inches for the 3.6R trims as well as the 2.5i trims.'),
 ('How is the figure measured?', "Subaru's 2016, 2017 and 2019 documents label it as ground clearance at base curb weight, that is, with no passengers or cargo."),
 ('How do I check my own Outback?', 'Park on level ground at normal load and measure from the ground to the lowest fixed point under the vehicle.')]

PAGE = {'gen_label': '2015–2019',
 'answer': "A 2015 to 2019 Subaru Outback has 8.7 inches of ground clearance in every trim, by Subaru's Compare Specs document for each model year.",
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': 'Approach, departure and breakover angles: not on this page.',
 'years': {'2019': 'clearance', '2018': 'clearance', '2017': 'clearance', '2016': 'clearance', '2015': 'clearance'},
 'sections': [{'id': 'clearance',
               'h': '2015 to 2019 Outback ground clearance',
               'table': {'head': ['Model year', 'Trims', 'Ground clearance'],
                         'rows': [['2019', '2.5i, 2.5i Premium, 2.5i Limited, 2.5i Touring, 3.6R Limited, 3.6R Touring', '8.7 in', 1],
                                  ['2018', '2.5i, 2.5i Premium, 2.5i Limited, 2.5i Touring, 3.6R Limited, 3.6R Touring', '8.7 in', 2],
                                  ['2017', '2.5i, 2.5i Premium, 2.5i Limited, 2.5i Touring, 3.6R Limited, 3.6R Touring', '8.7 in', 3],
                                  ['2016', '2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited', '8.7 in', 4],
                                  ['2015', '2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited', '8.7 in', 5]]},
               'notes': ["Subaru's 2016, 2017 and 2019 documents label the row as ground clearance at base curb weight."]}],
 'check': ['The figure applies to every trim of the model year.',
           'Passengers, cargo, a trailer on the hitch, other tires or a lift kit change the clearance of your own vehicle.',
           'Measure on level ground with the load you normally carry.'],
 'related': ['lift-kits', 'hitches', 'roof-racks'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK')],
 'reviewed': '2026-12-11'}
