"""Spec page: Nissan Titan bed size. Figure copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Bed size'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Bed Length: 67.0 Inches (2024 Crew Cab)'
SEO_TITLE = 'Nissan Titan Bed Length: 67.0 Inches (2024 Crew Cab)'
META = "Nissan Titan bed size from Nissan's 2024 specifications: the Crew Cab bed is 67.0 inches long in every grade. Width and depth are not listed."

FAQ = [('How long is the bed on a Nissan Titan Crew Cab?',
  "67.0 inches, in Nissan's 2024 Crew Cab dimensions table. The figure is the same for the SV, PRO-4X and Platinum Reserve."),
 ('How wide is the Titan bed?',
  "Nissan's 2024 Crew Cab table lists bed length only. This page does not give a width or depth because Nissan's table does not."),
 ('How do I measure my own bed for a cover?', 'Measure along the floor from the inside of the bulkhead to the inside of the closed tailgate.')]

PAGE = {'answer': "The 2024 Nissan Titan Crew Cab has a bed 67.0 inches long, by Nissan's dimensions table. The length is the same in the SV, PRO-4X and Platinum "
           'Reserve grades.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024, Crew Cab',
 'not_covered': "Bed width, the width between the wheelhouses and bed depth: Nissan's table does not list them. Also the 2024 King Cab and TITAN XD beds, and "
                'model years 2023 and earlier.',
 'sections': [{'id': 'bed',
               'h': 'Bed length (2024 Crew Cab)',
               'table': {'head': ['Grade', 'Bed length'], 'rows': [['SV', '67.0 in', 1], ['PRO-4X', '67.0 in', 1], ['Platinum Reserve', '67.0 in', 1]]}}],
 'check': ['Measure the floor of your own bed from the bulkhead to the closed tailgate before ordering a cover or rack.',
           'Bed accessories are sold by bed length, so match the product to the measured length and to the cab.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'bed-racks'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
