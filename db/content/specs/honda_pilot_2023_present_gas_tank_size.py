"""Generation spec page: 2023-present Honda Pilot gas tank size. Covers 2023 to 2026; figures copied from Honda's Specifications & Features sheet and online owner's manual for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2023–2026 Honda Pilot Gas Tank Size by Model Year'
SEO_TITLE = '2023–2026 Honda Pilot Gas Tank Size: 18.5 Gallons'
META = "2023 to 2026 Honda Pilot gas tank size from Honda's spec sheets and owner's manuals: 18.5 US gal (70.0 L) on every trim, regular 87 octane."

FAQ = [('How big is the gas tank on a 2023 to 2026 Honda Pilot?',
  "18.5 US gallons on every trim, by Honda's Specifications & Features sheet for each year. The owner's manual for each year prints 18.5 US gal (70.0 L)."),
 ('What fuel does it take?', "Unleaded gasoline, pump octane number 87 or higher, by the owner's manual for each of the four model years."),
 ('Is the tank a different size with AWD or on the TrailSport?', "No. Honda's sheets print 18.5 gallons in every trim column."),
 ('Did the tank size change between 2023 and 2026?', 'No. All four sheets and all four manuals print the same capacity.'),
 ('How far can it go on a tank?', 'This page does not give a range figure; range depends on the fuel economy of your drivetrain and how you drive.')]

PAGE = {'gen_label': '2023–2026',
 'answer': "A 2023 to 2026 Honda Pilot has an 18.5 US gallon (70.0 L) fuel tank on every trim, by Honda's Specifications & Features sheet and owner's manual for each "
           'model year. The manuals specify unleaded gasoline with a pump octane number of 87 or higher.',
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Driving range and fuel economy figures: not on this page.',
 'years': {'2026': 'all', '2025': 'all', '2024': 'all', '2023': 'all'},
 'sections': [{'id': 'all',
               'h': '2023 to 2026 Pilot fuel tank capacity',
               'table': {'head': ['Model year', 'Trims', 'Specification sheet', "Owner's manual", 'Fuel'],
                         'rows': [['2026', 'Every trim', '18.5 gal', '18.5 US gal (70.0 L)', 'Unleaded gasoline, pump octane number 87 or higher', [1, 5]],
                                  ['2025', 'Every trim', '18.5 gal', '18.5 US gal (70.0 L)', 'Unleaded gasoline, pump octane number 87 or higher', [2, 6]],
                                  ['2024', 'Every trim', '18.5 gal', '18.5 US gal (70.0 L)', 'Unleaded gasoline, pump octane number 87 or higher', [3, 7]],
                                  ['2023', 'Every trim', '18.5 gal', '18.5 US gal (70.0 L)', 'Unleaded gasoline, pump octane number 87 or higher', [4, 8]]]},
               'notes': ["The capacity comes from both documents; the fuel type comes from the owner's manual."]}],
 'check': ["Your owner's manual names the fuel for your vehicle; the fuel filler door label repeats it.",
           'The low fuel indicator comes on before the tank is empty, so a fill-up from the warning light takes less than 18.5 gallons.',
           'Use the trip computer on a full tank to learn the range of your own vehicle.'],
 'related': ['floor-mats', 'cargo-boxes', 'dash-cams'],
 'sources': [('Honda Newsroom, 2026 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-14c469388b7fed5af247fc02e2009aa7-2026-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2025 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-16f7afa1eda16f08561d54be9a01e83e-2025-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2024 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-5003aaa39c009393f5d06d620f07211a-2024-honda-pilot-specifications-features'),
             ('Honda Newsroom, 2023 Honda Pilot Specifications & Features',
              'https://hondanews.com/en-US/honda-automobiles/releases/release-4e58b4e0fcd795affa5685a66a1953ae-2023-honda-pilot-specifications-features'),
             ("Honda, Pilot 2026 online owner's manual (00X31-T90-6300), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902626iom/enu/details/131293047-16992.html'),
             ("Honda, Pilot 2025 online owner's manual (00X31-T90-6211), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902525iom/enu/details/131247047-16992.html'),
             ("Honda, Pilot 2024 online owner's manual (00X31-T90-6101), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/OM/AH/AT902424IOM/enu/details/131247047-16992.html'),
             ("Honda, Pilot 2023 online owner's manual (00X31-T90-6011), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902323iom/enu/details/131247047-16992.html')],
 'reviewed': '2026-12-13'}
