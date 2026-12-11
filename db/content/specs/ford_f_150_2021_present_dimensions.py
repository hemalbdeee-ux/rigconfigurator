"""Generation spec page: 2021-present Ford F-150 exterior dimensions, model year by model year. Figures copied from Ford's 2021, 2024 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'f-150', 'dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'F-150', 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2021, 2024 and 2026 Ford F-150 Dimensions by Model Year'
SEO_TITLE = '2021, 2024 and 2026 Ford F-150 Dimensions by Year'
META = "Ford F-150 length, wheelbase, height and width by cab and box from Ford's 2021, 2024 and 2026 spec sheets: 209.1 to 250.3 in long, 79.9 in wide."

FAQ = [('How long is a Ford F-150?',
  'From 209.1 inches as a 2021 Regular Cab with the 6.5-foot box to 250.3 inches as a 2021 SuperCab with the 8-foot box. A SuperCrew with the 5.5-foot box is '
  '231.7 inches for 2021 and 232.0 inches for 2024 and 2026.'),
 ('How wide is a Ford F-150?',
  "79.9 inches without mirrors, 95.7 inches across the standard mirrors and 83.6 inches with them folded, in all three of Ford's sheets. Trailer tow mirrors "
  'bring it to 105.9 inches.'),
 ('Will an F-150 fit in a garage?',
  'Compare the door opening and the depth with the row for your cab and box. The mirrors-folded width and the overall length are the figures that decide it.'),
 ('How tall is a Ford F-150?',
  'Cab height runs from about 75 to 77.6 inches on the regular trucks, by cab, box and drive. The Tremor is 79.2 to 79.3 inches and the 2026 Raptor 79.5 or '
  '80.7 inches by tire.')]

PAGE = {'gen_label': '2021, 2024 and 2026',
 'answer': 'A Ford F-150 is 209.1 to 250.3 inches long on a wheelbase of 122.8 to 164.1 inches, 79.9 inches wide without mirrors and about 75 to 77.6 inches '
           "tall at the cab, by Ford's 2021, 2024 and 2026 specification sheets. The size depends on cab, box length and model year.",
 'covers': 'Model years 2021, 2024 and 2026',
 'not_covered': "Model years 2022, 2023 and 2025: Ford's sheets for those years are not on this page yet. F-150 Lightning, and the Raptor for 2021 and 2024, "
                'are not in these sheets.',
 'years': {'2026': 'y2026', '2024': 'y2024', '2021': 'y2021'},
 'sections': [{'id': 'y2026',
               'h': '2026 F-150 length, wheelbase and height',
               'intro': 'Figures are in inches. Ford prints the cab height with the truck empty.',
               'table': {'head': ['Cab and box', 'Wheelbase', 'Overall length', 'Cab height, 4x2', 'Cab height, 4x4'],
                         'rows': [['Regular Cab, 6.5-ft box', '122.8 in', '209.4 in', '75.4 in', '76.9 in', 1],
                                  ['Regular Cab, 8-ft box', '141.5 in', '228.1 in', '75.0 in', '76.7 in', 1],
                                  ['SuperCab, 6.5-ft box', '145.4 in', '232.0 in', '75.3 in', '77.1 in', 1],
                                  ['SuperCrew, 5.5-ft box', '145.4 in', '232.0 in', '75.4 in', '77.1 in', 1],
                                  ['SuperCrew, 6.5-ft box', '157.2 in', '243.8 in (4x2); 243.9 in (4x4)', '78.5 in', '77.5 in', 1],
                                  ['Tremor, 5.5-ft box', '145.6 in', '231.5 in', '—', '79.2 in', 1],
                                  ['Raptor, 5.5-ft box', '145.4 in', '232.3 in', '—', '79.5 in (35-inch tire); 80.7 in (37-inch tire)', 1]]},
               'notes': ["The 78.5 in cab height of the 4x2 SuperCrew with the 6.5-foot box is what Ford's 2026 sheet prints; the 2021 and 2024 sheets print "
                         '75.8 in for the same truck.',
                         'For the Raptor, Ford prints a width of 79.8 in (35-inch tire) or 86.6 in (37-inch tire) without mirrors, 96.0 in with mirrors and '
                         '86.6 in with them folded.']},
              {'id': 'y2024',
               'h': '2024 F-150 length, wheelbase and height',
               'table': {'head': ['Cab and box', 'Wheelbase', 'Overall length', 'Cab height, 4x2', 'Cab height, 4x4'],
                         'rows': [['Regular Cab, 6.5-ft box', '122.8 in', '209.4 in', '75.4 in', '76.9 in', 2],
                                  ['Regular Cab, 8-ft box', '141.5 in', '228.1 in', '76.7 in', '76.7 in', 2],
                                  ['SuperCab, 6.5-ft box', '145.4 in', '232 in', '75.3 in', '77.1 in', 2],
                                  ['SuperCrew, 5.5-ft box', '145.4 in', '232.0 in', '75.4 in', '77.1 in', 2],
                                  ['SuperCrew, 5.5-ft box, Tremor', '145.4 in', '231.7 in', '—', '79.3 in', 2],
                                  ['SuperCrew, 6.5-ft box', '157.2 in', '243.8 in (4x2); 243.9 in (4x4)', '75.8 in', '77.5 in', 2]]},
               'notes': ["Ford's 2024 sheet prints 76.7 in for both the 4x2 and the 4x4 Regular Cab with the 8-foot box."]},
              {'id': 'y2021',
               'h': '2021 F-150 length, wheelbase and height',
               'table': {'head': ['Cab and box', 'Wheelbase', 'Overall length', 'Cab height, 4x2', 'Cab height, 4x4'],
                         'rows': [['Regular Cab, 6.5-ft box', '122.8 in', '209.1 in', '75.6 in', '77 in', 3],
                                  ['Regular Cab, 8-ft box', '141.5 in', '227.7 in', '75.2 in', '77 in', 3],
                                  ['SuperCab, 6.5-ft box', '145.4 in', '231.7 in', '75.5 in', '77.2 in', 3],
                                  ['SuperCab, 8-ft box', '164.1 in', '250.3 in', '75.6 in', '77.1 in', 3],
                                  ['SuperCrew, 5.5-ft box', '145.4 in', '231.7 in', '75.6 in', '77.2 in', 3],
                                  ['SuperCrew, 5.5-ft box, Tremor', '145.4 in', '231.7 in', '—', '79.3 in', 3],
                                  ['SuperCrew, 6.5-ft box', '157.2 in', '243.5 in', '75.8 in', '77.6 in', 3]]},
               'notes': ['The SuperCab with the 8-foot box is in the 2021 sheet only. The Tremor is marked as available from summer 2021.']},
              {'id': 'width',
               'h': 'F-150 width with and without mirrors',
               'table': {'head': ['Measurement', '2021', '2024', '2026'],
                         'rows': [['Width excluding mirrors', '79.9 in', '79.9 in', '79.9 in', [1, 2, 3]],
                                  ['Width including standard mirrors', '95.7 in', '95.7 in', '95.7 in', [1, 2, 3]],
                                  ['Width, standard mirrors folded', '83.6 in (Tremor 83.8 in)', '83.6 in (Tremor 83.8 in)', '83.6 in', [1, 2, 3]],
                                  ['Width including trailer tow mirrors', '105.9 in', '105.9 in', '105.9 in', [1, 2, 3]],
                                  ['Width, trailer tow mirrors folded', '85.3 in', '85.3 in', '85.3 in', [1, 2, 3]],
                                  ['Front track', '67.9 in (Tremor 68.5 in)', '67.9 in (Tremor 68.5 in)', '67.9 in (Tremor 68.5 in)', [1, 2, 3]],
                                  ['Rear track', '68.3 in (Tremor 69.1 in)', '68.3 in (Tremor 69.1 in)', '68.3 in (Tremor 69.1 in)', [1, 2, 3]]]},
               'notes': ['These figures are the same for every cab and box in the three sheets, with two exceptions in the 2026 sheet: it prints 79.7 in wide '
                         'and a 68.1 in front track for the 4x2 SuperCrew with the 6.5-foot box. The Raptor has its own figures, given above. Ford lists no '
                         'trailer tow mirrors for the Tremor.']}],
 'check': ['Pick your model year, then the row for your cab and box. The cab and box are named on the window sticker.',
           'For a garage, measure the door opening as well as the floor. Use the mirrors-folded width at the door and the overall length for depth, and leave '
           'room to walk around the truck.',
           'A lift kit, larger tires, a bed rack or a roof rack adds to the heights on this page; measure with the accessory fitted.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'running-boards', 'lift-kits'],
 'reviewed': '2026-12-06',
 'sources': [('Ford, 2026 F-150 Technical Specifications (v1.1, 31 Mar 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_F150_Specs.pdf'),
             ('Ford, 2024 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2024/specs/2024-Ford-F-150-Technical-Specs.pdf'),
             ('Ford, 2021 F-150 Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf')]}
