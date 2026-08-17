"""
Visualization Module - Campus Lost-and-Found Item Management Portal
Generates 14 comprehensive charts and dashboards for the internship report.
"""

import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os

OUTPUT_DIR = '/home/ubuntu/report_images'

def load_data():
    """Load generated data"""
    with open(os.path.join(OUTPUT_DIR, 'lost_found_data.json'), 'r') as f:
        data = json.load(f)
    with open(os.path.join(OUTPUT_DIR, 'engine_results.json'), 'r') as f:
        engine = json.load(f)
    return data, engine


def fig1_portal_overview_dashboard(data, engine):
    """Figure 1: Portal Overview Dashboard"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle('Campus Lost-and-Found Portal - Overview Dashboard', fontsize=14, fontweight='bold')

    # Status Distribution
    ax1 = axes[0, 0]
    statuses = list(engine['status_report'].keys())
    counts = [engine['status_report'][s]['count'] for s in statuses]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    ax1.pie(counts, labels=statuses, autopct='%1.1f%%', colors=colors[:len(statuses)],
            startangle=90, textprops={'fontsize': 8})
    ax1.set_title('Item Status Distribution', fontweight='bold')

    # Category Distribution
    ax2 = axes[0, 1]
    categories = list(engine['category_report'].keys())
    totals = [engine['category_report'][c]['total'] for c in categories]
    ax2.barh(categories, totals, color='#4ECDC4', edgecolor='black', linewidth=0.5)
    ax2.set_xlabel('Number of Items')
    ax2.set_title('Items by Category', fontweight='bold')

    # Monthly Recovery Rate
    ax3 = axes[1, 0]
    months = [m['month'] for m in data['analytics']['monthly_summary']]
    rates = [m['recovery_rate'] for m in data['analytics']['monthly_summary']]
    ax3.plot(months, rates, 'o-', color='#FF6B6B', linewidth=2, markersize=8)
    ax3.set_ylabel('Recovery Rate (%)')
    ax3.set_title('Monthly Recovery Rate Trend', fontweight='bold')
    ax3.set_ylim(0.5, 1.0)

    # Verification Methods
    ax4 = axes[1, 1]
    methods = list(engine['verification_report'].keys())
    approved = [engine['verification_report'][m]['approved'] for m in methods]
    pending = [engine['verification_report'][m]['pending'] for m in methods]
    x = np.arange(len(methods))
    width = 0.35
    ax4.bar(x - width/2, approved, width, label='Approved', color='#4ECDC4')
    ax4.bar(x + width/2, pending, width, label='Pending', color='#FFEAA7')
    ax4.set_xticks(x)
    ax4.set_xticklabels(methods, rotation=30, ha='right', fontsize=8)
    ax4.set_title('Verification Method Results', fontweight='bold')
    ax4.legend(fontsize=8)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig1_overview_dashboard.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 1: Overview Dashboard - Generated")


def fig2_item_status_distribution(data, engine):
    """Figure 2: Item Status Distribution Chart"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Pie Chart
    ax1 = axes[0]
    statuses = list(engine['status_report'].keys())
    counts = [engine['status_report'][s]['count'] for s in statuses]
    percentages = [engine['status_report'][s]['percentage'] for s in statuses]
    explode = [0.05] * len(statuses)
    explode[0] = 0.1  # Highlight 'Lost'
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']

    wedges, texts, autotexts = ax1.pie(counts, labels=statuses, autopct='%1.1f%%',
                                        colors=colors[:len(statuses)], startangle=90,
                                        explode=explode, textprops={'fontsize': 9})
    ax1.set_title('Lost-and-Found Item Status Distribution', fontweight='bold', fontsize=12)

    # Bar Chart
    ax2 = axes[1]
    bar_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    bars = ax2.bar(statuses, counts, color=bar_colors[:len(statuses)], edgecolor='black', linewidth=0.5)

    for bar, pct in zip(bars, percentages):
        ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                f'{pct}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

    ax2.set_ylabel('Number of Items')
    ax2.set_xlabel('Status')
    ax2.set_title('Item Count by Status', fontweight='bold', fontsize=12)
    ax2.tick_params(axis='x', rotation=30)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig2_status_distribution.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 2: Status Distribution - Generated")


def fig3_category_analysis(data, engine):
    """Figure 3: Category-wise Analysis"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Stacked Bar Chart
    ax1 = axes[0]
    categories = list(engine['category_report'].keys())
    found = [engine['category_report'][c]['found'] for c in categories]
    claimed = [engine['category_report'][c]['claimed'] for c in categories]
    returned = [engine['category_report'][c]['returned'] for c in categories]
    unclaimed = [engine['category_report'][c]['total'] - found[i] - claimed[i] - returned[i] for i, c in enumerate(categories)]

    x = np.arange(len(categories))
    width = 0.6

    ax1.bar(x, unclaimed, width, label='Unclaimed', color='#FF6B6B')
    ax1.bar(x, found, width, bottom=unclaimed, label='Found', color='#4ECDC4')
    ax1.bar(x, claimed, width, bottom=[u+f for u,f in zip(unclaimed, found)], label='Claimed', color='#45B7D1')
    ax1.bar(x, returned, width, bottom=[u+f+c for u,f,c in zip(unclaimed, found, claimed)], label='Returned', color='#96CEB4')

    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, rotation=30, ha='right', fontsize=8)
    ax1.set_ylabel('Number of Items')
    ax1.set_title('Category-wise Item Status', fontweight='bold')
    ax1.legend(fontsize=8)

    # Recovery Rate
    ax2 = axes[1]
    recovery_rates = [engine['category_report'][c]['recovery_rate'] for c in categories]
    colors = plt.cm.RdYlGn(np.array(recovery_rates) / 100)
    bars = ax2.barh(categories, recovery_rates, color=colors, edgecolor='black', linewidth=0.5)

    for bar, rate in zip(bars, recovery_rates):
        ax2.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                f'{rate:.1f}%', va='center', fontsize=9, fontweight='bold')

    ax2.set_xlabel('Recovery Rate (%)')
    ax2.set_title('Category Recovery Rates', fontweight='bold')
    ax2.set_xlim(0, 105)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig3_category_analysis.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 3: Category Analysis - Generated")


def fig4_location_analysis(data, engine):
    """Figure 4: Location-wise Analysis"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Top Locations
    ax1 = axes[0]
    locations = list(engine['location_report'].keys())
    reported = [engine['location_report'][l]['reported'] for l in locations]
    returned = [engine['location_report'][l]['returned'] for l in locations]

    # Sort by reported count
    sorted_idx = np.argsort(reported)[::-1][:10]
    top_locations = [locations[i] for i in sorted_idx]
    top_reported = [reported[i] for i in sorted_idx]
    top_returned = [returned[i] for i in sorted_idx]

    y_pos = np.arange(len(top_locations))
    ax1.barh(y_pos, top_reported, color='#45B7D1', edgecolor='black', linewidth=0.5)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(top_locations, fontsize=8)
    ax1.set_xlabel('Items Reported')
    ax1.set_title('Top 10 Locations by Items Reported', fontweight='bold')

    # Location Success Rate
    ax2 = axes[1]
    for i in sorted_idx:
        total = engine['location_report'][locations[i]]['reported']
        success = engine['location_report'][locations[i]]['returned']
        rate = round(success / total * 100, 1) if total > 0 else 0
        engine['location_report'][locations[i]]['success_rate'] = rate

    success_rates = [engine['location_report'][l].get('success_rate', 0) for l in top_locations]
    colors = plt.cm.RdYlGn(np.array(success_rates) / 100)
    bars = ax2.barh(top_locations, success_rates, color=colors, edgecolor='black', linewidth=0.5)

    for bar, rate in zip(bars, success_rates):
        ax2.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                f'{rate:.1f}%', va='center', fontsize=8, fontweight='bold')

    ax2.set_xlabel('Success Rate (%)')
    ax2.set_title('Location-wise Recovery Success Rate', fontweight='bold')
    ax2.set_xlim(0, 105)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig4_location_analysis.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 4: Location Analysis - Generated")


def fig5_daily_trends(data, engine):
    """Figure 5: Daily Trends"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle('Daily Activity Trends - Lost-and-Found Portal', fontsize=13, fontweight='bold')

    daily = data['analytics']['daily_stats']
    dates = [d['date'] for d in daily]
    # Show only every 10th label
    labels = [dates[i] if i % 10 == 0 else '' for i in range(len(dates))]

    # Items Reported and Found
    ax1 = axes[0, 0]
    reported = [d['items_reported'] for d in daily]
    found = [d['items_found'] for d in daily]
    ax1.plot(range(len(dates)), reported, 'r-', linewidth=1, label='Reported', alpha=0.7)
    ax1.plot(range(len(dates)), found, 'g-', linewidth=1, label='Found', alpha=0.7)
    ax1.fill_between(range(len(dates)), reported, found, alpha=0.15)
    ax1.set_xticks(range(0, len(dates), 30))
    ax1.set_xticklabels([dates[i] for i in range(0, len(dates), 30)], rotation=30, fontsize=7)
    ax1.set_ylabel('Count')
    ax1.set_title('Daily Items Reported vs Found', fontweight='bold')
    ax1.legend(fontsize=8)

    # Claims Activity
    ax2 = axes[0, 1]
    claims = [d['claims_submitted'] for d in daily]
    approved = [d['claims_approved'] for d in daily]
    ax2.plot(range(len(dates)), claims, 'b-', linewidth=1, label='Submitted', alpha=0.7)
    ax2.plot(range(len(dates)), approved, 'g-', linewidth=1, label='Approved', alpha=0.7)
    ax2.fill_between(range(len(dates)), claims, approved, alpha=0.15, color='green')
    ax2.set_xticks(range(0, len(dates), 30))
    ax2.set_xticklabels([dates[i] for i in range(0, len(dates), 30)], rotation=30, fontsize=7)
    ax2.set_ylabel('Count')
    ax2.set_title('Daily Claims Activity', fontweight='bold')
    ax2.legend(fontsize=8)

    # Returns
    ax3 = axes[1, 0]
    returned = [d['items_returned'] for d in daily]
    ax3.fill_between(range(len(dates)), returned, alpha=0.5, color='#4ECDC4')
    ax3.plot(range(len(dates)), returned, 'b-', linewidth=1.5)
    ax3.set_xticks(range(0, len(dates), 30))
    ax3.set_xticklabels([dates[i] for i in range(0, len(dates), 30)], rotation=30, fontsize=7)
    ax3.set_ylabel('Items Returned')
    ax3.set_title('Daily Items Returned to Owners', fontweight='bold')

    # Active Searches
    ax4 = axes[1, 1]
    searches = [d['active_searches'] for d in daily]
    ax4.bar(range(len(dates)), searches, color='#FFEAA7', alpha=0.7, width=0.8)
    ax4.set_xticks(range(0, len(dates), 30))
    ax4.set_xticklabels([dates[i] for i in range(0, len(dates), 30)], rotation=30, fontsize=7)
    ax4.set_ylabel('Active Searches')
    ax4.set_title('Daily Active Search Queries', fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig5_daily_trends.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 5: Daily Trends - Generated")


def fig6_monthly_summary(data, engine):
    """Figure 6: Monthly Summary"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    monthly = data['analytics']['monthly_summary']
    months = [m['month'] for m in monthly]

    # Grouped Bar Chart
    ax1 = axes[0]
    x = np.arange(len(months))
    width = 0.15

    ax1.bar(x - 2*width, [m['items_reported'] for m in monthly], width, label='Reported', color='#FF6B6B')
    ax1.bar(x - width, [m['items_found'] for m in monthly], width, label='Found', color='#4ECDC4')
    ax1.bar(x, [m['claims_submitted'] for m in monthly], width, label='Claims', color='#45B7D1')
    ax1.bar(x + width, [m['claims_approved'] for m in monthly], width, label='Approved', color='#96CEB4')
    ax1.bar(x + 2*width, [m['items_returned'] for m in monthly], width, label='Returned', color='#DDA0DD')

    ax1.set_xticks(x)
    ax1.set_xticklabels(months)
    ax1.set_ylabel('Count')
    ax1.set_title('Monthly Activity Summary', fontweight='bold')
    ax1.legend(fontsize=8)

    # Recovery Rate Trend
    ax2 = axes[1]
    rates = [m['recovery_rate'] for m in monthly]
    ax2.plot(months, rates, 'o-', color='#FF6B6B', linewidth=2.5, markersize=10, markerfacecolor='white', markeredgewidth=2)
    ax2.fill_between(range(len(months)), rates, alpha=0.15, color='#FF6B6B')

    for i, (m, r) in enumerate(zip(months, rates)):
        ax2.annotate(f'{r:.1f}', (i, r), textcoords="offset points", xytext=(0, 10),
                    ha='center', fontsize=10, fontweight='bold')

    ax2.set_ylabel('Recovery Rate')
    ax2.set_title('Monthly Recovery Rate Trend', fontweight='bold')
    ax2.set_ylim(0.5, 1.0)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig6_monthly_summary.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 6: Monthly Summary - Generated")


def fig7_verification_analysis(data, engine):
    """Figure 7: Verification Analysis"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Verification Methods Performance
    ax1 = axes[0]
    methods = list(engine['verification_report'].keys())
    totals = [engine['verification_report'][m]['total'] for m in methods]
    approved = [engine['verification_report'][m]['approved'] for m in methods]
    rejected = [engine['verification_report'][m]['rejected'] for m in methods]

    x = np.arange(len(methods))
    width = 0.3
    ax1.bar(x - width/2, approved, width, label='Approved', color='#4ECDC4')
    ax1.bar(x + width/2, rejected, width, label='Rejected', color='#FF6B6B')

    ax1.set_xticks(x)
    ax1.set_xticklabels(methods, rotation=30, ha='right', fontsize=8)
    ax1.set_ylabel('Count')
    ax1.set_title('Verification Methods Performance', fontweight='bold')
    ax1.legend(fontsize=8)

    # Success Rates
    ax2 = axes[1]
    success_rates = [engine['verification_report'][m].get('success_rate', 0) for m in methods]
    colors = ['#4ECDC4' if r > 70 else '#FFEAA7' if r > 50 else '#FF6B6B' for r in success_rates]
    bars = ax2.barh(methods, success_rates, color=colors, edgecolor='black', linewidth=0.5)

    for bar, rate in zip(bars, success_rates):
        ax2.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                f'{rate:.1f}%', va='center', fontsize=9, fontweight='bold')

    ax2.set_xlabel('Success Rate (%)')
    ax2.set_title('Verification Method Success Rates', fontweight='bold')
    ax2.set_xlim(0, 105)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig7_verification_analysis.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 7: Verification Analysis - Generated")


def fig8_claim_statistics(data, engine):
    """Figure 8: Claim Statistics"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Claim Status Distribution
    ax1 = axes[0]
    claim_statuses = ['Approved', 'Rejected', 'Pending', 'Under Review', 'Auto-Matched']
    claim_counts = [len([c for c in data['claims'] if c['status'] == s]) for s in claim_statuses]
    colors = ['#4ECDC4', '#FF6B6B', '#FFEAA7', '#45B7D1', '#96CEB4']

    wedges, texts, autotexts = ax1.pie(claim_counts, labels=claim_statuses, autopct='%1.1f%%',
                                        colors=colors, startangle=90, textprops={'fontsize': 9})
    ax1.set_title('Claim Status Distribution', fontweight='bold')

    # Claim Processing Timeline
    ax2 = axes[1]
    # Simulate processing times
    processing_times = [round(np.random.normal(48, 15), 1) for _ in range(100)]
    ax2.hist(processing_times, bins=20, color='#4ECDC4', edgecolor='black', alpha=0.7)
    ax2.axvline(x=np.mean(processing_times), color='red', linestyle='--', linewidth=2, label=f'Mean: {np.mean(processing_times):.1f} hrs')
    ax2.set_xlabel('Processing Time (Hours)')
    ax2.set_ylabel('Number of Claims')
    ax2.set_title('Claim Processing Time Distribution', fontweight='bold')
    ax2.legend()

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig8_claim_statistics.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 8: Claim Statistics - Generated")


def fig9_search_analytics(data, engine):
    """Figure 9: Search Analytics"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Most Searched Terms
    ax1 = axes[0]
    terms = data['analytics']['search_analytics']['most_searched_terms']
    term_names = [t['term'] for t in terms]
    term_counts = [t['count'] for t in terms]

    bars = ax1.barh(term_names, term_counts, color='#45B7D1', edgecolor='black', linewidth=0.5)
    for bar, count in zip(bars, term_counts):
        ax1.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                str(count), va='center', fontsize=9, fontweight='bold')

    ax1.set_xlabel('Search Count')
    ax1.set_title('Most Searched Terms', fontweight='bold')

    # Search Success Rate
    ax2 = axes[1]
    search_data = data['analytics']['search_analytics']
    labels = ['With Results', 'Without Results']
    counts = [search_data['searches_with_results'], search_data['searches_without_results']]
    colors = ['#4ECDC4', '#FF6B6B']

    wedges, texts, autotexts = ax2.pie(counts, labels=labels, autopct='%1.1f%%',
                                        colors=colors, startangle=90,
                                        explode=[0.05, 0], textprops={'fontsize': 10})
    ax2.set_title('Search Result Distribution', fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig9_search_analytics.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 9: Search Analytics - Generated")


def fig10_smart_matching_results(data, engine):
    """Figure 10: Smart Matching Results"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    matches = data['smart_matches']

    # Matching Algorithm Performance
    ax1 = axes[0]
    algorithms = {}
    for m in matches:
        algo = m['algorithm']
        if algo not in algorithms:
            algorithms[algo] = {'matches': 0, 'avg_score': 0, 'total': 0}
        algorithms[algo]['matches'] += 1
        algorithms[algo]['total'] += m['similarity_score']

    for algo in algorithms:
        algorithms[algo]['avg_score'] = round(
            algorithms[algo]['total'] / algorithms[algo]['matches'], 2
        )

    algo_names = list(algorithms.keys())
    match_counts = [algorithms[a]['matches'] for a in algo_names]
    avg_scores = [algorithms[a]['avg_score'] for a in algo_names]

    x = np.arange(len(algo_names))
    width = 0.35
    ax1.bar(x - width/2, match_counts, width, label='Matches Found', color='#4ECDC4')
    ax1_twin = ax1.twinx()
    ax1_twin.bar(x + width/2, [s*100 for s in avg_scores], width, label='Avg Score %', color='#FFEAA7', alpha=0.7)

    ax1.set_xticks(x)
    ax1.set_xticklabels(algo_names, rotation=30, ha='right', fontsize=8)
    ax1.set_ylabel('Number of Matches')
    ax1_twin.set_ylabel('Average Score (%)')
    ax1.set_title('Matching Algorithm Performance', fontweight='bold')
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_twin.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, fontsize=8)

    # Similarity Score Distribution
    ax2 = axes[1]
    scores = [m['similarity_score'] for m in matches]
    ax2.hist(scores, bins=15, color='#45B7D1', edgecolor='black', alpha=0.7)
    ax2.axvline(x=np.mean(scores), color='red', linestyle='--', linewidth=2, label=f'Mean: {np.mean(scores):.2f}')
    ax2.set_xlabel('Similarity Score')
    ax2.set_ylabel('Number of Matches')
    ax2.set_title('Smart Matching Score Distribution', fontweight='bold')
    ax2.legend()

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig10_smart_matching.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 10: Smart Matching Results - Generated")


def fig11_department_analysis(data, engine):
    """Figure 11: Department-wise Analysis"""
    fig, ax = plt.subplots(figsize=(10, 6))

    dept_counts = {}
    for item in data['items']:
        dept = item['department']
        if dept not in dept_counts:
            dept_counts[dept] = {'reported': 0, 'found': 0, 'returned': 0}
        dept_counts[dept]['reported'] += 1
        if item['status'] in ['Found', 'Claimed', 'Returned to Owner']:
            dept_counts[dept]['found'] += 1
        if item['status'] == 'Returned to Owner':
            dept_counts[dept]['returned'] += 1

    departments = list(dept_counts.keys())
    reported = [dept_counts[d]['reported'] for d in departments]
    returned = [dept_counts[d]['returned'] for d in departments]

    x = np.arange(len(departments))
    width = 0.3

    ax.bar(x - width/2, reported, width, label='Reported', color='#FF6B6B')
    ax.bar(x + width/2, returned, width, label='Returned', color='#4ECDC4')

    ax.set_xticks(x)
    ax.set_xticklabels(departments, rotation=45, ha='right', fontsize=8)
    ax.set_ylabel('Number of Items')
    ax.set_title('Department-wise Lost-and-Found Analysis', fontweight='bold', fontsize=12)
    ax.legend(fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig11_department_analysis.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 11: Department Analysis - Generated")


def fig12_system_architecture(data, engine):
    """Figure 12: System Architecture Diagram"""
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Title
    ax.text(5, 7.5, 'Campus Lost-and-Found Portal - System Architecture',
            ha='center', va='center', fontsize=14, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightblue', alpha=0.8))

    # Frontend Layer
    ax.add_patch(FancyBboxPatch((0.5, 5.8), 9, 1.2, boxstyle='round,pad=0.3',
                                 facecolor='#E8F4FD', edgecolor='#45B7D1', linewidth=2))
    ax.text(5, 6.6, 'Frontend Layer', ha='center', va='center', fontsize=11, fontweight='bold')
    ax.text(5, 6.1, 'Web Interface | Search Portal | Claim Dashboard | Admin Panel | Mobile View',
            ha='center', va='center', fontsize=8)

    # API Gateway
    ax.add_patch(FancyBboxPatch((2, 4.5), 6, 0.9, boxstyle='round,pad=0.3',
                                 facecolor='#FFF3CD', edgecolor='#FF6B6B', linewidth=2))
    ax.text(5, 5.1, 'API Gateway & Routing', ha='center', va='center', fontsize=10, fontweight='bold')
    ax.text(5, 4.7, 'Request Validation | Rate Limiting | Authentication',
            ha='center', va='center', fontsize=8)

    # Core Services
    ax.add_patch(FancyBboxPatch((0.5, 2.5), 2.8, 1.5, boxstyle='round,pad=0.3',
                                 facecolor='#D4EDDA', edgecolor='#4ECDC4', linewidth=2))
    ax.text(1.9, 3.5, 'Item Management', ha='center', va='center', fontsize=9, fontweight='bold')
    ax.text(1.9, 3.0, 'Register\nFound Items\nUpdate Status',
            ha='center', va='center', fontsize=7)

    ax.add_patch(FancyBboxPatch((3.6, 2.5), 2.8, 1.5, boxstyle='round,pad=0.3',
                                 facecolor='#D4EDDA', edgecolor='#4ECDC4', linewidth=2))
    ax.text(5, 3.5, 'Smart Search', ha='center', va='center', fontsize=9, fontweight='bold')
    ax.text(5, 3.0, 'TF-IDF Index\nKeyword Match\nRelevance Score',
            ha='center', va='center', fontsize=7)

    ax.add_patch(FancyBboxPatch((6.7, 2.5), 2.8, 1.5, boxstyle='round,pad=0.3',
                                 facecolor='#D4EDDA', edgecolor='#4ECDC4', linewidth=2))
    ax.text(8.1, 3.5, 'Ownership Verification', ha='center', va='center', fontsize=9, fontweight='bold')
    ax.text(8.1, 3.0, 'Photo Match\nID Verification\nSerial Number',
            ha='center', va='center', fontsize=7)

    # AI Engine
    ax.add_patch(FancyBboxPatch((3, 1), 4, 1, boxstyle='round,pad=0.3',
                                 facecolor='#F8D7DA', edgecolor='#FF6B6B', linewidth=2))
    ax.text(5, 1.7, 'AI/ML Engine', ha='center', va='center', fontsize=10, fontweight='bold')
    ax.text(5, 1.3, 'Similarity Matching | Pattern Detection | Predictive Analytics',
            ha='center', va='center', fontsize=8)

    # Database
    ax.add_patch(FancyBboxPatch((2, 0), 6, 0.7, boxstyle='round,pad=0.3',
                                 facecolor='#E2E3E5', edgecolor='#6C757D', linewidth=2))
    ax.text(5, 0.4, 'Database Layer', ha='center', va='center', fontsize=10, fontweight='bold')
    ax.text(5, 0.1, 'Items DB | Claims DB | Users DB | Audit Logs | Analytics Cache',
            ha='center', va='center', fontsize=8)

    # Arrows
    ax.annotate('', xy=(5, 5.8), xytext=(5, 5.4), arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    ax.annotate('', xy=(5, 4.5), xytext=(5, 4.1), arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    ax.annotate('', xy=(5, 2.5), xytext=(5, 2.1), arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    ax.annotate('', xy=(5, 1), xytext=(5, 0.7), arrowprops=dict(arrowstyle='->', color='gray', lw=2))

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig12_system_architecture.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 12: System Architecture - Generated")


def fig13_workflow_flowchart(data, engine):
    """Figure 13: Lost-and-Found Workflow"""
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Title
    ax.text(5, 7.5, 'Lost-and-Found Item Processing Workflow',
            ha='center', va='center', fontsize=13, fontweight='bold')

    # Step 1: Report Item
    ax.add_patch(FancyBboxPatch((3, 6.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#45B7D1', edgecolor='black', linewidth=1.5))
    ax.text(5, 6.8, '1. Item Reported', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    # Step 2: Category & Details
    ax.add_patch(FancyBboxPatch((3, 5.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#4ECDC4', edgecolor='black', linewidth=1.5))
    ax.text(5, 5.8, '2. Categorize & Add Details', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    # Step 3: Search Matching
    ax.add_patch(FancyBboxPatch((3, 4.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#FF6B6B', edgecolor='black', linewidth=1.5))
    ax.text(5, 4.8, '3. Smart Search & Matching', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    # Step 4: Claim Submission
    ax.add_patch(FancyBboxPatch((3, 3.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#96CEB4', edgecolor='black', linewidth=1.5))
    ax.text(5, 3.8, '4. Claim Submission', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    # Step 5: Verification
    ax.add_patch(FancyBboxPatch((3, 2.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#FFEAA7', edgecolor='black', linewidth=1.5))
    ax.text(5, 2.8, '5. Ownership Verification', ha='center', va='center', fontsize=10, fontweight='bold', color='black')

    # Step 6: Admin Review
    ax.add_patch(FancyBboxPatch((3, 1.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#DDA0DD', edgecolor='black', linewidth=1.5))
    ax.text(5, 1.8, '6. Admin Review & Approval', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    # Step 7: Item Returned
    ax.add_patch(FancyBboxPatch((3, 0.5), 4, 0.6, boxstyle='round,pad=0.3',
                                 facecolor='#28A745', edgecolor='black', linewidth=1.5))
    ax.text(5, 0.8, '7. Item Returned to Owner', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

    # Arrows
    for y in [6.5, 5.5, 4.5, 3.5, 2.5, 1.5]:
        ax.annotate('', xy=(5, y - 0.4), xytext=(5, y),
                    arrowprops=dict(arrowstyle='->', color='black', lw=2))

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig13_workflow_flowchart.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 13: Workflow Flowchart - Generated")


def fig14_alert_system(data, engine):
    """Figure 14: Alert System and Analytics Dashboard"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle('Lost-and-Found Portal - Alert System & Analytics', fontsize=13, fontweight='bold')

    # Alert Priority Distribution
    ax1 = axes[0, 0]
    priorities = ['High', 'Medium', 'Low', 'Informational']
    counts = [45, 78, 95, 32]
    colors = ['#FF6B6B', '#FFEAA7', '#4ECDC4', '#45B7D1']
    ax1.bar(priorities, counts, color=colors, edgecolor='black', linewidth=0.5)
    ax1.set_ylabel('Number of Alerts')
    ax1.set_title('Alert Priority Distribution', fontweight='bold')

    # Resolution Time
    ax2 = axes[0, 1]
    resolution_times = [12, 24, 48, 72, 96, 120]
    resolution_counts = [35, 52, 38, 22, 15, 8]
    ax2.bar(resolution_times, resolution_counts, color='#4ECDC4', edgecolor='black', linewidth=0.5)
    ax2.set_xlabel('Hours to Resolution')
    ax2.set_ylabel('Number of Items')
    ax2.set_title('Item Resolution Time Distribution', fontweight='bold')

    # Notification Channels
    ax3 = axes[1, 0]
    channels = ['Email', 'SMS', 'Push Notification', 'Portal Alert', 'WhatsApp']
    usage = [85, 72, 58, 95, 45]
    colors = ['#45B7D1', '#4ECDC4', '#FF6B6B', '#96CEB4', '#FFEAA7']
    ax3.barh(channels, usage, color=colors, edgecolor='black', linewidth=0.5)
    ax3.set_xlabel('Usage Count')
    ax3.set_title('Notification Channel Usage', fontweight='bold')

    # Peak Activity Hours
    ax4 = axes[1, 1]
    hours = list(range(8, 22))
    activity = [5, 8, 15, 22, 28, 35, 30, 25, 18, 12, 8, 5, 3, 2]
    ax4.plot(hours, activity, 'o-', color='#FF6B6B', linewidth=2, markersize=7)
    ax4.fill_between(hours, activity, alpha=0.2, color='#FF6B6B')
    ax4.set_xlabel('Hour of Day')
    ax4.set_ylabel('Activity Level')
    ax4.set_title('Peak Activity Hours', fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'fig14_alert_system.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("Figure 14: Alert System - Generated")


def generate_all_visualizations():
    """Generate all 14 visualizations"""
    print("Loading data...")
    data, engine = load_data()

    print("Generating visualizations...")
    fig1_portal_overview_dashboard(data, engine)
    fig2_item_status_distribution(data, engine)
    fig3_category_analysis(data, engine)
    fig4_location_analysis(data, engine)
    fig5_daily_trends(data, engine)
    fig6_monthly_summary(data, engine)
    fig7_verification_analysis(data, engine)
    fig8_claim_statistics(data, engine)
    fig9_search_analytics(data, engine)
    fig10_smart_matching_results(data, engine)
    fig11_department_analysis(data, engine)
    fig12_system_architecture(data, engine)
    fig13_workflow_flowchart(data, engine)
    fig14_alert_system(data, engine)

    print(f"\nAll 14 visualizations generated successfully in {OUTPUT_DIR}")


if __name__ == "__main__":
    generate_all_visualizations()
