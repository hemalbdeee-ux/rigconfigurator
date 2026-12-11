"""Spec page: Volkswagen Atlas ground clearance. Figures copied from Volkswagen's 2026 Atlas technical specification sheet."""
KEY = ('volkswagen', 'atlas', 'ground-clearance')
MAKE, MODEL, TOPIC_LABEL = 'Volkswagen', 'Atlas', 'Ground clearance'
PUBLISH = True
PUBLISH_AT = '2026-12-05'

TITLE = 'VW Atlas Ground Clearance: 6.3 Inches (2026)'
SEO_TITLE = 'VW Atlas Ground Clearance: 6.3 Inches (2026)'
META = "Volkswagen Atlas ground clearance from VW's 2026 technical specifications: 6.3 inches with front-wheel drive (160 mm) and with all-wheel drive (159 mm)."

FAQ = [('What is the ground clearance of a 2026 VW Atlas?', '6.3 inches. Volkswagen prints 6.3 in / 160 mm for the 2.0T FWD and 6.3 in / 159 mm for the 2.0T AWD.'), ('Does AWD raise the Atlas?', 'No. The sheet prints 6.3 inches in both columns; the millimeter figures differ by one.'), ('Does the Peak Edition sit higher?', 'The sheet prints one ground clearance figure per drivetrain and none by trim.')]

PAGE = {'answer': "The 2026 Volkswagen Atlas has 6.3 inches of ground clearance with front-wheel drive and with all-wheel drive, according to Volkswagen's technical specifications. In millimeters the sheet prints 160 for FWD and 159 for AWD.", 'covers': 'Model year 2026', 'not_covered': "2027 and 2018 to 2025 model years, and the Atlas Cross Sport: Volkswagen's sheets for those are not on this page yet.", 'sections': [{'id': 'clearance', 'h': 'Ground clearance (2026)', 'table': {'head': ["Row on VW's sheet", '2.0T FWD', '2.0T AWD'], 'rows': [['Ground Clearance (in/mm)', '6.3 / 160', '6.3 / 159', 1]]}, 'notes': ['Volkswagen prints one figure per drivetrain column and no separate figure for any trim.']}], 'check': ['Ground clearance changes with tire size, load and anything fitted under the body after the factory.', 'To check your own vehicle, park on level ground and measure from the ground to the lowest fixed point under the body.', "Your owner's manual and the labels on your own vehicle override this page."], 'related': ['running-boards', 'hitches', 'roof-racks'], 'sources': [('Volkswagen, 2026 Atlas Technical Specifications (media.vw.com)', 'https://media.vw.com/assets/applications/original/19808-2026-atlas-tech-specs-final-towing-update.pdf')], 'reviewed': '2026-12-02'}
