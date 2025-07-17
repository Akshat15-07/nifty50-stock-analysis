#  NIFTY 50 Stock Analysis Project

##  Objective
Analyze historical stock data for NIFTY 50 companies using Python to generate insights like:
- Top gainers and losers
- Momentum stocks
- Stock correlations

##  Tools Used
- Python
- Pandas
- SQLite
- yFinance
- Matplotlib / Seaborn

##  Folder Structure 
nifty50-stock-analysis/
├── data/ # SQLite databases
├── output/ # Charts and visuals
├── scripts/ # Python scripts for each week
├── final_report.ipynb # Final summary notebook
├── README.md # Project overview
└── requirements.txt # Package list


##  How to Run

Open terminal and run:

```bash
pip install -r requirements.txt
python scripts/week1_data_collection.py
python scripts/week2_processing.py
python scripts/week3_analysis.py 

## Demo Summary

Data Used: NIFTY 50 stocks from Yahoo Finance

Processing: Cleaned data, added moving averages and returns

Insights: Found top 5 gainers/losers, momentum stocks, and correlation between stocks





