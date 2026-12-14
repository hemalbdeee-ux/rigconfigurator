"""Generation spec page: 2020-2025 Subaru Outback tire size. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Tire Size by Trim and Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Tire Size by Trim and Year'
META = "2020 to 2025 Subaru Outback tire sizes from Subaru's spec comparisons: 225/65 R17 on Base, Premium and Wilderness, 225/60 R18 on the other trims."

FAQ = [('What size tires are on a 2025 Subaru Outback?',
  '225/65 R17 all-season on Base and Premium, 225/60 R18 all-season on Onyx Edition, Limited, Touring and the XT trims, and 225/65 R17 all-terrain on the Wilderness, by '
  "Subaru's 2025 document."),
 ('What tire size does the Outback Wilderness use?', "225/65 R17 all-terrain tires on 17-inch alloy wheels, in Subaru's 2022, 2023, 2024 and 2025 documents."),
 ('What size tires does a 2020 or 2021 Outback have?',
  '225/65 R17 all-season on Base and Premium; 225/60 R18 all-season on Limited, Touring, Onyx Edition XT, Limited XT and Touring XT.'),
 ('Which Outbacks have a full-size spare?',
  "In Subaru's 2023, 2024 and 2025 documents the Onyx Edition XT and the Wilderness have a full-size spare; the other trims have a temporary spare."),
 ('What is the bolt pattern?', "Subaru's Compare Specs documents do not print a bolt pattern, so it is not on this page.")]

PAGE = {'gen_label': '2020–2025',
 'answer': "A 2020 to 2025 Subaru Outback uses 225/65 R17 all-season tires on Base and Premium and 225/60 R18 all-season tires on the 18-inch trims, by Subaru's Compare "
           'Specs document for each year. The Wilderness (2022 to 2025) uses 225/65 R17 all-terrain tires.',
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'Tire pressures, load index and speed rating, wheel width and offset, the bolt pattern, and the spare tire of 2020 to 2022: not on this page.',
 'years': {'2025': 'y2023_2025', '2024': 'y2023_2025', '2023': 'y2023_2025', '2022': 'y2022', '2021': 'y2020_2021', '2020': 'y2020_2021'},
 'sections': [{'id': 'y2023_2025',
               'h': '2023, 2024 and 2025 Outback tires by trim',
               'table': {'head': ['Trims', 'Wheels', 'Tires'],
                         'rows': [['Base, Premium', '17-inch alloy', '225/65 R17 all-season', [1, 2, 3]],
                                  ['Onyx Edition, Limited, Touring, Onyx Edition XT, Limited XT, Touring XT', '18-inch alloy', '225/60 R18 all-season', [1, 2, 3]],
                                  ['Wilderness', '17-inch alloy', '225/65 R17 all-terrain', [1, 2, 3]]]},
               'notes': ['Spare tire in these three years: a full-size spare on Onyx Edition XT and Wilderness, a temporary spare on the other trims.']},
              {'id': 'y2022',
               'h': '2022 Outback tires by trim',
               'table': {'head': ['Trims', 'Wheels', 'Tires'],
                         'rows': [['Base, Premium', '17-inch alloy', '225/65 R17 all-season', 4],
                                  ['Limited, Touring, Onyx Edition XT, Limited XT, Touring XT', '18-inch alloy', '225/60 R18 all-season', 4],
                                  ['Wilderness', '17-inch alloy', '225/65 R17 all-terrain', 4]]}},
              {'id': 'y2020_2021',
               'h': '2020 and 2021 Outback tires by trim',
               'table': {'head': ['Trims', 'Wheels', 'Tires'],
                         'rows': [['Base, Premium', '17-inch alloy', '225/65 R17 all-season', [5, 6]],
                                  ['Limited, Touring, Onyx Edition XT, Limited XT, Touring XT', '18-inch alloy', '225/60 R18 all-season', [5, 6]]]}}],
 'check': ['Pick your model year above, then find your trim.',
           "Read the tire placard on the driver's door jamb: it names the original size and the pressure for your vehicle.",
           'Compare it with the size on your tire sidewall; a previous owner may have fitted another size.',
           'On an all-wheel-drive Subaru, keep all four tires the same size and type.'],
 'related': ['lift-kits', 'floor-mats', 'roof-racks'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK')],
 'reviewed': '2026-12-12'}
