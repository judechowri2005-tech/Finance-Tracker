# Student Finance Tracker with Live Currency Rates

A simple smart dashboard built with Python and Streamlit for the Component 3 assignment (Smart Dashboard Application Development), MCA, CHRIST (Deemed to be University).

**Student:** Jude | **Register No:** 2647129

## About

Students often lose track of where their money goes. This dashboard lets a student:

- Set a monthly budget
- Add expenses by category (Food, Transport, Books, Entertainment, Other)
- See total spent, remaining budget and a budget alert
- View spending by category in a bar chart
- See the total spent converted into USD, EUR, GBP and AED using **live exchange rates**

## Real-Time Data

Live currency rates are fetched from the free Exchange Rate API (https://open.er-api.com). No API key is needed.

## Technologies Used

- Python
- Streamlit (dashboard and user interface)
- pandas (data handling)
- requests (calling the live rates API)

## Project Structure

```
finance-tracker/
|-- app.py
|-- requirements.txt
|-- README.md
```

## How to Run

1. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
2. Start the app:
   ```
   streamlit run app.py
   ```
3. Open http://localhost:8501 in your browser.

## How It Works

1. Expenses are stored in a pandas DataFrame inside `st.session_state`, so they are kept while the app reruns.
2. The sidebar takes the budget and new expenses.
3. The app calculates total spent and remaining budget and shows an alert.
4. Spending is grouped by category and shown as a bar chart.
5. The live exchange rate API is called and the total is converted into other currencies.

## Live Links

- GitHub Repository: <paste your GitHub link here>
- Deployed App: <paste your Streamlit link here>