"""Generation spec page: 2022-present Toyota Tundra ground clearance. Covers 2023 and 2024; figures copied from Toyota's 2023 and 2024 brochure specification tables, which print the same figures."""
KIND = "generation"
GEN = '2022-present'
KEY = ('toyota', 'tundra', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', 'Tundra', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2023–2024 Toyota Tundra Ground Clearance: 9.3 in Gas, 8.5 in Hybrid'
SEO_TITLE = '2023–2024 Toyota Tundra Ground Clearance: 9.3 or 8.5 in'
META = "2023 and 2024 Toyota Tundra ground clearance from Toyota's own tables: 9.3 in for gas trucks, 8.5 in for hybrids, plus approach and departure angles."

FAQ = [('What is the ground clearance of a 2024 Toyota Tundra?',
  "Toyota's 2024 table lists a minimum ground clearance of 9.3 in for gas trucks and 8.5 in for hybrid trucks."),
 ('Is the 2023 Tundra ground clearance the same?', "Yes. Toyota's 2023 table prints the same 9.3 in gas and 8.5 in hybrid figures."),
 ("What are the Tundra's approach and departure angles?",
  "Toyota's 2023 and 2024 tables print 21.0/24.0 for approach/departure, and 26.2/24.2 for the TRD Pro."),
 ('Does this page cover 2022, 2025 and 2026 trucks?', 'No. The Toyota documents read for those years print no ground clearance figure.')]

PAGE = {'gen_label': '2023–2024',
 'answer': "The 2023 and 2024 Toyota Tundra has a minimum ground clearance of 9.3 in as a gas truck and 8.5 in as a hybrid, by Toyota's specification tables. "
           'Toyota prints approach/departure angles of 21.0/24.0, and 26.2/24.2 for the TRD Pro.',
 'covers': 'Model years 2023 and 2024',
 'not_covered': "2022, 2025 and 2026: the Toyota documents read for those years print no ground clearance figure. Toyota's tables give no ground clearance by "
                'grade and no breakover angle.',
 'years': {'2024': 'gc', '2023': 'gc'},
 'sections': [{'id': 'gc',
               'h': '2023 and 2024 Tundra minimum ground clearance and angles',
               'intro': "Toyota's 2023 and 2024 brochure tables print the same figures, so one table serves both model years.",
               'table': {'head': ['Measurement', 'Figure', 'Applies to'],
                         'rows': [['Minimum ground clearance, gas', '9.3 in', 'All four cab and bed combinations', [1, 2]],
                                  ['Minimum ground clearance, hybrid', '8.5 in', 'Hybrid trucks', [1, 2]],
                                  ['Approach/departure angle', '21.0/24.0', 'All four cab and bed combinations', [1, 2]],
                                  ['Approach/departure angle', '26.2/24.2', 'TRD Pro', [1, 2]]]},
               'notes': ['Toyota prints the angles as a pair of numbers under an off-highway heading.']}],
 'check': ['Check whether your truck is a gas i-FORCE or a hybrid i-FORCE MAX: Toyota prints a different figure for each.',
           'Tire size, a lift kit, running boards and load all change the clearance of your own truck, so measure it before a trail that needs every inch.',
           'Measure under the lowest point between the axles with the truck on level ground.'],
 'related': ['lift-kits', 'running-boards', 'hitches'],
 'sources': [('Toyota, 2023 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tundra_ebrochure.pdf'),
             ('Toyota, 2024 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-09'}
