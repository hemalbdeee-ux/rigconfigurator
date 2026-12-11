"""Generation spec page: 2024-present Toyota Tacoma ground clearance. Covers model year 2024; figures copied from Toyota's 2024 Tacoma press release. Toyota's 2024 brochure table prints no ground clearance."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024 Toyota Tacoma Ground Clearance'
SEO_TITLE = '2024 Toyota Tacoma Ground Clearance (Toyota Figures)'
META = '2024 Toyota Tacoma ground clearance as Toyota states it: up to 11 inches on the TRD Pro, with approach, breakover and departure angles.'

FAQ = [('What is the ground clearance of a 2024 Toyota Tacoma?',
  "Toyota's 2024 release states that running ground clearance maxes out at 11 inches on the TRD Pro. It gives no figure for the other grades."),
 ('What are the approach and departure angles of the 2024 Tacoma TRD Pro?',
  'Toyota states up to a 33.8-degree approach, 23.5-degree breakover and 25.7-degree departure angle on the TRD Pro without the tow package.'),
 ("Does Toyota's 2024 brochure list ground clearance?",
  'No. The 2024 brochure specification table prints overall dimensions and bed dimensions, but no ground clearance or angles.'),
 ('What about 2025 and 2026?', "Toyota's 2025 and 2026 releases print no ground clearance figure, so those years are not on this page.")]

PAGE = {'gen_label': '2024',
 'answer': "Toyota states that running ground clearance on the 2024 Tacoma maxes out at 11 inches, on the TRD Pro. Toyota's 2024 documents read for this page "
           'give no ground clearance figure for the other grades.',
 'covers': 'Model year 2024 (TRD Pro figure only)',
 'not_covered': "Ground clearance of the other 2024 grades, and all figures for 2025 and 2026: Toyota's brochure table and releases for those do not print "
                'them.',
 'years': {'2024': 'y2024'},
 'sections': [{'id': 'y2024',
               'h': '2024 Tacoma ground clearance and angles',
               'table': {'head': ['What Toyota states', 'Grade and condition', 'Figure'],
                         'rows': [['Running ground clearance, maximum', 'TRD Pro', '11 in', 1],
                                  ['Approach angle', 'TRD Pro without the tow package', 'Up to 33.8 degrees', 1],
                                  ['Breakover angle', 'TRD Pro without the tow package', 'Up to 23.5 degrees', 1],
                                  ['Departure angle', 'TRD Pro without the tow package', 'Up to 25.7 degrees', 1]]},
               'notes': ["The figures come from Toyota's release of 18 May 2023, published before the 2024 truck went on sale.",
                         "Toyota's 2024 brochure specification table prints no ground clearance row."]}],
 'check': ['Ground clearance changes with tire size, load and suspension: measure from level ground to the lowest point under your own truck if the exact '
           'figure matters.',
           'A hitch receiver, skid plates and running boards can sit lower than the figure a maker publishes.',
           "Look in the specifications section of your owner's manual for the figure for your grade.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['lift-kits', 'running-boards'],
 'sources': [('Toyota Newsroom, 2024 Toyota Tacoma is the Ultimate Adventure Machine (18 May 2023)',
              'https://pressroom.toyota.com/2024-toyota-tacoma-is-the-ultimate-adventure-machine/')],
 'reviewed': '2026-12-08'}
