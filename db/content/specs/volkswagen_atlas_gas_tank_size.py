"""Spec page: Volkswagen Atlas gas tank size. Figures copied from Volkswagen's 2026 Atlas technical specification sheet."""
KEY = ('volkswagen', 'atlas', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Volkswagen', 'Atlas', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-05'

TITLE = 'VW Atlas Gas Tank Size: 18.6 Gallons (2026)'
SEO_TITLE = 'VW Atlas Gas Tank Size: 18.6 Gallons (2026)'
META = "Volkswagen Atlas gas tank size from VW's 2026 technical specifications: 18.6 gallons (70.4 L) with front-wheel drive and with all-wheel drive."

FAQ = [('How big is the gas tank on a 2026 VW Atlas?', '18.6 gallons (70.4 liters), the same with front-wheel and all-wheel drive.'), ('Does AWD change the tank size?', 'No. Volkswagen prints 18.6 gal / 70.4 L in both columns.'), ('Why does a fill-up take less than 18.6 gallons?', 'The low-fuel warning comes on with fuel still in the tank, so a fill from the warning takes less than the listed capacity.')]

PAGE = {'answer': "The 2026 Volkswagen Atlas has an 18.6-gallon (70.4 L) fuel tank with either front-wheel or all-wheel drive, according to Volkswagen's technical specifications.", 'covers': 'Model year 2026', 'not_covered': "2027 and 2018 to 2025 model years, and the Atlas Cross Sport: Volkswagen's sheets for those are not on this page yet.", 'sections': [{'id': 'tank', 'h': 'Fuel tank capacity (2026)', 'table': {'head': ["Row on VW's sheet", '2.0T FWD', '2.0T AWD'], 'rows': [['Fuel Tank', '18.6 gal / 70.4 L', '18.6 gal / 70.4 L', 1]]}, 'notes': ['Volkswagen prints the row as "Fuel Tank" under capacities, with no footnote.']}], 'check': ["The capacities section of your owner's manual gives the tank size for your model year.", 'The low-fuel light comes on with fuel still in the tank, so a fill-up from the warning takes less than the listed capacity.', "Your owner's manual and the labels on your own vehicle override this page."], 'related': ['floor-mats', 'cargo-boxes'], 'sources': [('Volkswagen, 2026 Atlas Technical Specifications (media.vw.com)', 'https://media.vw.com/assets/applications/original/19808-2026-atlas-tech-specs-final-towing-update.pdf')], 'reviewed': '2026-12-02'}
