"""
Data Generator Module - Campus Lost-and-Found Item Management Portal
Generates realistic datasets for items, users, claims, search queries, and analytics.
"""

import json
import random
import string
from datetime import datetime, timedelta
import os

OUTPUT_DIR = '/home/ubuntu/report_images'

# Item categories and types
ITEM_CATEGORIES = {
    "Electronics": ["Laptop", "Smartphone", "Tablet", "Charger", "Headphones", "Earbuds", "USB Drive", "Power Bank"],
    "Books": ["Textbook", "Notebook", "Reference Book", "Lab Manual", "Project Report"],
    "Personal": ["Wallet", "ID Card", "Keys", "Watch", "Sunglasses", "Pen Drive", "Calculator"],
    "Accessories": ["Bag", "Backpack", "Laptop Bag", "Bottle", "Umbrella", "Helmet"],
    "Stationery": ["Geometry Box", "Calculator", "Pen Set", "Eraser Set", "Color Pencils"],
    "Clothing": ["Jacket", "Sweater", "Cap", "Scarf", "Gloves"],
    "Documents": ["Mark Sheet", "Certificate", "Application Form", "Passport", "Admit Card"]
}

LOCATIONS = [
    "Main Library", "Central Canteen", "Engineering Block", "Science Block",
    "Auditorium", "Gymnasium", "Hostel A", "Hostel B", "Hostel C",
    "Parking Area", "Sports Complex", "Seminar Hall", "Computer Lab",
    "Physics Lab", "Chemistry Lab", "Faculty Lounge", "Administrative Block",
    "Exam Hall", "Campus Bus Stop", "Food Court"
]

STATUSES = ["Lost", "Found", "Claimed", "Unclaimed", "Pending Verification", "Returned to Owner"]

DEPARTMENTS = [
    "Computer Science", "Information Technology", "Electronics",
    "Mechanical", "Civil", "Electrical", "Applied Sciences",
    "Management", "Architecture", "Pharmacy"
]

OWNER_IDS = [f"OW-{str(i).zfill(4)}" for i in range(1, 301)]

# Generate unique item IDs
def generate_item_id(idx):
    return f"LF-{str(idx).zfill(4)}"

def generate_unique_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))


def generate_items(num_items=350):
    """Generate lost-and-found items"""
    items = []
    for i in range(1, num_items + 1):
        category = random.choice(list(ITEM_CATEGORIES.keys()))
        item_type = random.choice(ITEM_CATEGORIES[category])

        # Generate description
        descriptions = {
            "Laptop": "Black Dell laptop with sticker on lid",
            "Smartphone": "Samsung Galaxy phone in blue case",
            "Wallet": "Brown leather wallet with ID cards",
            "ID Card": f"Student ID card - {random.choice(DEPARTMENTS)} department",
            "Bag": "Black backpack with laptop compartment",
            "Bottle": "Steel water bottle with name tag",
            "Textbook": "Engineering Mathematics textbook with notes"
        }
        description = descriptions.get(item_type, f"{item_type} in {random.choice(['black', 'blue', 'red', 'green', 'white', 'brown'])} color")

        # Dates
        lost_date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 200))
        found_date = lost_date + timedelta(days=random.randint(0, 15)) if random.random() > 0.3 else None
        claim_date = found_date + timedelta(days=random.randint(1, 10)) if found_date and random.random() > 0.2 else None

        # Status logic
        if found_date and claim_date:
            status = "Returned to Owner"
        elif found_date and not claim_date:
            status = "Unclaimed"
        elif not found_date:
            status = "Lost"
        elif random.random() > 0.7:
            status = "Pending Verification"
        else:
            status = "Claimed"

        # Ownership verification
        verification = {
            "method": random.choice(["Student ID Match", "Photo Evidence", "Description Match", "Serial Number", "Unique Marking"]),
            "verified": random.choice([True, False, "Pending"]),
            "evidence_type": random.choice(["Photo", "Document", "Description", "Witness Testimony"])
        }

        item = {
            "item_id": generate_item_id(i),
            "category": category,
            "item_type": item_type,
            "description": description,
            "location": random.choice(LOCATIONS),
            "status": status,
            "lost_date": lost_date.strftime("%Y-%m-%d"),
            "found_date": found_date.strftime("%Y-%m-%d") if found_date else None,
            "claim_date": claim_date.strftime("%Y-%m-%d") if claim_date else None,
            "owner_id": random.choice(OWNER_IDS) if status in ["Claimed", "Returned to Owner"] else None,
            "reporter_type": random.choice(["Student", "Faculty", "Staff"]),
            "department": random.choice(DEPARTMENTS),
            "verification": verification,
            "has_photo": random.random() > 0.3,
            "image_count": random.randint(1, 4) if random.random() > 0.3 else 0
        }
        items.append(item)
    return items


def generate_claims(num_claims=120):
    """Generate claim records"""
    claims = []
    for i in range(1, num_claims + 1):
        claim_date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 200))
        verification_date = claim_date + timedelta(days=random.randint(1, 7)) if random.random() > 0.3 else None

        claim = {
            "claim_id": f"CL-{str(i).zfill(4)}",
            "item_id": generate_item_id(random.randint(1, 350)),
            "owner_id": random.choice(OWNER_IDS),
            "claim_date": claim_date.strftime("%Y-%m-%d"),
            "verification_date": verification_date.strftime("%Y-%m-%d") if verification_date else None,
            "status": random.choice(["Approved", "Rejected", "Pending", "Under Review", "Auto-Matched"]),
            "verification_method": random.choice(["Photo Match", "Description Match", "ID Card Verification", "Serial Number Match"]),
            "confidence_score": round(random.uniform(0.5, 1.0), 2),
            "admin_notes": random.choice([
                "Verified with student ID",
                "Photo evidence matches",
                "Description highly accurate",
                "Pending additional verification",
                "Rejected - wrong item type"
            ])
        }
        claims.append(claim)
    return claims


def generate_search_queries(num_queries=200):
    """Generate search queries for the smart search feature"""
    queries = []
    for i in range(1, num_queries + 1):
        query = {
            "query_id": f"SQ-{str(i).zfill(4)}",
            "search_text": random.choice([
                "black laptop", "Samsung phone", "leather wallet",
                "student ID card", "backpack", "water bottle",
                "engineering book", "keys", "headphones",
                "tablet", "charger", "glasses",
                "jacket", "calculator", "umbrella"
            ]),
            "category_filter": random.choice(list(ITEM_CATEGORIES.keys()) + ["All"]),
            "location_filter": random.choice(LOCATIONS + ["All"]),
            "date_range": {
                "from": (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 100))).strftime("%Y-%m-%d"),
                "to": (datetime(2025, 1, 1) + timedelta(days=random.randint(101, 200))).strftime("%Y-%m-%d")
            },
            "results_count": random.randint(0, 15),
            "search_date": (datetime(2025, 3, 1) + timedelta(days=random.randint(0, 150))).strftime("%Y-%m-%d")
        }
        queries.append(query)
    return queries


def generate_analytics_data():
    """Generate analytics and statistics data"""
    analytics = {
        "daily_stats": [],
        "monthly_summary": [],
        "category_stats": {},
        "location_stats": {},
        "status_distribution": {},
        "verification_stats": {},
        "search_analytics": {}
    }

    # Daily statistics (180 days)
    for day in range(180):
        date = (datetime(2025, 1, 1) + timedelta(days=day)).strftime("%Y-%m-%d")
        daily = {
            "date": date,
            "items_reported": random.randint(1, 8),
            "items_found": random.randint(0, 6),
            "claims_submitted": random.randint(0, 5),
            "claims_approved": random.randint(0, 4),
            "items_returned": random.randint(0, 3),
            "active_searches": random.randint(5, 30)
        }
        analytics["daily_stats"].append(daily)

    # Monthly summary
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    for month in months:
        analytics["monthly_summary"].append({
            "month": month,
            "items_reported": random.randint(40, 80),
            "items_found": random.randint(25, 55),
            "claims_submitted": random.randint(15, 35),
            "claims_approved": random.randint(10, 28),
            "items_returned": random.randint(8, 22),
            "recovery_rate": round(random.uniform(0.65, 0.92), 2)
        })

    # Category statistics
    for category in ITEM_CATEGORIES.keys():
        analytics["category_stats"][category] = {
            "total_items": random.randint(20, 60),
            "found_items": random.randint(12, 40),
            "claimed_items": random.randint(8, 30),
            "unclaimed_items": random.randint(2, 15),
            "recovery_rate": round(random.uniform(0.60, 0.95), 2)
        }

    # Location statistics
    for location in LOCATIONS:
        analytics["location_stats"][location] = {
            "items_reported": random.randint(5, 30),
            "items_found": random.randint(3, 20),
            "claimed_items": random.randint(2, 15),
            "peak_hours": random.choice(["09:00-12:00", "12:00-15:00", "15:00-18:00"])
        }

    # Status distribution
    statuses = ["Lost", "Found", "Claimed", "Unclaimed", "Pending Verification", "Returned to Owner"]
    for status in statuses:
        analytics["status_distribution"][status] = random.randint(15, 80)

    # Verification statistics
    analytics["verification_stats"] = {
        "total_verifications": random.randint(100, 180),
        "successful_verifications": random.randint(80, 150),
        "failed_verifications": random.randint(5, 20),
        "pending_verifications": random.randint(10, 30),
        "verification_methods": {
            "Photo Match": random.randint(30, 60),
            "Description Match": random.randint(25, 50),
            "ID Card Verification": random.randint(20, 40),
            "Serial Number Match": random.randint(10, 25),
            "Unique Marking": random.randint(5, 15)
        },
        "average_verification_time_hours": round(random.uniform(12, 48), 1),
        "success_rate": round(random.uniform(0.75, 0.95), 2)
    }

    # Search analytics
    analytics["search_analytics"] = {
        "total_searches": 200,
        "searches_with_results": random.randint(120, 180),
        "searches_without_results": random.randint(20, 80),
        "average_results_per_search": round(random.uniform(2, 8), 1),
        "most_searched_terms": [
            {"term": "laptop", "count": random.randint(15, 30)},
            {"term": "phone", "count": random.randint(12, 25)},
            {"term": "wallet", "count": random.randint(10, 20)},
            {"term": "ID card", "count": random.randint(8, 18)},
            {"term": "bag", "count": random.randint(8, 15)},
            {"term": "keys", "count": random.randint(6, 12)},
            {"term": "book", "count": random.randint(5, 10)},
            {"term": "headphones", "count": random.randint(4, 10)},
            {"term": "charger", "count": random.randint(3, 8)},
            {"term": "bottle", "count": random.randint(3, 7)}
        ],
        "peak_search_hours": {
            "morning": random.randint(15, 40),
            "afternoon": random.randint(30, 60),
            "evening": random.randint(10, 25),
            "night": random.randint(2, 10)
        }
    }

    return analytics


def generate_smart_match_results(num_matches=50):
    """Generate smart matching results"""
    matches = []
    for i in range(1, num_matches + 1):
        match = {
            "match_id": f"MT-{str(i).zfill(4)}",
            "lost_item_id": generate_item_id(random.randint(1, 200)),
            "found_item_id": generate_item_id(random.randint(201, 350)),
            "similarity_score": round(random.uniform(0.5, 0.98), 2),
            "match_criteria": random.choice([
                "Category + Description + Location",
                "Item Type + Color + Date",
                "Keywords + Category",
                "Location + Date Range",
                "Full Description Match"
            ]),
            "matched": random.choice([True, True, True, False]),
            "confidence": round(random.uniform(0.4, 0.99), 2),
            "algorithm": random.choice(["TF-IDF", "Cosine Similarity", "Keyword Matching", "Hybrid Model"])
        }
        matches.append(match)
    return matches


def save_all_data():
    """Generate and save all data"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    items = generate_items(350)
    claims = generate_claims(120)
    search_queries = generate_search_queries(200)
    analytics = generate_analytics_data()
    smart_matches = generate_smart_match_results(50)

    # Save data to files
    data = {
        "items": items,
        "claims": claims,
        "search_queries": search_queries,
        "analytics": analytics,
        "smart_matches": smart_matches,
        "metadata": {
            "total_items": len(items),
            "total_claims": len(claims),
            "total_searches": len(search_queries),
            "total_matches": len(smart_matches),
            "departments": DEPARTMENTS,
            "locations": LOCATIONS,
            "categories": list(ITEM_CATEGORIES.keys())
        }
    }

    output_file = os.path.join(OUTPUT_DIR, "lost_found_data.json")
    with open(output_file, 'w') as f:
        json.dump(data, f, indent=2, default=str)

    print(f"Data generated successfully!")
    print(f"  Total Items: {len(items)}")
    print(f"  Total Claims: {len(claims)}")
    print(f"  Total Search Queries: {len(search_queries)}")
    print(f"  Total Smart Matches: {len(smart_matches)}")
    print(f"  Data saved to: {output_file}")

    return data


if __name__ == "__main__":
    save_all_data()
