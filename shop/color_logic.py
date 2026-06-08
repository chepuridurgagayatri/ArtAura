def suggest_wall_color(furniture_color):
    if not furniture_color:
        return None

    # Standardize the input (lowercase)
    furniture = furniture_color.strip().lower()

    # 🎨 Professional Color Mapping
    color_map = {
        'brown': {
            'color': 'Soft Cream or Beige',
            'reason': 'These warm neutrals complement the earthiness of brown furniture without making the room feel too dark.'
        },
        'black': {
            'color': 'Light Gray or Sage Green',
            'reason': 'Black furniture is bold; a soft gray provides a modern contrast, while Sage Green adds a calming, natural touch.'
        },
        'white': {
            'color': 'Navy Blue or Charcoal',
            'reason': 'Dark, moody walls make white furniture pop and create a high-end, sophisticated gallery look.'
        },
        'grey': {
            'color': 'Blush Pink or Mustard Yellow',
            'reason': 'Grey is a "cool" neutral, so adding a "warm" wall color prevents the room from feeling cold.'
        },
        'blue': {
            'color': 'Off-White or Pale Terracotta',
            'reason': 'Off-white keeps the room bright, while terracotta creates a classic "Mediterranean" contrast with blue.'
        },
        'green': {
            'color': 'Warm White',
            'reason': 'White creates a fresh, organic balance with green furniture, making the space feel like an indoor garden.'
        }
    }

    # Search for the match, or give a professional "Default" if not found
    return color_map.get(furniture, {
        'color': 'Neutral Greige',
        'reason': 'Since your color is unique, a balanced Greige (Gray-Beige) works with almost any furniture tone.'
    })