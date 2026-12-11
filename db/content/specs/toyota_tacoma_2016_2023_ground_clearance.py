"""Generation spec page: 2016-2023 Toyota Tacoma ground clearance. Covers 2021 and 2023, which print the same figure in Toyota's brochure specification tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2021 and 2023 Toyota Tacoma Ground Clearance'
SEO_TITLE = '2021 & 2023 Toyota Tacoma Ground Clearance'
META = "2021 and 2023 Toyota Tacoma ground clearance from Toyota's own tables: 9.4 inches for every cab and grade, TRD Pro included."

FAQ = [('What is the ground clearance of a 2023 Toyota Tacoma?', "9.4 inches for every cab and grade in Toyota's 2023 table."),
 ('What is the ground clearance of a 2021 Toyota Tacoma?', "9.4 inches for every cab and grade in Toyota's 2021 table."),
 ('Does the TRD Pro sit higher?',
  'Toyota prints the same 9.4-inch ground clearance for the TRD Pro. Its overall height is printed as 71.6 inches against 70.6 inches for the other grades.'),
 ('Does 4x4 change the figure?', "Toyota's tables print one ground clearance per grade and do not split it by drivetrain.")]

PAGE = {'gen_label': '2021 and 2023',
 'answer': "The 2021 and 2023 Toyota Tacoma has 9.4 inches of ground clearance in every cab and grade, by Toyota's specification table for each year. The TRD "
           'Pro is printed with the same figure.',
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet. Approach, departure and breakover angles are left out: the "
                'angle rows could not be matched to grades with certainty in both years.',
 'years': {'2023': 'gc', '2021': 'gc'},
 'sections': [{'id': 'gc',
               'h': '2021 and 2023 Tacoma ground clearance',
               'intro': "Toyota's 2021 and 2023 tables print the same figure in every column, so the two years share one table.",
               'table': {'head': ['Version', 'Ground clearance'],
                         'rows': [['Access Cab: SR, SR5, TRD Sport, TRD Off-Road', '9.4 in', [1, 2]],
                                  ['Double Cab: SR, SR5, TRD Sport, TRD Off-Road, Limited, TRD Pro', '9.4 in', [1, 2]],
                                  ['Double Cab Trail Special Edition (2023)', '9.4 in', 2]]}}],
 'check': ['Ground clearance is measured on an unloaded truck with the original tires; cargo, passengers and a trailer on the hitch lower it.',
           'Different tires, a lift kit or worn springs change the figure; measure from the lowest point under your own truck to level ground.',
           'Running boards and hitch-mounted accessories can sit lower than the figure Toyota prints.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['lift-kits', 'running-boards', 'led-light-bars']}
