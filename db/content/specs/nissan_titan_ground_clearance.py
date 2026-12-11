"""Spec page: Nissan Titan ground clearance. Figures copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Ground Clearance by Grade (2024)'
SEO_TITLE = 'Nissan Titan Ground Clearance by Grade (2024)'
META = "Nissan Titan ground clearance from Nissan's 2024 specifications: 8.4 to 10.6 inches at the front and 9.6 to 9.8 inches at the rear axle (Crew Cab)."

FAQ = [('What is the ground clearance of a 2024 Nissan Titan?',
  'Nissan lists minimum ground clearance at two points. At the front it is 8.4 to 10.6 inches depending on grade and drivetrain; at the rear axle it is 9.6 or '
  '9.8 inches.'),
 ('Which Titan sits highest?', 'The PRO-4X, with 10.6 inches at the front and 9.8 inches at the rear axle.'),
 ('Does 4x4 change the clearance?',
  'At the front, yes: the SV is listed at 8.4 inches as a 4x2 and 8.9 inches as a 4x4, the Platinum Reserve at 8.6 and 10.1 inches.')]

PAGE = {'answer': "The 2024 Nissan Titan Crew Cab has 8.4 to 10.6 inches of minimum ground clearance at the front and 9.6 to 9.8 inches at the rear axle, by Nissan's "
           'dimensions table. The PRO-4X has the most.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024, Crew Cab',
 'not_covered': 'The 2024 King Cab and TITAN XD, and model years 2023 and earlier.',
 'sections': [{'id': 'gc',
               'h': 'Minimum ground clearance (2024 Crew Cab)',
               'table': {'head': ['Grade', 'Front, 4x2', 'Front, 4x4', 'Rear axle'],
                         'rows': [['SV', '8.4 in', '8.9 in', '9.6 in', 1],
                                  ['PRO-4X', '—', '10.6 in', '9.8 in', 1],
                                  ['Platinum Reserve', '8.6 in', '10.1 in', '9.8 in', 1]]},
               'notes': ['A dash means Nissan lists no 4x2 version of that grade. Nissan gives one rear-axle figure per grade.']}],
 'check': ['Clearance changes with tire size, load and accessories such as running boards.',
           'Measure your own truck on level ground at the lowest point under the front and at the rear axle housing.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'running-boards'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
