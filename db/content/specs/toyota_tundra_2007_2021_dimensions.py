"""Generation spec page: 2007-2021 Toyota Tundra exterior dimensions. Covers model year 2021; figures copied from Toyota's 2021 brochure specification table."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2021 Toyota Tundra Dimensions: Length, Width, Height'
SEO_TITLE = '2021 Toyota Tundra Dimensions: Length, Width, Height'
META = "2021 Toyota Tundra dimensions from Toyota's own table: 228.9 or 247.8 in long, 79.9 in wide, 75.8 to 77.2 in tall, 145.7 or 164.6 in wheelbase."

FAQ = [('How long is a 2021 Toyota Tundra?',
  "228.9 in as a Double Cab with the standard bed or a CrewMax with the short bed, and 247.8 in as a Double Cab with the long bed, by Toyota's table."),
 ('How wide is a 2021 Toyota Tundra?', "79.9 in, for every cab and grade in Toyota's table."),
 ('How tall is a 2021 Toyota Tundra?', "From 75.8 in (4x2 CrewMax) to 77.2 in (TRD Pro), by Toyota's table."),
 ('What is the wheelbase of the 2021 Tundra?', '145.7 in, or 164.6 in for the Double Cab with the long bed.')]

PAGE = {'gen_label': '2021',
 'answer': "The 2021 Toyota Tundra is 228.9 in long (247.8 in as a long-bed Double Cab), 79.9 in wide and 75.8 to 77.2 in tall, by Toyota's specification "
           'table. The wheelbase is 145.7 in, or 164.6 in with the long bed.',
 'covers': 'Model year 2021',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet. Width with mirrors is not printed in Toyota's table.",
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra overall height and width',
               'intro': 'Figures are in inches, copied cell by cell. Toyota labels the height row 4x2/4x4: the figure before the slash is 4x2, the one after '
                        'is 4x4. A dash means Toyota lists no figure.',
               'table': {'head': ['Cab', 'Grade', 'Overall height (4x2/4x4)', 'Overall width'],
                         'rows': [['Double Cab', 'SR', '76.0/76.4', '79.9', 1],
                                  ['Double Cab', 'SR5', '76.0/76.4', '79.9', 1],
                                  ['Double Cab', 'Limited', '76.0/76.2', '79.9', 1],
                                  ['Double Cab', 'TRD Pro', '—/77.2', '79.9', 1],
                                  ['CrewMax', 'SR5', '75.8/76.2', '79.9', 1],
                                  ['CrewMax', 'Limited', '75.8/76.2', '79.9', 1],
                                  ['CrewMax', 'Platinum', '75.8/76.2', '79.9', 1],
                                  ['CrewMax', '1794 Edition', '75.8/76.2', '79.9', 1],
                                  ['CrewMax', 'TRD Pro', '—/77.2', '79.9', 1]]},
               'notes': ["The table's column title reads 1974 Edition; the rest of the brochure names the grade 1794 Edition."]},
              {'id': 'y2021l',
               'h': '2021 Tundra overall length and wheelbase',
               'intro': 'Toyota prints one length and one wheelbase per bed, the same in every grade cell of the row.',
               'table': {'head': ['Bed', 'Overall length', 'Wheelbase'],
                         'rows': [['Standard Bed (Double Cab)', '228.9 in', '145.7 in', 1],
                                  ['Long Bed (Double Cab)', '247.8 in', '164.6 in', 1],
                                  ['Short Bed (CrewMax)', '228.9 in', '145.7 in', 1]]},
               'notes': ['Toyota prints the Standard Bed row with four cells and the Short Bed row with five. They are matched here to the four Double Cab and '
                         "five CrewMax grade columns of the same table, in the table's own order."]}],
 'check': ['Measure your garage door opening and depth against the figures for your cab and bed, and allow for a hitch, bed rack or roof load.',
           'Overall height changes with tires, suspension and anything carried on the roof or a bed rack.',
           "The dimensions section of your owner's manual gives the figures for your own truck.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['tonneau-covers', 'bed-racks', 'running-boards'],
 'sources': [('Toyota, 2021 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
