"""Generation spec page: 2007-2021 Toyota Tundra ground clearance. Covers model year 2021; figures copied from Toyota's 2021 brochure specification table."""
KIND = "generation"
GEN = "2007-2021"
KEY = ("toyota", "tundra", 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tundra", 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-12'

TITLE = '2021 Toyota Tundra Ground Clearance'
SEO_TITLE = '2021 Toyota Tundra Ground Clearance by Grade'
META = "2021 Toyota Tundra ground clearance from Toyota's own table: 10.0 to 10.6 inches, depending on cab, grade and drivetrain."

FAQ = [('What is the ground clearance of a 2021 Toyota Tundra?',
  "Between 10.0 and 10.6 in, by Toyota's 2021 table. Most 4x4 versions are listed at 10.4 or 10.6 in."),
 ('What is the ground clearance of a 2021 Tundra TRD Pro?', '10.6 in, as a Double Cab and as a CrewMax. Toyota lists the TRD Pro as 4x4 only.'),
 ('Does the 4x4 sit higher than the 4x2?',
  'In most columns, yes: for example 10.2 in (4x2) against 10.6 in (4x4) for the Double Cab SR and SR5. The CrewMax Platinum and 1794 Edition are listed at '
  '10.4 in either way.'),
 ('Does Toyota list approach and departure angles?', 'Not in the 2021 brochure table.')]

PAGE = {'gen_label': '2021',
 'answer': "A 2021 Toyota Tundra has 10.0 to 10.6 inches of ground clearance, depending on cab, grade and drivetrain, by Toyota's specification table. The TRD "
           'Pro is listed at 10.6 in.',
 'covers': 'Model year 2021',
 'not_covered': "2007 to 2020: Toyota's tables for these years are not on this page yet. Approach, departure and breakover angles are not printed in Toyota's "
                '2021 table.',
 'years': {'2021': 'y2021'},
 'sections': [{'id': 'y2021',
               'h': '2021 Tundra ground clearance',
               'intro': 'Figures are copied cell by cell. Toyota labels each row 4x2/4x4: the figure before the slash is 4x2, the one after is 4x4. A dash '
                        'means Toyota lists no figure. Figures are in inches.',
               'table': {'head': ['Cab', 'Grade', 'Ground clearance (4x2/4x4)'],
                         'rows': [['Double Cab', 'SR', '10.2*/10.6', 1],
                                  ['Double Cab', 'SR5', '10.2*/10.6', 1],
                                  ['Double Cab', 'Limited', '10.2/10.4', 1],
                                  ['Double Cab', 'TRD Pro', '—/10.6', 1],
                                  ['CrewMax', 'SR5', '10.2/10.6', 1],
                                  ['CrewMax', 'Limited', '10.0/10.4', 1],
                                  ['CrewMax', 'Platinum', '10.4/10.4', 1],
                                  ['CrewMax', '1794 Edition', '10.4/10.4', 1],
                                  ['CrewMax', 'TRD Pro', '—/10.6', 1]]},
               'notes': ["The asterisk on two cells is Toyota's; the brochure prints no footnote for it.",
                         "The table's column title reads 1974 Edition; the rest of the brochure names the grade 1794 Edition."]}],
 'check': ['Ground clearance changes with tire size, load and suspension: measure from level ground to the lowest point under your own truck if the exact '
           'figure matters.',
           'A hitch receiver, skid plates and running boards can sit lower than the figure a maker publishes.',
           "The specifications section of your owner's manual gives the figure for your own truck.",
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['lift-kits', 'running-boards'],
 'sources': [('Toyota, 2021 Tundra eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/tundra_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
