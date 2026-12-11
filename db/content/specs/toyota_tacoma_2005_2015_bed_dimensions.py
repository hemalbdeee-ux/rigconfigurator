"""Generation spec page: 2005-2015 Toyota Tacoma bed dimensions. Only model year 2015 is covered; bed lengths are copied from Toyota's 2015 Tacoma news release."""
KIND = "generation"
GEN = '2005-2015'
KEY = ("toyota", "tacoma", 'bed-dimensions')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Bed dimensions'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2015 Toyota Tacoma Bed Length by Cab'
SEO_TITLE = "2015 Toyota Tacoma Bed Length by Cab (Toyota's Figures)"
META = "2015 Toyota Tacoma bed length from Toyota's own release: 73.5 in on the Access Cab, 60.3 or 73.5 in on the Double Cab."

FAQ = [('How long is the bed on a 2015 Toyota Tacoma?',
  '73.5 inches on the Access Cab. The Double Cab has a 60.3-inch bed on the 127.4-inch wheelbase or the 73.5-inch bed on the 140.6-inch wheelbase.'),
 ('How can I tell which Double Cab bed I have?',
  'By wheelbase: Toyota pairs the 60.3-inch bed with the 127.4-inch wheelbase and the 73.5-inch bed with the 140.6-inch wheelbase. Measuring the bed floor '
  'settles it.'),
 ('How wide and deep is the 2015 Tacoma bed?', "Toyota's 2015 release prints bed lengths only. Width and depth are not on this page.")]

PAGE = {'gen_label': '2015',
 'answer': 'The 2015 Toyota Tacoma Access Cab has a 73.5-inch bed. The Double Cab comes with a 60.3-inch bed on the 127.4-inch wheelbase or the 73.5-inch bed '
           "on the 140.6-inch wheelbase, by Toyota's 2015 release.",
 'covers': 'Model year 2015',
 'not_covered': "2005 to 2014: Toyota's documents for these years are not on this page yet. Bed width and depth: Toyota's 2015 release prints bed lengths "
                'only.',
 'years': {'2015': 'y2015'},
 'sections': [{'id': 'y2015',
               'h': '2015 Tacoma bed length',
               'intro': "Toyota's 2015 release gives the bed length for each cab together with its wheelbase.",
               'table': {'head': ['Cab', 'Wheelbase', 'Bed length'],
                         'rows': [['Access Cab', '127.4 in', '73.5 in', 1],
                                  ['Double Cab', '127.4 in', '60.3 in', 1],
                                  ['Double Cab', '140.6 in', '73.5 in', 1]]}}],
 'check': ['Measure the bed floor from the bulkhead to the inside of the closed tailgate before ordering a tonneau cover or bed rack.',
           'Covers and racks are sold by bed length, so match the 60.3-inch or 73.5-inch figure, not the cab name alone.',
           'A bed liner or bed-rail system changes the usable inside size; measure with it in place.',
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [("Toyota Newsroom, 2015 Toyota Tacoma Shows What It Takes to Remain America's Best-Selling Compact Pickup (10 Sep 2014)",
              'https://pressroom.toyota.com/2015-toyota-tacoma-product-news-release/')],
 'reviewed': '2026-12-07',
 'related': ['tonneau-covers', 'bed-racks', 'floor-mats']}
