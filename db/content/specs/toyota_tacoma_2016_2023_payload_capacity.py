"""Generation spec page: 2016-2023 Toyota Tacoma payload capacity, model year by model year. Covers 2021 and 2023; figures copied from Toyota's 2021 and 2023 brochure specification tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2021 and 2023 Toyota Tacoma Payload Capacity by Model Year'
SEO_TITLE = '2021 & 2023 Toyota Tacoma Payload Capacity by Year'
META = "2021 and 2023 Toyota Tacoma payload from Toyota's own tables: 1,095 to 1,685 lb depending on cab, grade, engine and drivetrain."

FAQ = [('What is the payload capacity of a 2023 Toyota Tacoma?',
  "Between 1,095 and 1,685 lb in Toyota's 2023 table. The 1,685 lb figure is for the 4x2 Access Cab SR and SR5 with the four-cylinder; the 1,095 lb figure is "
  'for the 4x4 Double Cab Limited.'),
 ('What is the payload capacity of a 2021 Toyota Tacoma?', "The same range, 1,095 to 1,685 lb, in Toyota's 2021 table."),
 ('What is the GVWR of these trucks?', '5,600 lb for every cab and grade in both tables. The 2023 table prints N/A for the Trail Special Edition.'),
 ('Is the brochure payload the limit for my truck?',
  "No. Toyota says the brochure figure is for comparison only. The limit for your truck is on the Tire and Loading Information label on the driver's door "
  'jamb.')]

PAGE = {'gen_label': '2021 and 2023',
 'answer': "A 2021 or 2023 Toyota Tacoma carries a payload of 1,095 to 1,685 lb, depending on cab, grade, engine and drivetrain, by Toyota's specification "
           'table for each year. Every version is listed with a 5,600 lb GVWR.',
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet. Long-bed Double Cab figures for 2021 and 2023 are left out: "
                "Toyota's long-bed row could not be matched to grades with certainty.",
 'years': {'2023': 'y2023', '2021': 'y2021'},
 'sections': [{'id': 'y2023',
               'h': '2023 Tacoma payload capacity',
               'intro': 'Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash means Toyota lists no figure. '
                        'Figures are in pounds.',
               'table': {'head': ['Cab', 'Grade', '4-cyl. A/T (4x2/4x4)', 'V6 A/T (4x2/4x4)', 'V6 M/T (4x2/4x4)'],
                         'rows': [['Access Cab', 'SR', '1685/1445', 'Left out (see note)', '—', 2],
                                  ['Access Cab', 'SR5', '1685/1445', 'Left out (see note)', '—', 2],
                                  ['Access Cab', 'TRD Sport', '—', '1525/1285', '—/1260', 2],
                                  ['Access Cab', 'TRD Off-Road', '—', '—/1285', '—', 2],
                                  ['Double Cab', 'SR', '1560/—', '—/1155', '—', 2],
                                  ['Double Cab', 'SR5', '1560/—', '1395/1155', '—', 2],
                                  ['Double Cab', 'Trail Special Edition', '—', 'N/A', '—', 2],
                                  ['Double Cab', 'TRD Sport', '—', '1395/1155', '—/1135', 2],
                                  ['Double Cab', 'TRD Off-Road', '—', '1395 (4x2); 4x4 left out (see note)', '—/1135', 2],
                                  ['Double Cab', 'Limited', '—', '1345/1095', '—', 2],
                                  ['Double Cab', 'TRD Pro', '—', '—/1155', '—/1135', 2]]},
               'notes': ['Left out: for these cells the printed payload does not equal the 5,600 lb GVWR minus the curb weight printed in the same table, '
                         "which is how Toyota's footnote defines payload.",
                         'N/A is what Toyota prints for the Trail Special Edition.',
                         "Toyota's footnote: payload capacity is the calculation of GVWR minus curb weight and should be used for comparison purposes only; "
                         'the limit for your truck is the load carrying capacity on the door-jamb label.']},
              {'id': 'y2021',
               'h': '2021 Tacoma payload capacity',
               'intro': 'Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash means Toyota lists no figure. '
                        'Figures are in pounds.',
               'table': {'head': ['Cab', 'Grade', '4-cyl. A/T (4x2/4x4)', 'V6 A/T (4x2/4x4)', 'V6 M/T (4x2/4x4)'],
                         'rows': [['Access Cab', 'SR', '1685/1445', 'Left out (see note)', '—', 1],
                                  ['Access Cab', 'SR5', '1685/1445', 'Left out (see note)', '—', 1],
                                  ['Access Cab', 'TRD Sport', '—', '1525/1285', '—/1260', 1],
                                  ['Access Cab', 'TRD Off-Road', '—', '—/1285', '—', 1],
                                  ['Double Cab', 'SR', '1560/—', '—/1155', '—', 1],
                                  ['Double Cab', 'SR5', '1560/—', '1395/1155', '—', 1],
                                  ['Double Cab', 'TRD Sport', '—', '1395/1155', '—/1135', 1],
                                  ['Double Cab', 'TRD Off-Road', '—', '1395 (4x2); 4x4 left out (see note)', '—/1135', 1],
                                  ['Double Cab', 'Limited', '—', '1345/1095', '—', 1],
                                  ['Double Cab', 'TRD Pro', '—', '—/1155', '—/1135', 1]]},
               'notes': ['Left out: for these cells the printed payload does not equal the 5,600 lb GVWR minus the curb weight printed in the same table, '
                         "which is how Toyota's footnote defines payload.",
                         "Toyota's footnote: payload capacity is the calculation of GVWR minus curb weight and should be used for comparison purposes only; "
                         'the limit for your truck is the load carrying capacity on the door-jamb label.']}],
 'check': ["Read the yellow Tire and Loading Information label on the driver's door jamb. It gives the combined weight of occupants and cargo your truck "
           'should never exceed.',
           'Add up passengers, cargo, accessories fitted after the truck was built and any trailer tongue weight, and keep the total under that label figure.',
           'A tonneau cover, bed rack or hitch counts against payload once it is on the truck.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['tonneau-covers', 'bed-racks', 'hitches']}
