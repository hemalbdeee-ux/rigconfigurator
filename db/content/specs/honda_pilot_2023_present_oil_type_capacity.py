"""Generation spec page: 2023-present Honda Pilot oil type and capacity. Covers 2023 to 2026; figures copied from the specifications page of Honda's online owner's manual for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Oil type and capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-17'

TITLE = '2023–2026 Honda Pilot Oil Type and Capacity'
SEO_TITLE = '2023–2026 Honda Pilot Oil Type and Capacity: 0W-20, 5.8 qt'
META = "2023 to 2026 Honda Pilot oil from Honda's owner's manuals: 0W-20, 5.8 US qt (5.5 L) with a filter change or 5.5 US qt (5.2 L) without, in every model year."

FAQ = [('What oil does a 2023 to 2026 Honda Pilot take?',
  "0W-20. Honda's owner's manual for each year recommends Honda Genuine Motor Oil 0W-20 or an API service SN or higher grade 0W-20."),
 ('How much oil does it take?',
  '5.8 US quarts (5.5 L) for a change including the filter, or 5.5 US quarts (5.2 L) without the filter, by the manual for each of the four model years.'),
 ('Is the capacity the same in every year?', 'Yes. The 2023, 2024, 2025 and 2026 manuals print the same oil grade and the same two capacities for the 3,471 cm3 engine.'),
 ('How often should the oil be changed?', "This page does not give an interval. Follow the maintenance schedule in your owner's manual."),
 ('How do I check the level after a change?',
  'Use the dipstick with the vehicle on level ground; the capacity figures are fill quantities, and the dipstick is the check.')]

PAGE = {'gen_label': '2023–2026',
 'answer': "A 2023 to 2026 Honda Pilot takes 0W-20 engine oil: 5.8 US quarts (5.5 L) for a change including the filter, or 5.5 US quarts (5.2 L) without, by Honda's "
           "owner's manual for each model year. Honda recommends Honda Genuine Motor Oil 0W-20 or an API service SN or higher grade 0W-20.",
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Oil filter part number, drain bolt torque and oil change interval: not on this page.',
 'years': {'2026': 'oil', '2025': 'oil', '2024': 'oil', '2023': 'oil'},
 'sections': [{'id': 'oil',
               'h': '2023 to 2026 Pilot engine oil',
               'table': {'head': ['Item', "As Honda's manuals print it (2023, 2024, 2025, 2026)"],
                         'rows': [['Recommended oil', 'Honda Genuine Motor Oil 0W-20', [1, 2, 3, 4]],
                                  ['Alternative', 'API service SN or higher grade 0W-20', [1, 2, 3, 4]],
                                  ['Capacity, change', '5.5 US qt (5.2 L)', [1, 2, 3, 4]],
                                  ['Capacity, change including filter', '5.8 US qt (5.5 L)', [1, 2, 3, 4]],
                                  ['Engine displacement', '211.7 cu-in (3,471 cm3)', [1, 2, 3, 4]]]},
               'notes': ["The specifications page of Honda's online owner's manual was read for each of the four model years; all four print the same lines."]}],
 'check': ["Confirm the grade in your owner's manual before buying oil.",
           'After filling, run the engine briefly, wait a few minutes and read the dipstick on level ground.',
           "Follow the maintenance schedule in your owner's manual for the change interval.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['floor-mats', 'seat-covers', 'dash-cams'],
 'sources': [("Honda, Pilot 2026 online owner's manual (00X31-T90-6300), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902626iom/enu/details/131293047-16992.html'),
             ("Honda, Pilot 2025 online owner's manual (00X31-T90-6211), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902525iom/enu/details/131247047-16992.html'),
             ("Honda, Pilot 2024 online owner's manual (00X31-T90-6101), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/OM/AH/AT902424IOM/enu/details/131247047-16992.html'),
             ("Honda, Pilot 2023 online owner's manual (00X31-T90-6011), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902323iom/enu/details/131247047-16992.html')],
 'reviewed': '2026-12-13'}
