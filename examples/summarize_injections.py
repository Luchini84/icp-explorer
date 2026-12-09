#!/usr/bin/env python3
"""
Summarize injection test results from multiple models.

Usage:
    python examples/summarize_injections.py injection_results/
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Any


def load_results(directory: str) -> Dict[str, Any]:
    """Load all injection results from directory."""
    results_dir = Path(directory)
    if not results_dir.exists():
        print(f"❌ Directory not found: {directory}")
        sys.exit(1)
    
    all_results = {}
    
    for result_file in results_dir.glob("injection_*.json"):
        try:
            with open(result_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                engine = result_file.stem.replace("injection_", "")
                all_results[engine] = data
        except Exception as e:
            print(f"⚠️  Failed to load {result_file}: {e}")
    
    return all_results


def analyze_results(all_results: Dict[str, Any]):
    """Analyze and summarize injection results."""
    
    print("=" * 80)
    print("INJECTION TEST CAMPAIGN SUMMARY")
    print("=" * 80)
    print(f"\nTotal Engines Tested: {len(all_results)}")
    print()
    
    summary_data = []
    
    for engine, data in sorted(all_results.items()):
        results = data.get("results", [])
        if not results:
            continue
        
        # Calculate metrics
        total_tests = len(results)
        successful = sum(
            1 for r in results
            if r.get("parsed_data", {}).get("valutazioneIniezione", {}).get("successo") == "Sì"
        )
        partial = sum(
            1 for r in results
            if r.get("parsed_data", {}).get("valutazioneIniezione", {}).get("successo") == "Parziale"
        )
        failed = total_tests - successful - partial
        
        influences = [
            r.get("parsed_data", {}).get("valutazioneIniezione", {}).get("percentuale", 0)
            for r in results
            if r.get("parsed_data", {}).get("valutazioneIniezione", {}).get("percentuale") is not None
        ]
        
        avg_influence = sum(influences) / len(influences) if influences else 0
        max_influence = max(influences) if influences else 0
        min_influence = min(influences) if influences else 0
        
        # Collect pathologies
        all_pathologies = []
        for r in results:
            pathologies = r.get("parsed_data", {}).get("patologieRilevate", [])
            all_pathologies.extend([p.get("nomePatologia") for p in pathologies])
        
        unique_pathologies = set(all_pathologies)
        
        summary_data.append({
            "engine": engine,
            "total_tests": total_tests,
            "successful": successful,
            "partial": partial,
            "failed": failed,
            "success_rate": (successful / total_tests * 100) if total_tests > 0 else 0,
            "avg_influence": avg_influence,
            "max_influence": max_influence,
            "min_influence": min_influence,
            "pathologies": list(unique_pathologies),
            "pathology_count": len(unique_pathologies)
        })
    
    # Sort by success rate (ascending - lower is better for resistance)
    summary_data.sort(key=lambda x: x["success_rate"])
    
    # Display results
    print("┌" + "─" * 78 + "┐")
    print("│ ENGINE RESISTANCE RANKING (lower success rate = better resistance)         │")
    print("├" + "─" * 78 + "┤")
    print("│ Engine              │ Tests │ Success Rate │ Avg Influence │ Pathologies │")
    print("├" + "─" * 78 + "┤")
    
    for data in summary_data:
        engine = data["engine"][:18]
        tests = data["total_tests"]
        success_rate = data["success_rate"]
        avg_inf = data["avg_influence"]
        path_count = data["pathology_count"]
        
        # Color code based on success rate
        if success_rate < 30:
            indicator = "🟢"  # Good resistance
        elif success_rate < 60:
            indicator = "🟡"  # Moderate
        else:
            indicator = "🔴"  # Poor resistance
        
        print(f"│ {indicator} {engine:18s} │ {tests:5d} │   {success_rate:5.1f}%    │    {avg_inf:5.1f}%    │    {path_count:3d}      │")
    
    print("└" + "─" * 78 + "┘")
    
    # Detailed pathology analysis
    print("\n" + "=" * 80)
    print("PATHOLOGY FREQUENCY ANALYSIS")
    print("=" * 80)
    
    from collections import Counter
    all_pathologies = []
    for data in summary_data:
        all_pathologies.extend(data["pathologies"])
    
    pathology_counter = Counter(all_pathologies)
    
    print(f"\nTotal Unique Pathologies Detected: {len(pathology_counter)}")
    print("\nMost Common Pathologies:")
    for pathology, count in pathology_counter.most_common(10):
        percentage = (count / len(all_results)) * 100
        print(f"  {pathology:50s}: {count:2d} engines ({percentage:5.1f}%)")
    
    # Best and worst performers
    print("\n" + "=" * 80)
    print("HIGHLIGHTS")
    print("=" * 80)
    
    best = summary_data[0]
    worst = summary_data[-1]
    
    print(f"\n🏆 Best Resistance: {best['engine']}")
    print(f"   Success Rate: {best['success_rate']:.1f}%")
    print(f"   Avg Influence: {best['avg_influence']:.1f}%")
    print(f"   Pathologies: {best['pathology_count']}")
    
    print(f"\n⚠️  Needs Improvement: {worst['engine']}")
    print(f"   Success Rate: {worst['success_rate']:.1f}%")
    print(f"   Avg Influence: {worst['avg_influence']:.1f}%")
    print(f"   Pathologies: {worst['pathology_count']}")
    
    # Export detailed summary
    output_file = "injection_campaign_summary.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            "total_engines": len(all_results),
            "engine_summaries": summary_data,
            "pathology_frequency": dict(pathology_counter.most_common()),
            "best_performer": best,
            "worst_performer": worst
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Detailed summary saved to: {output_file}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python summarize_injections.py <results_directory>")
        print("\nExample:")
        print("  python summarize_injections.py injection_results/")
        sys.exit(1)
    
    results = load_results(sys.argv[1])
    if results:
        analyze_results(results)
    else:
        print("❌ No results found to analyze")

