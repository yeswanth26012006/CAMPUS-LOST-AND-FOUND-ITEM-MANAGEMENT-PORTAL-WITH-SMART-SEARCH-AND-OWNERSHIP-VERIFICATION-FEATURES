"""
Main Application Orchestrator - Campus Lost-and-Found Item Management Portal
Coordinates data generation, search/verification engine, and visualization.
"""

import json
import os

OUTPUT_DIR = '/home/ubuntu/report_images'

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Step 1: Generate Data
    print("=" * 60)
    print("STEP 1: DATA GENERATION")
    print("=" * 60)
    from data_generator import save_all_data
    data = save_all_data()

    # Step 2: Run Search and Verification Engine
    print("\n" + "=" * 60)
    print("STEP 2: SEARCH AND VERIFICATION ENGINE")
    print("=" * 60)
    from search_verification import run_engine
    engine_results = run_engine()

    # Print key metrics
    print("\n--- Key System Metrics ---")
    print(f"Total Items: {data['metadata']['total_items']}")
    print(f"Total Claims: {data['metadata']['total_claims']}")
    print(f"Total Searches: {data['metadata']['total_searches']}")
    print(f"Total Smart Matches: {data['metadata']['total_matches']}")

    # Status summary
    status_report = engine_results['status_report']
    for status, info in status_report.items():
        print(f"  {status}: {info['count']} ({info['percentage']}%)")

    # Verification summary
    print(f"\nTotal Verifications: {sum(v['total'] for v in engine_results['verification_report'].values())}")
    print(f"Approved Claims: {sum(v['approved'] for v in engine_results['verification_report'].values())}")

    # Category summary
    print("\n--- Category Recovery Rates ---")
    for cat, info in engine_results['category_report'].items():
        print(f"  {cat}: {info['recovery_rate']}% recovery rate ({info['total']} items)")

    # Step 3: Generate Visualizations
    print("\n" + "=" * 60)
    print("STEP 3: VISUALIZATION GENERATION")
    print("=" * 60)
    from visualization import generate_all_visualizations
    generate_all_visualizations()

    # Summary
    print("\n" + "=" * 60)
    print("EXECUTION COMPLETE")
    print("=" * 60)
    print(f"Data files: {os.path.join(OUTPUT_DIR, 'lost_found_data.json')}")
    print(f"Engine results: {os.path.join(OUTPUT_DIR, 'engine_results.json')}")
    print(f"Visualizations: 14 charts in {OUTPUT_DIR}")

    # Count images
    images = [f for f in os.listdir(OUTPUT_DIR) if f.startswith('fig') and f.endswith('.png')]
    print(f"Total images generated: {len(images)}")


if __name__ == "__main__":
    main()
