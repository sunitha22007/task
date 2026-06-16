
 💰 Stock Portfolio Tracker

A simple Python-based **Stock Portfolio Tracker** that allows users to input their stock holdings, calculate total investment value, and save the results in **TXT or CSV format**.


📌 Features

* 📈 Displays a list of available stocks with prices
* 💼 Accepts user portfolio input (stock symbol + quantity)
* 🧮 Calculates individual stock value and total investment
* 📊 Generates a formatted portfolio summary
* 💾 Saves results as:

  * `.txt` file (readable report)
  * `.csv` file (for Excel / data analysis)
* ❌ Input validation for stock symbols and quantities


 🛠️ Technologies Used

* Python 3
* Built-in `csv` module

 🚀 How to Run

1. Make sure Python is installed:

   ```bash
   python --version
   ```

2. Run the script:

   ```bash
   python stock_portfolio_tracker.py
   ```
 📥 How It Works

1. The program shows available stocks and their prices
2. You enter stock symbols and quantities
3. The program calculates:

   * Value per stock (Price × Quantity)
   * Total portfolio value
4. You can optionally save results as:

   * `portfolio_result.txt`
   * `portfolio_result.csv`

 📊 Sample Output

```
Stock   Qty      Price        Value
AAPL      5      $180       $900
TSLA      2      $250       $500
-----------------------------------
TOTAL INVESTMENT: $1,400
```
 💾 File Output Examples

# TXT File

* Clean readable report of your portfolio

# CSV File

* Structured table format for Excel / Google Sheets

 🎯 Purpose of Project

This project helps beginners understand:

* Dictionaries in Python
* Loops and condition handling
* File handling (TXT & CSV)
* Basic financial calculations
* User input validation

 📌 Future Improvements

* Real-time stock price API integration 📡
* Graphical dashboard 📊
* Web-based version using Flask/Django 🌐
* Portfolio history tracking