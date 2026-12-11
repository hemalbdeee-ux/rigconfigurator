"""Generation spec page: 2015-2019 Subaru Outback gas tank size. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice); the 2018 Quick Guide adds liters and the low-fuel reserve."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2015–2019 Subaru Outback Gas Tank Size by Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Gas Tank Size by Model Year'
META = "2015 to 2019 Subaru Outback gas tank size from Subaru's own documents: 18.5 gallons for every trim, 2.5i and 3.6R, in each of the five model years."

FAQ = [('How big is the gas tank on a 2019 Subaru Outback?', "18.5 gallons for all six trims, by Subaru's 2019 Compare Specs document."),
 ('Is it the same for 2015 to 2018?', "Yes. Subaru's document for each of those years lists a fuel tank capacity of 18.5 gallons for every trim."),
 ('Do the 3.6R trims have a bigger tank?', 'No. Subaru lists 18.5 gallons for the 3.6R trims as well as the 2.5i trims.'),
 ('How much fuel is left when the low fuel light comes on?',
  "Subaru's 2018 Outback Quick Guide says approximately 2.6 US gallons (10.0 liters) remain. This page has that figure for 2018 only."),
 ('What fuel does it take?',
  "Subaru's 2018 Quick Guide calls for regular unleaded gasoline with an octane rating of 87 AKI or higher for both engines. Check your own manual for other years.")]

PAGE = {'gen_label': '2015–2019',
 'answer': "A 2015 to 2019 Subaru Outback has an 18.5-gallon fuel tank in every trim, by Subaru's Compare Specs document for each model year. Subaru's 2018 Quick Guide "
           'gives the same capacity as 70 liters.',
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': 'The low-fuel reserve for 2015, 2016, 2017 and 2019: only the 2018 Quick Guide was read for it.',
 'years': {'2019': 'tank', '2018': 'tank', '2017': 'tank', '2016': 'tank', '2015': 'tank'},
 'sections': [{'id': 'tank',
               'h': '2015 to 2019 Outback fuel tank capacity',
               'table': {'head': ['Model year', 'Applies to', 'Fuel tank capacity'],
                         'rows': [['2019', 'Every trim', '18.5 gal', 1],
                                  ['2018', 'Every trim', '18.5 gal', 2],
                                  ['2018', 'Quick Guide, both engines', '18.5 US gal (70 liters, 15.4 Imp gal)', 6],
                                  ['2017', 'Every trim', '18.5 gal', 3],
                                  ['2016', 'Every trim', '18.5 gal', 4],
                                  ['2015', 'Every trim', '18.5 gal', 5]]},
               'notes': ["Subaru's 2018 Quick Guide: when the low fuel indicator light comes on, approximately 2.6 US gal (10.0 liters) of fuel remain."]}],
 'check': ['The capacity applies to every trim of the model year.',
           'You will rarely pump the full 18.5 gallons: some fuel is still in the tank when the low fuel light comes on.',
           "Read the fuel section of your owner's manual for the fuel grade of your engine."],
 'related': ['roof-racks', 'cargo-boxes', 'hitches'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK'),
             ('Subaru, 2018 Outback Quick Guide (MSA5B1804A, issued May 2017)', 'https://techinfo.subaru.com/stis/doc/ownerManual/MSA5B1804A_STIS.pdf')],
 'reviewed': '2026-12-11'}
