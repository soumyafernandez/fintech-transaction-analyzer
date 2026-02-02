# Fintech Transaction Analyzer

This project simulates a basic fintech payment analytics system like Stripe or Razorpay exports.

It reads transaction data from a CSV file and automatically calculates:
- Total Revenue
- Payment Success Rate
- Payment Failure Rate
- Business Insight based on failure percentage

## Tech Stack
- Python
- CSV file handling

## How it Works
The program reads transaction data from a CSV file and loops through each record.
It calculates key fintech KPIs such as revenue and success rate.
It also generates a simple business insight automatically.

## Files
- fintech_analyzer.py → Main Python script
- transactions.csv → Sample transaction data

## Sample Output
Total Revenue: 350  
Success Rate: 60%  
Failure Rate: 40%  
Insight: High payment failure rate. Investigate gateway or UX issues.

## Use Case
This project represents a real-world fintech analyst task of evaluating payment performance and identifying improvement areas.

## Future Improvements
- Add date-based filtering
- Add charts using Power BI or matplotlib
- Integrate Stripe/Razorpay API
