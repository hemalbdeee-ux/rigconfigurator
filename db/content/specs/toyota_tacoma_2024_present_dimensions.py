"""Generation spec page: 2024-present Toyota Tacoma exterior dimensions. Covers model year 2024; figures copied from Toyota's 2024 brochure specification table."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024 Toyota Tacoma Dimensions: Length, Width, Height'
SEO_TITLE = '2024 Toyota Tacoma Dimensions: Length, Width, Height'
META = "2024 Toyota Tacoma dimensions from Toyota's own table: 213 or 226.2 in long, 76.9 or 77.9 in wide, 131.9 or 145.1 in wheelbase, by cab and grade."

FAQ = [('How long is a 2024 Toyota Tacoma?',
  '213 in with the first figure Toyota prints and 226.2 in with the second, which Toyota lists for the Double Cab SR5, TRD Sport, TRD Off-Road and '
  'Trailhunter. Toyota labels the pair 5-ft/6-ft bed.'),
 ('How wide is a 2024 Toyota Tacoma?',
  "76.9 in for the SR and SR5, and 77.9 in for the TRD PreRunner, TRD Sport, TRD Off-Road, Limited, Trailhunter and TRD Pro, by Toyota's table."),
 ('How tall is a 2024 Toyota Tacoma?', "From 73.8 in (Double Cab SR and SR5) to 75.8 in (TRD Pro and the upper Trailhunter figure) in Toyota's table."),
 ('What is the wheelbase of the 2024 Tacoma?', '131.9 in, or 145.1 in where Toyota prints a second, 6-ft bed figure.')]

PAGE = {'gen_label': '2024',
 'answer': "The 2024 Toyota Tacoma is 213 in or 226.2 in long, 76.9 in or 77.9 in wide and 73.8 to 75.8 in tall, depending on cab, bed and grade, by Toyota's "
           'specification table. The wheelbase is 131.9 in or 145.1 in.',
 'covers': 'Model year 2024',
 'not_covered': "2025 and 2026: Toyota's specification tables for these years are not on this page yet. Width with mirrors is not printed in Toyota's table.",
 'years': {'2024': 'y2024'},
 'sections': [{'id': 'y2024',
               'h': '2024 Tacoma exterior dimensions',
               'intro': 'Figures are in inches, copied cell by cell. Toyota labels the length and wheelbase rows 5-ft/6-ft bed: where a cell has two figures, '
                        "the first is the 5-ft bed and the second the 6-ft bed. A range in the height column is Toyota's own.",
               'table': {'head': ['Cab', 'Grade', 'Overall length', 'Overall width', 'Overall height', 'Wheelbase'],
                         'rows': [['XtraCab', 'SR', '213', '76.9', '74', '131.9', 1],
                                  ['XtraCab', 'SR5', '213', '76.9', '73.9', '131.9', 1],
                                  ['XtraCab', 'TRD PreRunner', '213', '77.9', '74.6', '131.9', 1],
                                  ['Double Cab', 'SR', '213', '76.9', '73.8', '131.9', 1],
                                  ['Double Cab', 'SR5', '213/226.2', '76.9', '73.8', '131.9/145.1', 1],
                                  ['Double Cab', 'TRD Sport', '213/226.2', '77.9', '74.4-74.7', '131.9/145.1', 1],
                                  ['Double Cab', 'TRD Off-Road', '213/226.2', '77.9', '74.6-75.3', '131.9/145.1', 1],
                                  ['Double Cab', 'Limited', '213', '77.9', 'Left out (see note)', '131.9', 1],
                                  ['Double Cab', 'Trailhunter', '213/226.2', '77.9', '75.5-75.8', '131.9/145.1', 1],
                                  ['Double Cab', 'TRD Pro', '213', '77.9', '75.8', '131.9', 1]]},
               'notes': ['Left out: the height Toyota prints for the Limited is identical to the width printed for the same grade and stands apart from every '
                         'other grade, so it is not repeated here.',
                         'Toyota prints a single length and wheelbase figure for the XtraCab grades.']}],
 'check': ['Measure your garage door opening and depth against the figures for your cab and bed, and allow for a hitch, bed rack or roof load.',
           'Overall height changes with tires, suspension and anything carried on the roof or a bed rack.',
           "The dimensions section of your owner's manual gives the figures for your own truck.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'running-boards'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
