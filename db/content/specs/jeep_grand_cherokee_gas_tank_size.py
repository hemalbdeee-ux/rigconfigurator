"""Spec page: Jeep Grand Cherokee fuel tank size. Figures copied from Jeep's 2026 Grand Cherokee FAQ on jeep.com and Jeep's 2014 Grand Cherokee Buyer's Guide."""
KEY = ('jeep', 'grand-cherokee', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Jeep', 'Grand Cherokee', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-02'

TITLE = 'Jeep Grand Cherokee Gas Tank Size: 23 Gallons (2026), 24.6 Gallons (2014)'
SEO_TITLE = 'Jeep Grand Cherokee Gas Tank Size: 23 Gallons (2026)'
META = "Jeep Grand Cherokee gas tank size from Jeep's own documents: 23 gallons for 2026 and 24.6 gallons for 2014. Regular unleaded is recommended for 2026."

FAQ = [('How big is the gas tank on a 2026 Jeep Grand Cherokee?', '23 gallons, by the FAQ on jeep.com. Jeep names regular unleaded gasoline as the recommended fuel.'), ('How big was the gas tank on a 2014 Grand Cherokee?', "24.6 gallons, by Jeep's 2014 Buyer's Guide, which lists the same tank for all four trims."), ('Can I pump a full 23 gallons?', 'Usually not. The low-fuel warning comes on with fuel still in the tank, so a fill-up takes less than the listed capacity.')]

PAGE = {'answer': 'The 2026 Jeep Grand Cherokee holds 23 gallons of gasoline in its fuel tank, according to Jeep. The 2014 Grand Cherokee had a 24.6-gallon tank.', 'covers': 'Model years 2014 and 2026', 'not_covered': "2015 to 2025 and 2027: Jeep's documents for those model years have not been read for this page yet.", 'sections': [{'id': 'fuel', 'h': 'Fuel tank capacity', 'table': {'head': ['Model year', 'Fuel tank', 'What Jeep adds'], 'rows': [['2026', '23 gal', 'Regular unleaded gasoline is the recommended fuel', 1], ['2014', '24.6 gal', 'Listed for Laredo, Limited, Overland and Summit', 2]]}}], 'check': ["The fuel type is in your owner's manual and usually inside the fuel door.", 'To estimate range, multiply the gallons you actually pump by your own average miles per gallon, not the listed capacity.', "Your owner's manual and the labels on your own vehicle override this page."], 'related': ['floor-mats', 'cargo-boxes'], 'sources': [('Jeep, 2026 Jeep Grand Cherokee FAQ (jeep.com, read 30 Nov 2026)', 'https://www.jeep.com/grand-cherokee/faq.html'), ("Jeep, 2014 Grand Cherokee Buyer's Guide, specifications (PDF, jeep.com)", 'https://www.jeep.com/assets/pdf/grand_cherokee_specs.pdf')], 'reviewed': '2026-11-30'}
