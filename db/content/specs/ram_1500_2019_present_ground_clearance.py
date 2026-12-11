"""Generation spec page: 2019-present Ram 1500 ground clearance. Covers model year 2019; ranges copied from the exterior dimensions table of Ram's 2019 Ram 1500 catalog. Given as ranges across the table's columns: 2WD and 4WD columns could not be matched with certainty. The with-skid-plate row is left out (incomplete in both reads)."""
KIND = "generation"
GEN = '2019-present'
KEY = ('ram', '1500', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Ram', '1500', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-13'

TITLE = '2019 Ram 1500 Ground Clearance: 8.3 to 8.7 Inches'
SEO_TITLE = '2019 Ram 1500 Ground Clearance: 8.3 to 8.7 Inches'
META = "2019 Ram 1500 ground clearance from Ram's own catalog: 8.3 to 8.7 in without a skid plate, 7.8 to 8.2 in at the front axle, on 275/55R20 tires."

FAQ = [('What is the ground clearance of a 2019 Ram 1500?',
  "Ram's 2019 catalog lists 8.3 to 8.7 in of ground clearance without a skid plate, depending on cab, box and drivetrain, for trucks on 275/55R20 tires."),
 ('What is the clearance under the axles?', 'Ram lists 7.8 to 8.2 in at the front axle and 8.6 to 8.7 in at the rear axle.'),
 ('Does the air suspension or the Off-Road Group change it?',
  "Yes, ride height changes with them, but the figures for those trucks are not on this page. Ram's table is printed for 275/55R20 tires only."),
 ('How do I check my own truck?', 'Park on level ground at normal load and measure from the ground to the lowest fixed point under the truck.')]

PAGE = {'gen_label': '2019',
 'answer': "The 2019 Ram 1500 has 8.3 to 8.7 in of ground clearance without a skid plate, by Ram's catalog. Ram lists 7.8 to 8.2 in at the front axle and 8.6 to 8.7 in "
           'at the rear axle, all for trucks on 275/55R20 tires.',
 'covers': 'Model year 2019',
 'not_covered': "2020 to 2026: Ram's documents for these years are not on this page yet. Figures by 2WD or 4WD, with a skid plate, with the air suspension, with the "
                'Off-Road Group and for the Rebel are not on this page.',
 'years': {'2019': 'y2019'},
 'sections': [{'id': 'y2019',
               'h': '2019 Ram 1500 ground clearance',
               'intro': "Ram's table has six columns for Quad Cab and Crew Cab pickups, 2WD and 4WD, on 275/55R20 tires. The range across those columns is shown.",
               'table': {'head': ["Row in Ram's table", 'Range across cab, box and drivetrain columns'],
                         'rows': [['Ground clearance, without skid plate', '8.3 to 8.7 in', 1],
                                  ['Ground clearance, front axle', '7.8 to 8.2 in', 1],
                                  ['Ground clearance, rear axle', '8.6 to 8.7 in', 1]]}}],
 'check': ['Other tire sizes, the air suspension and a lift or levelling kit change the clearance of your own truck.',
           'Running boards and a hitch hang lower than the body: measure them too before rough ground.',
           'Measure on level ground with the load you normally carry.'],
 'related': ['lift-kits', 'running-boards', 'hitches'],
 'sources': [('Ram, 2019 Ram 1500 catalog (eBrochure)',
              'https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/global/pdf/brochure/19MY%20Ram%201500%20DT%20eBrochure.pdf')],
 'reviewed': '2026-12-10'}
