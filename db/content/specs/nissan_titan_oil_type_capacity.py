"""Spec page: Nissan Titan oil capacity. Figure copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Oil capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Oil Capacity: 6.5 Quarts (2024, 5.6L V8)'
SEO_TITLE = 'Nissan Titan Oil Capacity: 6.5 Quarts (2024, 5.6L V8)'
META = "Nissan Titan engine oil capacity from Nissan's 2024 specifications: 6.5 quarts for the 5.6L V8 in the Crew Cab. Nissan's table gives no oil grade."

FAQ = [('How much oil does a 2024 Nissan Titan take?', "6.5 quarts, in Nissan's 2024 Crew Cab capacities table. Every 2024 Titan has the 5.6L V8."),
 ('What oil grade does the Titan use?',
  "Nissan's specification table does not print a grade. The recommended viscosity and specification are in the owner's manual."),
 ('Does the figure include the filter?', "Nissan's table does not say.")]

PAGE = {'answer': "The 2024 Nissan Titan Crew Cab's 5.6L V8 takes 6.5 quarts of engine oil, by Nissan's capacities table. The table does not give an oil grade.",
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024, Crew Cab',
 'not_covered': 'The oil grade and specification, the 2024 King Cab and TITAN XD tables, and model years 2023 and earlier.',
 'sections': [{'id': 'oil',
               'h': 'Engine oil capacity (2024 Crew Cab)',
               'table': {'head': ['Engine', 'Engine oil'], 'rows': [['5.6L V8', '6.5 qt', 1]]},
               'notes': ["Nissan's table does not say whether the figure includes the oil filter."]}],
 'check': ["Use the oil viscosity and specification in the maintenance section of your owner's manual.",
           'After a change, run the engine, wait a few minutes and set the final level with the dipstick, not by the quantity poured in.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['floor-mats', 'seat-covers'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
