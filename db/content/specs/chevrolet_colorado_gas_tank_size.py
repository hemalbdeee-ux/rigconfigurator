"""Spec page: Chevrolet Colorado gas tank size. Figures copied from Chevrolet's 2023 Colorado eBrochure."""
KEY = ('chevrolet', 'colorado', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Chevrolet', 'Colorado', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-04'

TITLE = 'Chevy Colorado Gas Tank Size: 21.4 Gallons (2023)'
SEO_TITLE = 'Chevy Colorado Gas Tank Size: 21.4 Gallons (2023)'
META = "Chevy Colorado gas tank size from Chevrolet's 2023 brochure: 21.4 gallons, one figure for every trim and engine."

FAQ = [('How big is the gas tank on a Chevy Colorado?', "21.4 gallons on the 2023 model, by Chevrolet's brochure."), ('Is the tank the same on every trim?', 'The 2023 brochure prints one fuel tank figure, with no split by trim, engine or drive.'), ('What about 2024 and later?', "Chevrolet's 2026 Colorado page prints no fuel tank figure, so later years are not on this page yet.")]

PAGE = {'answer': "The 2023 Chevrolet Colorado has a 21.4-gallon fuel tank, according to Chevrolet's brochure. Chevrolet labels the figure approximate and prints it once for all models.", 'covers': 'Model year 2023', 'not_covered': '2024 and later model years and 2022 and earlier: no Chevrolet document with a fuel tank figure for those years is on this page yet.', 'sections': [{'id': 'tank', 'h': 'Fuel tank capacity (2023)', 'table': {'head': ['Models', 'Fuel tank'], 'rows': [['All 2023 Colorado models', '21.4 gal', 1]]}, 'notes': ['The row is labeled "Fuel tank (approximate)" in the Maximum Capacities block of the brochure.']}], 'check': ["The capacities section of your owner's manual gives the tank size for your model year.", 'The low-fuel light comes on with fuel still in the tank, so a fill-up from the warning takes less than the listed capacity.', "Your owner's manual and the labels on your own vehicle override this page."], 'related': ['tonneau-covers', 'floor-mats'], 'sources': [('Chevrolet, 2023 Colorado eBrochure, specifications pages (PDF, chevrolet.com)', 'https://www.chevrolet.com/content/dam/chevrolet/na/us/english/index/shopping-tools/download-catalog/11-pdf/2023-chevrolet-colorado-ebrochure.pdf')], 'reviewed': '2026-12-01'}
