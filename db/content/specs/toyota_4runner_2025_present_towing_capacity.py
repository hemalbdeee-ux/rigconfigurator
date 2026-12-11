"""Generation spec page: 2025-present Toyota 4Runner towing capacity. Covers 2025, 2026 and 2027, one section per year; each figure copied from Toyota's press release for that model year (each release read twice)."""
KIND = "generation"
GEN = '2025-present'
KEY = ('toyota', '4runner', 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2025–2027 Toyota 4Runner Towing Capacity by Model Year'
SEO_TITLE = '2025–2027 Toyota 4Runner Towing Capacity by Year'
META = "2025 to 2027 Toyota 4Runner towing capacity from Toyota's own press releases: a maximum of 6,000 lb in each model year, with no figure per grade."

FAQ = [('What is the towing capacity of a 2025 Toyota 4Runner?',
  "Toyota's release for the 2025 4Runner states a maximum towing capacity of 6,000 lb. It does not split the figure by grade or powertrain."),
 ('What is the towing capacity of a 2026 Toyota 4Runner?', "Toyota's 2026 release states a maximum towing capacity of 6,000 lb for the 4Runner, with no grade named."),
 ('What is the towing capacity of a 2027 Toyota 4Runner?', "Toyota's 2027 release says the 4Runner delivers up to 6,000 lb of towing capacity, with no grade named."),
 ('Does every 2025 to 2027 4Runner grade tow 6,000 lb?',
  "Toyota's releases give one maximum and no figure per grade or powertrain, so this page cannot say. The rating for your grade is in its owner's manual."),
 ('What is the tongue weight limit?',
  "Toyota's three releases do not print one. Look it up in the towing section of your owner's manual before choosing a hitch or ball mount."),
 ('Is this the limit for my 4Runner?',
  "It is the maximum Toyota published for the model year. The limit for your own vehicle is in its owner's manual and on its door-jamb labels.")]

PAGE = {'gen_label': '2025–2027',
 'answer': "The sixth-generation Toyota 4Runner tows up to 6,000 lb in model years 2025, 2026 and 2027, by Toyota's press release for each year. Each release gives one "
           'maximum and names no grade or powertrain.',
 'covers': 'Model years 2025, 2026 and 2027',
 'not_covered': "Towing by grade, powertrain or drivetrain, and tongue weight: Toyota's releases print none of these. Toyota's product specification sheets for 2025 and "
                '2026 could not be opened for this page.',
 'years': {'2027': 'y2027', '2026': 'y2026', '2025': 'y2025'},
 'sections': [{'id': 'y2027',
               'h': '2027 4Runner towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Towing capacity, no grade named', 'Up to 6,000 lb', 3]]},
               'notes': ["Toyota's 2027 release adds that an integrated trailer brake controller and a digital rear-view mirror are available."]},
              {'id': 'y2026',
               'h': '2026 4Runner towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum towing capacity, no grade named', '6,000 lb', 2]]},
               'notes': ["Toyota's 2026 release gives the maximum only."]},
              {'id': 'y2025',
               'h': '2025 4Runner towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum towing capacity, no grade named', '6,000 lb', 1]]},
               'notes': ["Toyota's 2025 release gives the maximum only. The 2025 4Runner is a new generation, so figures for 2024 and earlier do not carry over."]}],
 'check': ['Pick your model year above. Toyota states the same maximum for all three years.',
           "Read the towing section of your owner's manual for the rating of your grade and for the tongue weight limit.",
           "Read the labels on the driver's door jamb: the trailer you can pull also depends on the weight of passengers and cargo in the vehicle.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'bike-racks', 'cargo-boxes'],
 'sources': [('Toyota Newsroom, The All-New 2025 Toyota 4Runner: The Icon That Inspires Exploration (10 Dec 2024)',
              'https://pressroom.toyota.com/the-all-new-2025-toyota-4runner-the-icon-that-inspires-exploration/'),
             ('Toyota Newsroom, The 2026 Toyota 4Runner: Engineered for Exploration (5 Nov 2025)',
              'https://pressroom.toyota.com/the-2026-toyota-4runner-engineered-for-exploration/'),
             ('Toyota Newsroom, The 2027 Toyota 4Runner: Legendary Capability, Refined for the Road Ahead (25 Nov 2026)',
              'https://pressroom.toyota.com/the-2027-toyota-4runner-legendary-capability-refined-for-the-road-ahead/')],
 'reviewed': '2026-12-11'}
