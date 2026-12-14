"""Generation spec page: 2023-present Honda Pilot tire size. Covers 2023 to 2026; figures copied from Honda's Specifications & Features sheet and online owner's manual for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-17'

TITLE = '2023–2026 Honda Pilot Tire Size by Model Year and Trim'
SEO_TITLE = '2023–2026 Honda Pilot Tire Size by Trim'
META = "2023 to 2026 Honda Pilot tire size from Honda's documents: 255/60 R18 or 255/50 R20 by trim, 265/60 R18 on TrailSport, 35 psi in the owner's manual."

FAQ = [('What size tires are on a 2023 to 2026 Honda Pilot?',
  "255/50 R20 on trims with 20 in wheels, 255/60 R18 on trims with 18 in wheels and 265/60 R18 on the TrailSport, by Honda's Specifications & Features sheet for each "
  'year.'),
 ('What tire size is on the Pilot TrailSport?',
  '265/60 R18, which Honda marks as Rugged Terrain, in each of the four sheets. The TrailSport is the only trim listed with a full-size spare.'),
 ('What tire pressure does Honda list?',
  "35 psi (240 kPa) for the regular tires and 60 psi (420 kPa) for the compact spare, by the owner's manual for each of the four model years."),
 ('What is the spare tire size?',
  'The manuals list a compact spare, T155/85D18 115M, and a full-size spare, 265/60R18 110T, and mark both as not available on all models.'),
 ('Did the tire sizes change between 2023 and 2026?',
  'No. A given trim has the same size in every sheet; the trim list itself changed, with LX and EX-L (7P) in 2023 and 2024 and Black Edition from 2025.')]

PAGE = {'gen_label': '2023–2026',
 'answer': 'A 2023 to 2026 Honda Pilot uses 255/50 R20 tires on trims with 20 in wheels, 255/60 R18 on trims with 18 in wheels and 265/60 R18 on the TrailSport, by '
           "Honda's Specifications & Features sheet for each model year. The owner's manuals list 35 psi for all three sizes.",
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'The wheel bolt pattern and lug nut torque: neither Honda document prints these.',
 'years': {'2026': 'y2025_2026', '2025': 'y2025_2026', '2024': 'y2023_2024', '2023': 'y2023_2024'},
 'sections': [{'id': 'y2025_2026',
               'h': '2025 and 2026 Pilot tire size by trim',
               'table': {'head': ['Trims', 'Tire size', 'Wheel', 'Spare'],
                         'rows': [['Sport, Touring, Elite, Black Edition', '255 / 50 R20', '20 in', 'Compact', [1, 2]],
                                  ['EX-L', '255 / 60 R18', '18 in', 'Compact', [1, 2]],
                                  ['TrailSport', '265 / 60 R18 (Rugged Terrain)', '18 in', 'Full-size', [1, 2]]]}},
              {'id': 'y2023_2024',
               'h': '2023 and 2024 Pilot tire size by trim',
               'table': {'head': ['Trims', 'Tire size', 'Wheel', 'Spare'],
                         'rows': [['Sport, Touring, Elite', '255 / 50 R20', '20 in', 'Compact', [3, 4]],
                                  ['LX, EX-L, EX-L (7P)', '255 / 60 R18', '18 in', 'Compact', [3, 4]],
                                  ['TrailSport', '265 / 60 R18 (Rugged Terrain)', '18 in', 'Full-size', [3, 4]]]}},
              {'id': 'manual',
               'h': "Sizes and pressures in the 2023 to 2026 owner's manuals",
               'table': {'head': ['Item', 'Size', 'Pressure'],
                         'rows': [['Regular tires', '255/60R18 108H, 265/60R18 110T, 255/50R20 105H', '35 psi (240 kPa)', [5, 6, 7, 8]],
                                  ['Compact spare', 'T155/85D18 115M', '60 psi (420 kPa)', [5, 6, 7, 8]],
                                  ['Full-size spare', '265/60R18 110T', '35 psi (240 kPa)', [5, 6, 7, 8]],
                                  ['Regular wheels', '18 x 8J or 20 x 8J', 'Not applicable', [5, 6, 7, 8]],
                                  ['Compact spare wheel', '18 x 4T', 'Not applicable', [5, 6, 7, 8]],
                                  ['Full-size spare wheel', '18 x 8J', 'Not applicable', [5, 6, 7, 8]]]},
               'notes': ["The specifications page of Honda's online owner's manual prints the same sizes and pressures for 2023, 2024, 2025 and 2026.",
                         'The manuals mark both spares as not available on all models.']}],
 'check': ["Read the tire information label on the driver's doorjamb: it names the original size and pressure for your vehicle.",
           'Compare it with the size on your tire sidewall; a previous owner may have changed it.',
           'Keep the load index and speed symbol at or above the original when you replace tires.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'floor-mats', 'running-boards'],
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
