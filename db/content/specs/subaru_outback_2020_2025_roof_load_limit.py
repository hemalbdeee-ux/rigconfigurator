"""Generation spec page: 2020-2025 Subaru Outback roof load limit. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'roof-load-limit')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Roof load limit'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Roof Rail Weight Limit by Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Roof Rail Weight Limit'
META = "2020 to 2025 Subaru Outback roof rail capacity from Subaru's spec comparisons: 150 lb maximum; Wilderness rails 200 lb dynamic and 700 lb static."

FAQ = [('How much weight can a 2025 Subaru Outback roof rack hold?',
  "Subaru's 2025 document lists the roof rails with integrated and retractable cross bars at 150 lb maximum capacity. The Wilderness rails are listed at 200 lb dynamic "
  'and 700 lb static maximum capacity.'),
 ('What is the roof limit of the Outback Wilderness?',
  "200 lb dynamic maximum capacity and 700 lb static maximum capacity, in Subaru's 2022, 2023, 2024 and 2025 documents."),
 ('What is the roof rail limit on a 2020 or 2021 Outback?',
  '150 lb maximum capacity for the roof rails with integrated and retractable cross bars, standard on every trim.'),
 ('Is 150 lb the limit while driving or parked?',
  "Subaru's documents print one maximum capacity for these rails and do not label it dynamic or static. Treat it as the limit and read your owner's manual."),
 ('Can I use a rooftop tent on an Outback?',
  "This page gives only the capacities Subaru prints. Only the Wilderness has a separate static figure (700 lb); compare the tent maker's requirements with your owner's "
  'manual.')]

PAGE = {'gen_label': '2020–2025',
 'answer': 'Subaru lists the roof rails with integrated and retractable cross bars of the 2020 to 2025 Outback at 150 lb maximum capacity. The Wilderness (2022 to 2025) '
           'has different roof rails, listed at 200 lb dynamic and 700 lb static maximum capacity.',
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'Separate static (parked) and dynamic (driving) limits for the 150 lb roof rails, and how Subaru counts the weight of added crossbars or carriers: '
                "Subaru's Compare Specs documents print neither.",
 'years': {'2025': 'y2022_2025', '2024': 'y2022_2025', '2023': 'y2022_2025', '2022': 'y2022_2025', '2021': 'y2020_2021', '2020': 'y2020_2021'},
 'sections': [{'id': 'y2022_2025',
               'h': '2022 to 2025 Outback roof rail capacity',
               'table': {'head': ['Trims', 'Roof rails', 'Capacity Subaru prints'],
                         'rows': [['Every trim except Wilderness', 'Roof rails with integrated and retractable cross bars', '150 lb maximum capacity', [1, 2, 3, 4]],
                                  ['Wilderness',
                                   'Wilderness roof rails',
                                   '200 lb dynamic maximum capacity, 700 lb static maximum capacity',
                                   [1, 2, 3, 4]]]}},
              {'id': 'y2020_2021',
               'h': '2020 and 2021 Outback roof rail capacity',
               'table': {'head': ['Trims', 'Roof rails', 'Capacity Subaru prints'],
                         'rows': [['Every trim', 'Roof rails with integrated and retractable cross bars', '150 lb maximum capacity', [5, 6]]]}}],
 'check': ['Pick your model year above, then check whether your Outback is a Wilderness.',
           "Read the roof rail section of your owner's manual for how to count the weight of crossbars and carriers.",
           'A roof box, basket or bike carrier has its own load rating: the lower of the two ratings is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['roof-racks', 'cargo-boxes', 'bike-racks'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK')],
 'reviewed': '2026-12-12'}
