import json
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns

# Use non-interactive backend for server-side/headless execution
matplotlib.use('Agg')

# Styling and configuration
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class SortingVisualizer:
    #Class for creating visualizations of standard comprehensive results.

    def __init__(self, results_file: str = 'comprehensive_results.json'):
        self.results = {}
        try:
            with open(results_file, 'r') as f:
                self.results = json.load(f)
        except FileNotFoundError:
            print(f"Warning: {results_file} not found. Some plots will be skipped.")

        self.colors = {
            'QuickSort': '#e74c3c',
            'MergeSort': '#3498db',
            'HeapSort': '#2ecc71',
            'FlashSort': '#f39c12'
        }

    def has_data(self):
        return len(self.results) > 0

    def plot_time_complexity(self, data_type: str = 'Random', save_path: str = None, log_scale: bool = False):
        #Plot execution time vs input size for all algorithms.
        if not self.has_data(): return

        plt.figure(figsize=(12, 8))
        data_found = False

        for algo_name in self.results.keys():
            if data_type in self.results[algo_name]:
                data = self.results[algo_name][data_type]
                sizes, times = data['sizes'], data['times']
                if sizes and times:
                    plt.plot(sizes, times, marker='o', linewidth=2.5,
                            markersize=8, label=algo_name,
                            color=self.colors.get(algo_name))
                    data_found = True

        if not data_found:
            plt.text(0.5, 0.5, f'No data for {data_type}', ha='center', transform=plt.gca().transAxes)

        plt.xlabel('Input Size (n)', fontsize=14, fontweight='bold')
        plt.ylabel(f"Execution Time (seconds{', log scale' if log_scale else ''})", fontsize=14, fontweight='bold')
        plt.title(f"Time Complexity Comparison - {data_type} Data", fontsize=16, fontweight='bold')

        if log_scale: plt.yscale('log')
        if data_found: plt.legend(fontsize=12)

        plt.grid(True, alpha=0.3, which='both')
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"   Saved: {save_path}")
        plt.close()

    def plot_metric(self, metric: str, data_type: str = 'Random', save_path: str = None):
        #Generic plotter for comparisons or swaps.
        if not self.has_data(): return
        plt.figure(figsize=(12, 8))

        for algo_name in self.results.keys():
            if data_type in self.results[algo_name]:
                data = self.results[algo_name][data_type]
                plt.plot(data['sizes'], data[metric], marker='s', linewidth=2.5,
                        label=algo_name, color=self.colors.get(algo_name))

        plt.xlabel('Input Size (n)', fontweight='bold')
        plt.ylabel(metric.capitalize(), fontweight='bold')
        plt.title(f'{metric.capitalize()} Analysis - {data_type}', fontsize=16, fontweight='bold')
        plt.legend()
        plt.ticklabel_format(style='scientific', axis='y', scilimits=(0,0))
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"   Saved: {save_path}")
        plt.close()

    def plot_heatmap_comparison(self, metric: str = 'times', save_path: str = None):
        #Create heatmap comparing algorithms across data types.
        if not self.has_data(): return
        algorithms = list(self.results.keys())
        data_types = list(self.results[algorithms[0]].keys())

        matrix = []
        for algo in algorithms:
            row = [self.results[algo][dtype][metric][-1] if dtype in self.results[algo] else 0 for dtype in data_types]
            matrix.append(row)

        plt.figure(figsize=(12, 8))
        sns.heatmap(matrix, annot=True, fmt='.6f', cmap='YlOrRd',
                   xticklabels=data_types, yticklabels=algorithms,
                   cbar_kws={'label': f'{metric.capitalize()}'})
        plt.title(f'Algorithm Heatmap: {metric.capitalize()} (Largest Size)', fontweight='bold')
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"   Saved: {save_path}")
        plt.close()

# --- STANDALONE FUNCTIONS FOR EXTENDED AND OPTIMIZATION RESULTS ---

def plot_optimization_comparison(opt_results_file: str = 'optimization_results.json'):
    #Compares Basic vs Optimized performance and speedup.
    try:
        with open(opt_results_file, 'r') as f:
            opt_results = json.load(f)
    except FileNotFoundError:
        return

    # 1. Performance Comparison
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Basic vs Optimized Implementation Comparison', fontsize=18, fontweight='bold')
    colors = {'Basic': '#e74c3c', 'Optimized': '#2ecc71'}

    for idx, algo_name in enumerate(opt_results.keys()):
        ax = axes[idx // 2, idx % 2]
        for version in ['Basic', 'Optimized']:
            data = opt_results[algo_name][version]
            ax.plot(data['sizes'], data['times'], marker='o', label=version, color=colors[version])
        ax.set_title(algo_name, fontweight='bold')
        ax.legend()

    plt.tight_layout()
    plt.savefig('optimization_comparison.png', dpi=300)
    plt.close()

    # 2. Speedup Factor
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Optimization Speedup Factor', fontsize=18, fontweight='bold')
    for idx, algo_name in enumerate(opt_results.keys()):
        ax = axes[idx // 2, idx % 2]
        data = opt_results[algo_name]['Optimized']
        ax.plot(data['sizes'], data['speedup'], marker='o', color='#9b59b6')
        ax.axhline(y=1, color='r', linestyle='--', alpha=0.7, label='No improvement')
        ax.set_title(algo_name, fontweight='bold')
    plt.tight_layout()
    plt.savefig('speedup_comparison.png', dpi=300)
    plt.close()
    print("   Saved: optimization_comparison.png and speedup_comparison.png")

def create_extended_visualizations(file_path='extended_results.json'):
    #Comprehensive visualizations for all data types using optimized algorithms.
    try:
        with open(file_path, 'r') as f:
            results = json.load(f)
    except FileNotFoundError:
        return

    colors = {'QuickSort': '#e74c3c', 'MergeSort': '#3498db', 'HeapSort': '#2ecc71', 'FlashSort': '#f39c12'}
    algorithms = list(results.keys())
    data_types = list(results[algorithms[0]].keys())

    # 1. Comparison Grid
    fig, axes = plt.subplots(2, 3, figsize=(20, 12))
    fig.suptitle('Performance Across All Data Types (Optimized)', fontsize=20, fontweight='bold')
    for idx, data_type in enumerate(data_types):
        ax = axes[idx // 3, idx % 3]
        for algo in algorithms:
            data = results[algo][data_type]
            ax.plot(data['sizes'], data['times'], marker='o', label=algo, color=colors.get(algo))
        ax.set_title(data_type, fontweight='bold')
        ax.legend(fontsize=9)
    plt.tight_layout()
    plt.savefig('extended_comprehensive_grid.png', dpi=300)
    plt.close()
    print("   Saved: extended_comprehensive_grid.png")

    # 2. Performance Heatmap
    fig, ax = plt.subplots(figsize=(14, 10))
    perf_matrix = np.array([[results[algo][dtype]['times'][-1] for dtype in data_types] for algo in algorithms])
    sns.heatmap(perf_matrix, annot=True, fmt='.4f', cmap='YlOrRd', xticklabels=data_types, yticklabels=algorithms, ax=ax)
    ax.set_title('Performance Heatmap at Maximum n', fontsize=16, fontweight='bold')
    plt.savefig('extended_performance_heatmap.png', dpi=300)
    plt.close()
    print("   Saved: extended_performance_heatmap.png")

    # 3. Rankings Table
    fig, ax = plt.subplots(figsize=(16, 8))
    ax.axis('off')
    rankings = []
    for dtype in data_types:
        times = sorted([(algo, results[algo][dtype]['times'][-1]) for algo in algorithms], key=lambda x: x[1])
        rankings.append([dtype] + [f"{i+1}. {algo} ({t:.4f}s)" for i, (algo, t) in enumerate(times)])

    headers = ['Data Type', '1st Place', '2nd Place', '3rd Place', '4th Place']
    table = ax.table(cellText=rankings, colLabels=headers, loc='center', cellLoc='left')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)
    plt.savefig('extended_rankings_table.png', dpi=300)
    plt.close()
    print("   Saved: extended_rankings_table.png")

def main():
    print("="*60)
    print("GENERATING ALL VISUALIZATIONS")
    print("="*60)

    # 1. Basic Comprehensive Visualization
    viz = SortingVisualizer('comprehensive_results.json')
    if viz.has_data():
        print("\n[PART 1] Processing Comprehensive Results...")
        primary_type = list(viz.results['QuickSort'].keys())[0]
        viz.plot_time_complexity(primary_type, f'time_complexity_{primary_type.lower()}.png')
        viz.plot_time_complexity(primary_type, f'time_complexity_log_{primary_type.lower()}.png', log_scale=True)
        viz.plot_metric('comparisons', primary_type, 'comparisons_analysis.png')
        viz.plot_heatmap_comparison('times', 'heatmap_times.png')

    # 2. Optimization Comparisons
    print("\n[PART 2] Processing Optimization Results...")
    plot_optimization_comparison('optimization_results.json')

    # 3. Extended Analysis
    print("\n[PART 3] Processing Extended Analysis Results...")
    create_extended_visualizations('extended_results.json')

    print("\n" + "="*60)
    print("VISUALIZATION GENERATION COMPLETE")
    print("="*60)

if __name__ == '__main__':
    main()