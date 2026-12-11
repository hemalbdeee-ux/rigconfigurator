"""Generation spec page: 2022-present Toyota Tundra towing capacity, model year by model year. Covers 2022 to 2026; 2023 and 2024 figures copied from Toyota's brochure specification tables (both years print the same figures), 2022, 2025 and 2026 from Toyota's releases and the 2026 brochure."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2022–2026 Toyota Tundra Towing Capacity by Model Year'
SEO_TITLE = '2022–2026 Toyota Tundra Towing Capacity by Year'
META = "2022 to 2026 Toyota Tundra towing capacity from Toyota's documents: up to 12,000 lb, 8,300 lb for the 2023 and 2024 SR, 10,340 to 11,450 lb as a hybrid."

FAQ = [('What is the towing capacity of a 2024 Toyota Tundra?',
  "Up to 12,000 lb. Toyota's 2024 table prints that figure for the SR5 Double Cab with the 6.5-ft bed, the i-FORCE engine and 4x2. The SR is listed at 8,300 "
  'lb and the i-FORCE MAX hybrids at 10,340 to 11,450 lb.'),
 ('Is the 2023 Tundra towing capacity different from 2024?',
  "No. Toyota's 2023 and 2024 brochure tables print the same maximum towing figures for every grade row on this page."),
 ('What is the towing capacity of a 2025 or 2026 Toyota Tundra?',
  "Toyota's releases for both years state a maximum towing capacity of 12,000 lb. They do not break the figure down by grade."),
 ('What is the towing capacity of a 2022 Toyota Tundra?',
  "Toyota's launch release for the 2022 truck states a maximum towing capacity of up to 12,000 lb. It gives no figure by grade."),
 ('Is this the limit for my truck?',
  "It is the figure Toyota published for that configuration. The limit for your truck is in its owner's manual and on its door-jamb labels, and it drops with "
  'passengers and cargo on board.')]

PAGE = {'gen_label': '2022–2026',
 'answer': "A 2022 to 2026 Toyota Tundra tows up to 12,000 lb, by Toyota's own documents. Toyota's 2023 and 2024 tables print that figure for the SR5 Double "
           'Cab with the 6.5-ft bed and 4x2, 8,300 lb for the SR and 10,340 to 11,450 lb for the i-FORCE MAX hybrids.',
 'covers': 'Model years 2022, 2023, 2024, 2025 and 2026',
 'not_covered': "Grade-by-grade figures for 2022, 2025 and 2026: Toyota's documents read for those years give the lineup maximum only. For 2023 and 2024 "
                "grades other than SR5, Toyota's table leaves some cab and bed cells blank, so this page gives the range printed for the grade instead of a "
                'figure per cab.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'sr5', '2023': 'sr5', '2022': 'y2022'},
 'sections': [{'id': 'y2026',
               'h': '2026 Tundra towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'],
                         'rows': [['Maximum towing capacity (2026 release)', '12,000 lb', 5],
                                  ['Available max towing capacity (2026 brochure)', 'Up to 12,000 lb', 6],
                                  ['Towing capacity of the Limited CrewMax shown in a brochure photo', '11,120 lb', 6]]},
               'notes': ["Toyota's 2026 release and brochure give no table of towing figures by grade."]},
              {'id': 'y2025',
               'h': '2025 Tundra towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum towing capacity for Tundra', '12,000 lb', 4]]},
               'notes': ["Toyota's 2025 release gives the lineup maximum only."]},
              {'id': 'sr5',
               'h': '2023 and 2024 Tundra SR5, i-FORCE 3.4L twin-turbo V6, by cab and bed',
               'intro': "Toyota's 2023 and 2024 brochure tables print the same figures, so one table serves both model years.",
               'table': {'head': ['Drivetrain', 'Double Cab, 6.5-ft bed', 'Double Cab, 8.1-ft bed', 'CrewMax, 5.5-ft bed', 'CrewMax, 6.5-ft bed'],
                         'rows': [['4x2', '12,000 lb', '11,370 lb', '11,400 lb', '11,270 lb', [1, 2]],
                                  ['4x4', '11,200 lb', '11,090 lb', '11,160 lb', '11,010 lb', [1, 2]]]}},
              {'id': 'grades',
               'h': '2023 and 2024 Tundra, other grades: maximum towing printed for the grade',
               'intro': 'Where Toyota prints more than one figure for a grade, the lowest and highest are shown. A dash means Toyota lists no figure.',
               'table': {'head': ['Grade', 'Powertrain', '4x2', '4x4'],
                         'rows': [['SR', 'i-FORCE', '8,300 lb', '8,300 lb', [1, 2]],
                                  ['Limited', 'i-FORCE', '11,230 to 11,400 lb', '10,970 to 11,120 lb', [1, 2]],
                                  ['Platinum', 'i-FORCE', '11,180 to 11,310 lb', '10,890 to 11,050 lb', [1, 2]],
                                  ['1794 Edition', 'i-FORCE', '11,290 to 11,380 lb', '10,890 to 11,050 lb', [1, 2]],
                                  ['Limited', 'i-FORCE MAX hybrid', '11,350 to 11,450 lb', '11,040 to 11,170 lb', [1, 2]],
                                  ['Platinum', 'i-FORCE MAX hybrid', '11,290 to 11,380 lb', '10,960 to 11,020 lb', [1, 2]],
                                  ['1794 Edition', 'i-FORCE MAX hybrid', '11,290 to 11,380 lb', '10,960 to 11,020 lb', [1, 2]],
                                  ['TRD Pro', 'i-FORCE MAX hybrid', '—', '11,175 lb', [1, 2]],
                                  ['Capstone', 'i-FORCE MAX hybrid', '—', '10,340 lb', [1, 2]]]},
               'notes': ["Toyota attaches a footnote to its towing figures. Read the towing section of the owner's manual for the equipment and loading "
                         'conditions behind them.']},
              {'id': 'y2022',
               'h': '2022 Tundra towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum towing capacity', 'Up to 12,000 lb', 3]]},
               'notes': ["Toyota's 2022 launch release gives the lineup maximum only."]}],
 'check': ['Pick your model year above, then find your grade, cab, bed, powertrain and drivetrain in the table.',
           "Read the labels on the driver's door jamb and the towing section of your owner's manual for the limits of your own truck.",
           'Check the tongue weight limit in the manual before choosing a hitch or ball mount.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks', 'tonneau-covers'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf'),
             ('Toyota Newsroom, Absolute Powerhouse: Next-Generation 2022 Toyota Tundra (19 Sep 2021)',
              'https://pressroom.toyota.com/absolute-powerhouse-next-generation-2022-toyota-tundra/'),
             ('Toyota Newsroom, 2025 Toyota Tundra Adds TRD Rally Package and More (13 Aug 2024)',
              'https://pressroom.toyota.com/2025-toyota-tundra-adds-trd-rally-package-and-more/'),
             ('Toyota Newsroom, 2026 Toyota Tundra: A Bold New Chapter in Full-Size Pickup Excellence (22 Jul 2025)',
              'https://pressroom.toyota.com/2026-toyota-tundra-a-bold-new-chapter-in-full-size-pickup-excellence/'),
             ('Toyota, 2026 Tundra eBrochure', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2026/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-09'}
