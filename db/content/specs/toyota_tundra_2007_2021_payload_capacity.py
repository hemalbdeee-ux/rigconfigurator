"""Generation spec page: 2007-2021 Toyota Tundra payload capacity. Covers model year 2021; figures copied from Toyota's 2021 brochure specification table."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2021 Toyota Tundra Payload Capacity'
SEO_TITLE = '2021 Toyota Tundra Payload Capacity by Cab and Grade'
META = "2021 Toyota Tundra payload from Toyota's own table: 1,520 to 1,730 lb with the 5.7L V8, depending on cab, bed, grade and drivetrain."

FAQ = [('What is the payload capacity of a 2021 Toyota Tundra?',
  "Between 1,520 and 1,730 lb in Toyota's 2021 table. The 1,730 lb figure is for the 4x2 Double Cab SR and SR5 with the standard bed; the 1,520 lb figure is "
  'for the 4x4 CrewMax Limited.'),
 ('What is the payload of a 2021 Tundra TRD Pro?', '1,630 lb as a Double Cab and 1,560 lb as a CrewMax, both 4x4.'),
 ('What is the GVWR of a 2021 Tundra Double Cab?',
  "6,900 lb (4x2) or 7,100 lb (4x4) with the standard bed, and 7,000 lb or 7,200 lb with the long bed. Toyota's table prints no GVWR row for the CrewMax short "
  'bed.'),
 ('Is the brochure payload the limit for my truck?',
  "No. Toyota's footnote says the figure is GVWR minus curb weight and is for comparison only. The limit for your truck is on the Tire and Loading Information "
  "label on the driver's door jamb.")]

PAGE = {'gen_label': '2021',
 'answer': "A 2021 Toyota Tundra carries a maximum payload of 1,520 to 1,730 lb, depending on cab, bed, grade and drivetrain, by Toyota's specification table. "
           'The highest figure is for the 4x2 Double Cab SR and SR5 with the standard bed.',
 'covers': 'Model year 2021',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet.",
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra maximum payload',
               'intro': 'Figures are copied cell by cell. Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash '
                        'means Toyota lists no figure. Figures are in pounds, for the 5.7L V8.',
               'table': {'head': ['Cab', 'Grade', 'Bed', 'Maximum payload (4x2/4x4)'],
                         'rows': [['Double Cab', 'SR', 'Standard Bed', '1,730/1,630', 1],
                                  ['Double Cab', 'SR5', 'Standard Bed', '1,730/1,630', 1],
                                  ['Double Cab', 'Limited', 'Standard Bed', '1,660/1,570', 1],
                                  ['Double Cab', 'TRD Pro', 'Standard Bed', '—/1,630', 1],
                                  ['Double Cab', 'Not named (see note)', 'Long Bed', '1,700/1,600', 1],
                                  ['CrewMax', 'SR5', 'Short Bed', '1,660/1,560', 1],
                                  ['CrewMax', 'Limited', 'Short Bed', '1,620/1,520', 1],
                                  ['CrewMax', 'Platinum', 'Short Bed', '1,620/1,530', 1],
                                  ['CrewMax', '1794 Edition', 'Short Bed', '1,620/1,530', 1],
                                  ['CrewMax', 'TRD Pro', 'Short Bed', '—/1,560', 1]]},
               'notes': ["Toyota's footnote: payload is the calculation of GVWR minus curb weight and should be used for comparison purposes only.",
                         'Toyota prints the Standard Bed row with four cells and the Short Bed row with five. They are matched here to the four Double Cab and '
                         "five CrewMax grade columns of the same table, in the table's own order.",
                         'Toyota prints the long-bed row with two cells holding the same figure; the Double Cab grades they belong to could not be matched '
                         'with certainty, so no grade is named.',
                         "The table's column title reads 1974 Edition; the rest of the brochure names the grade 1794 Edition."]}],
 'check': ["Read the yellow Tire and Loading Information label on the driver's door jamb. It gives the combined weight of occupants and cargo your truck "
           'should never exceed.',
           "Subtract passengers, a bed rack, a tonneau cover and the trailer's tongue weight from that figure before you load the bed.",
           'Options and accessories added to the truck reduce the payload left for cargo.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['bed-racks', 'tonneau-covers', 'hitches'],
 'sources': [('Toyota, 2021 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
