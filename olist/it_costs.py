
import numpy as np

def calculate_it_costs(n_sellers, n_items):

    alpha = 3157.27
    beta = 978.23

    return (
        alpha * np.sqrt(n_sellers)
        + beta * np.sqrt(n_items)
    )
