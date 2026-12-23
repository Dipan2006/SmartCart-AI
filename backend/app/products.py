

from app.models import Product

sample_products = [

    # LAPTOPS
    {
        "name": "HP 15s Laptop",
        "brand": "HP",
        "category": "laptop",
        "price": 47990,
        "rating": 4.3,
        "description": "Laptop for programming",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "Lenovo IdeaPad Slim 3",
        "brand": "Lenovo",
        "category": "laptop",
        "price": 44990,
        "rating": 4.4,
        "description": "Laptop for students",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "AMD Ryzen 5"
    },
    {
        "name": "Dell Inspiron 15",
        "brand": "Dell",
        "category": "laptop",
        "price": 52990,
        "rating": 4.2,
        "description": "Laptop for office and study",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "ASUS VivoBook 15",
        "brand": "ASUS",
        "category": "laptop",
        "price": 49990,
        "rating": 4.4,
        "description": "Laptop for multitasking",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "Acer Aspire 5",
        "brand": "Acer",
        "category": "laptop",
        "price": 45990,
        "rating": 4.1,
        "description": "Laptop for students",
        "ram": "8GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "Apple MacBook Air M2",
        "brand": "Apple",
        "category": "laptop",
        "price": 79990,
        "rating": 4.7,
        "description": "Premium laptop for productivity",
        "ram": "8GB",
        "storage": "256GB SSD",
        "processor": "Apple M2"
    },

    {
        "name": "HP Pavilion 14",
        "brand": "HP",
        "category": "laptop",
        "price": 58990,
        "rating": 4.5,
        "description": "Lightweight laptop for students and professionals",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "ASUS TUF Gaming F15",
        "brand": "ASUS",
        "category": "laptop",
        "price": 72990,
        "rating": 4.6,
        "description": "Gaming laptop for gaming and development",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "Dell Vostro 3520",
        "brand": "Dell",
        "category": "laptop",
        "price": 52990,
        "rating": 4.3,
        "description": "Business laptop for office and study",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "Lenovo LOQ 15",
        "brand": "Lenovo",
        "category": "laptop",
        "price": 74990,
        "rating": 4.6,
        "description": "Performance laptop for gaming and programming",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "AMD Ryzen 5"
    },
    {
        "name": "Acer Nitro V 15",
        "brand": "Acer",
        "category": "laptop",
        "price": 69990,
        "rating": 4.5,
        "description": "Gaming laptop with dedicated graphics",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "MSI Thin 15",
        "brand": "MSI",
        "category": "laptop",
        "price": 67990,
        "rating": 4.4,
        "description": "Thin gaming and productivity laptop",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "ASUS Vivobook Go 15",
        "brand": "ASUS",
        "category": "laptop",
        "price": 36990,
        "rating": 4.2,
        "description": "Affordable laptop for everyday student use",
        "ram": "8GB",
        "storage": "512GB SSD",
        "processor": "AMD Ryzen 5"
    },
    {
        "name": "Lenovo ThinkPad E14",
        "brand": "Lenovo",
        "category": "laptop",
        "price": 64990,
        "rating": 4.6,
        "description": "Professional laptop for business and programming",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core i5"
    },
    {
        "name": "Samsung Galaxy Book4",
        "brand": "Samsung",
        "category": "laptop",
        "price": 61990,
        "rating": 4.4,
        "description": "Slim laptop for productivity and multitasking",
        "ram": "16GB",
        "storage": "512GB SSD",
        "processor": "Intel Core 5"
    },
    {
        "name": "Apple MacBook Air M3",
        "brand": "Apple",
        "category": "laptop",
        "price": 99990,
        "rating": 4.8,
        "description": "Premium laptop for productivity and development",
        "ram": "8GB",
        "storage": "256GB SSD",
        "processor": "Apple M3"
    },


    # MOBILES
    {
        "name": "Samsung Galaxy M Series",
        "brand": "Samsung",
        "category": "mobile",
        "price": 17999,
        "rating": 4.2,
        "description": "Smartphone with good battery",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Exynos"
    },
    {
        "name": "OnePlus Nord CE",
        "brand": "OnePlus",
        "category": "mobile",
        "price": 22999,
        "rating": 4.5,
        "description": "Smartphone for daily use",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon"
    },
    {
        "name": "Redmi Note Series",
        "brand": "Redmi",
        "category": "mobile",
        "price": 15999,
        "rating": 4.3,
        "description": "Budget smartphone",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek"
    },
    {
        "name": "Realme Narzo Series",
        "brand": "Realme",
        "category": "mobile",
        "price": 13999,
        "rating": 4.1,
        "description": "Affordable smartphone",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek"
    },
    {
        "name": "Vivo T Series",
        "brand": "Vivo",
        "category": "mobile",
        "price": 19999,
        "rating": 4.2,
        "description": "Smartphone with good camera",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon"
    },
    {
        "name": "iPhone 15",
        "brand": "Apple",
        "category": "mobile",
        "price": 59990,
        "rating": 4.7,
        "description": "Premium smartphone",
        "ram": "6GB",
        "storage": "128GB",
        "processor": "Apple A16"
    },


    {
        "name": "Samsung Galaxy A35 5G",
        "brand": "Samsung",
        "category": "mobile",
        "price": 25999,
        "rating": 4.4,
        "description": "5G smartphone with AMOLED display",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Exynos 1380"
    },
    {
        "name": "OnePlus Nord CE4",
        "brand": "OnePlus",
        "category": "mobile",
        "price": 24999,
        "rating": 4.5,
        "description": "Fast charging smartphone",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon 7 Gen 3"
    },
    {
        "name": "Redmi Note 13 Pro 5G",
        "brand": "Redmi",
        "category": "mobile",
        "price": 24999,
        "rating": 4.4,
        "description": "Smartphone with high resolution camera",
        "ram": "8GB",
        "storage": "256GB",
        "processor": "Snapdragon 7s Gen 2"
    },
    {
        "name": "Realme 12 Pro 5G",
        "brand": "Realme",
        "category": "mobile",
        "price": 25999,
        "rating": 4.3,
        "description": "Smartphone with portrait camera",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon 6 Gen 1"
    },
    {
        "name": "Vivo V30 5G",
        "brand": "Vivo",
        "category": "mobile",
        "price": 33999,
        "rating": 4.5,
        "description": "Smartphone with premium camera",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon 7 Gen 3"
    },
    {
        "name": "iQOO Z9 5G",
        "brand": "iQOO",
        "category": "mobile",
        "price": 19999,
        "rating": 4.4,
        "description": "Performance focused smartphone",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek Dimensity 7200"
    },
    {
        "name": "Motorola Edge 50 Fusion",
        "brand": "Motorola",
        "category": "mobile",
        "price": 22999,
        "rating": 4.3,
        "description": "Curved display smartphone",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon 7s Gen 2"
    },
    {
        "name": "Google Pixel 8a",
        "brand": "Google",
        "category": "mobile",
        "price": 39999,
        "rating": 4.6,
        "description": "Smartphone with Google AI features",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Google Tensor G3"
    },
    {
        "name": "Nothing Phone 2a",
        "brand": "Nothing",
        "category": "mobile",
        "price": 23999,
        "rating": 4.4,
        "description": "Smartphone with unique transparent design",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek Dimensity 7200 Pro"
    },
    {
        "name": "POCO X6 5G",
        "brand": "POCO",
        "category": "mobile",
        "price": 18999,
        "rating": 4.3,
        "description": "5G smartphone for gaming and entertainment",
        "ram": "8GB",
        "storage": "256GB",
        "processor": "Snapdragon 7s Gen 2"
    },


    # TABLETS
    {
        "name": "Samsung Galaxy Tab A9",
        "brand": "Samsung",
        "category": "tablet",
        "price": 14999,
        "rating": 4.3,
        "description": "Tablet for study and entertainment",
        "ram": "4GB",
        "storage": "64GB",
        "processor": "MediaTek Helio G99"
    },
    {
        "name": "Lenovo Tab M11",
        "brand": "Lenovo",
        "category": "tablet",
        "price": 17999,
        "rating": 4.2,
        "description": "Tablet for students",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek Helio G88"
    },
    {
        "name": "Samsung Galaxy Tab S9 FE",
        "brand": "Samsung",
        "category": "tablet",
        "price": 32999,
        "rating": 4.6,
        "description": "Tablet for students, note taking and entertainment",
        "ram": "6GB",
        "storage": "128GB",
        "processor": "Exynos 1380"
    },
    {
        "name": "Samsung Galaxy Tab S10 FE",
        "brand": "Samsung",
        "category": "tablet",
        "price": 36999,
        "rating": 4.7,
        "description": "Premium tablet for productivity and learning",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Exynos 1580"
    },
    {
        "name": "Apple iPad 10th Generation",
        "brand": "Apple",
        "category": "tablet",
        "price": 34900,
        "rating": 4.7,
        "description": "Tablet for study, creativity and entertainment",
        "ram": "4GB",
        "storage": "64GB",
        "processor": "Apple A14 Bionic"
    },
    {
        "name": "Apple iPad Air M2",
        "brand": "Apple",
        "category": "tablet",
        "price": 59900,
        "rating": 4.8,
        "description": "Powerful tablet for creative work and multitasking",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Apple M2"
    },
    {
        "name": "OnePlus Pad Go",
        "brand": "OnePlus",
        "category": "tablet",
        "price": 19999,
        "rating": 4.4,
        "description": "Affordable tablet for entertainment and study",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek Helio G99"
    },
    {
        "name": "OnePlus Pad 2",
        "brand": "OnePlus",
        "category": "tablet",
        "price": 39999,
        "rating": 4.7,
        "description": "High performance tablet for productivity",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon 8 Gen 3"
    },
    {
        "name": "Xiaomi Pad 6",
        "brand": "Xiaomi",
        "category": "tablet",
        "price": 26999,
        "rating": 4.5,
        "description": "Tablet for gaming, study and multimedia",
        "ram": "8GB",
        "storage": "256GB",
        "processor": "Snapdragon 870"
    },
    {
        "name": "Redmi Pad Pro",
        "brand": "Redmi",
        "category": "tablet",
        "price": 21999,
        "rating": 4.4,
        "description": "Large display tablet for learning and entertainment",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "Snapdragon 7s Gen 2"
    },
    {
        "name": "Lenovo Tab P12",
        "brand": "Lenovo",
        "category": "tablet",
        "price": 25999,
        "rating": 4.5,
        "description": "Large screen tablet for reading and productivity",
        "ram": "8GB",
        "storage": "128GB",
        "processor": "MediaTek Dimensity 7050"
    },
    {
        "name": "Realme Pad 2",
        "brand": "Realme",
        "category": "tablet",
        "price": 17999,
        "rating": 4.3,
        "description": "Budget tablet for online classes and entertainment",
        "ram": "8GB",
        "storage": "256GB",
        "processor": "MediaTek Helio G99"
    },


    # HEADPHONES
    {
        "name": "boAt Rockerz 450",
        "brand": "boAt",
        "category": "headphone",
        "price": 1499,
        "rating": 4.1,
        "description": "Wireless Bluetooth headphone",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "Sony WH-CH520",
        "brand": "Sony",
        "category": "headphone",
        "price": 4490,
        "rating": 4.5,
        "description": "Wireless headphone with long battery life",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "JBL Tune 760NC",
        "brand": "JBL",
        "category": "headphone",
        "price": 5999,
        "rating": 4.4,
        "description": "Noise cancelling wireless headphone",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },

    
    {
        "name": "Sony WH-1000XM5",
        "brand": "Sony",
        "category": "headphone",
        "price": 24990,
        "rating": 4.8,
        "description": "Premium wireless noise cancelling headphones",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "JBL Tune 770NC",
        "brand": "JBL",
        "category": "headphone",
        "price": 5999,
        "rating": 4.5,
        "description": "Wireless headphones with active noise cancellation",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "boAt Nirvana 751 ANC",
        "brand": "boAt",
        "category": "headphone",
        "price": 3999,
        "rating": 4.3,
        "description": "Wireless headphones with ANC and long battery life",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "Noise Two Wireless",
        "brand": "Noise",
        "category": "headphone",
        "price": 1499,
        "rating": 4.2,
        "description": "Affordable wireless over ear headphones",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "Sennheiser HD 450BT",
        "brand": "Sennheiser",
        "category": "headphone",
        "price": 8990,
        "rating": 4.6,
        "description": "Wireless headphones with noise cancellation",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "boAt Rockerz 550",
        "brand": "boAt",
        "category": "headphone",
        "price": 1799,
        "rating": 4.3,
        "description": "Wireless over ear headphones for music and gaming",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "Realme Buds Wireless 3",
        "brand": "Realme",
        "category": "headphone",
        "price": 1799,
        "rating": 4.2,
        "description": "Wireless neckband earphones with noise cancellation",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "OnePlus Bullets Wireless Z2",
        "brand": "OnePlus",
        "category": "headphone",
        "price": 1999,
        "rating": 4.4,
        "description": "Wireless neckband with fast charging",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "JBL Wave Buds",
        "brand": "JBL",
        "category": "headphone",
        "price": 2499,
        "rating": 4.3,
        "description": "True wireless earbuds with deep bass sound",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    },
    {
        "name": "Samsung Galaxy Buds FE",
        "brand": "Samsung",
        "category": "headphone",
        "price": 6999,
        "rating": 4.5,
        "description": "True wireless earbuds with active noise cancellation",
        "ram": "N/A",
        "storage": "N/A",
        "processor": "N/A"
    }
    

]


def seed_products(db):
    added_count = 0

    for item in sample_products:
        existing_product = db.query(Product).filter(
            Product.name == item["name"]
        ).first()

        if existing_product is None:
            db.add(Product(**item))
            added_count += 1

    db.commit()
    print(f"{added_count} new products added successfully!")
