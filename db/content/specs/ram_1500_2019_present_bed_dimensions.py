"""Generation spec page: 2019-present Ram 1500 bed (cargo box) dimensions. Covers model year 2019; figures copied from the cargo box dimensions table of Ram's 2019 Ram 1500 catalog. Box volume left out."""
KIND = "generation"
GEN = '2019-present'
KEY = ('ram', '1500', 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2019 Ram 1500 Bed Dimensions: 5\'7" and 6\'4" Boxes'
SEO_TITLE = '2019 Ram 1500 Bed Dimensions: 5\'7" and 6\'4" Boxes'
META = '2019 Ram 1500 bed size from Ram\'s own catalog: 67.4 in long (5\'7" box) or 76.3 in (6\'4" box), 66.4 in wide, 51.0 in between the wheelhousings.'

FAQ = [('How long is the bed of a 2019 Ram 1500?',
  'Ram\'s 2019 catalog lists the length at the floor with the tailgate closed as 67.4 in for the 5\'7" box and 76.3 in for the 6\'4" box.'),
 ('How wide is the 2019 Ram 1500 bed?', 'Ram lists a cargo width of 66.4 in and 51.0 in between the wheelhousings for both boxes. The tailgate opening is 60.0 in wide.'),
 ('How deep is the bed?', 'Ram lists 21.4 in for the 5\'7" box and 21.5 in for the 6\'4" box.'),
 ('Do these figures fit a truck with the RamBox system?',
  "Ram's table does not give separate RamBox measurements, so measure a RamBox truck before ordering a cover or rack.")]

PAGE = {'gen_label': '2019',
 'answer': 'The 2019 Ram 1500 bed is 67.4 in long at the floor with the 5\'7" box and 76.3 in with the 6\'4" box, by Ram\'s catalog. Both boxes are 66.4 in wide, with '
           '51.0 in between the wheelhousings.',
 'covers': 'Model year 2019',
 'not_covered': "2020 to 2026: Ram's documents for these years are not on this page yet. Box volume and RamBox measurements are not on this page.",
 'years': {'2019': 'y2019'},
 'sections': [{'id': 'y2019',
               'h': '2019 Ram 1500 cargo box dimensions',
               'intro': "Ram's table gives inches with millimetres in brackets; the inch figures are shown here.",
               'table': {'head': ['Measurement', '5\'7" box', '6\'4" box'],
                         'rows': [['Length at floor, tailgate closed', '67.4 in', '76.3 in', 1],
                                  ['Cargo width', '66.4 in', '66.4 in', 1],
                                  ['Distance between wheelhousings', '51.0 in', '51.0 in', 1],
                                  ['Depth', '21.4 in', '21.5 in', 1],
                                  ['Tailgate opening width', '60.0 in', '60.0 in', 1]]}}],
 'check': ['Your cab and box length are on the window sticker.',
           'Measure your own bed at the floor, tailgate closed, before ordering a tonneau cover or rack: a bedliner changes the usable size.',
           'Sellers of covers and racks list fit by cab and box length, so have both ready.'],
 'related': ['tonneau-covers', 'bed-racks', 'hitches'],
 'sources': [('Ram, 2019 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/global/pdf/brochure/19MY%20Ram%201500%20DT%20eBrochure.pdf')],
 'reviewed': '2026-12-10'}
