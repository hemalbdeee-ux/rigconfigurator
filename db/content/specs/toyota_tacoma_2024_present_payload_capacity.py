"""Generation spec page: 2024-present Toyota Tacoma payload capacity, model year by model year. Covers 2024, 2025 and 2026; figures copied from Toyota's 2024 brochure specification table and Toyota's 2025 and 2026 press releases."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'payload-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Payload capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024–2026 Toyota Tacoma Payload Capacity by Model Year'
SEO_TITLE = '2024–2026 Toyota Tacoma Payload Capacity by Year'
META = "2024 to 2026 Toyota Tacoma payload from Toyota's own documents: 1,230 to 1,705 lb in the 2024 table, and a maximum of up to 1,705 lb for 2025 and 2026."

FAQ = [('What is the payload capacity of a 2024 Toyota Tacoma?',
  "Between 1,230 and 1,705 lb in the automatic-transmission and hybrid rows of Toyota's 2024 table. The 1,705 lb figure is in the i-FORCE MAX row for the TRD "
  'Off-Road; the 1,230 lb figure is for the 4x4 XtraCab SR and SR5.'),
 ('What is the payload capacity of a 2025 Toyota Tacoma?', "Toyota's 2025 release states a maximum payload of up to 1,705 lb. It gives no figure per grade."),
 ('What is the payload capacity of a 2026 Toyota Tacoma?', "Toyota's 2026 release states a payload of up to 1,705 lb. It gives no figure per grade."),
 ('Does the hybrid carry less?',
  "Not always. In Toyota's 2024 table the i-FORCE MAX figures run from 1,425 to 1,705 lb, and the highest payload on the page is an i-FORCE MAX figure."),
 ('Is the brochure payload the limit for my truck?',
  "No. The limit for your truck is the combined weight of occupants and cargo on the Tire and Loading Information label on the driver's door jamb.")]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024 Toyota Tacoma carries a maximum payload of 1,230 to 1,705 lb, depending on cab, grade, bed, powertrain and drivetrain, by Toyota's "
           'specification table. For 2025 and 2026 Toyota states a maximum of up to 1,705 lb.',
 'covers': 'Model years 2024, 2025 and 2026',
 'not_covered': "Grade-by-grade figures for 2025 and 2026: Toyota's releases for those years give the lineup maximum only. The 2024 manual-transmission row is "
                'left out: it prints three figures and the grades they belong to could not be matched with certainty.',
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2024'},
 'sections': [{'id': 'y2026',
               'h': '2026 Tacoma payload capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Payload, whole lineup', 'Up to 1,705 lb', 3]]},
               'notes': ["Toyota's 2026 release gives the lineup maximum only."]},
              {'id': 'y2025',
               'h': '2025 Tacoma payload capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum payload, whole lineup', 'Up to 1,705 lb', 2]]},
               'notes': ["Toyota's 2025 release gives the lineup maximum only."]},
              {'id': 'y2024',
               'h': '2024 Tacoma maximum payload',
               'intro': 'Figures are in pounds and each cell is copied as Toyota prints it. Toyota labels the i-FORCE row 4x2/4x4: the figure before the slash '
                        'is 4x2, the one after is 4x4. Where a grade comes with two bed lengths, Toyota prints the bed beside each figure. The i-FORCE MAX row '
                        'is 4x4 only. A dash means Toyota lists no figure.',
               'table': {'head': ['Cab', 'Grade', 'i-FORCE 2.4L automatic (4x2/4x4)', 'i-FORCE MAX 2.4L (4x4)'],
                         'rows': [['XtraCab', 'SR', '1460/1230', '—', 1],
                                  ['XtraCab', 'SR5', '1460/1230', '—', 1],
                                  ['XtraCab', 'TRD PreRunner', '1405/—', '—', 1],
                                  ['Double Cab', 'SR', '1495/1500', '—', 1],
                                  ['Double Cab', 'SR5', '1510 (5-ft. bed)/1605 (6-ft. bed)/1505 (5-ft. bed)/1405 (6-ft. bed)', '—', 1],
                                  ['Double Cab', 'TRD Sport', '1445 (5-ft. bed)/1680 (6-ft. bed)/1430 (5-ft. bed)/1700 (6-ft. bed)', '1620', 1],
                                  ['Double Cab', 'TRD Off-Road', '—/1610 (5-ft. bed)/1655 (6-ft. bed)', '1705', 1],
                                  ['Double Cab', 'Limited', '—/1590', '1610', 1],
                                  ['Double Cab', 'Trailhunter', '—', '1475 (5-ft. bed)/1425 (6-ft. bed)', 1],
                                  ['Double Cab', 'TRD Pro', '—', '1680', 1]]},
               'notes': ['Toyota prints the i-FORCE row with eight cells and the i-FORCE MAX row with five. They are matched here to the eight grades and the '
                         "five grades that the same table lists with each powertrain, in the table's own order.",
                         'In every cell on this page the printed payload equals the GVWR minus the base curb weight printed in the same table.',
                         'The manual-transmission row (three 4x4 figures) is left out because its grades could not be matched with certainty.']}],
 'check': ["Read the yellow Tire and Loading Information label on the driver's door jamb. It gives the combined weight of occupants and cargo your truck "
           'should never exceed.',
           "Subtract passengers, a bed rack, a tonneau cover, a tent and the trailer's tongue weight from that figure before you load the bed.",
           'Options and accessories added to the truck reduce the payload left for cargo.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['bed-racks', 'tonneau-covers', 'hitches'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf'),
             ('Toyota Newsroom, The 2025 Toyota Tacoma is Ready for Adventure (17 Dec 2024)',
              'https://pressroom.toyota.com/the-2025-toyota-tacoma-is-ready-for-adventure/'),
             ('Toyota Newsroom, The 2026 Toyota Tacoma: Adventure Awaits (13 Nov 2025)',
              'https://pressroom.toyota.com/the-2026-toyota-tacoma-adventure-awaits/')],
 'reviewed': '2026-12-08'}
