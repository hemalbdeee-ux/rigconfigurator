"""Generation spec page: 2015-2019 Subaru Outback roof load limit. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'roof-load-limit')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Roof load limit'
PUBLISH = True
PUBLISH_AT = '2026-12-15'

TITLE = '2015–2019 Subaru Outback Roof Rail Weight Limit by Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Roof Rail Weight Limit'
META = "2015 to 2019 Subaru Outback roof rail capacity from Subaru's spec comparisons: 150 lb maximum on the factory rails with retractable cross bars."

FAQ = [('How much weight can a 2019 Subaru Outback roof rack hold?',
  "Subaru's 2019 document lists the roof rails with integrated and retractable cross bars at 150 lb maximum capacity. It prints no figure for the Touring's low-profile "
  'rails.'),
 ('What is the roof rail limit on a 2015 or 2016 Outback?',
  '150 lb maximum capacity for the roof rails with integrated and retractable cross bars, standard on all four trims.'),
 ('What about the Touring trims?',
  "The 2017 to 2019 Touring trims have low-profile roof rails instead. Subaru's documents print no capacity for them; read the owner's manual."),
 ('Is 150 lb the limit while driving or parked?',
  "Subaru's documents print one maximum capacity and do not label it dynamic or static. Treat it as the limit and read your owner's manual."),
 ('Does the limit include the rack itself?',
  "This page cannot confirm how Subaru counts added crossbars or carriers. Subaru's accessory lines say to consult the owner's manual for the total roof load limit.")]

PAGE = {'gen_label': '2015–2019',
 'answer': 'Subaru lists the factory roof rails with integrated and retractable cross bars of the 2015 to 2019 Outback at 150 lb maximum capacity. The 2017 to 2019 '
           "Touring trims have low-profile roof rails, for which Subaru's documents print no figure.",
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': "A capacity for the low-profile roof rails of the 2017 to 2019 Touring trims, and separate static (parked) and dynamic (driving) limits: Subaru's "
                'Compare Specs documents print neither.',
 'years': {'2019': 'y2017_2019', '2018': 'y2017_2019', '2017': 'y2017_2019', '2016': 'y2015_2016', '2015': 'y2015_2016'},
 'sections': [{'id': 'y2017_2019',
               'h': '2017, 2018 and 2019 Outback roof rail capacity',
               'table': {'head': ['Trims', 'Roof rails', 'Capacity Subaru prints'],
                         'rows': [['2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited',
                                   'Roof rails with integrated and retractable cross bars',
                                   '150 lb maximum capacity',
                                   [1, 2, 3]],
                                  ['2.5i Touring, 3.6R Touring', 'Low-profile roof rails, silver finish', 'No figure printed', [1, 2, 3]]]},
               'notes': ["Subaru's 2018 and 2019 documents list a Thule crossbar set for the Touring roof rails as an accessory."]},
              {'id': 'y2015_2016',
               'h': '2015 and 2016 Outback roof rail capacity',
               'table': {'head': ['Trims', 'Roof rails', 'Capacity Subaru prints'],
                         'rows': [['2.5i, 2.5i Premium, 2.5i Limited, 3.6R Limited',
                                   'Roof rails with integrated and retractable cross bars',
                                   '150 lb maximum capacity',
                                   [4, 5]]]},
               'notes': ["On a roof-mounted accessory line, Subaru's 2015 and 2016 documents say to consult the vehicle owner's manual for the total roof load limit."]}],
 'check': ['Pick your model year above, then find your trim.',
           "Read the roof rail section of your owner's manual for the total roof load limit and how to count the weight of a carrier.",
           'A roof box, basket or bike carrier has its own load rating: the lower of the two ratings is your limit.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['roof-racks', 'cargo-boxes', 'bike-racks'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK')],
 'reviewed': '2026-12-11'}
