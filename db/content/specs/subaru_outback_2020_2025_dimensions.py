"""Generation spec page: 2020-2025 Subaru Outback dimensions. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Dimensions by Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Dimensions: Length, Width, Height'
META = "2020 to 2025 Subaru Outback dimensions from Subaru's spec comparisons: 191.3 in long for 2020 to 2022, 191.9 in for 2023 to 2025; Wilderness listed apart."

FAQ = [('How long is a 2025 Subaru Outback?', "191.9 in, or 191.3 in for the Wilderness, by Subaru's 2025 Compare Specs document."),
 ('How wide is a 2023 to 2025 Outback?', '74.2 in, or 74.6 in for the Wilderness. Subaru does not say on this line whether mirrors are included.'),
 ('How tall is an Outback with its roof rails?', '66.1 in in every year from 2020 to 2025; the Wilderness is 66.9 in. Subaru labels the line "with roof rails".'),
 ('What are the dimensions of a 2020, 2021 or 2022 Outback?',
  '191.3 in long, 73.0 in wide and 66.1 in high, on a 108.1 in wheelbase. The 2022 Wilderness is 74.6 in wide and 66.9 in high.'),
 ('Will an Outback fit in my garage?',
  'Measure the garage opening and depth and compare them with the length and height here. Add the height of anything carried on the roof.')]

PAGE = {'gen_label': '2020–2025',
 'answer': 'A 2023 to 2025 Subaru Outback is 191.9 in long, 74.2 in wide and 66.1 in high; a 2020 to 2022 Outback is 191.3 in long, 73.0 in wide and 66.1 in high, by '
           "Subaru's Compare Specs document for each year. Every year has a 108.1 in wheelbase; the Wilderness has its own figures.",
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'Width including mirrors, interior dimensions, curb weight and turning circle: not on this page.',
 'years': {'2025': 'y2023_2025', '2024': 'y2023_2025', '2023': 'y2023_2025', '2022': 'y2022', '2021': 'y2020_2021', '2020': 'y2020_2021'},
 'sections': [{'id': 'y2023_2025',
               'h': '2023, 2024 and 2025 Outback exterior dimensions',
               'table': {'head': ['Trims', 'Length / width / height (with roof rails)', 'Wheelbase', 'Track, front / rear'],
                         'rows': [['Every trim except Wilderness', '191.9 in / 74.2 in / 66.1 in', '108.1 in', '61.8 in / 62.8 in', [1, 2, 3]],
                                  ['Wilderness', '191.3 in / 74.6 in / 66.9 in', '108.1 in', '62.0 in / 63.0 in', [1, 2, 3]]]}},
              {'id': 'y2022',
               'h': '2022 Outback exterior dimensions',
               'table': {'head': ['Trims', 'Length / width / height (with roof rails)', 'Wheelbase', 'Track, front / rear'],
                         'rows': [['Every trim except Wilderness', '191.3 in / 73.0 in / 66.1 in', '108.1 in', '61.8 in / 62.8 in', 4],
                                  ['Wilderness', '191.3 in / 74.6 in / 66.9 in', '108.1 in', '62.0 in / 63.0 in', 4]]}},
              {'id': 'y2020_2021',
               'h': '2020 and 2021 Outback exterior dimensions',
               'table': {'head': ['Trims', 'Length / width / height (with roof rails)', 'Wheelbase', 'Track, front / rear'],
                         'rows': [['Every trim', '191.3 in / 73.0 in / 66.1 in', '108.1 in', '61.8 in / 62.8 in', [5, 6]]]},
               'notes': ['"With roof rails" is how Subaru labels the length, width and height line in each document.']}],
 'check': ['Pick your model year above; the Wilderness has its own row from 2022.',
           'A roof box, basket or bike carrier adds to the height: measure the loaded vehicle before a low garage or car park.',
           'Measure your own vehicle if a few tenths of an inch matter, for example for a fitted cover.'],
 'related': ['roof-racks', 'cargo-boxes', 'running-boards'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK')],
 'reviewed': '2026-12-12'}
