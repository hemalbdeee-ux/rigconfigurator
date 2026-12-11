"""Generation spec page: 2007-2021 Toyota Tundra fuel tank size. Covers model year 2021; tank sizes copied from Toyota's 2021 brochure specification table. Grade columns of the fuel tank rows could not be mapped, so no grade is given."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2021 Toyota Tundra Gas Tank Size: 26.4 or 38.0 Gallons'
SEO_TITLE = '2021 Toyota Tundra Gas Tank Size: 26.4 or 38.0 Gallons'
META = "2021 Toyota Tundra fuel tank size from Toyota's own table: a 26.4-gallon tank or a 38.0-gallon tank, depending on grade and options."

FAQ = [('How big is the gas tank on a 2021 Toyota Tundra?', "Toyota's 2021 table lists two tanks: 26.4 gallons and 38.0 gallons."),
 ('Which 2021 Tundra grades have the 38-gallon tank?',
  'Toyota marks the 38.0-gallon tank standard or optional in eight grade columns and the 26.4-gallon tank standard in three. Which columns those are could not '
  'be read with certainty, so this page does not assign tanks to grades.'),
 ('How do I know which tank my Tundra has?',
  "The fuel tank capacity is in the specifications section of your owner's manual, and your window sticker lists the larger tank if it was an option on your "
  'truck.'),
 ('Does this apply to 2007 to 2020 trucks?', "This page covers Toyota's 2021 table only.")]

PAGE = {'gen_label': '2021',
 'answer': "The 2021 Toyota Tundra has either a 26.4-gallon or a 38.0-gallon fuel tank, by Toyota's specification table. Toyota marks each tank standard or "
           'optional by grade.',
 'covers': 'Model year 2021 (tank sizes only)',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet. Which 2021 grade has which tank: the standard and optional marks in "
                "Toyota's fuel tank rows could not be matched to grade columns with certainty.",
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra fuel tank sizes',
               'table': {'head': ['Fuel tank', 'How Toyota marks it'],
                         'rows': [['26.4 gal', 'Standard in three grade columns', 1], ['38.0 gal', 'Standard in six grade columns, optional in two', 1]]},
               'notes': ["Toyota's table has nine grade columns. The marks are counted as printed, but their column positions could not be read with "
                         'certainty, so no grade is named.']}],
 'check': ["The specifications section of your owner's manual gives the fuel tank capacity for your own truck.",
           "The fuel type and minimum octane are printed inside the fuel filler door and in the owner's manual.",
           'Range depends on load, speed and towing: a trailer cuts it sharply.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks'],
 'sources': [('Toyota, 2021 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
