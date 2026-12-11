"""Generation spec page: 2024-present Toyota Tacoma bed dimensions. Covers model year 2024; figures copied from Toyota's 2024 brochure specification table."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024 Toyota Tacoma Bed Dimensions'
SEO_TITLE = '2024 Toyota Tacoma Bed Dimensions (5-ft and 6-ft Bed)'
META = "2024 Toyota Tacoma bed size from Toyota's own table: 60.3 in or 73.5 in long inside, 44.7 in between the wheelwells, 20.2 or 21.2 in deep."

FAQ = [('How long is the bed of a 2024 Toyota Tacoma?', "Toyota's 2024 table lists an inside bed length of 60.3 in for the 5-ft bed and 73.5 in for the 6-ft bed."),
 ('How wide is the 2024 Tacoma bed between the wheelwells?',
  "44.7 in, for every cab and grade in Toyota's table. The bed is 53 in wide at the tailgate and 56.4 in at the accessory rail."),
 ('How deep is the 2024 Tacoma bed?', "20.2 in on 4x2 trucks and 21.2 in on 4x4 trucks, by Toyota's table."),
 ('Which grades have only the 5-ft bed?',
  "Toyota's table prints only the 5-ft bed length for the Limited and the TRD Pro, and only the 6-ft bed length for the TRD PreRunner.")]

PAGE = {'gen_label': '2024',
 'answer': "The 2024 Toyota Tacoma bed is 60.3 in long inside as a 5-ft bed and 73.5 in as a 6-ft bed, by Toyota's specification table. It is 44.7 in wide "
           'between the wheelwells and 20.2 in (4x2) or 21.2 in (4x4) deep.',
 'covers': 'Model year 2024',
 'not_covered': "2025 and 2026: Toyota's specification tables for these years are not on this page yet.",
 'years': {'2024': 'y2024'},
 'sections': [{'id': 'y2024',
               'h': '2024 Tacoma bed length and depth',
               'intro': 'Figures are in inches, copied cell by cell. In the length column the figure before the slash is the 5-ft bed and the one after is the '
                        '6-ft bed. In the depth column the figure before the slash is 4x2 and the one after is 4x4. A dash means Toyota lists no figure.',
               'table': {'head': ['Cab', 'Grade', 'Inside bed length (5-ft/6-ft bed)', 'Inside bed depth (4x2/4x4)'],
                         'rows': [['XtraCab', 'SR', '60.3/73.5', '20.2/21.2', 1],
                                  ['XtraCab', 'SR5', '60.3/73.5', '20.2/21.2', 1],
                                  ['XtraCab', 'TRD PreRunner', '—/73.5', '20.2/—', 1],
                                  ['Double Cab', 'SR', '60.3/73.5', '20.2/21.2', 1],
                                  ['Double Cab', 'SR5', '60.3/73.5', '20.2/21.2', 1],
                                  ['Double Cab', 'TRD Sport', '60.3/73.5', '20.2/21.2', 1],
                                  ['Double Cab', 'TRD Off-Road', '60.3/73.5', '—/21.2', 1],
                                  ['Double Cab', 'Limited', '60.3/—', '—/21.2', 1],
                                  ['Double Cab', 'Trailhunter', '60.3/73.5', '—/21.2', 1],
                                  ['Double Cab', 'TRD Pro', '60.3/—', '—/21.2', 1]]}},
              {'id': 'y2024w',
               'h': '2024 Tacoma bed width',
               'intro': 'Toyota prints the same three inside widths for every cab and grade.',
               'table': {'head': ['Inside bed width', 'Figure'],
                         'rows': [['At tailgate', '53 in', 1], ['At accessory rail', '56.4 in', 1], ['Between wheelwells', '44.7 in', 1]]}}],
 'check': ['Measure your own bed along the floor from the bulkhead to the closed tailgate before ordering a tonneau cover or bed rack: accessories are sold by '
           'bed length.',
           'A bed liner, bed mat or rail system changes the usable inside width and depth.',
           'Order by cab and bed length as printed on your window sticker, not by the nominal 5-ft or 6-ft name alone.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['tonneau-covers', 'bed-racks'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
