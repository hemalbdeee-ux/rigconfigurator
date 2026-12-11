"""Generation spec page: 2020-2025 Subaru Outback ground clearance. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Ground Clearance by Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Ground Clearance by Year'
META = "2020 to 2025 Subaru Outback ground clearance from Subaru's spec comparisons: 8.7 inches for every trim, 9.5 inches for the 2022 to 2025 Wilderness."

FAQ = [('What is the ground clearance of a 2025 Subaru Outback?', "8.7 inches, or 9.5 inches for the Wilderness, by Subaru's 2025 Compare Specs document."),
 ('What is the ground clearance of the Outback Wilderness?', '9.5 inches in model years 2022, 2023, 2024 and 2025.'),
 ('What is the ground clearance of a 2020 or 2021 Outback?', '8.7 inches for all seven trims. There was no Wilderness in those two model years.'),
 ('Do the XT trims sit higher?', 'No. Subaru lists 8.7 inches for the XT trims, the same as the 2.5-liter trims.'),
 ('How is the figure measured?', "Subaru's documents label it as ground clearance at base curb weight, that is, with no passengers or cargo."),
 ('How do I check my own Outback?', 'Park on level ground at normal load and measure from the ground to the lowest fixed point under the vehicle.')]

PAGE = {'gen_label': '2020–2025',
 'answer': "A 2020 to 2025 Subaru Outback has 8.7 inches of ground clearance in every trim except the Wilderness, which has 9.5 inches (2022 to 2025), by Subaru's "
           'Compare Specs document for each model year.',
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'Approach, departure and breakover angles: not on this page.',
 'years': {'2025': 'y2022_2025', '2024': 'y2022_2025', '2023': 'y2022_2025', '2022': 'y2022_2025', '2021': 'y2020_2021', '2020': 'y2020_2021'},
 'sections': [{'id': 'y2022_2025',
               'h': '2022 to 2025 Outback ground clearance',
               'table': {'head': ['Model year', 'Trims', 'Ground clearance'],
                         'rows': [['2025', 'Every trim except Wilderness', '8.7 in', 1],
                                  ['2025', 'Wilderness', '9.5 in', 1],
                                  ['2024', 'Every trim except Wilderness', '8.7 in', 2],
                                  ['2024', 'Wilderness', '9.5 in', 2],
                                  ['2023', 'Every trim except Wilderness', '8.7 in', 3],
                                  ['2023', 'Wilderness', '9.5 in', 3],
                                  ['2022', 'Every trim except Wilderness', '8.7 in', 4],
                                  ['2022', 'Wilderness', '9.5 in', 4]]},
               'notes': ["Subaru's 2022, 2024 and 2025 documents label the row as ground clearance at base curb weight."]},
              {'id': 'y2020_2021',
               'h': '2020 and 2021 Outback ground clearance',
               'table': {'head': ['Model year', 'Trims', 'Ground clearance'],
                         'rows': [['2021', 'All seven trims', '8.7 in', 5], ['2020', 'All seven trims', '8.7 in', 6]]},
               'notes': ["Subaru's 2020 and 2021 documents label the row as ground clearance at base curb weight."]}],
 'check': ['Pick your model year above, then find your trim.',
           'Passengers, cargo, a trailer on the hitch, other tires or a lift kit change the clearance of your own vehicle.',
           'Measure on level ground with the load you normally carry.'],
 'related': ['lift-kits', 'hitches', 'roof-racks'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK')],
 'reviewed': '2026-12-11'}
