"""Generation spec page: 2021-present Ford F-150 bed size, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Bed size'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = '2021, 2024 and 2026 Ford F-150 Bed Size: 5.5, 6.5 and 8 ft Boxes'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Bed Size by Box'
META = "Ford F-150 bed dimensions from Ford's 2021, 2024 and 2026 sheets: 67.1, 78.9 or 97.6 in long at the floor and 50.6 in between the wheelhouses."

FAQ = [('Did the F-150 bed size change between 2021 and 2026?',
  "Not in Ford's sheets. The 2021, 2024 and 2026 sheets print the same length, width between the wheelhouses, height and volume for each box."),
 ('How long is the 5.5 ft F-150 bed in inches?', '67.1 inches at the floor. The 6.5 ft box is 78.9 inches and the 8 ft box 97.6 inches.'),
 ('How wide is the F-150 bed between the wheel wells?', '50.6 inches, in all three boxes.'),
 ('Will a cover from a 2021 F-150 fit a 2026?',
  "Ford's sheets give the same box dimensions for both years. Confirm the fit with the cover maker, because rail and tailgate details are not in these "
  'sheets.')]

PAGE = {'answer': "The 2021, 2024 and 2026 Ford F-150 share the same box dimensions in Ford's specification sheets: 67.1, 78.9 or 97.6 inches long at the floor, 50.6 "
           'inches between the wheelhouses and 21.4 inches deep.',
 'years': {'2026': 'box', '2024': 'box', '2021': 'box'},
 'not_covered': "Model years 2022, 2023 and 2025. The wall-to-wall width of the box: Ford's sheets do not list it.",
 'sections': [{'id': 'box',
               'h': 'F-150 box dimensions (2021, 2024 and 2026)',
               'intro': "Ford's sheets for the three model years were read separately and print the same figures.",
               'table': {'head': ['Measurement', '5.5 ft box', '6.5 ft box', '8 ft box'],
                         'rows': [['Inside length at the floor', '67.1 in', '78.9 in', '97.6 in', [1, 2, 3]],
                                  ['Width between the wheelhouses', '50.6 in', '50.6 in', '50.6 in', [1, 2, 3]],
                                  ['Inside height', '21.4 in', '21.4 in', '21.4 in', [1, 2, 3]],
                                  ['Cargo box volume', '52.8 cu ft', '62.3 cu ft', '77.4 cu ft', [1, 2, 3]]]},
               'notes': ["Ford's 2026 sheet lists the Raptor's 5.5 ft box at 67.2 inches."]}],
 'check': ['Measure your own bed along the floor from the bulkhead to the closed tailgate to confirm which box you have.',
           "Order covers and racks by box length and model year range, and check the maker's fit notes.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks'],
 'gen_label': '2021, 2024 and 2026',
 'reviewed': '2026-12-05',
 'covers': 'Model years 2021, 2024 and 2026',
 'sources': [('Ford, 2026 F-150 Technical Specifications (v1.1, 31 Mar 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_F150_Specs.pdf'),
             ('Ford, 2024 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-F-150-Technical-Specs.pdf'),
             ('Ford, 2021 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf')]}
