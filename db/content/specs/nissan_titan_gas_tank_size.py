"""Spec page: Nissan Titan gas tank size. Figure copied from Nissan's 2024 TITAN press kit."""
KEY = ('nissan', 'titan', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Nissan', 'Titan', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-08'

TITLE = 'Nissan Titan Gas Tank Size: 26.0 Gallons (2024)'
SEO_TITLE = 'Nissan Titan Gas Tank Size: 26.0 Gallons (2024)'
META = "Nissan Titan fuel tank size from Nissan's 2024 specifications: 26.0 gallons for the Crew Cab, in every grade and with 4x2 or 4x4."

FAQ = [('How big is the gas tank on a Nissan Titan?', "26.0 gallons, in Nissan's 2024 Crew Cab capacities table."),
 ('Does the grade or 4x4 change the tank size?', "Not in Nissan's table. It prints one fuel tank figure for the whole Crew Cab lineup."),
 ('Why does a fill-up take less than 26 gallons?',
  'The low-fuel warning comes on with fuel still in the tank, so a fill from the warning takes less than the full capacity.')]

PAGE = {'answer': "The 2024 Nissan Titan Crew Cab has a 26.0-gallon fuel tank, by Nissan's capacities table. Nissan prints one figure for all grades and both "
           'drivetrains.',
 'reviewed': '2026-12-05',
 'covers': 'Model year 2024, Crew Cab',
 'not_covered': 'The 2024 King Cab and TITAN XD, and model years 2023 and earlier.',
 'sections': [{'id': 'tank',
               'h': 'Fuel tank capacity (2024 Crew Cab)',
               'table': {'head': ['Model', 'Fuel tank'], 'rows': [['TITAN Crew Cab, 5.6L V8, all grades', '26.0 gal', 1]]}}],
 'check': ["The fuel capacity of your own truck is in the specifications section of its owner's manual.",
           'A fill from the low-fuel warning takes less than the full capacity because some fuel remains in the tank.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['tonneau-covers', 'hitches'],
 'sources': [('Nissan, 2024 TITAN press kit, Crew Cab specifications (usa.nissannews.com, read 5 Dec 2026)',
              'https://usa.nissannews.com/en-US/releases/2024-nissan-titan-press-kit')]}
