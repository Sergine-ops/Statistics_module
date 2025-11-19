class StatisticsEngine:
    def __init__(self):
        self.data = []

    def add_data(self, value):
        self.data.append(value)

    def mean(self):
        if not self.data:
            return 0
        return sum(self.data) / len(self.data)

    def median(self):
        if not self.data:
            return 0
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]
        
    def mode(self):
        if not self.data:
            return None
        frequency = {}
        for value in self.data:
            frequency[value] = frequency.get(value, 0) + 1
        max_freq = max(frequency.values())
        modes = [key for key, freq in frequency.items() if freq == max_freq]
        return modes[0] if len(modes) == 1 else modes

    def variance(self):
        if not self.data:
            return 0
        mean_value = self.mean()
        return sum((x - mean_value) ** 2 for x in self.data) / len(self.data)
    

    def standard_deviation(self):
        if not self.data:
            return 0
        mean_value = self.mean()
        sq_diff = [(x - mean_value) ** 2 for x in self.data]
        variance = sum(sq_diff) / len(self.data)

        return variance ** 0.5
    
    def quartiles(self):
        if not self.data:
            return (0, 0, 0)
        sorted_data = sorted(self.data)
        n = len(sorted_data)

        def median_of_list(data):
            m = len(data)
            mid = m // 2
            if m % 2 == 0:
                return (data[mid - 1] + data[mid]) / 2
            else:
                return data[mid]

        Q2 = self.median()
        if n % 2 == 0:
            lower_half = sorted_data[:n // 2]
            upper_half = sorted_data[n // 2:]
        else:
            lower_half = sorted_data[:n // 2]
            upper_half = sorted_data[n // 2 + 1:]

        Q1 = median_of_list(lower_half)
        Q3 = median_of_list(upper_half)

        return (Q1, Q2, Q3)
    

    def iqr(self):
        if not self.data:
            return 0
        Q1, _, Q3 = self.quartiles()
        return Q3 - Q1
    

    def range(self):
        if not self.data:
            return 0
        return max(self.data) - min(self.data)
    

    def summary(self):
        return {
            "mean": self.mean(),
            "median": self.median(),
            "mode": self.mode(),
            "variance": self.variance(),
            "standard_deviation": self.standard_deviation(),
            "quartiles": self.quartiles(),
            "iqr": self.iqr(),
            "range": self.range()
        }
     
    