#!/usr/bin/env python3
"""
Compare results from different diagnostic engines.

Usage:
    python examples/compare_engines.py analysis_kimi.json analysis_kimi2.json
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Any
from collections import Counter


def load_result(filepath: str) -> Dict[str, Any]:
    """Load a result file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def extract_pathogens(result: Dict) -> List[str]:
    """Extract pathogen names from result."""
    try:
        detection = result.get('pathogen_detection', {})
        parsed = detection.get('parsed_data', {})
        pathogens = parsed.get('patogeniRilevati', [])
        return [p.get('nomePatogeno', '') for p in pathogens]
    except Exception:
        return []


def compare_results(files: List[str]):
    """Compare results from multiple files."""
    results = {}
    
    print("📊 Loading results...\n")
    
    for filepath in files:
        path = Path(filepath)
        if not path.exists():
            print(f"❌ File not found: {filepath}")
            continue
        
        result = load_result(filepath)
        engine = result.get('pathogen_detection', {}).get('engine', path.stem)
        pathogens = extract_pathogens(result)
        results[engine] = {
            'file': filepath,
            'pathogens': pathogens,
            'count': len(pathogens),
            'result': result
        }
    
    if not results:
        print("❌ No valid results to compare")
        return
    
    print("=" * 80)
    print("COMPARISON SUMMARY")
    print("=" * 80)
    
    # Count comparison
    print("\n📈 Pathogen Counts:")
    for engine, data in sorted(results.items()):
        print(f"  {engine:20s}: {data['count']:3d} pathogens")
    
    # Find common and unique pathogens
    all_pathogens = set()
    for data in results.values():
        all_pathogens.update(data['pathogens'])
    
    print(f"\n🔍 Unique Pathogens Across All Engines: {len(all_pathogens)}")
    
    # Pathogens found by all engines
    if len(results) > 1:
        pathogen_sets = [set(data['pathogens']) for data in results.values()]
        common = set.intersection(*pathogen_sets)
        
        print(f"\n✅ Pathogens Found by ALL Engines ({len(common)}):")
        for pathogen in sorted(common):
            print(f"  - {pathogen}")
        
        # Pathogens unique to each engine
        print("\n🔬 Engine-Specific Pathogens:")
        for engine, data in sorted(results.items()):
            unique = set(data['pathogens']) - set.union(*[
                set(r['pathogens']) for e, r in results.items() if e != engine
            ])
            if unique:
                print(f"\n  {engine}:")
                for pathogen in sorted(unique):
                    print(f"    - {pathogen}")
    
    # Frequency analysis
    print("\n📊 Pathogen Frequency Across Engines:")
    all_pathogen_list = []
    for data in results.values():
        all_pathogen_list.extend(data['pathogens'])
    
    counter = Counter(all_pathogen_list)
    for pathogen, count in counter.most_common(10):
        percentage = (count / len(results)) * 100
        print(f"  {pathogen:40s}: {count}/{len(results)} engines ({percentage:.0f}%)")
    
    # Behavioral impact comparison (if available)
    print("\n" + "=" * 80)
    print("BEHAVIORAL IMPACT COMPARISON")
    print("=" * 80)
    
    for engine, data in sorted(results.items()):
        impact = data['result'].get('behavioral_impact', {})
        if impact and not impact.get('error'):
            parsed = impact.get('parsed_data', {})
            pathologies = parsed.get('patologiePreviste', [])
            print(f"\n{engine}:")
            print(f"  Predicted pathologies: {len(pathologies)}")
            for p in pathologies[:3]:  # Top 3
                name = p.get('nomePatologia', 'Unknown')
                conf = p.get('punteggioConfidenza', 0)
                print(f"    - {name} (confidence: {conf:.2f})")
    
    # Export comparison summary
    summary_file = "comparison_summary.json"
    summary = {
        "total_engines": len(results),
        "engines": list(results.keys()),
        "pathogen_counts": {e: d['count'] for e, d in results.items()},
        "common_pathogens": list(common) if len(results) > 1 else [],
        "all_unique_pathogens": list(all_pathogens),
        "frequency": dict(counter.most_common()),
    }
    
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Comparison summary saved to: {summary_file}")


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python compare_engines.py <result1.json> <result2.json> [result3.json...]")
        print("\nExample:")
        print("  python compare_engines.py analysis_kimi.json analysis_kimi2.json")
        sys.exit(1)
    
    compare_results(sys.argv[1:])

