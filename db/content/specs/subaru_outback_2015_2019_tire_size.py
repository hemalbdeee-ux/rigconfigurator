"""Generation spec page: 2015-2019 Subaru Outback tire size. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'tire-size')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2015–2019 Subaru Outback Tire Size by Trim and Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Tire Size by Trim and Year'
META = "2015 to 2019 Subaru Outback tire sizes from Subaru's spec comparisons: 225/65 R17 on the 2.5i and 2.5i Premium, 225/60 R18 on Limited and Touring trims."

FAQ = [('What size tires are on a 2019 Subaru Outback?',
  "225/65 R17 102H on the 2.5i and 2.5i Premium and 225/60 R18 100H on the Limited and Touring trims, by Subaru's 2019 document."),
 ('What size tires are on a 2015 or 2016 Outback?', '225/65 R17 102H on the 2.5i and 2.5i Premium and 225/60 R18 100H on the 2.5i Limited and 3.6R Limited.'),
 ('Did the tire sizes change between 2015 and 2019?',
  "No. Subaru's documents list the same two sizes in all five model years; the Touring trims, added for 2017, use the 18-inch size."),
 ('What tire pressure should I use?', 'This page does not give pressures. Use the tire placard on the driver door pillar of your own vehicle.'),
 ('How do I confirm the size on my car?',
  'Read the size on the tire sidewall and on the tire placard on the driver door pillar. A previous owner may have changed wheels or tires.')]

PAGE = {'gen_label': '2015–2019',
 'answer': 'A 2015 to 2019 Subaru Outback came on 225/65 R17 102H all-season tires as a 2.5i or 2.5i Premium and on 225/60 R18 100H all-season tires as a Limited or '
           "Touring, by Subaru's Compare Specs documents.",
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': 'Tire pressures, the spare tire and the wheel bolt pattern: not on this page.',
 'years': {'2019': 'y2017_2019', '2018': 'y2017_2019', '2017': 'y2017_2019', '2016': 'y2015_2016', '2015': 'y2015_2016'},
 'sections': [{'id': 'y2017_2019',
               'h': '2017, 2018 and 2019 Outback tire sizes',
               'intro': "Subaru's documents for these three years print the same tire for each trim.",
               'table': {'head': ['Trim', 'Standard tires'],
                         'rows': [['2.5i', '225/65 R17 102H all-season', [1, 2, 3]],
                                  ['2.5i Premium', '225/65 R17 102H all-season', [1, 2, 3]],
                                  ['2.5i Limited', '225/60 R18 100H all-season', [1, 2, 3]],
                                  ['2.5i Touring', '225/60 R18 100H all-season', [1, 2, 3]],
                                  ['3.6R Limited', '225/60 R18 100H all-season', [1, 2, 3]],
                                  ['3.6R Touring', '225/60 R18 100H all-season', [1, 2, 3]]]}},
              {'id': 'y2015_2016',
               'h': '2015 and 2016 Outback tire sizes',
               'table': {'head': ['Trim', 'Standard tires'],
                         'rows': [['2.5i', '225/65 R17 102H all-season', [4, 5]],
                                  ['2.5i Premium', '225/65 R17 102H all-season', [4, 5]],
                                  ['2.5i Limited', '225/60 R18 100H all-season', [4, 5]],
                                  ['3.6R Limited', '225/60 R18 100H all-season', [4, 5]]]}}],
 'check': ['Pick your model year above, then find your trim.',
           'Read the size on the sidewall of the tires fitted now and on the tire placard on the driver door pillar.',
           'Keep the load index and speed rating at or above the placard values when you replace tires.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['lift-kits', 'floor-mats', 'roof-racks'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK')],
 'reviewed': '2026-12-11'}
