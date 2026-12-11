"""Generation spec page: 2015-2019 Subaru Outback cargo space. Covers 2015 to 2019; figures copied from Subaru's Compare Specs document for each model year (each read twice)."""
KIND = "generation"
GEN = '2015-2019'
KEY = ('subaru', 'outback', 'cargo-space')
MAKE, MODEL, TOPIC_LABEL = 'Subaru', 'Outback', 'Cargo space'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2015–2019 Subaru Outback Cargo Space by Model Year'
SEO_TITLE = '2015–2019 Subaru Outback Cargo Space by Model Year'
META = "2015 to 2019 Subaru Outback cargo space from Subaru's spec comparisons: 35.5 cu ft behind the rear seat and 73.3 cu ft with the rear seat lowered."

FAQ = [('How much cargo space does a 2019 Subaru Outback have?', "35.5 cu ft, or 73.3 cu ft with the rear seat lowered, by Subaru's 2019 Compare Specs document."),
 ('Is cargo space the same for 2015 to 2018?',
  "Yes. Subaru's document for each of those years prints the same two figures: 35.5 cu ft and a maximum of 73.3 cu ft with the rear seat lowered."),
 ('Does cargo space differ by trim?', "No. Subaru's documents list the same two figures for every trim, 2.5i and 3.6R, in each year."),
 ('Does the figure include a roof box?', 'No. It is the volume inside the vehicle. A roof box or basket adds its own volume on top.')]

PAGE = {'gen_label': '2015–2019',
 'answer': "A 2015 to 2019 Subaru Outback has 35.5 cu ft of cargo space, and a maximum of 73.3 cu ft with the rear seat lowered, by Subaru's Compare Specs document for "
           'each year. The figures are the same for every trim.',
 'covers': 'Model years 2015, 2016, 2017, 2018 and 2019',
 'not_covered': 'Cargo floor length, opening width and liftover height: not on this page.',
 'years': {'2019': 'cargo', '2018': 'cargo', '2017': 'cargo', '2016': 'cargo', '2015': 'cargo'},
 'sections': [{'id': 'cargo',
               'h': '2015 to 2019 Outback cargo volume',
               'intro': "Subaru's document for each model year prints the same two cargo volumes for every trim.",
               'table': {'head': ['Model year', 'Cargo volume', 'Maximum cargo volume, rear seat lowered'],
                         'rows': [['2019', '35.5 cu ft', '73.3 cu ft', 1],
                                  ['2018', '35.5 cu ft', '73.3 cu ft', 2],
                                  ['2017', '35.5 cu ft', '73.3 cu ft', 3],
                                  ['2016', '35.5 cu ft', '73.3 cu ft', 4],
                                  ['2015', '35.5 cu ft', '73.3 cu ft', 5]]}}],
 'check': ['The figures apply to every trim of the model year.',
           'Measure the cargo floor of your own vehicle before buying a cargo liner, crate or drawer system: this page gives volume only.',
           'For long loads, check the length with the rear seat lowered in your own vehicle.'],
 'related': ['cargo-boxes', 'roof-racks', 'floor-mats'],
 'sources': [('Subaru, 2019 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2019/OBK'),
             ('Subaru, 2018 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2018/OBK'),
             ('Subaru, 2017 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2017/OBK'),
             ('Subaru, 2016 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2016/OBK'),
             ('Subaru, 2015 Outback Compare Specs (trim comparison)', 'https://www.subaru.com/services/vehicles/pdf/trimComparison/2015/OBK')],
 'reviewed': '2026-12-11'}
