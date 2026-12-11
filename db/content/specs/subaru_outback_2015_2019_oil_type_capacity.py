"""Generation spec page: 2015-2019 Subaru Outback oil type and capacity. Covers 2018 only; figures copied from Subaru's 2018 Outback Quick Guide (read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Oil type and capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2018 Subaru Outback Oil Type and Capacity'
SEO_TITLE = '2018 Subaru Outback Oil Type and Capacity (2.5 and 3.6)'
META = "2018 Subaru Outback oil type and capacity from Subaru's Quick Guide: 0W-20 synthetic and 5.1 qt for the 2.5-liter, 5W-30 and 6.9 qt for the 3.6-liter."

FAQ = [('What oil does a 2018 Subaru Outback take?',
  "0W-20 synthetic for the 2.5-liter 4-cylinder and 5W-30 for the 3.6-liter 6-cylinder, by Subaru's 2018 Outback Quick Guide."),
 ('How much oil does a 2018 Outback 2.5i hold?', '5.1 US quarts (4.8 liters), by the same guide.'),
 ('How much oil does a 2018 Outback 3.6R hold?', '6.9 US quarts (6.5 liters).'),
 ('How often should the oil be changed?',
  "Subaru's 2018 Quick Guide gives a replacement interval of 6,000 miles under normal driving conditions for both engines. Your maintenance schedule has the full "
  'rules.'),
 ('What about 2015, 2016, 2017 and 2019?',
  "They are not on this page yet: Subaru's document for those years has not been read. Use the owner's manual for your model year.")]

PAGE = {'gen_label': '2018',
 'answer': "A 2018 Subaru Outback 2.5i uses 0W-20 synthetic oil and holds 5.1 US quarts; the 3.6R uses 5W-30 and holds 6.9 US quarts, by Subaru's 2018 Outback Quick "
           'Guide.',
 'covers': 'Model year 2018',
 'not_covered': "2015, 2016, 2017 and 2019: Subaru's documents with oil data for these years could not be read for this page. Oil filter part numbers and drain plug "
                'torque are not on this page.',
 'years': {'2018': 'y2018'},
 'sections': [{'id': 'y2018',
               'h': '2018 Outback engine oil by engine',
               'table': {'head': ['Engine', 'Oil viscosity', 'Engine oil capacity'],
                         'rows': [['2.5-liter 4-cylinder (2.5i trims)', '0W-20 synthetic', '5.1 US qt (4.8 liters)', 1],
                                  ['3.6-liter 6-cylinder (3.6R trims)', '5W-30', '6.9 US qt (6.5 liters)', 1]]},
               'notes': ['Subaru\'s guide calls for oil of API classification SN with the words "RESOURCE CONSERVING", or ILSAC GF-5 with the ILSAC certification '
                         '(starburst) mark.',
                         'The guide gives a replacement interval of 6,000 miles under normal driving conditions for both engines.',
                         'The guide does not say on this line whether the capacity includes the oil filter.']}],
 'check': ['Find your engine: 2.5i trims have the 4-cylinder, 3.6R trims the 6-cylinder.',
           'After an oil change, check the level on the dipstick on level ground instead of relying on the quantity alone.',
           "Read the maintenance section of your owner's manual for the schedule that fits how you drive."],
 'related': ['floor-mats', 'dash-cams', 'seat-covers'],
 'sources': [('Subaru, 2018 Outback Quick Guide (MSA5B1804A, issued May 2017)', 'https://techinfo.subaru.com/stis/doc/ownerManual/MSA5B1804A_STIS.pdf')],
 'reviewed': '2026-12-11'}
