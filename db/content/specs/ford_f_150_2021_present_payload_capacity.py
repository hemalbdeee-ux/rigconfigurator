"""Generation spec page: 2021-present Ford F-150 payload capacity, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = '2021, 2024 and 2026 Ford F-150 Payload Capacity by Model Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Payload Capacity by Year'
META = "Ford F-150 maximum payload by engine from Ford's own sheets: up to 3,325 lb for 2021, 2,445 lb for 2024 and 2,440 lb for 2026."

FAQ = [('What is the payload of a 2021 F-150?',
  'Up to 3,325 lb, with the 5.0L V8 and the Heavy-Duty Payload Package. The highest figures for the other 2021 engines run from 1,840 lb (3.0L diesel) to '
  '3,250 lb (3.5L EcoBoost).'),
 ('What is the payload of a 2024 F-150?',
  "Ford's 2024 sheet lists an available maximum of 2,445 lb with the 3.5L EcoBoost, 2,230 lb with the 5.0L V8, 1,775 lb with the 2.7L EcoBoost and 1,755 lb "
  'with the PowerBoost hybrid.'),
 ('What is the payload of a 2026 F-150?', "Up to 2,440 lb with the 3.5L EcoBoost and 4x2, by Ford's 2026 sheet."),
 ('Where is the payload of my own truck?',
  "On the yellow tire and loading label on the driver's door jamb. It is the figure for your truck as built and is usually lower than the maximum for the "
  'engine.')]

PAGE = {'answer': "The F-150's highest payload figure is 3,325 lb for 2021 (5.0L V8 with the Heavy-Duty Payload Package), 2,445 lb for 2024 and 2,440 lb for 2026 "
           "(both 3.5L EcoBoost). These are maximums by engine from Ford's specification sheets.",
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 maximum payload by engine',
               'table': {'head': ['Engine', '4x2', '4x4'],
                         'rows': [['2.7L EcoBoost V6', '1,775 lb', '1,715 lb', 1],
                                  ['5.0L V8', '2,235 lb', '2,080 lb', 1],
                                  ['3.5L EcoBoost V6', '2,440 lb', '2,175 lb', 1],
                                  ['3.5L PowerBoost Full Hybrid V6', '2,045 lb', '1,740 lb', 1],
                                  ['3.5L EcoBoost V6 High Output', '—', '1,405 lb', 1],
                                  ['5.2L supercharged V8 (37 in tires)', '—', '1,410 lb', 1]]},
               'notes': ["Ford's note: maximum payload varies with accessories and vehicle configuration; see the door-jamb label for the carrying capacity of "
                         'a specific vehicle.']},
              {'id': 'y2024',
               'h': '2024 F-150 maximum payload by engine',
               'intro': 'Ford\'s 2024 sheet has one row, "Avail. Max Payload", with no drivetrain split.',
               'table': {'head': ['Engine', 'Available maximum payload'],
                         'rows': [['2.7L EcoBoost V6', '1,775 lb', 2],
                                  ['5.0L V8', '2,230 lb', 2],
                                  ['3.5L EcoBoost V6', '2,445 lb', 2],
                                  ['3.5L PowerBoost Full Hybrid V6', '1,755 lb', 2]]}},
              {'id': 'y2021',
               'h': '2021 F-150 highest payload figure by engine',
               'intro': "Ford's 2021 sheet lists payload by cab, wheelbase, drivetrain and GVWR. This table gives the highest figure it prints for each "
                        'engine.',
               'table': {'head': ['Engine', 'Highest figure', 'Package Ford marks on it'],
                         'rows': [['3.3L Ti-VCT V6', '1,985 lb', 'None', 3],
                                  ['2.7L EcoBoost V6', '2,480 lb', '2.7L V6 EcoBoost Payload Package', 3],
                                  ['5.0L V8', '3,325 lb', 'Heavy-Duty Payload Package', 3],
                                  ['3.0L Power Stroke V6 diesel', '1,840 lb', 'None', 3],
                                  ['3.5L EcoBoost V6', '3,250 lb', 'Heavy-Duty Payload Package', 3],
                                  ['3.5L PowerBoost Full Hybrid V6', '2,120 lb', 'None', 3]]},
               'notes': ['The 3,325 and 3,250 lb figures are for a Regular Cab with the 141.5-inch wheelbase, 4x2 and a 7,850 lb GVWR.']}],
 'check': ['Pick your model year, then your engine.',
           "Read the yellow tire and loading label on the driver's door jamb for the payload of your own truck.",
           'Subtract passengers, accessories and trailer tongue weight to see what is left for cargo.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['bed-racks', 'tonneau-covers', 'hitches'],
 'gen_label': '2021, 2024 and 2026',
 'reviewed': '2026-12-05',
 'covers': 'Model years 2021, 2024 and 2026',
 'sources': [('Ford, 2026 F-150 Technical Specifications (v1.1, 31 Mar 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_F150_Specs.pdf'),
             ('Ford, 2024 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-F-150-Technical-Specs.pdf'),
             ('Ford, 2021 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf')],
 'not_covered': "Model years 2022, 2023 and 2025: Ford's sheets for those years are not on this page yet. F-150 Lightning and, for 2021 and 2024, the Raptor "
                'are not in these sheets.'}
