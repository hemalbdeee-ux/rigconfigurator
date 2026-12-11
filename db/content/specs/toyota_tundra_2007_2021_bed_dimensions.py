"""Generation spec page: 2007-2021 Toyota Tundra bed dimensions. Covers model year 2021; figures copied from Toyota's 2021 brochure specification table."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2021 Toyota Tundra Bed Dimensions'
SEO_TITLE = '2021 Toyota Tundra Bed Dimensions (All Three Beds)'
META = "2021 Toyota Tundra bed size from Toyota's own table: 66.7, 78.7 or 97.6 in long inside, 50.0 in between the wheelwells and 22.2 in deep."

FAQ = [('How long is the bed of a 2021 Toyota Tundra?',
  "Toyota's 2021 table lists an inside bed length of 66.7 in for the short bed, 78.7 in for the standard bed and 97.6 in for the long bed."),
 ('How long is the bed on a 2021 Tundra CrewMax?', '66.7 in inside. Toyota lists the short bed for every CrewMax grade.'),
 ('How wide is the 2021 Tundra bed between the wheelwells?', "50.0 in, for every cab and grade in Toyota's table. The bed is 66.4 in wide at the tailgate."),
 ('How deep is the 2021 Tundra bed?', "22.2 in, for every cab and grade in Toyota's table.")]

PAGE = {'gen_label': '2021',
 'answer': "The 2021 Toyota Tundra bed is 66.7 in long inside as the short bed, 78.7 in as the standard bed and 97.6 in as the long bed, by Toyota's "
           'specification table. Every bed is 50.0 in wide between the wheelwells and 22.2 in deep.',
 'covers': 'Model year 2021',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet.",
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra inside bed length',
               'table': {'head': ['Cab', 'Grade', 'Bed', 'Inside bed length'],
                         'rows': [['Double Cab', 'SR', 'Standard Bed', '78.7 in', 1],
                                  ['Double Cab', 'SR5', 'Standard Bed', '78.7 in', 1],
                                  ['Double Cab', 'Limited', 'Standard Bed', '78.7 in', 1],
                                  ['Double Cab', 'TRD Pro', 'Standard Bed', '78.7 in', 1],
                                  ['Double Cab', 'Not named (see note)', 'Long Bed', '97.6 in', 1],
                                  ['CrewMax', 'SR5', 'Short Bed', '66.7 in', 1],
                                  ['CrewMax', 'Limited', 'Short Bed', '66.7 in', 1],
                                  ['CrewMax', 'Platinum', 'Short Bed', '66.7 in', 1],
                                  ['CrewMax', '1794 Edition', 'Short Bed', '66.7 in', 1],
                                  ['CrewMax', 'TRD Pro', 'Short Bed', '66.7 in', 1]]},
               'notes': ['Toyota prints the Standard Bed row with four cells and the Short Bed row with five. They are matched here to the four Double Cab and '
                         "five CrewMax grade columns of the same table, in the table's own order.",
                         'Toyota prints the long-bed row with two cells holding the same figure; the Double Cab grades they belong to could not be matched '
                         'with certainty, so no grade is named.',
                         "The table's column title reads 1974 Edition; the rest of the brochure names the grade 1794 Edition."]},
              {'id': 'y2021w',
               'h': '2021 Tundra bed width and depth',
               'intro': 'Toyota prints the same figures for every cab and grade.',
               'table': {'head': ['Dimension', 'Figure'],
                         'rows': [['Bed width at tailgate', '66.4 in', 1], ['Bed width between wheelwells', '50.0 in', 1], ['Bed depth', '22.2 in', 1]]}}],
 'check': ['Measure your own bed along the floor from the bulkhead to the closed tailgate before ordering a tonneau cover or bed rack: accessories are sold by '
           'bed length.',
           'A bed liner, bed mat or rail system changes the usable inside width and depth.',
           'Order by cab and bed as printed on your window sticker.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['tonneau-covers', 'bed-racks'],
 'sources': [('Toyota, 2021 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
