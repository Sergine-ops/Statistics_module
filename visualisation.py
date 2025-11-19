def plot_distribution(data, title="Data Distribution"):
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=30, alpha=0.7, color='blue', edgecolor='black')
    plt.title(title)
    plt.xlabel('Value')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.show()

def plot_comparison_boxplot(data_dict, title="Comparison Boxplot"):
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))
    plt.boxplot(data_dict.values(), labels=data_dict.keys())
    plt.title(title)
    plt.ylabel('Value')
    plt.grid(axis='y', alpha=0.75)
    plt.show()


def plot_correlation_heatmap(data, title="Correlation Heatmap"):
    import seaborn as sns
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 8))
    correlation_matrix = data.corr()
    sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap='coolwarm', square=True)
    plt.title(title)
    plt.show()

def plot_survival_by_feature(data, feature, title="Survival by Feature"):
    import seaborn as sns
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))
    sns.countplot(x=feature, hue='Survived', data=data)
    plt.title(title)
    plt.xlabel(feature)
    plt.ylabel('Count')
    plt.legend(title='Survived', labels=['No', 'Yes'])
    plt.show()

def create_statistical_Dashboard(data):
    """Creates a simple dashboard with various statistical plots."""
    plot_distribution(data, title="Overall Data Distribution")
    plot_correlation_heatmap(data, title="Data Correlation Heatmap")

    if 'Survived' in data.columns:
        plot_survival_by_feature(data, feature='Pclass', title="Survival by Passenger Class")
        plot_survival_by_feature(data, feature='Sex', title="Survival by Gender")
        plot_survival_by_feature(data, feature='Embarked', title="Survival by Embarkation Point")
    age_data = data['Age'].dropna().tolist()
    plot_distribution(age_data, title="Age Distribution")

    fare_data = data['Fare'].dropna().tolist()
    plot_distribution(fare_data, title="Fare Distribution")
    class_fare_data = {
        '1st Class': data[data['Pclass'] == 1]['Fare'].dropna().tolist(),
        '2nd Class': data[data['Pclass'] == 2]['Fare'].dropna().tolist(),
        '3rd Class': data[data['Pclass'] == 3]['Fare'].dropna().tolist()
    }
    plot_comparison_boxplot(class_fare_data, title="Fare Comparison by Passenger Class")
    def summary(self):
        return {
            'count': len(self.data),
            'mean': self.mean(),
            'median': self.median(),
            'mode': self.mode(),
            'variance': self.variance(),
            'standard_deviation': self.standard_deviation(),
            'quartiles': self.quartiles()
        }
    
    



        

