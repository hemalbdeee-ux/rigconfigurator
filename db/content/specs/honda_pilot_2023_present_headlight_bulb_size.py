"""Generation spec page: 2023-present Honda Pilot headlight bulb type. Covers 2023 to 2026; figures copied from the specifications page of Honda's online owner's manual for each model year (each read twice)."""
KIND = "generation"
GEN = '2023-present'
KEY = ('honda', 'pilot', 'headlight-bulb-size')
MAKE, MODEL, TOPIC_LABEL = 'Honda', 'Pilot', 'Headlight bulb size'
PUBLISH = True
PUBLISH_AT = '2026-12-17'

TITLE = '2023–2026 Honda Pilot Headlight Bulb Type by Model Year'
SEO_TITLE = '2023–2026 Honda Pilot Headlight Bulb Size: LED'
META = "2023 to 2026 Honda Pilot headlight bulbs from Honda's owner's manuals: low and high beams are LED in every year; back-up and rear turn bulbs are 21 W."

FAQ = [('What headlight bulb does a 2023 to 2026 Honda Pilot use?',
  "None with a bulb size. Honda's owner's manual for each year lists the low beam and high beam headlights as LED."),
 ('Are the fog lights LED too?', 'Yes. The manuals list the fog lights as LED; the 2023, 2024 and 2025 manuals mark them as not available on all models.'),
 ('Which exterior lights use a replaceable bulb?',
  'The back-up lights (21 W) and the rear turn signal lights (21 W, amber). The 2026 manual adds the bulb types W21W and WY21W.'),
 ('Are the brake lights and taillights LED?',
  'Yes, in all four manuals, along with the front turn signals, the parking/daytime running lights and the rear license plate light.'),
 ('Can I replace an LED headlight myself?',
  "This page does not cover the procedure. An LED headlight has no separate bulb to change; see your owner's manual or a Honda dealer.")]

PAGE = {'gen_label': '2023–2026',
 'answer': "A 2023 to 2026 Honda Pilot has LED low beam and high beam headlights, by Honda's owner's manual for each model year, so there is no headlight bulb size to "
           'look up. The exterior lights listed with a bulb are the back-up lights and rear turn signals, both 21 W.',
 'covers': 'Model years 2023, 2024, 2025 and 2026',
 'not_covered': 'Interior light bulbs and replacement procedures: not on this page.',
 'years': {'2026': 'lights', '2025': 'lights', '2024': 'lights', '2023': 'lights'},
 'sections': [{'id': 'lights',
               'h': '2023 to 2026 Pilot exterior lights',
               'table': {'head': ['Light', '2023, 2024 and 2025 manuals', '2026 manual'],
                         'rows': [['Headlights (low beam)', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Headlights (high beam)', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Fog lights', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Front turn signal lights', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Parking/daytime running lights', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Brake lights', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Taillights', 'LED', 'LED', [1, 2, 3, 4]],
                                  ['Back-up lights', '21 W', '21 W (W21W)', [1, 2, 3, 4]],
                                  ['Rear turn signal lights', '21 W (Amber)', '21 W Amber (WY21W)', [1, 2, 3, 4]],
                                  ['Rear license plate light', 'LED', 'LED', [1, 2, 3, 4]]]},
               'notes': ["The specifications page of Honda's online owner's manual was read for each of the four model years.",
                         'The 2023, 2024 and 2025 manuals mark the fog lights as not available on all models.']}],
 'check': ['Look at the lamp before buying a bulb: an LED unit has no separate bulb to replace.',
           "For the back-up and rear turn signal bulbs, match the wattage and type in your owner's manual.",
           'Check that both sides work after any replacement.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['led-light-bars', 'dash-cams', 'floor-mats'],
 'sources': [("Honda, Pilot 2026 online owner's manual (00X31-T90-6300), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902626iom/enu/details/131293047-16992.html'),
             ("Honda, Pilot 2025 online owner's manual (00X31-T90-6211), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902525iom/enu/details/131247047-16992.html'),
             ("Honda, Pilot 2024 online owner's manual (00X31-T90-6101), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/OM/AH/AT902424IOM/enu/details/131247047-16992.html'),
             ("Honda, Pilot 2023 online owner's manual (00X31-T90-6011), Specifications",
              'https://techinfo.honda.com/rjanisis/pubs/om/ah/at902323iom/enu/details/131247047-16992.html')],
 'reviewed': '2026-12-13'}
