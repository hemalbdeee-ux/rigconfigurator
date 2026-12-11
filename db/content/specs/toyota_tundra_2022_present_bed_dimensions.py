"""Generation spec page: 2022-present Toyota Tundra bed dimensions. Covers 2022 to 2025; inside bed measurements copied from Toyota's 2023 and 2024 brochure tables (same figures in both), bed lengths by cab for 2022 and 2025 from Toyota's releases."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2022–2025 Toyota Tundra Bed Size: 5.5, 6.5 and 8.1-ft Beds'
SEO_TITLE = '2022–2025 Toyota Tundra Bed Size: 5.5, 6.5, 8.1 ft'
META = "2022 to 2025 Toyota Tundra bed size from Toyota's own documents: 65.6, 77.6 or 96.5 in long inside, 58.7 in wide and 48.7 in between the wheelwells."

FAQ = [('How long is the bed on a 2024 Toyota Tundra?',
  "Toyota's 2024 table lists an inside bed length of 65.6 in for the 5.5-ft bed, 77.6 in for the 6.5-ft bed and 96.5 in for the 8.1-ft bed."),
 ('How wide is the Tundra bed between the wheelwells?',
  "48.7 in, by Toyota's 2023 and 2024 tables. The inside bed width is 58.7 in and the inside depth is 20.9 in for every cab and bed."),
 ('Which Tundra cab comes with which bed?',
  "Toyota's 2022 and 2025 releases pair the Double Cab with the 6.5-ft or 8.1-ft bed and the CrewMax with the 5.5-ft or 6.5-ft bed. The 2023 and 2024 tables "
  'have the same four combinations.'),
 ('Are the 2023 and 2024 bed measurements the same?', "Yes. Toyota's 2023 and 2024 brochure tables print the same inside bed measurements.")]

PAGE = {'gen_label': '2022–2025',
 'answer': "The 2022 to 2025 Toyota Tundra comes with a 5.5-ft, 6.5-ft or 8.1-ft bed. Toyota's 2023 and 2024 tables give inside lengths of 65.6, 77.6 and 96.5 "
           'in, an inside width of 58.7 in, 48.7 in between the wheelwells and a depth of 20.9 in.',
 'covers': 'Model years 2022, 2023, 2024 and 2025',
 'not_covered': "2026. Inside measurements in inches for 2022 and 2025: Toyota's releases for those years name the bed lengths only.",
 'years': {'2025': 'y2025', '2024': 'inside', '2023': 'inside', '2022': 'y2022'},
 'sections': [{'id': 'y2025',
               'h': '2025 Tundra beds by cab',
               'table': {'head': ['Cab', 'Beds Toyota names'], 'rows': [['Double Cab', '6.5-ft or 8.1-ft bed', 4], ['CrewMax', '5.5-ft or 6.5-ft bed', 4]]},
               'notes': ["Toyota's 2025 release names the bed lengths in feet and gives no inside measurements."]},
              {'id': 'inside',
               'h': '2023 and 2024 Tundra inside bed dimensions by cab and bed',
               'intro': "Toyota's 2023 and 2024 brochure tables print the same figures, so one table serves both model years.",
               'table': {'head': ['Measurement', 'Double Cab, 6.5-ft bed', 'Double Cab, 8.1-ft bed', 'CrewMax, 5.5-ft bed', 'CrewMax, 6.5-ft bed'],
                         'rows': [['Inside bed length', '77.6 in', '96.5 in', '65.6 in', '77.6 in', [1, 2]],
                                  ['Inside bed width', '58.7 in', '58.7 in', '58.7 in', '58.7 in', [1, 2]],
                                  ['Inside bed width between wheelwells', '48.7 in', '48.7 in', '48.7 in', '48.7 in', [1, 2]],
                                  ['Inside bed depth', '20.9 in', '20.9 in', '20.9 in', '20.9 in', [1, 2]]]},
               'notes': ['Toyota names the beds 5.5-ft Short Bed, 6.5-ft Standard Bed and 8.1-ft Long Bed.']},
              {'id': 'y2022',
               'h': '2022 Tundra beds by cab',
               'table': {'head': ['Cab', 'Beds Toyota names'], 'rows': [['Double Cab', '6.5-ft or 8.1-ft bed', 3], ['CrewMax', '5.5-ft or 6.5-ft bed', 3]]},
               'notes': ["Toyota's 2022 launch release names the bed lengths in feet and gives no inside measurements."]}],
 'check': ['Find your cab and bed on the window sticker, then read the matching column.',
           'Measure your own bed before ordering a tonneau cover or a rack: bed liners and rail caps change the usable size.',
           'Sellers of covers and racks list fit by cab and bed length, so have both ready.'],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf'),
             ('Toyota Newsroom, Absolute Powerhouse: Next-Generation 2022 Toyota Tundra (19 Sep 2021)',
              'https://pressroom.toyota.com/absolute-powerhouse-next-generation-2022-toyota-tundra/'),
             ('Toyota Newsroom, 2025 Toyota Tundra Adds TRD Rally Package and More (13 Aug 2024)',
              'https://pressroom.toyota.com/2025-toyota-tundra-adds-trd-rally-package-and-more/')],
 'reviewed': '2026-12-09'}
