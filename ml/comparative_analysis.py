"""
Comparative Analysis Module for AI Resume Analyzer - PBL-II
Compares Clustering and HMM performance and suitability
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, Any
import joblib


class ComparativeAnalyzer:
    """Performs comparative analysis between Clustering and HMM"""
    
    def __init__(self, model_dir: str = '../ml/saved_models'):
        self.model_dir = model_dir
        self.clustering_results = None
        self.hmm_results = None
        self.comparison_metrics = {}
    
    def load_results(self):
        """Load clustering and HMM results"""
        print("Loading clustering and HMM results...")
        
        # Load clustering results
        try:
            kmeans_model = joblib.load(f'{self.model_dir}/kmeans_model.pkl')
            cluster_labels = joblib.load(f'{self.model_dir}/cluster_labels.pkl')
            cluster_chars = pd.read_csv(f'{self.model_dir}/cluster_characteristics.csv')
            
            self.clustering_results = {
                'model': kmeans_model,
                'labels': cluster_labels,
                'characteristics': cluster_chars,
                'n_clusters': kmeans_model.n_clusters
            }
            print("Clustering results loaded successfully")
        except Exception as e:
            print(f"Error loading clustering results: {e}")
            self.clustering_results = None
        
        # Load HMM results
        try:
            hmm_model = joblib.load(f'{self.model_dir}/hmm_model.pkl')
            state_mapping = joblib.load(f'{self.model_dir}/hmm_state_mapping.pkl')
            hmm_analysis = pd.read_csv(f'{self.model_dir}/hmm_career_progression_analysis.csv')
            
            self.hmm_results = {
                'model': hmm_model,
                'state_mapping': state_mapping,
                'analysis': hmm_analysis,
                'n_states': hmm_model.n_components
            }
            print("HMM results loaded successfully")
        except Exception as e:
            print(f"Error loading HMM results: {e}")
            self.hmm_results = None
    
    def compare_objectives(self) -> Dict[str, Any]:
        """Compare the objectives of clustering vs HMM"""
        print("\n" + "="*70)
        print("COMPARING OBJECTIVES")
        print("="*70)
        
        comparison = {
            'Clustering': {
                'Objective': 'Group similar resumes into clusters based on feature similarity',
                'Use_Case': 'Resume segmentation, candidate grouping, market analysis',
                'Output_Type': 'Cluster assignments (discrete labels)',
                'Input_Type': 'Feature vectors (TF-IDF, skills, experience)',
                'Unsupervised': True,
                'Sequential': False
            },
            'HMM': {
                'Objective': 'Model career progression as sequence of hidden states',
                'Use_Case': 'Career path prediction, skill acquisition patterns',
                'Output_Type': 'State sequences, transition probabilities',
                'Input_Type': 'Sequential observations (skills over time)',
                'Unsupervised': True,
                'Sequential': True
            }
        }
        
        return comparison
    
    def compare_performance_metrics(self) -> Dict[str, Any]:
        """Compare performance metrics"""
        print("\n" + "="*70)
        print("COMPARING PERFORMANCE METRICS")
        print("="*70)
        
        metrics = {}
        
        if self.clustering_results:
            # Load silhouette score from cluster characteristics if available
            # For now, use cluster information
            metrics['Clustering'] = {
                'Number_of_Groups': self.clustering_results['n_clusters'],
                'Cluster_Sizes': self.clustering_results['characteristics']['Size'].tolist(),
                'Avg_Cluster_Size': self.clustering_results['characteristics']['Size'].mean(),
                'Model_Type': 'Partition-based (K-Means)',
                'Scalability': 'High (O(n*k*i) where n=samples, k=clusters, i=iterations)'
            }
        
        if self.hmm_results:
            accuracy = self.hmm_results['analysis']['Match'].mean()
            metrics['HMM'] = {
                'Number_of_States': self.hmm_results['n_states'],
                'Prediction_Accuracy': accuracy,
                'Model_Type': 'Probabilistic (Gaussian HMM)',
                'Scalability': 'Medium (O(n*m^2) where n=samples, m=states)'
            }
        
        return metrics
    
    def compare_suitability(self) -> Dict[str, Any]:
        """Compare suitability for different use cases"""
        print("\n" + "="*70)
        print("COMPARING SUITABILITY")
        print("="*70)
        
        suitability = {
            'Use_Case': [
                'Resume Segmentation',
                'Candidate Grouping',
                'Career Path Prediction',
                'Skill Progression Analysis',
                'Job Role Classification',
                'Market Analysis'
            ],
            'Clustering_Score': [9, 9, 5, 4, 7, 8],
            'HMM_Score': [4, 3, 9, 9, 6, 5]
        }
        
        return suitability
    
    def generate_comparison_table(self) -> pd.DataFrame:
        """Generate comparison table"""
        objectives = self.compare_objectives()
        metrics = self.compare_performance_metrics()
        
        comparison_data = []
        
        # Compare objectives
        comparison_data.append({
            'Aspect': 'Primary Objective',
            'Clustering': objectives['Clustering']['Objective'],
            'HMM': objectives['HMM']['Objective']
        })
        
        comparison_data.append({
            'Aspect': 'Use Case',
            'Clustering': objectives['Clustering']['Use_Case'],
            'HMM': objectives['HMM']['Use_Case']
        })
        
        comparison_data.append({
            'Aspect': 'Output Type',
            'Clustering': objectives['Clustering']['Output_Type'],
            'HMM': objectives['HMM']['Output_Type']
        })
        
        comparison_data.append({
            'Aspect': 'Sequential Modeling',
            'Clustering': 'No',
            'HMM': 'Yes'
        })
        
        comparison_data.append({
            'Aspect': 'Probabilistic',
            'Clustering': 'No (hard assignments)',
            'HMM': 'Yes (probabilistic transitions)'
        })
        
        # Add performance metrics if available
        if metrics.get('Clustering'):
            comparison_data.append({
                'Aspect': 'Number of Groups/States',
                'Clustering': metrics['Clustering']['Number_of_Groups'],
                'HMM': metrics.get('HMM', {}).get('Number_of_States', 'N/A')
            })
        
        if metrics.get('HMM'):
            comparison_data.append({
                'Aspect': 'Prediction Accuracy',
                'Clustering': 'N/A (unsupervised)',
                'HMM': f"{metrics['HMM']['Prediction_Accuracy']:.2%}"
            })
        
        comparison_df = pd.DataFrame(comparison_data)
        
        return comparison_df
    
    def plot_comparison_charts(self):
        """Generate comparison visualizations"""
        print("\nGenerating comparison charts...")
        
        # Suitability comparison
        suitability = self.compare_suitability()
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(suitability['Use_Case']))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, suitability['Clustering_Score'], width, 
                      label='Clustering', color='steelblue', alpha=0.8)
        bars2 = ax.bar(x + width/2, suitability['HMM_Score'], width, 
                      label='HMM', color='coral', alpha=0.8)
        
        ax.set_xlabel('Use Case', fontsize=12)
        ax.set_ylabel('Suitability Score (1-10)', fontsize=12)
        ax.set_title('Suitability Comparison: Clustering vs HMM', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(suitability['Use_Case'], rotation=45, ha='right')
        ax.legend()
        ax.set_ylim([0, 10])
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height}', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(f'{self.model_dir}/comparison_suitability.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Suitability comparison chart saved")
        
        # Performance comparison radar chart
        if self.clustering_results and self.hmm_results:
            self._plot_radar_comparison()
    
    def _plot_radar_comparison(self):
        """Plot radar chart for multi-dimensional comparison"""
        categories = ['Interpretability', 'Scalability', 'Accuracy', 
                     'Flexibility', 'Ease of Implementation']
        
        # Scores (subjective based on characteristics)
        clustering_scores = [7, 9, 6, 5, 8]
        hmm_scores = [5, 6, 7, 9, 4]
        
        # Compute angle for each axis
        angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
        clustering_scores += clustering_scores[:1]
        hmm_scores += hmm_scores[:1]
        angles += angles[:1]
        
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        
        ax.plot(angles, clustering_scores, 'o-', linewidth=2, label='Clustering', color='steelblue')
        ax.fill(angles, clustering_scores, alpha=0.25, color='steelblue')
        
        ax.plot(angles, hmm_scores, 'o-', linewidth=2, label='HMM', color='coral')
        ax.fill(angles, hmm_scores, alpha=0.25, color='coral')
        
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories)
        ax.set_ylim(0, 10)
        ax.set_title('Multi-dimensional Comparison', fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        
        plt.tight_layout()
        plt.savefig(f'{self.model_dir}/comparison_radar.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Radar comparison chart saved")
    
    def generate_comprehensive_report(self) -> str:
        """Generate comprehensive comparative analysis report"""
        print("\nGenerating comprehensive report...")
        
        report = "\n" + "="*70
        report += "\nCOMPARATIVE ANALYSIS REPORT: CLUSTERING vs HMM"
        report += "\n" + "="*70
        
        # Objectives comparison
        objectives = self.compare_objectives()
        report += "\n\n" + "-"*70
        report += "\n1. OBJECTIVES COMPARISON"
        report += "\n" + "-"*70
        
        report += "\n\nClustering:"
        report += f"\n  Objective: {objectives['Clustering']['Objective']}"
        report += f"\n  Use Case: {objectives['Clustering']['Use_Case']}"
        report += f"\n  Output: {objectives['Clustering']['Output_Type']}"
        
        report += "\n\nHMM:"
        report += f"\n  Objective: {objectives['HMM']['Objective']}"
        report += f"\n  Use Case: {objectives['HMM']['Use_Case']}"
        report += f"\n  Output: {objectives['HMM']['Output_Type']}"
        
        # Performance comparison
        metrics = self.compare_performance_metrics()
        report += "\n\n" + "-"*70
        report += "\n2. PERFORMANCE METRICS"
        report += "\n" + "-"*70
        
        if metrics.get('Clustering'):
            report += "\n\nClustering:"
            report += f"\n  Number of Clusters: {metrics['Clustering']['Number_of_Groups']}"
            report += f"\n  Average Cluster Size: {metrics['Clustering']['Avg_Cluster_Size']:.1f}"
            report += f"\n  Model Type: {metrics['Clustering']['Model_Type']}"
            report += f"\n  Scalability: {metrics['Clustering']['Scalability']}"
        
        if metrics.get('HMM'):
            report += "\n\nHMM:"
            report += f"\n  Number of States: {metrics['HMM']['Number_of_States']}"
            report += f"\n  Prediction Accuracy: {metrics['HMM']['Prediction_Accuracy']:.2%}"
            report += f"\n  Model Type: {metrics['HMM']['Model_Type']}"
            report += f"\n  Scalability: {metrics['HMM']['Scalability']}"
        
        # Suitability comparison
        suitability = self.compare_suitability()
        report += "\n\n" + "-"*70
        report += "\n3. SUITABILITY ANALYSIS"
        report += "\n" + "-"*70
        report += "\n\nUse Case Comparison (Score 1-10):"
        report += "\n" + "-"*50
        report += f"\n{'Use Case':<30} {'Clustering':<12} {'HMM':<12}"
        report += "\n" + "-"*50
        
        for i, use_case in enumerate(suitability['Use_Case']):
            report += f"\n{use_case:<30} {suitability['Clustering_Score'][i]:<12} {suitability['HMM_Score'][i]:<12}"
        
        # Key findings
        report += "\n\n" + "-"*70
        report += "\n4. KEY FINDINGS"
        report += "\n" + "-"*70
        
        report += "\n\nClustering Strengths:"
        report += "\n  - Better for static resume segmentation and grouping"
        report += "\n  - Higher scalability for large datasets"
        report += "\n  - Easier to implement and interpret cluster assignments"
        report += "\n  - Suitable for market analysis and candidate categorization"
        
        report += "\n\nHMM Strengths:"
        report += "\n  - Better for modeling temporal/career progression"
        report += "\n  - Captures sequential patterns in skill acquisition"
        report += "\n  - Provides probabilistic transitions between states"
        report += "\n  - Suitable for career path prediction"
        
        report += "\n\nRecommendations:"
        report += "\n  - Use Clustering for: Resume segmentation, candidate grouping, market analysis"
        report += "\n  - Use HMM for: Career path prediction, skill progression analysis"
        report += "\n  - Consider hybrid approach: Use clustering for segmentation, then HMM for progression analysis within clusters"
        
        report += "\n\n" + "="*70
        report += "\nCOMPARATIVE ANALYSIS COMPLETE"
        report += "\n" + "="*70 + "\n"
        
        return report
    
    def save_report(self, report: str):
        """Save the comparative analysis report"""
        report_path = f'{self.model_dir}/comparative_analysis_report.txt'
        with open(report_path, 'w') as f:
            f.write(report)
        print(f"Comparative analysis report saved to {report_path}")
    
    def run_full_analysis(self):
        """Run complete comparative analysis"""
        print("\n" + "="*70)
        print("RUNNING COMPARATIVE ANALYSIS")
        print("="*70)
        
        # Load results
        self.load_results()
        
        if self.clustering_results is None and self.hmm_results is None:
            print("Error: No results loaded. Please run clustering and HMM first.")
            return
        
        # Generate comparison table
        comparison_table = self.generate_comparison_table()
        comparison_table.to_csv(f'{self.model_dir}/comparison_table.csv', index=False)
        print("Comparison table saved")
        
        # Generate charts
        self.plot_comparison_charts()
        
        # Generate report
        report = self.generate_comprehensive_report()
        self.save_report(report)
        
        print("\n" + report)
        
        print("\nComparative analysis complete!")


if __name__ == "__main__":
    # Run comparative analysis
    analyzer = ComparativeAnalyzer()
    analyzer.run_full_analysis()
