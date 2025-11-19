import pandas as pd
import numpy as np
from module_1.statistics_engine import StatisticsEngine

# Load Titanic CSV data
def load_titanic_data(file_path):
    """
    Reads a CSV file and returns a Pandas DataFrame.
    """
    data = pd.read_csv(file_path)
    return data


# Analyze survival column using StatisticsEngine
def analyze_titanic_survival(data):
    survived = data['Survived'].dropna().tolist()
    stats_engine = StatisticsEngine(survived)
    return stats_engine.summary()


# Analyze any numeric column
def analyze_column(data, column_name):
    column_data = data[column_name].dropna().tolist()
    stats_engine = StatisticsEngine(column_data)
    return stats_engine.summary()


# Compare groups for a target column
def compare_groups(data, group_column, target_column):
    group_stats = {}
    for group in data[group_column].dropna().unique():
        group_data = data[data[group_column] == group][target_column].dropna().tolist()
        stats_engine = StatisticsEngine(group_data)
        group_stats[group] = stats_engine.summary()
    return group_stats


# Correlation between two columns
def correlation_analysis(data, column_x, column_y):
    x = data[column_x].dropna()
    y = data[column_y].dropna()
    common_indices = x.index.intersection(y.index)
    correlation = np.corrcoef(x[common_indices], y[common_indices])[0, 1]
    return correlation


# Survival statistics for Age
def survival_statistics(data):
    survived_stats = analyze_column(data[data['Survived'] == 1], 'Age')
    not_survived_stats = analyze_column(data[data['Survived'] == 0], 'Age')
    return {
        'Survived': survived_stats,
        'Not Survived': not_survived_stats
    }
