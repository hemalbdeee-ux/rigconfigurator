"""Generation spec page: Tesla Model Y hitch receiver size, 2020 to present. Figures copied from the Towing and Accessories page of both editions of Tesla's Model Y Owner's Manual (2020-2024 and 2025+), each read twice."""
KIND = "generation"
GEN = '2020-present'
KEY = ('tesla', 'model-y', 'hitch-receiver-size')
MAKE, MODEL, TOPIC_LABEL = 'Tesla', 'Model Y', 'Hitch receiver size'
PUBLISH = True
PUBLISH_AT = '2026-12-16'

TITLE = '2020–2026 Tesla Model Y Hitch Receiver Size'
SEO_TITLE = '2020–2026 Tesla Model Y Hitch Receiver Size: 2 in x 2 in'
META = "Tesla Model Y hitch receiver size from Tesla's owner's manuals: the towing package has a 2 in x 2 in receiver, rated 160 lb vertical load for carriers."

FAQ = [('What size hitch receiver does a Tesla Model Y have?',
  "The towing package includes a 2 in x 2 in (5 cm x 5 cm) hitch receiver, in both editions of Tesla's Model Y owner's manual."),
 ('How much weight can a bike rack on the Model Y hitch carry?',
  'Tesla says the hitch receiver is designed to support vertical loads up to 160 lb (72 kg) when carrying accessories.'),
 ('Does the Model Y come with a ball mount?', 'No. Tesla says the Model Y towing package does not include a ball mount.'),
 ('What ball mount fits?', 'Tesla says the receiver supports a ball mount with a length of up to 8.5 in (22 cm) and a rise of up to 0.75 in (2 cm).'),
 ('What hitch class is it?', "Tesla's manual gives the receiver size but does not name a hitch class.")]

PAGE = {'gen_label': '2020–2026',
 'answer': "The Tesla Model Y towing package includes a 2 in x 2 in (5 cm x 5 cm) hitch receiver, according to both editions of Tesla's owner's manual (2020-2024 and "
           '2025+). Used for an accessory carrier, the receiver is designed for vertical loads up to 160 lb (72 kg).',
 'covers': "Model years 2020 to 2024, and 2025 and 2026 (the two editions of Tesla's Model Y owner's manual: 2020-2024 and 2025+)",
 'not_covered': "A hitch class: Tesla's manual does not name one. Towing capacity and tongue weight have their own page.",
 'years': {'2020': 'receiver', '2021': 'receiver', '2022': 'receiver', '2023': 'receiver', '2024': 'receiver', '2025': 'receiver', '2026': 'receiver'},
 'sections': [{'id': 'receiver',
               'h': 'Model Y hitch receiver (towing package)',
               'table': {'head': ['Item', "As Tesla's manual prints it"],
                         'rows': [['Hitch receiver', '2 in x 2 in (5 cm x 5 cm), included in the towing package', [1, 2]],
                                  ['Vertical load when carrying accessories', 'Up to 160 lb (72 kg)', [1, 2]],
                                  ['Ball mount', 'Not included in the towing package', [1, 2]],
                                  ['Ball mount length the receiver supports', 'Up to 8.5 in (22 cm)', [1, 2]],
                                  ['Ball mount rise the receiver supports', 'Up to 0.75 in (2 cm)', [1, 2]]]},
               'notes': ['Source 1 is the 2025+ edition of the manual and source 2 the 2020-2024 edition; both print the same figures.',
                         'The towing package also includes wiring for an accessory carrier with lights.']}],
 'check': ['Check that your Model Y has the towing package before buying a hitch-mounted carrier.',
           'Add the weight of the carrier to the weight of what it carries and keep the total within 160 lb.',
           "Choose a ball mount within Tesla's length and rise limits.",
           "Your owner's manual and the labels on your own vehicle override this page."],
 'related': ['hitches', 'bike-racks', 'cargo-boxes'],
 'sources': [("Tesla, Model Y Owner's Manual (2025+ edition, North America), Towing and Accessories",
              'https://www.tesla.com/ownersmanual/modely/en_us/GUID-F5C80FF5-8DE3-4750-8BAF-0DCC0CFA0C5C.html'),
             ("Tesla, Model Y Owner's Manual (2020-2024 edition, North America), Towing and Accessories",
              'https://www.tesla.com/ownersmanual/2020_2024_modely/en_us/GUID-F5C80FF5-8DE3-4750-8BAF-0DCC0CFA0C5C.html')],
 'reviewed': '2026-12-12'}
