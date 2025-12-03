import difflib

# Real Database - The Hub Karen
SHOPS = [
    # Anchors & Groceries
    {
        "id": "carrefour",
        "name": "Carrefour",
        "category": "Groceries & Home",
        "location": "Ground Floor",
        "description": "Hypermarket for all your daily needs.",
        "keywords": ["food", "groceries", "supermarket", "home", "drinks", "snacks", "vegetables", "fruit", "bread", "milk"]
    },
    {
        "id": "woolworths",
        "name": "Woolworths",
        "category": "Fashion & Home",
        "location": "Ground Floor",
        "description": "Premium fashion and home goods.",
        "keywords": ["clothes", "fashion", "home", "bedding", "towels", "kitchen"]
    },
    
    # Fashion & Sports
    {
        "id": "decathlon",
        "name": "Decathlon",
        "category": "Sports",
        "location": "1st Floor",
        "description": "Sports gear for over 70 sports.",
        "keywords": ["sports", "gym", "shoes", "running", "football", "basketball", "swimming", "gear", "clothes", "activewear", "camping", "bikes"]
    },
    {
        "id": "adidas",
        "name": "Adidas",
        "category": "Fashion",
        "location": "Ground Floor",
        "description": "Iconic sportswear and sneakers.",
        "keywords": ["shoes", "sneakers", "sports", "clothes", "fashion", "running"]
    },
    {
        "id": "puma",
        "name": "PUMA",
        "category": "Fashion",
        "location": "Ground Floor",
        "description": "Sport and lifestyle footwear and apparel.",
        "keywords": ["shoes", "sneakers", "sports", "clothes", "fashion"]
    },
    {
        "id": "bata",
        "name": "Bata",
        "category": "Footwear",
        "location": "Ground Floor",
        "description": "Affordable and stylish shoes for everyone.",
        "keywords": ["shoes", "heels", "boots", "school", "kids", "men", "women"]
    },
    {
        "id": "aldo",
        "name": "Aldo",
        "category": "Footwear",
        "location": "Ground Floor",
        "description": "Trendy shoes and accessories.",
        "keywords": ["shoes", "heels", "bags", "accessories", "fashion"]
    },
    {
        "id": "miniso",
        "name": "Miniso",
        "category": "Lifestyle",
        "location": "Ground Floor",
        "description": "Japanese-inspired lifestyle products.",
        "keywords": ["gifts", "toys", "home", "accessories", "cute", "gadgets", "plushies"]
    },

    # Food & Dining
    {
        "id": "artcaffe",
        "name": "Artcaffe",
        "category": "Restaurant",
        "location": "Piazza",
        "description": "Best for meetings, coffee, and pastries.",
        "keywords": ["coffee", "food", "breakfast", "lunch", "dinner", "meeting", "cafe", "tea", "eat", "restaurant", "cake", "pastry"]
    },
    {
        "id": "kfc",
        "name": "KFC",
        "category": "Fast Food",
        "location": "Food Court",
        "description": "Finger Lickin' Good chicken.",
        "keywords": ["chicken", "fries", "fast food", "burger", "lunch", "dinner", "eat"]
    },
    {
        "id": "burger_king",
        "name": "Burger King",
        "category": "Fast Food",
        "location": "Food Court",
        "description": "Home of the Whopper.",
        "keywords": ["burger", "fries", "fast food", "lunch", "dinner", "eat"]
    },
    {
        "id": "cold_stone",
        "name": "Cold Stone Creamery",
        "category": "Dessert",
        "location": "Piazza",
        "description": "Premium ice cream and cakes.",
        "keywords": ["ice cream", "dessert", "cake", "sweet", "treat"]
    },
    {
        "id": "chiq",
        "name": "ChiQ Japanese Restaurant",
        "category": "Restaurant",
        "location": "Piazza",
        "description": "Authentic Japanese cuisine and sushi.",
        "keywords": ["sushi", "japanese", "food", "dinner", "lunch", "asian", "noodles"]
    },

    # Electronics
    {
        "id": "safaricom",
        "name": "Safaricom",
        "category": "Electronics",
        "location": "Ground Floor",
        "description": "Customer care and mobile devices.",
        "keywords": ["phone", "sim", "data", "internet", "mobile", "electronics"]
    },
    {
        "id": "elite_apple",
        "name": "Elite Apple Store",
        "category": "Electronics",
        "location": "Ground Floor",
        "description": "Authorized Apple reseller.",
        "keywords": ["iphone", "macbook", "ipad", "apple", "electronics", "laptop", "computer"]
    },

    # Health & Beauty
    {
        "id": "healthy_u",
        "name": "Healthy U",
        "category": "Health",
        "location": "Ground Floor",
        "description": "Health food and supplements.",
        "keywords": ["health", "vitamins", "supplements", "organic", "food", "tea"]
    },
    {
        "id": "mac",
        "name": "M.A.C",
        "category": "Beauty",
        "location": "Ground Floor",
        "description": "Professional makeup and cosmetics.",
        "keywords": ["makeup", "cosmetics", "lipstick", "beauty"]
    },
    {
        "id": "optica",
        "name": "Optica",
        "category": "Health",
        "location": "Ground Floor",
        "description": "Eye care and glasses.",
        "keywords": ["glasses", "eyes", "sunglasses", "contact lenses", "doctor"]
    },

    # Services
    {
        "id": "smart_gyms",
        "name": "Smart Gyms",
        "category": "Fitness",
        "location": "1st Floor",
        "description": "Affordable and smart fitness.",
        "keywords": ["gym", "fitness", "workout", "exercise"]
    }
]

def search_logic(query):
    """
    Search for a shop based on the query using fuzzy matching.
    Returns the best matching shop or None.
    """
    query = query.lower()
    
    # 1. Exact/Partial Name Match
    for shop in SHOPS:
        if query in shop["name"].lower():
            return shop
            
    # 2. Keyword Match
    for shop in SHOPS:
        if any(k in query for k in shop["keywords"]):
            return shop
            
    # 3. Fuzzy Match on Name and Keywords
    all_keywords = []
    keyword_map = {}
    
    for shop in SHOPS:
        all_keywords.append(shop["name"].lower())
        keyword_map[shop["name"].lower()] = shop
        for k in shop["keywords"]:
            all_keywords.append(k)
            keyword_map[k] = shop
            
    matches = difflib.get_close_matches(query, all_keywords, n=1, cutoff=0.5) # Lowered cutoff for better fuzzy matching
    
    if matches:
        match_key = matches[0]
        return keyword_map.get(match_key)
        
    return None
