"""Generation spec page: 2021-present Ford Bronco battery, model year by model year. Figures copied from Ford's 2022, 2025 and 2026 technical specification sheets."""
KIND = 'generation'
GEN = '2021-present'
KEY = ('ford', 'bronco', 'battery-size')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Bronco', 'Battery size'
PUBLISH = True
PUBLISH_AT = '2026-12-09'

TITLE = '2022, 2025 and 2026 Ford Bronco Battery Size by Model Year'
SEO_TITLE = '2022, 2025 and 2026 Ford Bronco Battery Size by Year'
META = "Ford Bronco battery from Ford's 2022, 2025 and 2026 spec sheets: a single H7 AGM battery rated 80 Ah and 800 cold-cranking amps."

FAQ = [('What size battery does a Ford Bronco take?', "Ford's 2022 and 2026 sheets list an H7 AGM battery rated 80 amp-hours and 800 cold-cranking amps."),
 ('Is the Bronco battery an AGM?', "Yes, Ford's 2022 and 2026 sheets both print H7 AGM."),
 ('Is the battery the same for every Bronco engine?',
  'In these sheets, yes: the 2022 sheet prints the same battery for the 2.3L and 2.7L, and the 2026 sheet for the 2.3L, 2.7L and 3.0L.'),
 ('What does the 2025 sheet say?', 'It prints the ratings, 80 amp-hours and 800 cold-cranking amps at 0°F, without a group size.')]

PAGE = {'gen_label': '2022, 2025 and 2026',
 'answer': "A Ford Bronco has a single H7 AGM battery rated 80 Ah and 800 cold-cranking amps, by Ford's 2022 and 2026 specification sheets. The 2025 sheet "
           'prints the same 80 Ah and 800 CCA ratings without naming the group size.',
 'covers': 'Model years 2022, 2025 and 2026',
 'not_covered': "Model years 2021, 2023 and 2024: Ford's sheets for those years are not on this page yet. Battery dimensions and terminal layout are not in "
                "Ford's sheets.",
 'years': {'2026': 'y2026', '2025': 'y2025', '2022': 'y2022'},
 'sections': [{'id': 'y2026',
               'h': '2026 Bronco battery',
               'table': {'head': ['Engine', 'Battery', 'Capacity', 'Cold-cranking amps'],
                         'rows': [['2.3L EcoBoost I-4', 'Single, H7 AGM', '80 Ah', '800 CCA', 1],
                                  ['2.7L EcoBoost V6', 'Single, H7 AGM', '80 Ah', '800 CCA', 1],
                                  ['3.0L EcoBoost V6', 'Single, H7 AGM', '80 Ah', '800 CCA', 1]]}},
              {'id': 'y2025',
               'h': '2025 Bronco battery',
               'table': {'head': ['Item', 'Figure'], 'rows': [['Ampere-hour rating', '80', 2], ['Cold-cranking amps at 0°F', '800', 2]]},
               'notes': ["Ford's 2025 sheet prints no battery group size."]},
              {'id': 'y2022',
               'h': '2022 Bronco battery',
               'table': {'head': ['Engine', 'Battery', 'Capacity', 'Cold-cranking amps'],
                         'rows': [['2.3L EcoBoost I-4', 'Group H7 AGM', '80 Ah', '800 CCA', 3], ['2.7L EcoBoost V6', 'Group H7 AGM', '80 Ah', '800 CCA', 3]]}}],
 'check': ['Read the label on the battery in your Bronco: it shows the group size, the amp-hour rating and the cold-cranking amps.',
           'Replace an AGM battery with an AGM battery of the same group size.',
           "The battery section of your owner's manual gives the replacement procedure for your year.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['led-light-bars', 'dash-cams'],
 'reviewed': '2026-12-06',
 'sources': [('Ford, 2026 Bronco Technical Specifications (v1.0, 18 Feb 2026)',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2026/specs/2026_Ford_Bronco_Technical_Specifications.pdf'),
             ('Ford, 2025 Bronco Specs and Dimensions',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Bronco-Technical-Specifications.pdf'),
             ('Ford, 2022 Bronco Two- and Four-Door Technical Specifications',
              'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2022/specs/2022-Ford-Bronco-Technical-Specifications.pdf')]}
