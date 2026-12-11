"""Generation spec page: 2020-2025 Subaru Outback cargo space. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'cargo-space')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Cargo space'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Cargo Space by Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Cargo Space by Model Year'
META = "2020 to 2025 Subaru Outback cargo space from Subaru's spec comparisons: 32.5 and 75.7 cu ft for 2020 to 2022, 32.6 and 75.6 cu ft for 2023 to 2025."

FAQ = [('How much cargo space does a 2025 Subaru Outback have?',
  "32.6 cu ft, or 75.6 cu ft with the rear seat lowered, by Subaru's 2025 Compare Specs document. The 2023 and 2024 documents print the same figures."),
 ('How much cargo space does a 2020, 2021 or 2022 Outback have?', '32.5 cu ft, or a maximum of 75.7 cu ft with the rear seat lowered.'),
 ('Does the Wilderness have less cargo space?', "No. Subaru's 2022 to 2025 documents list the same two figures for the Wilderness as for the other trims."),
 ('Does cargo space differ by trim?', "No. Subaru's documents list the same two figures for every trim in each year."),
 ('Does the figure include a roof box?', 'No. It is the volume inside the vehicle. A roof box or basket adds its own volume on top.')]

PAGE = {'gen_label': '2020–2025',
 'answer': 'A 2023 to 2025 Subaru Outback has 32.6 cu ft of cargo space, or 75.6 cu ft with the rear seat lowered; a 2020 to 2022 Outback has 32.5 and 75.7 cu ft, by '
           "Subaru's Compare Specs document for each year. The figures are the same for every trim.",
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'Cargo floor length, opening width and liftover height: not on this page.',
 'years': {'2025': 'y2023_2025', '2024': 'y2023_2025', '2023': 'y2023_2025', '2022': 'y2020_2022', '2021': 'y2020_2022', '2020': 'y2020_2022'},
 'sections': [{'id': 'y2023_2025',
               'h': '2023, 2024 and 2025 Outback cargo volume',
               'table': {'head': ['Model year', 'Cargo volume', 'Cargo volume, rear seat lowered'],
                         'rows': [['2025', '32.6 cu ft', '75.6 cu ft', 1], ['2024', '32.6 cu ft', '75.6 cu ft', 2], ['2023', '32.6 cu ft', '75.6 cu ft', 3]]}},
              {'id': 'y2020_2022',
               'h': '2020, 2021 and 2022 Outback cargo volume',
               'table': {'head': ['Model year', 'Cargo volume', 'Maximum cargo volume, rear seat lowered'],
                         'rows': [['2022', '32.5 cu ft', '75.7 cu ft', 4], ['2021', '32.5 cu ft', '75.7 cu ft', 5], ['2020', '32.5 cu ft', '75.7 cu ft', 6]]}}],
 'check': ['The figures apply to every trim of the model year.',
           'Measure the cargo floor of your own vehicle before buying a cargo liner, crate or drawer system: this page gives volume only.',
           'For long loads, check the length with the rear seat lowered in your own vehicle.'],
 'related': ['cargo-boxes', 'roof-racks', 'floor-mats'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK')],
 'reviewed': '2026-12-11'}
