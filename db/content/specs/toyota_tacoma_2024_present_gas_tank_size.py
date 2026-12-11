"""Generation spec page: 2024-present Toyota Tacoma fuel tank size. Covers model year 2024; figures copied from Toyota's 2024 brochure specification table."""
KIND = "generation"
GEN = "2024-present"
KEY = ("toyota", "tacoma", 'gas-tank-size')
MAKE, MODEL, TOPIC_LABEL = "Toyota", "Tacoma", 'Gas tank size'
PUBLISH = True
PUBLISH_AT = '2026-12-11'

TITLE = '2024 Toyota Tacoma Gas Tank Size: 18.2 Gallons'
SEO_TITLE = '2024 Toyota Tacoma Gas Tank Size: 18.2 Gallons'
META = "2024 Toyota Tacoma fuel tank size from Toyota's own table: 18.2 gallons for every cab and grade, i-FORCE and i-FORCE MAX hybrid alike."

FAQ = [('How big is the gas tank on a 2024 Toyota Tacoma?', "18.2 gallons, for every cab and grade in Toyota's 2024 specification table."),
 ('Does the 2024 Tacoma hybrid have a smaller tank?', 'No. Toyota prints 18.2 gallons for both the i-FORCE 2.4L and the i-FORCE MAX 2.4L hybrid.'),
 ('Is the tank the same for 2025 and 2026?', "This page does not say. Toyota's 2025 and 2026 releases print no fuel tank figure."),
 ('Why does my truck take less than 18.2 gallons at the pump?',
  "The low fuel warning comes on with fuel still in the tank. Your owner's manual gives the tank capacity for your truck.")]

PAGE = {'gen_label': '2024',
 'answer': "The 2024 Toyota Tacoma has an 18.2-gallon fuel tank in every cab and grade, by Toyota's specification table. The figure is the same for the "
           'i-FORCE 2.4L and the i-FORCE MAX hybrid.',
 'covers': 'Model year 2024',
 'not_covered': "2025 and 2026: Toyota's specification tables for these years are not on this page yet.",
 'years': {'2024': 'y2024'},
 'sections': [{'id': 'y2024',
               'h': '2024 Tacoma fuel tank size',
               'intro': 'Toyota prints one fuel tank row with a figure for each powertrain a grade comes with. A dash means the grade is not listed with that '
                        'powertrain.',
               'table': {'head': ['Cab', 'Grade', 'i-FORCE 2.4L', 'i-FORCE MAX 2.4L'],
                         'rows': [['XtraCab', 'SR', '18.2 gal', '—', 1],
                                  ['XtraCab', 'SR5', '18.2 gal', '—', 1],
                                  ['XtraCab', 'TRD PreRunner', '18.2 gal', '—', 1],
                                  ['Double Cab', 'SR', '18.2 gal', '—', 1],
                                  ['Double Cab', 'SR5', '18.2 gal', '—', 1],
                                  ['Double Cab', 'TRD Sport', '18.2 gal', '18.2 gal', 1],
                                  ['Double Cab', 'TRD Off-Road', '18.2 gal', '18.2 gal', 1],
                                  ['Double Cab', 'Limited', '18.2 gal', '18.2 gal', 1],
                                  ['Double Cab', 'Trailhunter', '—', '18.2 gal', 1],
                                  ['Double Cab', 'TRD Pro', '—', '18.2 gal', 1]]}}],
 'check': ["The specifications section of your owner's manual gives the fuel tank capacity for your own truck.",
           "The fuel type and minimum octane are printed inside the fuel filler door and in the owner's manual.",
           'Range depends on load, speed and towing: a trailer cuts it sharply.',
           "Your owner's manual and the labels on your own truck override this page."],
 'related': ['hitches', 'bed-racks'],
 'sources': [('Toyota, 2024 Tacoma eBrochure, specifications table', 'https://www.toyota.com/content/dam/toyota/brochures/pdf/2024/tacoma_ebrochure.pdf')],
 'reviewed': '2026-12-08'}
