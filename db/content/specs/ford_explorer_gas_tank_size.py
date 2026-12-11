"""Spec page: Ford Explorer gas tank size. Figures copied from Ford's 2025 Explorer technical specification sheet."""
KEY = ('ford', 'explorer', 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = 'Ford', 'Explorer', 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-04'

TITLE = 'Ford Explorer Gas Tank Size: 17.9 or 20.2 Gallons (2025)'
SEO_TITLE = 'Ford Explorer Gas Tank Size: 17.9 or 20.2 Gal (2025)'
META = "Ford Explorer gas tank size from Ford's 2025 spec sheet: 17.9 gallons with the 2.3L EcoBoost I-4 and 20.2 gallons with the 3.0L EcoBoost V6."

FAQ = [('How big is the gas tank on a 2025 Ford Explorer?', '17.9 gallons with the 2.3L EcoBoost I-4 and 20.2 gallons with the 3.0L EcoBoost V6.'), ('Which Explorer has the bigger tank?', 'Any Explorer with the 3.0L EcoBoost V6. Ford prints the fuel capacity by engine, not by trim.'), ('How do I know which engine I have?', "The engine is named on the window sticker and in the owner's manual; the tank size follows from it.")]

PAGE = {'answer': "The 2025 Ford Explorer has a 17.9-gallon fuel tank with the 2.3L EcoBoost I-4 and a 20.2-gallon tank with the 3.0L EcoBoost V6, according to Ford's specification sheet.", 'covers': 'Model year 2025', 'not_covered': "2026 and 2020 to 2024 model years, and earlier generations: Ford's sheets for those years are not on this page yet.", 'sections': [{'id': 'tank', 'h': 'Fuel capacity by engine (2025)', 'table': {'head': ['Engine', 'Fuel capacity'], 'rows': [['2.3L EcoBoost I-4', '17.9 gal', 1], ['3.0L EcoBoost V6', '20.2 gal', 1]]}, 'notes': ['Ford prints the row as "Fuel capacity" in the engine details table, with no footnote.']}], 'check': ["The capacities section of your owner's manual gives the tank size for your engine and model year.", 'The low-fuel light comes on with fuel still in the tank, so a fill-up from the warning takes less than the listed capacity.', "Your owner's manual and the labels on your own vehicle override this page."], 'related': ['floor-mats', 'cargo-boxes'], 'sources': [('Ford, 2025 Explorer Technical Specifications (fromtheroad.ford.com)', 'https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Explorer-Technical-Specs.pdf')], 'reviewed': '2026-12-01'}
