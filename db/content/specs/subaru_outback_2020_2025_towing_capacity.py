"""Generation spec page: 2020-2025 Subaru Outback towing capacity. Covers 2020 to 2025; figures copied from Subaru's Compare Specs document for each model year (each read twice); tongue load from Subaru's 2020 Outback Getting Started Guide."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020–2025 Subaru Outback Towing Capacity by Model Year'
SEO_TITLE = '2020–2025 Subaru Outback Towing Capacity by Year'
META = "2020 to 2025 Subaru Outback towing capacity from Subaru's own documents: 2,700 lb with the 2.5-liter engine, 3,500 lb for XT trims and the Wilderness."

FAQ = [('How much can a 2020 to 2025 Subaru Outback tow?',
  "2,700 lb in the 2.5-liter trims and 3,500 lb in the turbocharged XT trims and the Wilderness, by Subaru's Compare Specs document for each year."),
 ('Which Outback trims tow 3,500 lb?', 'The Onyx Edition XT, Limited XT and Touring XT in every year from 2020 to 2025, and the Wilderness from 2022 to 2025.'),
 ('How much can the Outback Wilderness tow?', 'Subaru lists a maximum towing capacity of 3,500 lb for the Wilderness in 2022, 2023, 2024 and 2025.'),
 ('What is the tongue weight limit?',
  "Subaru's 2020 Outback Getting Started Guide says the tongue load should be 8 to 11% of the trailer weight and must not exceed 350 pounds. This page has that line for "
  '2020 only.'),
 ('Is this the limit for my Outback?',
  "It is the figure Subaru published for that trim and year. The limit for your own vehicle is in its owner's manual and on its labels.")]

PAGE = {'gen_label': '2020–2025',
 'answer': "A 2020 to 2025 Subaru Outback tows up to 2,700 lb with the 2.5-liter engine and up to 3,500 lb as an XT trim or a Wilderness, by Subaru's Compare Specs "
           'document for each model year.',
 'covers': 'Model years 2020, 2021, 2022, 2023, 2024 and 2025',
 'not_covered': 'Tongue weight for 2021 to 2025 and the requirements for trailer brakes: not on this page.',
 'years': {'2025': 'y2023_2025', '2024': 'y2023_2025', '2023': 'y2023_2025', '2022': 'y2022', '2021': 'y2020_2021', '2020': 'y2020_2021'},
 'sections': [{'id': 'y2023_2025',
               'h': '2023, 2024 and 2025 Outback towing capacity',
               'intro': "Subaru's documents for these three years list the same nine trims and the same figures.",
               'table': {'head': ['Trims', 'Maximum towing capacity'],
                         'rows': [['Base, Premium, Onyx Edition, Limited, Touring', '2,700 lb', [1, 2, 3]],
                                  ['Onyx Edition XT, Wilderness, Limited XT, Touring XT', '3,500 lb', [1, 2, 3]]]}},
              {'id': 'y2022',
               'h': '2022 Outback towing capacity',
               'table': {'head': ['Trims', 'Maximum towing capacity'],
                         'rows': [['Base, Premium, Limited, Touring', '2,700 lb', 4], ['Onyx Edition XT, Wilderness, Limited XT, Touring XT', '3,500 lb', 4]]}},
              {'id': 'y2020_2021',
               'h': '2020 and 2021 Outback towing capacity',
               'table': {'head': ['Trims', 'Maximum towing capacity'],
                         'rows': [['Base, Premium, Limited, Touring', '2,700 lb', [5, 6]], ['Onyx Edition XT, Limited XT, Touring XT', '3,500 lb', [5, 6]]]}},
              {'id': 'guide2020',
               'h': "2020 Outback towing limits in Subaru's Getting Started Guide",
               'table': {'head': ['What Subaru states', 'Figure'],
                         'rows': [['Maximum gross trailer weight, 2.5L models', '2,700 pounds', 7],
                                  ['Maximum gross trailer weight, 2.4L models', '3,500 pounds', 7],
                                  ['Trailer tongue load', '8 to 11% of the total trailer weight, not more than 350 pounds', 7]]},
               'notes': ['The guide prints one tongue load maximum and does not split it by engine.']}],
 'check': ['Pick your model year above, then find your trim. XT trims and the Wilderness have the 2.4-liter turbocharged engine.',
           "Read the trailer towing section of your owner's manual for the tongue weight limit and for when trailer brakes are required.",
           'Match the hitch, ball mount and ball to the trailer weight; the lowest rating of the three is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'bike-racks', 'cargo-boxes'],
 'sources': [('Subaru, 2025 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2025/OBK'),
             ('Subaru, 2024 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2024/OBK'),
             ('Subaru, 2023 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2023/OBK'),
             ('Subaru, 2022 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2022/OBK'),
             ('Subaru, 2021 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2021/OBK'),
             ('Subaru, 2020 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2020/OBK'),
             ('Subaru, 2020 Outback Getting Started Guide', 'https://techinfo.subaru.com/stis/doc/ownerManual/3906362_2020_Outback_GSG_1st-opt.pdf')],
 'reviewed': '2026-12-11'}
