"""Generation spec page: 2021-present Ford F-150 towing capacity, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = '2021, 2024 and 2026 Ford F-150 Towing Capacity by Model Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Towing Capacity by Year'
META = "Ford F-150 maximum towing by engine from Ford's own sheets: up to 14,000 lb for 2021 and 13,500 lb for 2024 and 2026 with the 3.5L EcoBoost."

FAQ = [('What is the towing capacity of a 2021 F-150?',
  'Up to 14,000 lb, with the 3.5L EcoBoost V6 and the Max Trailer Tow Package. The highest figures for the other 2021 engines run from 8,200 lb (3.3L V6) to '
  '13,000 lb (5.0L V8).'),
 ('What is the towing capacity of a 2024 F-150?',
  "Ford's 2024 sheet lists an available maximum of 13,500 lb with the 3.5L EcoBoost, 12,000 lb with the 5.0L V8, 11,200 lb with the PowerBoost hybrid and "
  '8,400 lb with the 2.7L EcoBoost.'),
 ('What is the towing capacity of a 2026 F-150?',
  'Up to 13,500 lb with the 3.5L EcoBoost and 4x4. Ford ties the highest 2026 figures to a SuperCrew with the Max Tow/Haul Package and the Max Tow Axle '
  'upgrade.'),
 ('Will my truck tow the maximum for its engine?',
  "Only if it has the cab, axle ratio and packages behind that figure. The rating for your own truck is in the towing tables of its owner's manual.")]

PAGE = {'answer': "The F-150's highest towing figure is 14,000 lb for 2021 and 13,500 lb for 2024 and 2026, all with the 3.5L EcoBoost V6. These are maximums by "
           "engine from Ford's specification sheets; most trucks are rated lower.",
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 maximum towing by engine',
               'table': {'head': ['Engine', '4x2', '4x4'],
                         'rows': [['2.7L EcoBoost V6', '8,400 lb', '8,200 lb', 1],
                                  ['5.0L V8', '12,800 lb', '12,800 lb', 1],
                                  ['3.5L EcoBoost V6', '13,300 lb', '13,500 lb', 1],
                                  ['3.5L PowerBoost Full Hybrid V6', '12,400 lb', '11,600 lb', 1],
                                  ['3.5L EcoBoost V6 High Output', '—', '8,200 lb', 1],
                                  ['5.2L supercharged V8', '—', '8,700 lb', 1]]},
               'notes': ["Ford's footnote: F-150 SuperCrew, requires the Max Tow/Haul Package (53T) and the optional Max Tow Axle upgrade. It applies to the "
                         '5.0L, 3.5L EcoBoost and PowerBoost figures. A dash means Ford lists no 4x2 figure.']},
              {'id': 'y2024',
               'h': '2024 F-150 maximum towing by engine',
               'intro': 'Ford\'s 2024 sheet has one row, "Avail. Max Towing", with no drivetrain split.',
               'table': {'head': ['Engine', 'Available maximum towing'],
                         'rows': [['2.7L EcoBoost V6', '8,400 lb', 2],
                                  ['5.0L V8', '12,000 lb', 2],
                                  ['3.5L EcoBoost V6', '13,500 lb', 2],
                                  ['3.5L PowerBoost Full Hybrid V6', '11,200 lb', 2]]}},
              {'id': 'y2021',
               'h': '2021 F-150 highest conventional towing figure by engine',
               'intro': "Ford's 2021 sheet lists conventional towing by cab, wheelbase, drivetrain and axle ratio. This table gives the highest figure it "
                        'prints for each engine.',
               'table': {'head': ['Engine', 'Highest figure', 'Package Ford marks on it'],
                         'rows': [['3.3L Ti-VCT V6', '8,200 lb', 'None', 3],
                                  ['2.7L EcoBoost V6', '10,100 lb', '2.7L V6 EcoBoost Payload Package', 3],
                                  ['5.0L V8', '13,000 lb', 'Max Trailer Tow Package', 3],
                                  ['3.0L Power Stroke V6 diesel', '12,100 lb', 'Max Trailer Tow Package', 3],
                                  ['3.5L EcoBoost V6', '14,000 lb', 'Max Trailer Tow Package', 3],
                                  ['3.5L PowerBoost Full Hybrid V6', '12,700 lb', 'Max Trailer Tow Package', 3]]},
               'notes': ['Without the marked package the 2021 tables top out lower, for example 11,300 lb for the 3.5L EcoBoost and 10,500 lb for the 5.0L V8. '
                         "The figure for one cab, wheelbase and axle ratio can be well under the engine's highest."]}],
 'check': ['Pick your model year, then your engine.',
           'Check the axle ratio and tow package on your window sticker or door-jamb label; the high figures need them.',
           "Use the towing tables in your owner's manual for the rating by cab, box, drivetrain and axle ratio.",
           "Add the trailer's tongue weight to passengers and cargo and keep the total under the payload on the door-jamb label.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'tonneau-covers', 'running-boards'],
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
