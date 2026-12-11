"""Generation spec page: 2024-present Toyota Tacoma engine oil capacity. Covers model year 2024; figures copied from Toyota's 2024 brochure specification table. The table does not print the oil grade."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Oil capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024 Toyota Tacoma Oil Capacity: 5.6 Quarts'
SEO_TITLE = '2024 Toyota Tacoma Oil Capacity: 5.6 Quarts'
META = "2024 Toyota Tacoma engine oil capacity from Toyota's own table: 5.6 quarts with filter for the i-FORCE 2.4L and the i-FORCE MAX hybrid."

FAQ = [('How much oil does a 2024 Toyota Tacoma take?', "5.6 quarts with the filter, for every cab and grade in Toyota's 2024 specification table."),
 ('Does the 2024 Tacoma hybrid take a different amount?', 'No. Toyota prints 5.6 quarts with filter for both the i-FORCE 2.4L and the i-FORCE MAX 2.4L.'),
 ('What type of oil does the 2024 Tacoma use?',
  "Toyota's brochure gives capacity only. The oil grade and specification are in the maintenance data section of the owner's manual."),
 ('Is the capacity the same for 2025 and 2026?', "This page does not say. Toyota's 2025 and 2026 releases print no oil capacity.")]

PAGE = {'gen_label': '2024',
 'answer': "The 2024 Toyota Tacoma takes 5.6 quarts of engine oil with the filter, by Toyota's specification table. The figure is the same for the i-FORCE "
           '2.4L and the i-FORCE MAX hybrid. The table does not print the oil grade.',
 'covers': 'Model year 2024 (capacity only)',
 'not_covered': "The oil grade (viscosity and specification) for any year, and capacities for 2025 and 2026: Toyota's 2024 brochure prints capacity only, and "
                'the 2025 and 2026 releases print neither.',
 'years': {'2024': 'y2024'},
 'sections': [{'id': 'y2024',
               'h': '2024 Tacoma engine oil capacity',
               'intro': "Toyota's row is labelled engine oil capacity, quarts with filter, with a figure for each powertrain a grade comes with. A dash means "
                        'the grade is not listed with that powertrain.',
               'table': {'head': ['Cab', 'Grade', 'i-FORCE 2.4L', 'i-FORCE MAX 2.4L'],
                         'rows': [['XtraCab', 'SR', '5.6 qt', '—', 1],
                                  ['XtraCab', 'SR5', '5.6 qt', '—', 1],
                                  ['XtraCab', 'TRD PreRunner', '5.6 qt', '—', 1],
                                  ['Double Cab', 'SR', '5.6 qt', '—', 1],
                                  ['Double Cab', 'SR5', '5.6 qt', '—', 1],
                                  ['Double Cab', 'TRD Sport', '5.6 qt', '5.6 qt', 1],
                                  ['Double Cab', 'TRD Off-Road', '5.6 qt', '5.6 qt', 1],
                                  ['Double Cab', 'Limited', '5.6 qt', '5.6 qt', 1],
                                  ['Double Cab', 'Trailhunter', '—', '5.6 qt', 1],
                                  ['Double Cab', 'TRD Pro', '—', '5.6 qt', 1]]}}],
 'check': ["Look up the oil grade and specification in the maintenance data section of your owner's manual before you buy oil.",
           'After an oil change, fill short of the listed capacity, run the engine briefly, wait, then top up to the upper mark on the dipstick.',
           'Do not carry this figure back to a 2023 or earlier Tacoma: those trucks have different engines.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['floor-mats', 'seat-covers'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
