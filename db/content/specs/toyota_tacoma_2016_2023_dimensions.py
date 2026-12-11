"""Generation spec page: 2016-2023 Toyota Tacoma exterior dimensions, model year by model year. Covers 2021 and 2023; figures copied from Toyota's 2021 and 2023 brochure specification tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2021 and 2023 Toyota Tacoma Dimensions by Model Year'
SEO_TITLE = '2021 & 2023 Toyota Tacoma Dimensions by Model Year'
META = "2021 and 2023 Toyota Tacoma dimensions from Toyota's own tables: 212.3 or 225.5 in long, 74.4 or 75.2 in wide, 70.6 in high (TRD Pro 71.6)."

FAQ = [('How long is a 2023 Toyota Tacoma?', "212.3 inches with the standard bed and 225.5 inches as a long-bed Double Cab, by Toyota's 2023 table."),
 ('How wide is a Toyota Tacoma?', '74.4 inches as an SR or SR5 and 75.2 inches in the other grades, in both the 2021 and the 2023 table.'),
 ('How tall is a Toyota Tacoma?', '70.6 inches, or 71.6 inches as a TRD Pro, in both tables.'),
 ('What is the wheelbase?', '127.4 inches with the standard bed and 140.6 inches as a long-bed Double Cab.'),
 ("Do Toyota's width figures include the mirrors?",
  "Toyota's tables do not say. Measure your own truck with the mirrors out before relying on the figure for a tight garage.")]

PAGE = {'gen_label': '2021 and 2023',
 'answer': 'A 2021 or 2023 Toyota Tacoma is 212.3 inches long with the standard bed or 225.5 inches as a long-bed Double Cab, 74.4 or 75.2 inches wide and '
           "70.6 inches high, by Toyota's specification table for each year. The TRD Pro is 71.6 inches high.",
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet. Interior dimensions and turning circle are not on this page.",
 'years': {'2023': 'y2023', '2021': 'y2021'},
 'sections': [{'id': 'y2023',
               'h': '2023 Tacoma exterior dimensions',
               'intro': "Toyota's standard-bed figures cover the Access Cab and the short-bed Double Cab; the long bed is printed for the Double Cab SR5, TRD "
                        'Sport and TRD Off-Road.',
               'table': {'head': ['Measurement', 'Figure'],
                         'rows': [['Overall height', '70.6 in; TRD Pro 71.6 in', 2],
                                  ['Overall width',
                                   '74.4 in for SR and SR5; 75.2 in for TRD Sport, TRD Off-Road, Limited and TRD Pro; 75.2 in for Trail Special Edition',
                                   2],
                                  ['Overall length, standard bed', '212.3 in', 2],
                                  ['Overall length, long bed (Double Cab SR5, TRD Sport, TRD Off-Road)', '225.5 in', 2],
                                  ['Wheelbase, standard bed', '127.4 in', 2],
                                  ['Wheelbase, long bed (Double Cab SR5, TRD Sport, TRD Off-Road)', '140.6 in', 2],
                                  ['Track, front/rear', '63/63.2 in; TRD Pro 64/64.2 in; Trail Special Edition 63.5/63.7 in', 2]]}},
              {'id': 'y2021',
               'h': '2021 Tacoma exterior dimensions',
               'table': {'head': ['Measurement', 'Figure'],
                         'rows': [['Overall height', '70.6 in; TRD Pro 71.6 in', 1],
                                  ['Overall width', '74.4 in for SR and SR5; 75.2 in for TRD Sport, TRD Off-Road, Limited and TRD Pro', 1],
                                  ['Overall length, standard bed', '212.3 in', 1],
                                  ['Overall length, long bed (Double Cab SR5, TRD Sport, TRD Off-Road)', '225.5 in', 1],
                                  ['Wheelbase, standard bed', '127.4 in', 1],
                                  ['Wheelbase, long bed (Double Cab SR5, TRD Sport, TRD Off-Road)', '140.6 in', 1],
                                  ['Track, front/rear', '63/63.2 in; TRD Pro 64/64.2 in', 1]]}}],
 'check': ['Measure your garage opening and depth against the length and height for your bed, and allow for a hitch, bed rack or roof rack.',
           "Lift kits, larger tires and antennas raise the height above Toyota's figure; measure your own truck.",
           'Car covers and bed accessories are sold by cab and bed length, so confirm both before ordering.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['tonneau-covers', 'bed-racks', 'running-boards']}
