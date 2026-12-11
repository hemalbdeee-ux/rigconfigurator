"""Generation spec page: 2021-present Ford F-150 tire size, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2021, 2024 and 2026 Ford F-150 Tire Size by Model Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Tire Size by Year'
META = "Ford F-150 tire sizes from Ford's 2021, 2024 and 2026 sheets: 245/70R17 standard, with 17 to 22 inch options, and the 2026 sizes by trim."

FAQ = [('What size tires come on a 2021 F-150?',
  "245/70R17 all-season tires are standard in Ford's 2021 sheet. Options run from 265/70R17 to 275/50R22, and the Tremor has 275/70R18 all-terrain tires."),
 ('What size tires come on a 2024 F-150?', "Ford's 2024 sheet lists the same sizes as 2021: 245/70R17 standard, with 17, 18, 20 and 22 inch options."),
 ('What size tires come on a 2026 F-150?',
  'It depends on the trim: 245/70R17 on the XL and XLT 4x2, 265/60R18 or 275/65R18 on the STX and Lariat, and 275/60R20 on the King Ranch and Platinum.'),
 ('Which size is on my truck?', "The tire and loading label on the driver's door jamb gives the original size for your truck.")]

PAGE = {'answer': "The Ford F-150's standard tire is 245/70R17 in Ford's 2021, 2024 and 2026 specification sheets, with options up to 275/50R22. The 2026 sheet ties "
           'each size to a trim; the 2021 and 2024 sheets list the sizes without trims.',
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 standard tires by trim',
               'table': {'head': ['Tire', 'Trim and drivetrain'],
                         'rows': [['245/70R17 all-season', 'XL, XLT 4x2', 1],
                                  ['265/70R17 all-terrain', 'XL 4x4', 1],
                                  ['265/60R18 all-season', 'STX, Lariat 4x2', 1],
                                  ['275/65R18 all-terrain', 'STX, XLT, Lariat 4x4', 1],
                                  ['275/70R18 all-terrain', 'Tremor', 1],
                                  ['275/60R20 all-season', 'King Ranch, Platinum 4x2', 1],
                                  ['275/60R20 all-terrain', 'King Ranch, Platinum 4x4', 1]]}},
              {'id': 'y2026opt',
               'h': '2026 F-150 optional tires',
               'table': {'head': ['Tire', 'Trim or package'],
                         'rows': [['265/70R17C all-terrain', 'XL Fleet, FX4 Package', 1],
                                  ['265/60R18 all-season', 'XLT 4x2', 1],
                                  ['265/70R18C all-terrain', 'XLT 4x4', 1],
                                  ['275/60R20 all-season', 'STX, Lariat 4x2', 1],
                                  ['275/60R20 all-terrain', 'STX, Lariat 4x4', 1],
                                  ['275/50R22 all-season', 'STX Lobo Package, King Ranch, Platinum', 1],
                                  ['37x12.5R17 all-terrain', 'Raptor 37 Package', 1]]}},
              {'id': 'y2024',
               'h': '2024 F-150 tires',
               'intro': "Ford's 2024 sheet names the Tremor tire and otherwise lists sizes as standard or optional, without trims.",
               'table': {'head': ['Tire', 'Listed as'],
                         'rows': [['245/70R17 BSW all-season', 'Standard', 2],
                                  ['245/70R17 OWL all-terrain', 'Optional', 2],
                                  ['265/70R17C BSW all-terrain', 'Optional', 2],
                                  ['265/60R18 BSW all-season', 'Optional', 2],
                                  ['275/65R18 OWL all-terrain', 'Optional', 2],
                                  ['265/70R18C OWL all-terrain', 'Optional', 2],
                                  ['275/60R20 BSW all-season', 'Optional', 2],
                                  ['275/60R20 OWL all-terrain', 'Optional', 2],
                                  ['275/60R20 BSW all-terrain', 'Optional', 2],
                                  ['275/50R22 BSW all-season', 'Optional', 2],
                                  ['275/70R18 BSW all-terrain', 'Tremor', 2]]}},
              {'id': 'y2021',
               'h': '2021 F-150 tires',
               'intro': "Ford's 2021 sheet uses the same layout.",
               'table': {'head': ['Tire', 'Listed as'],
                         'rows': [['245/70R17 BSW all-season', 'Standard', 3],
                                  ['245/70R17 OWL all-terrain', 'Optional', 3],
                                  ['LT265/70R17C BSW all-terrain', 'Optional', 3],
                                  ['265/60R18 BSW all-season', 'Optional', 3],
                                  ['275/65R18 OWL all-terrain', 'Optional', 3],
                                  ['LT265/70R18C OWL all-terrain', 'Optional', 3],
                                  ['275/60R20 BSW all-season', 'Optional', 3],
                                  ['275/60R20 OWL all-terrain', 'Optional', 3],
                                  ['275/60R20 BSW all-terrain', 'Optional', 3],
                                  ['275/50R22 BSW all-season', 'Optional', 3],
                                  ['275/70R18 BSW all-terrain', 'Tremor', 3]]},
               'notes': ['BSW is black sidewall and OWL is outlined white letters. Ford\'s 2021 sheet marks the Tremor tire "available summer 2021".']}],
 'check': ["Read the size on the sidewall of the tires fitted now and compare it with the tire and loading label on the driver's door jamb.",
           'Keep the load index and speed rating at or above the original when you replace tires.',
           'A larger tire changes the speedometer reading and can rub; check the fit before buying.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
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
