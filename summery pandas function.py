import pandas as pd
pd.set_option("display.max_rows", 5)
reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0)

from learntools.core import binder; binder.bind(globals())
from learntools.pandas.summary_functions_and_maps import *

median_points = reviews.points.median()

countries = pd.Series(reviews.country).drop_duplicates()

reviews_per_country = reviews.country.value_counts() 

centered_price = reviews.price-reviews.price.mean()

bargain_wine = reviews.loc[(reviews['points']/reviews['price']).idxmax(),'title']

n_trop = reviews.description.map(lambda desc: "tropical" in desc).sum()
n_fruity = reviews.description.map(lambda desc: "fruity" in desc).sum()
descriptor_counts = pd.Series([n_trop, n_fruity], index=['tropical', 'fruity'])

def conver(row):
    if row.country=='Canada':
        return 3
    if row.points<85:
        return 1
    elif row.points<95:
        return 2
    else:
        return 3
star_ratings = reviews.apply(conver,axis='columns')
