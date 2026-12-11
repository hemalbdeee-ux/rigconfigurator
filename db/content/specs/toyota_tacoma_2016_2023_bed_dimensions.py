"""Generation spec page: 2016-2023 Toyota Tacoma bed dimensions. Covers 2021 and 2023, which print the same figures in Toyota's brochure specification tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2021 and 2023 Toyota Tacoma Bed Size'
SEO_TITLE = "2021 & 2023 Toyota Tacoma Bed Size (Toyota's Figures)"
META = "2021 and 2023 Toyota Tacoma bed size from Toyota's own tables: 73.7 in long on the Access Cab, 60.5 or 73.7 in on the Double Cab."

FAQ = [('How long is the bed on a 2023 Toyota Tacoma?',
  '73.7 inches on the Access Cab. The Double Cab has a 60.5-inch bed, or the 73.7-inch long bed on the SR5, TRD Sport and TRD Off-Road.'),
 ('Is the 2021 Tacoma bed the same size?', "Yes. Toyota's 2021 and 2023 tables print the same bed length, height and width."),
 ('How wide and deep is the Tacoma bed?', "Toyota's tables print a bed width of 41.5 inches and a bed height of 19.1 inches for every cab and grade."),
 ('Which Tacomas come with the long bed?',
  "In Toyota's tables the longer wheelbase and overall length are printed for the Double Cab SR5, TRD Sport and TRD Off-Road.")]

PAGE = {'gen_label': '2021 and 2023',
 'answer': 'The 2021 and 2023 Toyota Tacoma Access Cab has a 73.7-inch bed. The Double Cab has a 60.5-inch bed, or a 73.7-inch long bed on the SR5, TRD Sport '
           'and TRD Off-Road. Toyota prints a bed width of 41.5 inches and a bed height of 19.1 inches.',
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet.",
 'years': {'2023': 'bed', '2021': 'bed'},
 'sections': [{'id': 'bed',
               'h': '2021 and 2023 Tacoma bed dimensions',
               'intro': "Toyota's 2021 and 2023 tables print the same bed figures, so the two years share one table.",
               'table': {'head': ['Measurement, as Toyota labels it', 'Figure'],
                         'rows': [['Bed length, Access Cab (standard bed)', '73.7 in', [1, 2]],
                                  ['Bed length, Double Cab (standard bed)', '60.5 in', [1, 2]],
                                  ['Bed length, Double Cab long bed (SR5, TRD Sport, TRD Off-Road)', '73.7 in', [1, 2]],
                                  ['Bed height', '19.1 in', [1, 2]],
                                  ['Bed width', '41.5 in', [1, 2]]]},
               'notes': ["Toyota's bed-length row also prints a long-bed figure in the Double Cab SR column, but its wheelbase and overall-length rows print "
                         'no long bed for that grade, so the SR is not listed with the long bed here.',
                         "Toyota's table does not say where the 41.5-inch width is measured. The 2023 Trail Special Edition is printed with the 60.5-inch bed "
                         'only.']}],
 'check': ['Measure the bed floor from the bulkhead to the inside of the closed tailgate before ordering a tonneau cover or bed rack.',
           'Covers and racks are sold by bed length: match the 60.5-inch or 73.7-inch figure, not the cab name alone.',
           'A bed liner or deck-rail accessory changes the usable inside size; measure with it in place.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['tonneau-covers', 'bed-racks', 'floor-mats']}
