"""Generation spec page: 2024-present Toyota Tacoma towing capacity, model year by model year. Covers 2024, 2025 and 2026; figures copied from Toyota's 2024 brochure specification table and Toyota's 2025 and 2026 press releases."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024–2026 Toyota Tacoma Towing Capacity by Model Year'
SEO_TITLE = '2024–2026 Toyota Tacoma Towing Capacity by Year'
META = "2024 to 2026 Toyota Tacoma towing capacity from Toyota's own documents: 3,500 lb for the 2024 SR, 6,000 to 6,500 lb for every other 2024 grade."

FAQ = [('What is the towing capacity of a 2024 Toyota Tacoma?',
  "Between 3,500 and 6,500 lb. Toyota's 2024 table lists 3,500 lb for the SR, 6,500 lb for the XtraCab SR5 and TRD PreRunner, 6,400 lb for the Double Cab SR5, "
  'TRD Sport and TRD Off-Road, 6,300 lb for the Limited and 6,000 lb for the Trailhunter and TRD Pro.'),
 ('What is the towing capacity of a 2025 Toyota Tacoma?',
  "Toyota's 2025 release states a maximum towing capacity of up to 6,500 lb for the lineup. It does not break the figure down by grade."),
 ('What is the towing capacity of a 2026 Toyota Tacoma?',
  "Toyota's 2026 release states a maximum capacity of 6,500 lb. It does not break the figure down by grade."),
 ('What is the tongue weight limit of a 2024 Tacoma?',
  "Toyota's 2024 table lists a maximum tongue weight of 650 lb for the XtraCab grades and 640 lb for the Double Cab grades."),
 ('Is this the limit for my truck?',
  "It is the figure Toyota published for that cab and grade. The limit for your truck is in its owner's manual and on its door-jamb labels.")]

PAGE = {'gen_label': '2024–2026',
 'answer': "A 2024 Toyota Tacoma tows 3,500 lb as an SR and 6,000 to 6,500 lb in every other grade, by Toyota's specification table. For 2025 and 2026 Toyota "
           'states a lineup maximum of 6,500 lb.',
 'covers': 'Model years 2024, 2025 and 2026',
 'not_covered': "Grade-by-grade figures for 2025 and 2026: Toyota's releases for those years give the lineup maximum only.",
 'years': {'2026': 'y2026', '2025': 'y2025', '2024': 'y2024'},
 'sections': [{'id': 'y2026',
               'h': '2026 Tacoma towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum towing capacity, whole lineup', '6,500 lb', 3]]},
               'notes': ["Toyota's 2026 release gives the lineup maximum only."]},
              {'id': 'y2025',
               'h': '2025 Tacoma towing capacity',
               'table': {'head': ['What Toyota states', 'Figure'], 'rows': [['Maximum towing capacity, whole lineup', 'Up to 6,500 lb', 2]]},
               'notes': ["Toyota's 2025 release gives the lineup maximum only."]},
              {'id': 'y2024',
               'h': '2024 Tacoma towing capacity',
               'intro': "Toyota's 2024 brochure lists one maximum towing weight and one maximum tongue weight per cab and grade.",
               'table': {'head': ['Cab', 'Grade', 'Maximum towing weight', 'Maximum tongue weight'],
                         'rows': [['XtraCab', 'SR', '3,500 lb', '650 lb', 1],
                                  ['XtraCab', 'SR5', '6,500 lb', '650 lb', 1],
                                  ['XtraCab', 'TRD PreRunner', '6,500 lb', '650 lb', 1],
                                  ['Double Cab', 'SR', '3,500 lb', '640 lb', 1],
                                  ['Double Cab', 'SR5', '6,400 lb', '640 lb', 1],
                                  ['Double Cab', 'TRD Sport', '6,400 lb', '640 lb', 1],
                                  ['Double Cab', 'TRD Off-Road', '6,400 lb', '640 lb', 1],
                                  ['Double Cab', 'Limited', '6,300 lb', '640 lb', 1],
                                  ['Double Cab', 'Trailhunter', '6,000 lb', '640 lb', 1],
                                  ['Double Cab', 'TRD Pro', '6,000 lb', '640 lb', 1]]},
               'notes': ["Toyota's brochure adds: never tow beyond a vehicle's published towing capacities."]}],
 'check': ['Pick your model year above, then find your cab and grade in the table.',
           "Read the labels on the driver's door jamb and the towing section of your owner's manual for the limits of your own truck.",
           'Check the tongue weight limit in the manual before choosing a hitch or ball mount.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks', 'tonneau-covers'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf'),
             ('Toyota Newsroom, The 2025 Toyota Tacoma is Ready for Adventure (17 Dec 2024)',
              'https://pressroom.toyota.com/the-2025-toyota-tacoma-is-ready-for-adventure/'),
             ('Toyota Newsroom, The 2026 Toyota Tacoma: Adventure Awaits (13 Nov 2025)',
              'https://pressroom.toyota.com/the-2026-toyota-tacoma-adventure-awaits/')],
 'reviewed': '2026-12-08'}
