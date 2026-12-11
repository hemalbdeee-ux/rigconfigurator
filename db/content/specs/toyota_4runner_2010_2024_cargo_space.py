"""Generation spec page: 2010-2024 Toyota 4Runner cargo space. Covers 2021, 2022 and 2024; figures copied from the specifications table of Toyota's eBrochure for each of those years, which print the same figures. Which grades have the third row is left out."""
KIND = "generation"
GEN = '2010-2024'
KEY = ('toyota', '4runner', 'cargo-space')
MAKE, MODEL, TOPIC_LABEL = 'Toyota', '4Runner', 'Cargo space'
PUBLISH = True
PUBLISH_AT = '2026-12-14'

TITLE = '2021, 2022 and 2024 Toyota 4Runner Cargo Space: 47.2 cu ft'
SEO_TITLE = '2021, 2022, 2024 Toyota 4Runner Cargo Space: 47.2 cu ft'
META = "Toyota 4Runner cargo space for 2021, 2022 and 2024 from Toyota's own brochures: 47.2 cu ft behind the second row, 89.7 cu ft behind the front seats."

FAQ = [('How much cargo space does a 2024 Toyota 4Runner have?',
  "47.2 cu ft behind the second-row seats and 89.7 cu ft behind the front seats, by Toyota's 2024 specification table."),
 ('Is it the same for 2021 and 2022?', "Yes. Toyota's 2021 and 2022 tables print the same figures in every grade column."),
 ('How much space is there with the sliding rear cargo deck?', '46.3 cu ft behind the second row and 88.8 cu ft behind the front seats.'),
 ('How much space is left behind the third row?', '9.0 cu ft, in the grade columns where Toyota prints a third-row figure.'),
 ('Does cargo volume tell me how much weight I can carry?',
  "No. Toyota's footnote says cargo and load capacity are limited by weight and distribution; the load limit is on the door-jamb label.")]

PAGE = {'gen_label': '2021, 2022, 2024',
 'answer': 'The Toyota 4Runner has 47.2 cu ft of cargo space behind the second-row seats and 89.7 cu ft behind the front seats in model years 2021, 2022 and 2024, by '
           "Toyota's specification tables. With the sliding rear cargo deck the figures are 46.3 and 88.8 cu ft, and 9.0 cu ft remain behind a third row.",
 'covers': 'Model years 2021, 2022 and 2024',
 'not_covered': "2010 to 2020 and 2023: Toyota's documents for these years are not on this page yet. Which grades offer the third row is not on this page: Toyota prints "
                'the third-row figure in only some grade columns, and they could not be matched to grades with certainty.',
 'years': {'2024': 'cargo', '2022': 'cargo', '2021': 'cargo'},
 'sections': [{'id': 'cargo',
               'h': '4Runner interior cargo volume, 2021, 2022 and 2024',
               'intro': "Toyota's tables for the three model years print the same figures.",
               'table': {'head': ["Row in Toyota's table", 'Cargo volume', 'Grade columns'],
                         'rows': [['Behind front/second-row seats', '89.7/47.2 cu ft', 'Every grade column in all three years', [1, 2, 3]],
                                  ['Behind front/second-row seats with sliding deck', '88.8/46.3 cu ft', 'Every grade column in all three years', [1, 2, 3]],
                                  ['Behind front/second/third-row seats', '88.8/46.3/9.0 cu ft', 'Printed in some grade columns only', [1, 2, 3]]]},
               'notes': ["Toyota's footnote on these figures: cargo and load capacity limited by weight and distribution."]}],
 'check': ['Measure the opening and the floor of your own vehicle before buying a cargo liner, drawer system or dog crate: volume figures do not give length and width.',
           'A sliding rear cargo deck or a third row lowers the figure, as the table shows.',
           "The weight you can carry is on the Tire and Loading Information label on the driver's door jamb, not in the volume figure.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['cargo-boxes', 'roof-racks', 'floor-mats'],
 'sources': [('Toyota, 2024 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/4runner_ebrochure.pdf'),
             ('Toyota, 2022 4Runner eBrochure, specifications and features tables', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2022/4runner_ebrochure.pdf'),
             ('Toyota, 2021 4Runner eBrochure, specifications and features tables',
              'https://www.toyota.com/content/dam/toyota/brochures/pdf/2021/4runner_ebrochure.pdf')],
 'reviewed': '2026-12-10'}
