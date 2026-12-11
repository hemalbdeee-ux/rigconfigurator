"""Spec page: Nissan Titan tire size. Figures copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Tire Size by Grade (2024 Titan and Titan XD)'
SEO_TITLE = 'Nissan Titan Tire Size by Grade (2024)'
META = "Nissan Titan tire sizes from Nissan's 2024 specifications: 265/70R18, 275/70R18 and 275/60R20 on the Titan, LT sizes on the Titan XD, by grade."

FAQ = [('What size tires are on a 2024 Nissan Titan?',
  'The Crew Cab SV has 265/70R18 all-season tires, the PRO-4X 275/70R18 all-terrain tires and the Platinum Reserve 275/60R20 all-season tires.'),
 ('What size tires are on the Titan XD?', 'LT245/75R17 on the SV, LT275/65R18 all-terrain on the PRO-4X and LT265/60R20 on the Platinum Reserve.'),
 ('Can the SV have 20-inch tires?',
  'Yes. Nissan lists 275/60R20 all-season tires as an option on the Titan SV and LT265/60R20 as an option on the Titan XD SV.'),
 ('What size is the spare?', 'Nissan lists a full-size spare in the standard tire size of each grade, on a non-matching wheel on most versions.')]

PAGE = {'answer': 'The 2024 Nissan Titan Crew Cab comes on 265/70R18 (SV), 275/70R18 all-terrain (PRO-4X) or 275/60R20 (Platinum Reserve) tires. The Titan XD uses LT '
           'tires: LT245/75R17, LT275/65R18 or LT265/60R20.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024, Titan Crew Cab and Titan XD Crew Cab',
 'not_covered': 'The 2024 King Cab table, and model years 2023 and earlier.',
 'sections': [{'id': 'titan',
               'h': 'Titan Crew Cab tires (2024)',
               'table': {'head': ['Grade', 'Standard tire', 'Standard wheel', 'Optional tire'],
                         'rows': [['SV', '265/70R18 all-season', '18 x 8.0J aluminum-alloy', '275/60R20 all-season', 1],
                                  ['PRO-4X', '275/70R18 all-terrain', '18 x 8.0J aluminum-alloy', '—', 1],
                                  ['Platinum Reserve', '275/60R20 all-season', '20 x 8.0J aluminum-alloy', '—', 1]]},
               'notes': ["The optional SV tire comes with Nissan's optional 20-inch wheels."]},
              {'id': 'xd',
               'h': 'Titan XD Crew Cab tires (2024)',
               'table': {'head': ['Grade', 'Standard tire', 'Standard wheel', 'Optional tire'],
                         'rows': [['SV', 'LT245/75R17 all-season', '17 x 7.5-inch styled steel', 'LT265/60R20 all-season', 1],
                                  ['PRO-4X', 'LT275/65R18 all-terrain', '18 x 7.5-inch aluminum-alloy', '—', 1],
                                  ['Platinum Reserve', 'LT265/60R20 all-season', '20 x 7.5-inch aluminum-alloy', '—', 1]]},
               'notes': ["Nissan's tables give the sizes without load index or speed rating. Those are on the sidewall and on the door-jamb label."]}],
 'check': ["Read the size on the sidewall of the tires fitted now and compare it with the tire and loading label on the driver's door jamb.",
           'A Titan XD needs LT tires of the listed load range; do not replace them with passenger tires of the same dimensions.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards', 'floor-mats'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab and XD Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
