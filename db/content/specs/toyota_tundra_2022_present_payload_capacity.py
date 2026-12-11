"""Generation spec page: 2022-present Toyota Tundra payload capacity, model year by model year. Covers 2022 to 2025; 2023 and 2024 figures copied from Toyota's brochure specification tables (same figures in both), 2022 and 2025 lineup maximum from Toyota's releases. 2026: no payload figure in the documents read."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2022–2025 Toyota Tundra Payload Capacity by Model Year'
SEO_TITLE = '2022–2025 Toyota Tundra Payload Capacity by Year'
META = "2022 to 2025 Toyota Tundra payload from Toyota's own documents: a 1,940 lb maximum, and 1,485 to 1,940 lb by grade in the 2023 and 2024 tables."

FAQ = [('What is the payload capacity of a 2024 Toyota Tundra?',
  "Between 1,485 and 1,940 lb. Toyota's 2024 table prints 1,940 lb for the SR5 Double Cab with the 6.5-ft bed and 4x2, and 1,485 lb for the Capstone."),
 ('Is the 2023 Tundra payload different from 2024?',
  "No. Toyota's 2023 and 2024 brochure tables print the same maximum payload figures for every grade row on this page."),
 ('What is the payload of a 2022 or 2025 Toyota Tundra?',
  "Toyota's releases for both years state a maximum payload of 1,940 lb. They do not break the figure down by grade."),
 ('How much payload does the Tundra hybrid have?',
  "Toyota's 2023 and 2024 tables list the i-FORCE MAX hybrid grades between 1,485 lb (Capstone) and 1,680 lb (Limited 4x2)."),
 ('Is this the limit for my truck?',
  'No. It is the figure Toyota published for that configuration. The limit for your own truck is on the tire and loading label on its door jamb and in its '
  "owner's manual.")]

PAGE = {'gen_label': '2022–2025',
 'answer': "A 2022 to 2025 Toyota Tundra carries a maximum payload of 1,940 lb, by Toyota's own documents. Toyota's 2023 and 2024 tables print that figure for "
           'the SR5 Double Cab with the 6.5-ft bed and 4x2, and 1,485 to 1,680 lb for the i-FORCE MAX hybrid grades.',
 'covers': 'Model years 2022, 2023, 2024 and 2025',
 'not_covered': "2026: Toyota's 2026 release and brochure print no payload figure. Grade-by-grade figures for 2022 and 2025: Toyota's releases give the lineup "
                "maximum only. For 2023 and 2024 grades other than SR5, Toyota's table leaves some cab and bed cells blank, so this page gives the range "
                'printed for the grade.',
 'years': {'2025': 'y2025', '2024': 'sr5', '2023': 'sr5', '2022': 'y2022'},
 'sections': [{'id': 'y2025',
               'h': '2025 Tundra payload',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum payload', '1,940 lb', 4]]},
               'notes': ["Toyota's 2025 release gives the lineup maximum only."]},
              {'id': 'sr5',
               'h': '2023 and 2024 Tundra SR5, i-FORCE 3.4L twin-turbo V6, by cab and bed',
               'intro': "Toyota's 2023 and 2024 brochure tables print the same figures, so one table serves both model years.",
               'table': {'head': ['Drivetrain', 'Double Cab, 6.5-ft bed', 'Double Cab, 8.1-ft bed', 'CrewMax, 5.5-ft bed', 'CrewMax, 6.5-ft bed'],
                         'rows': [['4x2', '1,940 lb', '1,875 lb', '1,830 lb', '1,810 lb', [1, 2]],
                                  ['4x4', '1,885 lb', '1,810 lb', '1,820 lb', '1,720 lb', [1, 2]]]}},
              {'id': 'grades',
               'h': '2023 and 2024 Tundra, other grades: maximum payload printed for the grade',
               'intro': 'Where Toyota prints more than one figure for a grade, the lowest and highest are shown. A dash means Toyota lists no figure.',
               'table': {'head': ['Grade', 'Powertrain', '4x2', '4x4'],
                         'rows': [['SR', 'i-FORCE', '1,810 to 1,940 lb', '1,810 to 1,885 lb', [1, 2]],
                                  ['Limited', 'i-FORCE', '1,700 to 1,860 lb', '1,645 to 1,820 lb', [1, 2]],
                                  ['Platinum', 'i-FORCE', '1,630 to 1,720 lb', '1,575 to 1,665 lb', [1, 2]],
                                  ['1794 Edition', 'i-FORCE', '1,630 to 1,720 lb', '1,575 to 1,665 lb', [1, 2]],
                                  ['Limited', 'i-FORCE MAX hybrid', '1,665 to 1,680 lb', '1,605 to 1,665 lb', [1, 2]],
                                  ['Platinum', 'i-FORCE MAX hybrid', '1,640 to 1,655 lb', '1,565 to 1,595 lb', [1, 2]],
                                  ['1794 Edition', 'i-FORCE MAX hybrid', '1,640 to 1,655 lb', '1,565 to 1,595 lb', [1, 2]],
                                  ['TRD Pro', 'i-FORCE MAX hybrid', '—', '1,600 lb', [1, 2]],
                                  ['Capstone', 'i-FORCE MAX hybrid', '—', '1,485 lb', [1, 2]]]},
               'notes': ["Toyota's 2024 footnote on these figures: payload includes the weight of occupants, cargo and options and is limited by weight "
                         'distribution.']},
              {'id': 'y2022',
               'h': '2022 Tundra payload',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum payload capacity', '1,940 lb', 3]]},
               'notes': ["Toyota's 2022 launch release gives the lineup maximum only."]}],
 'check': ['Pick your model year above, then find your grade, cab, bed, powertrain and drivetrain in the table.',
           "Read the tire and loading label on the driver's door jamb: it gives the combined weight of occupants and cargo your own truck can carry.",
           'Subtract passengers, accessories and trailer tongue weight from that figure before loading the bed.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf'),
             ('Toyota Newsroom, Absolute Powerhouse: Next-Generation 2022 Toyota Tundra (19 Sep 2021)',
              'https://pressroom.toyota.com/absolute-powerhouse-next-generation-2022-toyota-tundra/'),
             ('Toyota Newsroom, 2025 Toyota Tundra Adds TRD Rally Package and More (13 Aug 2024)',
              'https://pressroom.toyota.com/2025-toyota-tundra-adds-trd-rally-package-and-more/')],
 'reviewed': '2026-12-09'}
