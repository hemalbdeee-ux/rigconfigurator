"""Spec page: Nissan Titan towing capacity. Figures copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Towing Capacity: Up to 9,290 lb (2024)'
SEO_TITLE = 'Nissan Titan Towing Capacity: Up to 9,290 lb (2024)'
META = "Nissan Titan towing capacity from Nissan's 2024 specifications: 9,050 to 9,290 lb for the Crew Cab by grade and drivetrain, with tongue weights."

FAQ = [('How much can a 2024 Nissan Titan tow?',
  "Up to 9,290 lb. That is the figure for the Crew Cab SV 4x2 in Nissan's 2024 table; the other Crew Cab versions are listed between 9,050 and 9,200 lb."),
 ('How much can the Titan PRO-4X tow?', '9,070 lb. The PRO-4X is 4x4 only.'),
 ('What is the tongue weight limit?', 'Nissan lists 905 to 929 lb for the 2024 Crew Cab, depending on grade and drivetrain.'),
 ('Is this the limit for my truck?',
  "It is what Nissan published for a properly equipped truck of that grade. The limit for your own truck is in its owner's manual and on its labels.")]

PAGE = {'answer': "A 2024 Nissan Titan Crew Cab tows between 9,050 and 9,290 lb when properly equipped, by Nissan's specification table. The highest figure, 9,290 "
           'lb, is for the SV with 4x2.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024, Crew Cab',
 'not_covered': 'The 2024 King Cab and TITAN XD tables, and model years 2023 and earlier. Nissan built no Titan after model year 2024.',
 'sections': [{'id': 'trailer',
               'h': 'Maximum trailer weight by grade (2024 Crew Cab)',
               'table': {'head': ['Grade', '4x2', '4x4'],
                         'rows': [['SV', '9,290 lb', '9,130 lb', 1], ['PRO-4X', '—', '9,070 lb', 1], ['Platinum Reserve', '9,200 lb', '9,050 lb', 1]]},
               'notes': ['Nissan labels the row "when properly equipped". A dash means Nissan lists no 4x2 version.']},
              {'id': 'tongue',
               'h': 'Maximum tongue weight by grade (2024 Crew Cab)',
               'table': {'head': ['Grade', '4x2', '4x4'],
                         'rows': [['SV', '929 lb', '913 lb', 1], ['PRO-4X', '—', '907 lb', 1], ['Platinum Reserve', '920 lb', '905 lb', 1]]},
               'notes': ["Nissan's note under the table says towing capacity is affected by the vehicle, the tow weight, road grades and weather, including "
                         "high temperatures, and refers to the owner's manual."]}],
 'check': ['Find your grade and drivetrain in the table.',
           "Read the towing section of your owner's manual for the equipment each trailer weight needs.",
           "Add the trailer's tongue weight to passengers and cargo and keep the total under the payload on the door-jamb label.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'tonneau-covers', 'running-boards'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
