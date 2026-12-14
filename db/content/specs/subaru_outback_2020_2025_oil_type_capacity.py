"""Generation spec page: 2020-2025 Subaru Outback oil type and capacity. Covers 2020 only; figures copied from Subaru's 2020 Outback Getting Started Guide (read twice)."""
KIND = "generation"
GEN = '2020-2025'
KEY = ('subaru', 'outback', 'oil-type-capacity')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Oil type and capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2020 Subaru Outback Oil Type and Capacity'
SEO_TITLE = '2020 Subaru Outback Oil Type and Capacity (2.5 and 2.4T)'
META = "2020 Subaru Outback oil type and capacity from Subaru's Getting Started Guide: 0W-20 synthetic; 4.4 US qt for the 2.5-liter, 4.8 US qt for the 2.4 turbo."

FAQ = [('What oil does a 2020 Subaru Outback take?', "0W-20 synthetic for both engines, by Subaru's 2020 Outback Getting Started Guide."),
 ('How much oil does a 2020 Outback 2.5 hold?', '4.4 US quarts during an oil and filter change, by the same guide.'),
 ('How much oil does a 2020 Outback XT (2.4-liter turbo) hold?', '4.8 US quarts during an oil and filter change.'),
 ('Which oil specification does Subaru ask for?',
  'API classification SN or SN PLUS with the words "RESOURCE CONSERVING", or ILSAC GF-5 with the ILSAC certification (starburst) mark.'),
 ('What about 2021 to 2025?',
  "They are not on this page yet: Subaru's document with oil data for those years has not been read. Use the owner's manual for your model year.")]

PAGE = {'gen_label': '2020',
 'answer': 'A 2020 Subaru Outback uses 0W-20 synthetic oil. The 2.5-liter engine takes 4.4 US quarts and the 2.4-liter turbo engine 4.8 US quarts during an oil and '
           "filter change, by Subaru's 2020 Outback Getting Started Guide.",
 'covers': 'Model year 2020',
 'not_covered': "2021, 2022, 2023, 2024 and 2025: Subaru's documents with oil data for these years could not be read for this page. The oil change interval, oil filter "
                'part numbers and drain plug torque are not on this page.',
 'years': {'2020': 'y2020'},
 'sections': [{'id': 'y2020',
               'h': '2020 Outback engine oil by engine',
               'table': {'head': ['Engine', 'Oil viscosity', 'Engine oil capacity'],
                         'rows': [['2.5L engine', '0W-20 synthetic', '4.4 US quarts (during oil and filter change)', 1],
                                  ['2.4L turbo engine (XT trims)', '0W-20 synthetic', '4.8 US quarts (during oil and filter change)', 1]]},
               'notes': ['Subaru\'s guide calls for oil of API classification SN or SN PLUS with the words "RESOURCE CONSERVING", or ILSAC GF-5 with the ILSAC '
                         'certification (starburst) mark.',
                         'The guide adds that there is approximately 1 quart between the low and full level on the dipstick.']}],
 'check': ['Find your engine: XT trims have the 2.4-liter turbo, the other trims the 2.5-liter.',
           'After an oil change, check the level on the dipstick on level ground instead of relying on the quantity alone.',
           'Read the maintenance schedule in your warranty and maintenance booklet for the change interval that fits how you drive.'],
 'related': ['floor-mats', 'dash-cams', 'seat-covers'],
 'sources': [('Subaru, 2020 Outback Getting Started Guide', 'https://techinfo.subaru.com/stis/doc/ownerManual/3906362_2020_Outback_GSG_1st-opt.pdf')],
 'reviewed': '2026-12-12'}
