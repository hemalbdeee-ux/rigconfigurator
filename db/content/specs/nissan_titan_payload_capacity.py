"""Spec page: Nissan Titan payload capacity. Figures copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Payload Capacity by Grade (2024)'
SEO_TITLE = 'Nissan Titan Payload Capacity by Grade (2024)'
META = "Nissan Titan payload capacity from Nissan's 2024 specifications: 1,350 to 1,650 lb for the Crew Cab by grade and drivetrain, 1,710 lb lineup maximum."

FAQ = [('What is the payload of a 2024 Nissan Titan?',
  "Nissan's 2024 Crew Cab table lists 1,350 to 1,650 lb, depending on grade and drivetrain. Nissan's overview of the truck states a maximum payload of 1,710 "
  'lb when properly equipped.'),
 ('Which Crew Cab carries the most?', "The SV 4x4, at 1,650 lb in Nissan's table."),
 ('What counts as payload?',
  'Everything added to the empty truck: people, cargo, accessories such as a bed cover or rack, and the tongue weight of a trailer.'),
 ('Where is the payload of my own truck?', "On the tire and loading label on the driver's door jamb.")]

PAGE = {'answer': "A 2024 Nissan Titan Crew Cab carries between 1,350 and 1,650 lb, by Nissan's specification table. Nissan's overview of the 2024 Titan gives 1,710 "
           'lb as the maximum payload when properly equipped.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024',
 'not_covered': 'The 2024 King Cab and TITAN XD tables, and model years 2023 and earlier.',
 'sections': [{'id': 'crew',
               'h': 'Maximum payload by grade (2024 Crew Cab)',
               'table': {'head': ['Grade', '4x2', '4x4'],
                         'rows': [['SV', '1,600 lb', '1,650 lb', 1], ['PRO-4X', '—', '1,490 lb', 1], ['Platinum Reserve', '1,350 lb', '1,400 lb', 1]]},
               'notes': ["Nissan's footnote on this row: when properly equipped."]},
              {'id': 'max',
               'h': 'Lineup maximum Nissan states (2024)',
               'table': {'head': ['What Nissan states', 'Figure'], 'rows': [['Maximum payload capacity, TITAN, when properly equipped', '1,710 lb', 1]]},
               'notes': ["This figure is in the overview text of Nissan's press kit. It is higher than any Crew Cab figure in the table, and the overview does "
                         'not name the cab or grade it belongs to.']}],
 'check': ["Read the yellow tire and loading label on the driver's door jamb: it gives the payload of your own truck as built.",
           'Subtract passengers, accessories and trailer tongue weight to see what is left for cargo.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['bed-racks', 'tonneau-covers', 'hitches'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
