"""Generation spec page: 2007-2021 Toyota Tundra towing capacity. Covers model year 2021; figures copied from Toyota's 2021 brochure specification table."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2021 Toyota Tundra Towing Capacity'
SEO_TITLE = '2021 Toyota Tundra Towing Capacity by Cab and Grade'
META = "2021 Toyota Tundra towing capacity from Toyota's own table: 8,800 to 10,200 lb with the 5.7L V8, depending on cab, bed, grade and drivetrain."

FAQ = [('What is the towing capacity of a 2021 Toyota Tundra?',
  "Between 8,800 and 10,200 lb in Toyota's 2021 table. The 10,200 lb figure is for the 4x2 Double Cab SR and SR5 with the standard bed."),
 ('How much can a 2021 Tundra CrewMax tow?', "From 8,800 lb (4x4 Limited, Platinum and 1794 Edition) to 10,100 lb (4x2 SR5), by Toyota's table."),
 ('How much can a 2021 Tundra TRD Pro tow?', '9,900 lb as a Double Cab and 9,200 lb as a CrewMax. Toyota lists the TRD Pro as 4x4 only.'),
 ('Does the 2021 Tundra need a tow package for these figures?',
  "Toyota's table marks the 5.7L V8 Tow Package standard on every grade. It includes the towing receiver hitch, 4.30 axle ratio, TOW/HAUL mode switch, trailer "
  'brake controller, heavy-duty battery, 170-amp alternator and 4-/7-pin connector.'),
 ('Is this the limit for my truck?',
  "It is the figure Toyota published for that cab, bed and grade. The limit for your truck is in its owner's manual and on its door-jamb labels.")]

PAGE = {'gen_label': '2021',
 'answer': "A 2021 Toyota Tundra tows 8,800 to 10,200 lb with the 5.7L V8, depending on cab, bed, grade and drivetrain, by Toyota's specification table. The "
           'highest figure, 10,200 lb, is for the 4x2 Double Cab SR and SR5 with the standard bed.',
 'covers': 'Model year 2021',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet.",
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra maximum towing',
               'intro': 'Figures are copied cell by cell. Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash '
                        'means Toyota lists no figure. Figures are in pounds, for the 5.7L V8.',
               'table': {'head': ['Cab', 'Grade', 'Bed', 'Maximum towing (4x2/4x4)'],
                         'rows': [['Double Cab', 'SR', 'Standard Bed', '10,200/9,900', 1],
                                  ['Double Cab', 'SR5', 'Standard Bed', '10,200/9,900', 1],
                                  ['Double Cab', 'Limited', 'Standard Bed', '10,100/9,100', 1],
                                  ['Double Cab', 'TRD Pro', 'Standard Bed', '—/9,900', 1],
                                  ['Double Cab', 'Not named (see note)', 'Long Bed', '10,100/9,800', 1],
                                  ['CrewMax', 'SR5', 'Short Bed', '10,100/9,800', 1],
                                  ['CrewMax', 'Limited', 'Short Bed', '9,400/8,800', 1],
                                  ['CrewMax', 'Platinum', 'Short Bed', '9,400/8,800', 1],
                                  ['CrewMax', '1794 Edition', 'Short Bed', '9,400/8,800', 1],
                                  ['CrewMax', 'TRD Pro', 'Short Bed', '—/9,200', 1]]},
               'notes': ['Toyota marks the 5.7L V8 Tow Package standard on every grade in this table.',
                         'Toyota prints the Standard Bed row with four cells and the Short Bed row with five. They are matched here to the four Double Cab and '
                         "five CrewMax grade columns of the same table, in the table's own order.",
                         'Toyota prints the long-bed row with two cells holding the same figure; the Double Cab grades they belong to could not be matched '
                         'with certainty, so no grade is named.',
                         "The table's column title reads 1974 Edition; the rest of the brochure names the grade 1794 Edition."]}],
 'check': ['Find your cab, bed and grade in the table, then your drivetrain.',
           "Read the labels on the driver's door jamb and the towing section of your owner's manual for the limits of your own truck.",
           "Check the tongue weight limit in the manual before choosing a hitch or ball mount: Toyota's brochure table does not print it.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks', 'tonneau-covers'],
 'sources': [('Toyota, 2021 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
