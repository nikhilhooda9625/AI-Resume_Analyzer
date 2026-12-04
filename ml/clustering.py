"""
Clustering Module for AI Resume Analyzer - PBL-II
Implements K-Means clustering for resume analysis
"""

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.sparse import hstack
import joblib
import os
from typing import Dict, Any, Tuple
import time


class ResumeClustering:
    """Implements clustering algorithms for resume analysis"""
    
    def __init__(self, model_dir: str = '../ml/saved_models'):
        self.model_dir = model_dir
        self.kmeans_model = None
        self.dbscan_model = None
        self.scaler = None
        self.cluster_labels = None
        self.features = None
        self.feature_names = None
        
        os.makedirs(model_dir, exist_ok=True)
    
    def load_feature_extractors(self):
        """Load pre-trained feature extractors"""
        print("Loading feature extractors...")
        self.tfidf_vectorizer = joblib.load(f'{self.model_dir}/tfidf_vectorizer.pkl')
        self.label_encoder = joblib.load(f'{self.model_dir}/label_encoder.pkl')
        self.scaler_clustering = joblib.load(f'{self.model_dir}/scaler.pkl')
        self.skill_keywords = joblib.load(f'{self.model_dir}/skill_keywords.pkl')
        print("Feature extractors loaded successfully")
    
    def extract_clustering_features(self, df: pd.DataFrame) -> np.ndarray:
        """Extract features suitable for clustering"""
        print("Extracting clustering features...")
        
        # Extract TF-IDF features from resume text
        resume_texts = df['Resume_str'].fillna('')
        tfidf_features = self.tfidf_vectorizer.transform(resume_texts)
        
        # Extract numeric features
        experience = pd.to_numeric(df['Experience_Years'], errors='coerce').fillna(0).values.reshape(-1, 1)
        grad_year = pd.to_numeric(df['Graduation_Year'], errors='coerce').fillna(0).values.reshape(-1, 1)
        
        # Scale numeric features
        numeric_features = np.hstack([experience, grad_year])
        numeric_scaled = self.scaler_clustering.transform(numeric_features)
        
        # Extract skill features
        skill_features = np.zeros((len(df), len(self.skill_keywords)))
        for idx, skills in enumerate(df['Skills'].fillna('')):
            skills_lower = str(skills).lower()
            for skill_idx, skill in enumerate(self.skill_keywords):
                if skill in skills_lower:
                    skill_features[idx, skill_idx] = 1
        
        # Combine all features
        combined_features = hstack([tfidf_features, numeric_scaled, skill_features])
        
        self.features = combined_features
        print(f"Feature extraction complete. Shape: {combined_features.shape}")
        
        return combined_features
    
    def find_optimal_clusters(self, max_clusters: int = 15) -> Dict[str, Any]:
        """Find optimal number of clusters using elbow method and silhouette analysis"""
        print("\n" + "="*70)
        print("FINDING OPTIMAL NUMBER OF CLUSTERS")
        print("="*70)
        
        if self.features is None:
            raise ValueError("Features not extracted. Call extract_clustering_features first.")
        
        # Convert sparse to dense for clustering (sample if too large)
        if hasattr(self.features, 'toarray'):
            features_dense = self.features.toarray()
        else:
            features_dense = self.features
        
        # Sample if dataset is too large
        if features_dense.shape[0] > 5000:
            sample_indices = np.random.choice(features_dense.shape[0], 5000, replace=False)
            features_sample = features_dense[sample_indices]
        else:
            features_sample = features_dense
        
        inertias = []
        silhouette_scores = []
        k_range = range(2, max_clusters + 1)
        
        for k in k_range:
            print(f"\nTesting k={k}...")
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(features_sample)
            
            inertias.append(kmeans.inertia_)
            if len(set(labels)) > 1:
                sil_score = silhouette_score(features_sample, labels)
                silhouette_scores.append(sil_score)
                print(f"  Silhouette Score: {sil_score:.4f}")
            else:
                silhouette_scores.append(0)
                print(f"  Silhouette Score: N/A (single cluster)")
        
        # Plot elbow method
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        ax1.plot(k_range, inertias, 'bo-', linewidth=2, markersize=8)
        ax1.set_xlabel('Number of Clusters (k)', fontsize=12)
        ax1.set_ylabel('Inertia', fontsize=12)
        ax1.set_title('Elbow Method', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        
        ax2.plot(k_range, silhouette_scores, 'ro-', linewidth=2, markersize=8)
        ax2.set_xlabel('Number of Clusters (k)', fontsize=12)
        ax2.set_ylabel('Silhouette Score', fontsize=12)
        ax2.set_title('Silhouette Analysis', fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.model_dir}/optimal_clusters_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Find optimal k (elbow + silhouette)
        optimal_k_elbow = self._find_elbow_point(k_range, inertias)
        optimal_k_silhouette = k_range[np.argmax(silhouette_scores)]
        
        print(f"\nOptimal k (Elbow Method): {optimal_k_elbow}")
        print(f"Optimal k (Silhouette): {optimal_k_silhouette}")
        
        return {
            'k_range': list(k_range),
            'inertias': inertias,
            'silhouette_scores': silhouette_scores,
            'optimal_k_elbow': optimal_k_elbow,
            'optimal_k_silhouette': optimal_k_silhouette
        }
    
    def _find_elbow_point(self, k_range, inertias):
        """Find elbow point using the second derivative method"""
        if len(inertias) < 3:
            return k_range[0]
        
        # Calculate second derivative
        diffs = np.diff(inertias)
        second_diffs = np.diff(diffs)
        
        # Find point with maximum second derivative (sharpest change)
        elbow_idx = np.argmax(second_diffs) + 1
        return k_range[elbow_idx]
    
    def fit_kmeans(self, n_clusters: int = 5) -> Dict[str, Any]:
        """Fit K-Means clustering algorithm"""
        print("\n" + "="*70)
        print("TRAINING K-MEANS CLUSTERING")
        print("="*70)
        print(f"Number of clusters: {n_clusters}")
        
        start_time = time.time()
        
        # Convert sparse to dense if needed
        if hasattr(self.features, 'toarray'):
            features_dense = self.features.toarray()
        else:
            features_dense = self.features
        
        # Fit K-Means
        self.kmeans_model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10,
            max_iter=300
        )
        self.cluster_labels = self.kmeans_model.fit_predict(features_dense)
        
        training_time = time.time() - start_time
        
        # Calculate metrics
        silhouette = silhouette_score(features_dense, self.cluster_labels)
        davies_bouldin = davies_bouldin_score(features_dense, self.cluster_labels)
        calinski_harabasz = calinski_harabasz_score(features_dense, self.cluster_labels)
        
        print(f"\nTraining completed in {training_time:.2f} seconds")
        print(f"Silhouette Score: {silhouette:.4f}")
        print(f"Davies-Bouldin Index: {davies_bouldin:.4f}")
        print(f"Calinski-Harabasz Index: {calinski_harabasz:.4f}")
        
        # Cluster distribution
        unique, counts = np.unique(self.cluster_labels, return_counts=True)
        print(f"\nCluster Distribution:")
        for cluster, count in zip(unique, counts):
            print(f"  Cluster {cluster}: {count} samples ({count/len(self.cluster_labels)*100:.1f}%)")
        
        return {
            'model': self.kmeans_model,
            'labels': self.cluster_labels,
            'training_time': training_time,
            'silhouette_score': silhouette,
            'davies_bouldin_score': davies_bouldin,
            'calinski_harabasz_score': calinski_harabasz,
            'cluster_distribution': dict(zip(unique.tolist(), counts.tolist()))
        }
    
    def fit_dbscan(self, eps: float = 0.5, min_samples: int = 5) -> Dict[str, Any]:
        """Fit DBSCAN clustering algorithm"""
        print("\n" + "="*70)
        print("TRAINING DBSCAN CLUSTERING")
        print("="*70)
        print(f"eps: {eps}, min_samples: {min_samples}")
        
        start_time = time.time()
        
        # Convert sparse to dense if needed
        if hasattr(self.features, 'toarray'):
            features_dense = self.features.toarray()
        else:
            features_dense = self.features
        
        # Fit DBSCAN
        self.dbscan_model = DBSCAN(eps=eps, min_samples=min_samples)
        dbscan_labels = self.dbscan_model.fit_predict(features_dense)
        
        training_time = time.time() - start_time
        
        # Calculate metrics (ignore noise points labeled as -1)
        unique_labels = set(dbscan_labels)
        n_clusters = len(unique_labels) - (1 if -1 in unique_labels else 0)
        n_noise = list(dbscan_labels).count(-1)
        
        print(f"\nTraining completed in {training_time:.2f} seconds")
        print(f"Number of clusters: {n_clusters}")
        print(f"Number of noise points: {n_noise} ({n_noise/len(dbscan_labels)*100:.1f}%)")
        
        metrics = {
            'model': self.dbscan_model,
            'labels': dbscan_labels,
            'training_time': training_time,
            'n_clusters': n_clusters,
            'n_noise': n_noise
        }
        
        # Calculate silhouette score if we have valid clusters
        if n_clusters > 1:
            valid_mask = dbscan_labels != -1
            if np.sum(valid_mask) > 1:
                silhouette = silhouette_score(features_dense[valid_mask], dbscan_labels[valid_mask])
                metrics['silhouette_score'] = silhouette
                print(f"Silhouette Score: {silhouette:.4f}")
        
        return metrics
    
    def visualize_clusters(self, labels: np.ndarray, method: str = 'kmeans'):
        """Visualize clusters using PCA for dimensionality reduction"""
        print(f"\nGenerating cluster visualization for {method}...")
        
        # Convert to dense if sparse
        if hasattr(self.features, 'toarray'):
            features_dense = self.features.toarray()
        else:
            features_dense = self.features
        
        # Sample if too large
        if features_dense.shape[0] > 2000:
            sample_indices = np.random.choice(features_dense.shape[0], 2000, replace=False)
            features_sample = features_dense[sample_indices]
            labels_sample = labels[sample_indices]
        else:
            features_sample = features_dense
            labels_sample = labels
        
        # Apply PCA for visualization
        from sklearn.decomposition import PCA
        pca = PCA(n_components=2)
        features_2d = pca.fit_transform(features_sample)
        
        # Plot
        plt.figure(figsize=(12, 8))
        scatter = plt.scatter(features_2d[:, 0], features_2d[:, 1], 
                             c=labels_sample, cmap='viridis', 
                             alpha=0.6, s=50, edgecolors='k', linewidth=0.5)
        
        plt.colorbar(scatter, label='Cluster')
        plt.xlabel(f'PC1 ({pca.explained_variance_ratio_[0]*100:.1f}% variance)', fontsize=12)
        plt.ylabel(f'PC2 ({pca.explained_variance_ratio_[1]*100:.1f}% variance)', fontsize=12)
        plt.title(f'Cluster Visualization - {method.upper()}', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        save_path = f'{self.model_dir}/clusters_{method}_visualization.png'
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Cluster visualization saved to {save_path}")
    
    def analyze_cluster_characteristics(self, df: pd.DataFrame, labels: np.ndarray) -> pd.DataFrame:
        """Analyze characteristics of each cluster"""
        print("\nAnalyzing cluster characteristics...")
        
        df_with_clusters = df.copy()
        df_with_clusters['Cluster'] = labels
        
        cluster_analysis = []
        
        for cluster_id in sorted(df_with_clusters['Cluster'].unique()):
            cluster_data = df_with_clusters[df_with_clusters['Cluster'] == cluster_id]
            
            analysis = {
                'Cluster': cluster_id,
                'Size': len(cluster_data),
                'Percentage': len(cluster_data) / len(df_with_clusters) * 100,
                'Avg_Experience': cluster_data['Experience_Years'].replace('Not Mentioned', 0).astype(float).mean(),
                'Common_Education': cluster_data['Education_Level'].mode()[0] if len(cluster_data) > 0 else 'N/A',
                'Top_Job_Role': cluster_data['Category'].mode()[0] if len(cluster_data) > 0 else 'N/A'
            }
            
            # Extract top skills for this cluster
            all_skills = []
            for skills in cluster_data['Skills'].fillna(''):
                if skills != 'Not Mentioned':
                    all_skills.extend(str(skills).lower().split('|'))
            
            from collections import Counter
            skill_counter = Counter(all_skills)
            top_skills = [skill for skill, count in skill_counter.most_common(5)]
            analysis['Top_Skills'] = ', '.join(top_skills) if top_skills else 'N/A'
            
            cluster_analysis.append(analysis)
        
        cluster_df = pd.DataFrame(cluster_analysis)
        
        # Save to file
        cluster_df.to_csv(f'{self.model_dir}/cluster_characteristics.csv', index=False)
        print("Cluster characteristics saved to cluster_characteristics.csv")
        
        # Print summary
        print("\n" + "-"*70)
        print("CLUSTER CHARACTERISTICS")
        print("-"*70)
        print(cluster_df.to_string(index=False))
        
        return cluster_df
    
    def save_models(self):
        """Save trained clustering models"""
        if self.kmeans_model is not None:
            joblib.dump(self.kmeans_model, f'{self.model_dir}/kmeans_model.pkl')
            print("K-Means model saved")
        
        if self.dbscan_model is not None:
            joblib.dump(self.dbscan_model, f'{self.model_dir}/dbscan_model.pkl')
            print("DBSCAN model saved")
        
        if self.cluster_labels is not None:
            joblib.dump(self.cluster_labels, f'{self.model_dir}/cluster_labels.pkl')
            print("Cluster labels saved")


if __name__ == "__main__":
    # Test clustering
    print("Loading dataset...")
    df = pd.read_csv('../dataset/AI_Resume_Analyzer_Enhanced_Dataset.csv')
    
    clustering = ResumeClustering()
    clustering.load_feature_extractors()
    
    # Extract features
    features = clustering.extract_clustering_features(df)
    
    # Find optimal clusters
    optimal_results = clustering.find_optimal_clusters(max_clusters=15)
    
    # Fit K-Means with optimal k
    n_clusters = optimal_results['optimal_k_silhouette']
    kmeans_results = clustering.fit_kmeans(n_clusters=n_clusters)
    
    # Visualize clusters
    clustering.visualize_clusters(kmeans_results['labels'], method='kmeans')
    
    # Analyze cluster characteristics
    cluster_chars = clustering.analyze_cluster_characteristics(df, kmeans_results['labels'])
    
    # Save models
    clustering.save_models()
    
    print("\nClustering analysis complete!")
