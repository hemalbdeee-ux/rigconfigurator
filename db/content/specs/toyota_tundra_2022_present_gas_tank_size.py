"""Generation spec page: 2022-present Toyota Tundra fuel tank size. Covers 2023, 2024 and 2026; 2023 and 2024 tank sizes copied from Toyota's brochure tables (grade columns could not be mapped, so no grade is named), 2026 from Toyota's release."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2023–2026 Toyota Tundra Gas Tank Size: 22.5 or 32.2 Gallons'
SEO_TITLE = '2023–2026 Toyota Tundra Gas Tank Size: 22.5 or 32.2 Gal'
META = "Toyota Tundra fuel tank size from Toyota's own documents: 22.5 or 32.2 gallons for 2023 and 2024, and 32.2 gallons on every 2026 model."

FAQ = [('How big is the gas tank on a 2024 Toyota Tundra?', "Toyota's 2024 table lists two tanks: 22.5 gallons and 32.2 gallons."),
 ('How big is the gas tank on a 2026 Toyota Tundra?',
  "32.2 gallons. Toyota's 2026 release says all Tundra models get the 32.2-gallon tank and that the smaller tank option is eliminated."),
 ('Which 2023 and 2024 grades have the 32.2-gallon tank?',
  'Toyota marks the 22.5-gallon tank standard in two grade columns and the 32.2-gallon tank available in one and standard in five. Which columns those are '
  'could not be read with certainty, so this page does not assign tanks to grades.'),
 ('How do I know which tank my Tundra has?', "The fuel tank capacity is in the specifications section of your owner's manual.")]

PAGE = {'gen_label': '2023–2026',
 'answer': "The 2023 and 2024 Toyota Tundra has either a 22.5-gallon or a 32.2-gallon fuel tank, by Toyota's specification tables. For 2026 Toyota states that "
           'all Tundra models have the 32.2-gallon tank.',
 'covers': 'Model years 2023, 2024 and 2026',
 'not_covered': '2022 and 2025: the Toyota documents read for those years print no fuel tank figure. Which 2023 or 2024 grade has which tank: the marks in '
                "Toyota's fuel tank rows could not be matched to grade columns with certainty.",
 'years': {'2026': 'y2026', '2024': 'tanks', '2023': 'tanks'},
 'sections': [{'id': 'y2026',
               'h': '2026 Tundra fuel tank size',
               'table': {'head': ['Fuel tank', 'What Toyota states'], 'rows': [['32.2 gal', 'All Tundra models; the smaller tank option is eliminated', 3]]}},
              {'id': 'tanks',
               'h': '2023 and 2024 Tundra fuel tank sizes',
               'intro': "Toyota's 2023 and 2024 brochure tables print the same two tanks with the same marks.",
               'table': {'head': ['Fuel tank', 'How Toyota marks it'],
                         'rows': [['22.5 gal', 'Standard in two grade columns', [1, 2]],
                                  ['32.2 gal', 'Available in one grade column, standard in five', [1, 2]]]},
               'notes': ["Toyota's grade columns are SR, SR5, Limited, Platinum, 1794 Edition, TRD Pro and Capstone. The marks are counted as printed, but "
                         'their column positions could not be read with certainty, so no grade is named.']}],
 'check': ["The specifications section of your owner's manual gives the fuel tank capacity for your own truck.",
           "The fuel type and minimum octane are printed inside the fuel filler door and in the owner's manual.",
           'Range depends on load, speed and towing: a trailer cuts it sharply.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf'),
             ('Toyota Newsroom, 2026 Toyota Tundra: A Bold New Chapter in Full-Size Pickup Excellence (22 Jul 2025)',
              'https://pressroom.toyota.com/2026-toyota-tundra-a-bold-new-chapter-in-full-size-pickup-excellence/')],
 'reviewed': '2026-12-09'}
