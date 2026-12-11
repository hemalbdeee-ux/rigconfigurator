"""Generation spec page: 2010-2024 Toyota 4Runner fuel tank size. Covers 2021, 2022 and 2024; the figure copied from the specifications table of Toyota's eBrochure for each of those years, which print the same figure."""
KIND = "generation"
GEN = '2010-2024'
KEY = ('toyota', '4runner', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2021, 2022 and 2024 Toyota 4Runner Gas Tank Size: 23 Gallons'
SEO_TITLE = '2021, 2022, 2024 Toyota 4Runner Gas Tank Size: 23 Gallons'
META = "Toyota 4Runner fuel tank size for 2021, 2022 and 2024 from Toyota's own brochures: 23 gallons on every grade in each of the three model years."

FAQ = [('How big is the gas tank on a 2024 Toyota 4Runner?', "23 gallons, by Toyota's 2024 specification table. The figure is the same in every grade column."),
 ('Is it the same for 2021 and 2022?', "Yes. Toyota's 2021 and 2022 tables also print 23 gallons in every grade column."),
 ('Does the TRD Pro or Limited have a different tank?', 'No. Toyota prints 23 gallons for every grade in these three model years.'),
 ('How far can a 4Runner go on a tank?',
  'Range depends on load, speed, terrain and towing. Multiply the tank size by the fuel economy you actually get, and keep a reserve.')]

PAGE = {'gen_label': '2021, 2022, 2024',
 'answer': "The Toyota 4Runner holds 23 gallons of fuel in model years 2021, 2022 and 2024, by Toyota's specification tables. The figure is the same in every grade "
           'column in each year.',
 'covers': 'Model years 2021, 2022 and 2024',
 'not_covered': "2010 to 2020 and 2023: Toyota's documents for these years are not on this page yet.",
 'years': {'2024': 'tank', '2022': 'tank', '2021': 'tank'},
 'sections': [{'id': 'tank',
               'h': '4Runner fuel tank capacity, 2021, 2022 and 2024',
               'table': {'head': ['Model year', 'Fuel tank', 'Grade columns'],
                         'rows': [['2024', '23 gal', 'All seven grade columns', 1],
                                  ['2022', '23 gal', 'All eight grade columns', 2],
                                  ['2021', '23 gal', 'All nine grade columns', 3]]}}],
 'check': ["The fuel tank capacity and the fuel type for your own vehicle are in the specifications section of the owner's manual.",
           'Range falls sharply with a trailer, a loaded roof rack or larger tires.',
           "Your owner's manual overrides this page."],
 'related': ['roof-racks', 'cargo-boxes', 'hitches'],
 'sources': [('Toyota, 2024 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/4runner_ebrochure.pdf'),
             ('Toyota, 2022 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2022/4runner_ebrochure.pdf'),
             ('Toyota, 2021 4Runner eBrochure, specifications and features tables',
              'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/4runner_ebrochure.pdf')],
 'reviewed': '2026-12-10'}
