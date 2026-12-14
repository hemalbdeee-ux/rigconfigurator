"""Generation spec page: 2020-2025 Subaru Outback gas tank size. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Gas Tank Size by Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Gas Tank Size: 18.5 Gallons'
META = "2020 to 2025 Subaru Outback gas tank size from Subaru's spec comparisons: 18.5 gallons on every trim in every year, 2.5-liter, XT turbo and Wilderness."

FAQ = [('How big is the gas tank on a 2025 Subaru Outback?', "18.5 gallons on every trim, by Subaru's 2025 Compare Specs document."),
 ('Is the tank the same size on a 2020 Outback?', "Yes. Subaru's documents for 2020, 2021, 2022, 2023 and 2024 print the same 18.5 gallons for every trim."),
 ('Do the XT turbo trims or the Wilderness have a different tank?', 'No. Subaru lists 18.5 gallons for the XT trims and for the Wilderness as well.'),
 ('How far can an Outback go on a tank?',
  'This page does not give a range. It depends on the fuel economy of your engine and how you drive; the fuel economy label of your vehicle has the EPA figures.'),
 ('How much fuel is left when the low fuel light comes on?',
  "Subaru's Compare Specs documents do not print a reserve figure. Read the fuel section of your owner's manual.")]

PAGE = {'gen_label': '2020–2025',
 'answer': "Every 2020 to 2025 Subaru Outback has an 18.5-gallon fuel tank, by Subaru's Compare Specs document for each model year. The figure is the same for the "
           '2.5-liter trims, the XT turbo trims and the Wilderness.',
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'The fuel reserve when the low fuel light comes on, and driving range: not on this page.',
 'years': {'2025': 'y2020_2025', '2024': 'y2020_2025', '2023': 'y2020_2025', '2022': 'y2020_2025', '2021': 'y2020_2025', '2020': 'y2020_2025'},
 'sections': [{'id': 'y2020_2025',
               'h': '2020 to 2025 Outback fuel tank capacity',
               'table': {'head': ['Model year', 'Fuel tank capacity', 'Applies to'],
                         'rows': [['2025', '18.5 gallons', 'Every trim', 1],
                                  ['2024', '18.5 gallons', 'Every trim', 2],
                                  ['2023', '18.5 gallons', 'Every trim', 3],
                                  ['2022', '18.5 gallons', 'Every trim', 4],
                                  ['2021', '18.5 gallons', 'Every trim', 5],
                                  ['2020', '18.5 gallons', 'Every trim', 6]]},
               'notes': ['The Wilderness trim was added for 2022; Subaru lists the same 18.5 gallons for it in 2022 to 2025.']}],
 'check': ['The figure is the total tank capacity; a fill-up from the low fuel light takes less than that.',
           "The fuel grade your engine needs is printed inside the fuel door and in your owner's manual.",
           'Extra fuel carried in cans counts against your payload, and on the roof against the roof rail limit.'],
 'related': ['cargo-boxes', 'roof-racks', 'hitches'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK')],
 'reviewed': '2026-12-12'}
