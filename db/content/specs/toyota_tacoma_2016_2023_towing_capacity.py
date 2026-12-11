"""Generation spec page: 2016-2023 Toyota Tacoma towing capacity, model year by model year. Covers 2021 and 2023; figures copied from Toyota's 2021 and 2023 brochure specification tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2021 and 2023 Toyota Tacoma Towing Capacity by Model Year'
SEO_TITLE = '2021 & 2023 Toyota Tacoma Towing Capacity by Year'
META = "2021 and 2023 Toyota Tacoma towing capacity from Toyota's own tables: 3,500 lb with the four-cylinder, 6,400 to 6,800 lb with the V6."

FAQ = [('What is the towing capacity of a 2023 Toyota Tacoma?',
  "3,500 lb with the 2.7-liter four-cylinder and 6,400 to 6,800 lb with the 3.5-liter V6, by Toyota's 2023 table. The 6,800 lb figure is for the 4x2 Access "
  'Cab SR, SR5 and TRD Sport with the V6 automatic.'),
 ('What is the towing capacity of a 2021 Toyota Tacoma?',
  "The same range: 3,500 lb with the four-cylinder and 6,400 to 6,800 lb with the V6, by Toyota's 2021 table."),
 ('How much can a Tacoma TRD Pro tow?', '6,400 lb with either transmission in both the 2021 and the 2023 table.'),
 ('What tongue weight does Toyota list?',
  "Toyota prints a tongue load of 350 lb for the four-cylinder and 640 to 680 lb for the V6 automatic, in both years' tables."),
 ('Is this the limit for my truck?',
  "It is the figure Toyota published for that cab, grade, engine and drivetrain. The limit for your truck is in its owner's manual and on its door-jamb "
  'labels.')]

PAGE = {'gen_label': '2021 and 2023',
 'answer': "A 2021 or 2023 Toyota Tacoma tows 3,500 lb with the 2.7-liter four-cylinder and 6,400 to 6,800 lb with the 3.5-liter V6, by Toyota's specification "
           'table for each year. The 6,800 lb maximum belongs to the 4x2 Access Cab with the V6 automatic.',
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet. Long-bed Double Cab figures for 2021 and 2023 are left out: "
                "Toyota's long-bed row could not be matched to grades with certainty.",
 'years': {'2023': 'y2023', '2021': 'y2021'},
 'sections': [{'id': 'y2023',
               'h': '2023 Tacoma towing capacity',
               'intro': 'Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash means Toyota lists no figure. '
                        'Figures are in pounds.',
               'table': {'head': ['Cab', 'Grade', '4-cyl. A/T (4x2/4x4)', 'V6 A/T (4x2/4x4)', 'V6 M/T (4x2/4x4)'],
                         'rows': [['Access Cab', 'SR', '3500/3500', '6800/6500', '—', 2],
                                  ['Access Cab', 'SR5', '3500/3500', '6800/6500', '—', 2],
                                  ['Access Cab', 'TRD Sport', '—', '6800/6500', '—/6500', 2],
                                  ['Access Cab', 'TRD Off-Road', '—', '—/6500', '—/6500', 2],
                                  ['Double Cab', 'SR', '3500/—', '—/6400', '—', 2],
                                  ['Double Cab', 'SR5', '3500/—', '6700/6400', '—', 2],
                                  ['Double Cab', 'Trail Special Edition', '—', '—/6400', '—', 2],
                                  ['Double Cab', 'TRD Sport', '—', '6700/6400', '—/6400', 2],
                                  ['Double Cab', 'TRD Off-Road', '—', '6700/6400', '—/6400', 2],
                                  ['Double Cab', 'Limited', '—', '6600/6400', '—', 2],
                                  ['Double Cab', 'TRD Pro', '—', '—/6400', '—/6400', 2]]},
               'notes': ['Toyota prints a separate V6 A/T Long Bed row with fewer cells than the table has columns. Its figures could not be matched to grades '
                         'with certainty, so the row is left out.',
                         "Toyota's footnote on towing: the figures are calculated with the SAE J2807 method, and the maximum you can tow depends on curb "
                         'weight plus cargo, occupants and added equipment.']},
              {'id': 'y2021',
               'h': '2021 Tacoma towing capacity',
               'intro': 'Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash means Toyota lists no figure. '
                        'Figures are in pounds.',
               'table': {'head': ['Cab', 'Grade', '4-cyl. A/T (4x2/4x4)', 'V6 A/T (4x2/4x4)', 'V6 M/T (4x2/4x4)'],
                         'rows': [['Access Cab', 'SR', '3500/3500', '6800/6500', '—', 1],
                                  ['Access Cab', 'SR5', '3500/3500', '6800/6500', '—', 1],
                                  ['Access Cab', 'TRD Sport', '—', '6800/6500', '—/6500', 1],
                                  ['Access Cab', 'TRD Off-Road', '—', '—/6500', '—/6500', 1],
                                  ['Double Cab', 'SR', '3500/—', '—/6400', '—', 1],
                                  ['Double Cab', 'SR5', '3500/—', '6700/6400', '—', 1],
                                  ['Double Cab', 'TRD Sport', '—', '6700/6400', '—/6400', 1],
                                  ['Double Cab', 'TRD Off-Road', '—', '6700/6400', '—/6400', 1],
                                  ['Double Cab', 'Limited', '—', '6600/6400', '—', 1],
                                  ['Double Cab', 'TRD Pro', '—', '—/6400', '—/6400', 1]]},
               'notes': ['Toyota prints a separate V6 A/T Long Bed row with fewer cells than the table has columns. Its figures could not be matched to grades '
                         'with certainty, so the row is left out.',
                         "Toyota's 2021 table marks the Class-IV towing hitch receiver as standard and labels the item V6 "
                         'only.']}],
 'check': ['Pick your model year above, then find your cab and grade and read across to your engine and transmission.',
           "Read the labels on the driver's door jamb and the towing section of your owner's manual for the limits of your own truck.",
           'Check the tongue weight limit in the manual before choosing a hitch or ball mount.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['hitches', 'bed-racks', 'tonneau-covers']}
