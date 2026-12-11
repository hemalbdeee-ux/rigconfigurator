"""Generation spec page: 2005-2015 Toyota Tacoma towing capacity. Only model year 2015 is covered; the figure is copied from Toyota's 2015 Tacoma news release."""
KIND = "generation"
GEN = '2005-2015'
KEY = ("toyota", "tacoma", 'towing-capacity')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Towing capacity'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2015 Toyota Tacoma Towing Capacity'
SEO_TITLE = "2015 Toyota Tacoma Towing Capacity (Toyota's Figure)"
META = "2015 Toyota Tacoma towing capacity from Toyota's own release: up to 6,500 lb for Access Cab models with the V6 Tow Package."

FAQ = [('What is the towing capacity of a 2015 Toyota Tacoma?',
  "Up to 6,500 lb. Toyota's 2015 release gives that maximum for Access Cab models equipped with the V6 Tow Package and calls it SAE-certified."),
 ('How much can a 2015 Tacoma Double Cab or a four-cylinder tow?',
  "Toyota's 2015 release does not print a figure for the Double Cab or for the 2.7-liter four-cylinder, so this page does not give one."),
 ('Which engine is the V6 in the 2015 Tacoma?', "Toyota's release lists a 4.0-liter DOHC V6 with 236 hp and 266 lb-ft of torque."),
 ('Is this the limit for my truck?',
  "It is the lineup maximum Toyota published. The limit for your truck is in its owner's manual and on its door-jamb labels.")]

PAGE = {'gen_label': '2015',
 'answer': "A 2015 Toyota Tacoma tows up to 6,500 lb. Toyota's 2015 release gives that SAE-certified maximum for Access Cab models equipped with the V6 Tow "
           'Package; it prints no figure for other versions.',
 'covers': 'Model year 2015',
 'not_covered': "2005 to 2014: Toyota's documents for these years are not on this page yet. For 2015, Toyota's release gives no towing figure for the Double "
                'Cab or the four-cylinder engine.',
 'years': {'2015': 'y2015'},
 'sections': [{'id': 'y2015',
               'h': '2015 Tacoma towing capacity',
               'intro': "Toyota's 2015 Tacoma release states one towing figure, with its conditions.",
               'table': {'head': ['Version, as Toyota states it', 'Maximum towing capacity'],
                         'rows': [['Access Cab with the V6 Tow Package', 'Up to 6,500 lb (SAE-certified)', 1]]},
               'notes': ['The figure applies only with the V6 Tow Package. A truck without that package is not covered by this figure.']}],
 'check': ['Confirm that your truck has the 4.0-liter V6 and the V6 Tow Package before relying on the 6,500 lb figure.',
           "Read the towing section of your owner's manual: it lists the limit for your cab, engine and drivetrain, and the tongue weight limit.",
           "Check the labels on the driver's door jamb for the weight ratings of your own truck.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [("Toyota Newsroom, 2015 Toyota Tacoma Shows What It Takes to Remain America's Best-Selling Compact Pickup (10 Sep 2014)",
              'https://pressroom.toyota.com/2015-toyota-tacoma-product-news-release/')],
 'reviewed': '2026-12-07',
 'related': ['hitches', 'bed-racks', 'tonneau-covers']}
