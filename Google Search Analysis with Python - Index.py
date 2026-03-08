import pandas as pd
from pytrends.request import TrendReq
import matplotlib.pyplot as plt
import time

trendingTopics = TrendReq(hl='en-US', tz=-480, retries = 0, backoff_factor = 0.0) # Had Google Response Code 429 Due to too many requests, retries and backoff_factor added as possible solution

kw_list=["Cloud Computing"] ## Variable indicating search term, "Cloud Computing"

trendingTopics.build_payload(kw_list, cat=0, timeframe='today 12-m')
time.sleep(15)

##data = trendingTopics.interest_over_time()
##
##data = data.sort_values(by=kw_list[0], ascending = False)
##
##data = data.head(10)
##
##print('\nInterest Over Time \n', data) ## Interest Over time
##
##trendingTopics.build_payload(kw_list, cat=0, timeframe='2024-01-01 2024-02-01', geo='', gprop='')
##
##data = trendingTopics.interest_over_time()
##
##data = data.sort_values(by=kw_list[0], ascending = False)
##
##data = data.head(10)
##
##print('\nHistorical Hour Interest \n', data) ## Historical Hour Interest
##
##data = trendingTopics.interest_by_region()

##data = data.sort_values(by="Cloud Computing", ascending = False)
##
##data = data.head(10)
##
##print('\nInterest By Region \n', data) ## Historical Interest by Region
##
##data.reset_index().plot(x = 'geoName', y = 'Cloud Computing', figsize = (10,5), kind = "bar")
##
##plt.style.use('fivethirtyeight')
##plt.xlabel('Region')
##plt.ylabel('Percentage of Peak Interest', fontweight='bold')
##plt.title('Percentage of Peak Interest v Region')
##plt.show() ## Print Bar Graph Visualization of Percentage of Peak Interest v Region

## Related Queries: label for high probability of user search for more related topic based quieries
try:
    trendingTopics.build_payload(kw_list = ["Cloud Computing"])
    related_queries = trendingTopics.related_queries()
    related_queries.values()
    print(related_queries)
except (KeyError, IndexError):
    print("No related queries found for 'Cloud Computing'")
