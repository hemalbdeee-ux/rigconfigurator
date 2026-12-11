"""Generation spec page: 2010-2024 Toyota 4Runner towing capacity. Covers 2021, 2022 and 2024; the maximum copied from Toyota's eBrochure for each of those years, which print the same figure."""
KIND = "generation"
GEN = '2010-2024'
KEY = ('toyota', '4runner', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2021, 2022 and 2024 Toyota 4Runner Towing Capacity: 5,000 lb'
SEO_TITLE = '2021, 2022, 2024 Toyota 4Runner Towing Capacity: 5,000 lb'
META = "Toyota 4Runner towing capacity for 2021, 2022 and 2024 from Toyota's own brochures: up to 5,000 lb in each year, with no split by grade."

FAQ = [('What is the towing capacity of a 2024 Toyota 4Runner?', "Up to 5,000 lb, by Toyota's 2024 brochure. Toyota does not split the figure by grade."),
 ('What is the towing capacity of a 2021 or 2022 4Runner?', "Up to 5,000 lb. Toyota's 2021 and 2022 brochures print the same figure as the 2024 brochure."),
 ('Does the figure differ between SR5, TRD Off-Road and Limited?', "Toyota's brochures for these years give one figure for the 4Runner and name no grade."),
 ('What is the tongue weight limit?', "Toyota's brochures for these years do not print a tongue weight. The towing section of your owner's manual gives it."),
 ('Is this the limit for my 4Runner?', "It is the maximum Toyota published. The limit for your vehicle is in its owner's manual and on its door-jamb labels.")]

PAGE = {'gen_label': '2021, 2022, 2024',
 'answer': "The Toyota 4Runner tows up to 5,000 lb in model years 2021, 2022 and 2024, by Toyota's brochure for each year. Toyota gives one figure for the 4Runner and "
           'does not split it by grade.',
 'covers': 'Model years 2021, 2022 and 2024',
 'not_covered': "2010 to 2020 and 2023: Toyota's documents for these years are not on this page yet. Towing by grade and tongue weight: Toyota's brochures print "
                'neither.',
 'years': {'2024': 'tow', '2022': 'tow', '2021': 'tow'},
 'sections': [{'id': 'tow',
               'h': '4Runner maximum towing capacity, 2021, 2022 and 2024',
               'table': {'head': ['Model year', 'Maximum towing capacity', 'Applies to, as Toyota states it'],
                         'rows': [['2024', 'Up to 5,000 lb', '4Runner, no grade named', 1],
                                  ['2022', 'Up to 5,000 lb', '4Runner, no grade named', 2],
                                  ['2021', 'Up to 5,000 lb', '4Runner, no grade named', 3]]},
               'notes': ["Toyota's footnote on towing: never tow beyond a vehicle's published towing capacities; the maximum depends on base curb weight plus the total "
                         'weight of cargo, occupants and added equipment.']}],
 'check': ["Read the towing section of your owner's manual for the trailer weight and tongue weight limits of your own 4Runner.",
           "Read the labels on the driver's door jamb for GVWR and axle ratings, and keep passengers, cargo and tongue weight inside them.",
           'Check the rating stamped on your hitch, ball mount and ball: the lowest rating in the chain is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'roof-racks', 'cargo-boxes'],
 'sources': [('Toyota, 2024 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/4runner_ebrochure.pdf'),
             ('Toyota, 2022 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2022/4runner_ebrochure.pdf'),
             ('Toyota, 2021 4Runner eBrochure, specifications and features tables',
              'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/4runner_ebrochure.pdf')],
 'reviewed': '2026-12-10'}
