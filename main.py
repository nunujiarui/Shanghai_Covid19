#-*- coding: utf-8 -*-
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif']=['SimHei'] #用来正常显示中文标签
plt.rcParams['axes.unicode_minus']=False #用来正常显示负号
plt.rcParams['font.family'] = 'Heiti TC'

from covid_report import getdata,data_processing,covid_visualization

# get data
latest_data_global,prev_data_global,latest_data_us,prev_data_us = getdata.GET_csse_covid_19_daily_reports()
ts_confirmed_us,ts_confirmed_global,ts_deaths_us,ts_deaths_global,ts_recovered_global = getdata.GET_csse_covid_19_time_series()



# data processing
ts_confirmed_CHINA_incre, loc_data_CHINA, sorted_provinces = data_processing.ts_process_CHINA(ts_confirmed_global,clip=True)
ts_deaths_CHINA_incre, _, _ = data_processing.ts_process_CHINA(ts_deaths_global,clip=True)
ts_recovered_CHINA_incre, _, _ = data_processing.ts_process_CHINA(ts_recovered_global,clip=True)

ts_confirmed_us_incre,loc_data_us,sorted_state = data_processing.ts_process_US(ts_confirmed_us,clip=True)
ts_deaths_us_incre,_,_,population = data_processing.ts_process_US(ts_deaths_us,death = True,clip=True)

latest_data_CHINA = data_processing.daily_process(latest_data_global, country = 'China')
prev_data_CHINA = data_processing.daily_process(prev_data_global, country = 'China')
latest_data_US = data_processing.daily_process(latest_data_us, country = 'US')
prev_data_US = data_processing.daily_process(prev_data_us, country = 'US')


# visualization
covid_visualization.Decompose(
  ts_confirmed_us_incre,          # ts_confirmed_CHINA_incre
  latest_data_US,
  prev_data_US,
  start='2020-03-01',
  end='2022-03-01',
  ma = [7,30],
  method = '新增',                 # method = '累计'
  #specify = 'New York',            # specify = 'Shanghai' specify = 'All' specify = None
  verbose = 1,
  kind = '确诊',                   # kind = '死亡' kind = '治愈',
  country = '美国'                 # country = '中国'
)
