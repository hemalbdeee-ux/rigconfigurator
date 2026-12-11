"""Generation spec page: 2005-2015 Toyota Tacoma tire size. Only model year 2015 is covered; tire sizes are copied from Toyota's 2015 Tacoma news release."""
KIND = "generation"
GEN = '2005-2015'
KEY = ("toyota", "tacoma", 'tire-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Tire size'
PUBLISH = True
PUBLISH_AT = '2026-12-10'

TITLE = '2015 Toyota Tacoma Tire Sizes Toyota Published'
SEO_TITLE = "2015 Toyota Tacoma Tire Size (Toyota's Figures)"
META = "2015 Toyota Tacoma tire sizes from Toyota's own release: LT265/70R16 on the TRD Pro, 265/65R17 with the Sport Package, 265/60R18 with the Limited Package."

FAQ = [('What size tires are on a 2015 Tacoma TRD Pro?',
  "BF Goodrich LT265/70R16 All-Terrain KO tires on 16-inch beadlock-style TRD alloy wheels, by Toyota's 2015 release."),
 ('What size tires come with the 2015 Tacoma Sport Package?', '265/65R17 tires on 17-inch alloy wheels.'),
 ('What size tires come with the 2015 Tacoma Limited Package?', '265/60R18 tires on 18-inch wheels.'),
 ('What about the base 2015 Tacoma?',
  "Toyota's 2015 release prints no tire size for the base truck or the other packages. The door-jamb label on the truck gives it.")]

PAGE = {'gen_label': '2015',
 'answer': "Toyota's 2015 Tacoma release prints three tire sizes: LT265/70R16 on the TRD Pro Series, 265/65R17 with the Sport Package and 265/60R18 with the "
           'Limited Package. It gives no size for the base truck.',
 'covers': 'Model year 2015',
 'not_covered': "2005 to 2014: Toyota's documents for these years are not on this page yet. For 2015, the base truck and the other packages: Toyota's release "
                'prints no tire size for them. Tire pressures and load ratings are not covered.',
 'years': {'2015': 'y2015'},
 'sections': [{'id': 'y2015',
               'h': '2015 Tacoma tire sizes',
               'intro': "These are the sizes Toyota's 2015 release names, each with the wheel it is paired with.",
               'table': {'head': ['Version', 'Tire', 'Wheel'],
                         'rows': [['TRD Pro Series', 'BF Goodrich LT265/70R16 All-Terrain KO', '16-in. beadlock-style TRD alloy', 1],
                                  ['Sport Package', '265/65R17', '17-in. alloy', 1],
                                  ['Limited Package', '265/60R18', '18-in.', 1]]},
               'notes': ["Toyota's release also states that the truck carries a full-size spare; it does not print the spare's size."]}],
 'check': ['Read the size molded into the sidewall of the tires on your truck: wheels and tires are often changed after purchase.',
           "The Tire and Loading Information label on the driver's door jamb gives the original tire size and cold inflation pressure for your truck.",
           "When you replace tires, match the load index and speed rating on that label or in the owner's manual, especially if you tow.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'sources': [("Toyota Newsroom, 2015 Toyota Tacoma Shows What It Takes to Remain America's Best-Selling Compact Pickup (10 Sep 2014)",
              'https://pressroom.toyota.com/2015-toyota-tacoma-product-news-release/')],
 'reviewed': '2026-12-07',
 'related': ['lift-kits', 'running-boards', 'floor-mats']}
