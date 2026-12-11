"""Generation spec page: 2016-2023 Toyota Tacoma gas tank size. Covers 2021 and 2023, which print the same figure in Toyota's brochure specification tables."""
KIND = "generation"
GEN = '2016-2023'
KEY = ("toyota", "tacoma", 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2021 and 2023 Toyota Tacoma Gas Tank Size'
SEO_TITLE = '2021 & 2023 Toyota Tacoma Gas Tank Size'
META = "2021 and 2023 Toyota Tacoma fuel tank size from Toyota's own tables: 21.1 gallons for every cab, grade and engine."

FAQ = [('How big is the gas tank on a 2023 Toyota Tacoma?', "21.1 gallons for every cab and grade in Toyota's 2023 table."),
 ('How big is the gas tank on a 2021 Toyota Tacoma?', "21.1 gallons for every cab and grade in Toyota's 2021 table."),
 ('Does the four-cylinder have a smaller tank?', "No. Toyota's tables print one fuel tank figure per grade, 21.1 gallons, with no split by engine."),
 ('Why does a fill-up take less than 21.1 gallons?',
  'The low-fuel warning comes on with fuel still in the tank, so a fill from the warning takes less than the full capacity.')]

PAGE = {'gen_label': '2021 and 2023',
 'answer': "The 2021 and 2023 Toyota Tacoma holds 21.1 gallons of fuel in every cab and grade, by Toyota's specification table for each year.",
 'covers': 'Model years 2021 and 2023',
 'not_covered': "2016 to 2020 and 2022: Toyota's tables for these years are not on this page yet.",
 'years': {'2023': 'tank', '2021': 'tank'},
 'sections': [{'id': 'tank',
               'h': '2021 and 2023 Tacoma fuel tank capacity',
               'intro': "Toyota's 2021 and 2023 tables print the same figure in every column, so the two years share one table.",
               'table': {'head': ['Version', 'Fuel tank'],
                         'rows': [['Access Cab: SR, SR5, TRD Sport, TRD Off-Road', '21.1 gal', [1, 2]],
                                  ['Double Cab: SR, SR5, TRD Sport, TRD Off-Road, Limited, TRD Pro', '21.1 gal', [1, 2]],
                                  ['Double Cab Trail Special Edition (2023)', '21.1 gal', 2]]}}],
 'check': ["The capacities section of your owner's manual gives the tank size and the fuel grade for your year.",
           'A fill from the low-fuel warning takes less than the full capacity because some fuel remains in the tank.',
           'Range falls when you tow or carry a loaded bed rack, so plan fuel stops on the tank size, not on the unloaded mileage.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [('Toyota, 2021 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tacoma_ebrochure.pdf'),
             ('Toyota, 2023 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2023/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-07',
 'related': ['tonneau-covers', 'bed-racks', 'hitches']}
