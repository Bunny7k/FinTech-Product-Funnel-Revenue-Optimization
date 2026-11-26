# FinTech Product Funnel & Revenue Optimization

## Executive Summary
Low order conversion is a major business concern for SaaS FinTech companies, as revenue is directly linked to successfully completed orders. Using SQL, Python and Power BI, I analyzed order status data and developed a dashboard to track customer progression through the product funnel.The analysis covers 10,000 financial verification orders across eight business clients, identifying key conversion bottlenecks and revenue improvement opportunities.
The analysis identified workflow entry and successful bank connection as the two major revenue improvement opportunities. Based on these findings, I recommend the following product improvements:

1. Simplify workflow instructions and improve the user experience.
2. Introduce automated reminder emails and text messages.
3. Improve client engagement and customer support.
   Business Problem
   Completed financial verification orders are a key source of revenue for the SaaS FinTech business. However, a significant number of customers do not complete the verification process, resulting in potential revenue loss.
   The objective of this project is to identify where customers are dropping out of the workflow, understand client-level conversion performance and recommend business solutions to improve order completion and revenue.

## Order Completion Flowchart
<img width="1252" height="712" alt="image" src="https://github.com/user-attachments/assets/66a00485-6822-4049-be26-97e95afeea93" />


### Methodology
1. SQL: Extracted, transformed and aggregated order status data from a PostgreSQL database to identify the maximum stage reached by each order.
2. Power BI: Developed an interactive dashboard to track funnel conversion, customer drop-offs, client performance and revenue opportunities.
3. Python: Built a revenue optimization model to simulate conversion improvements and estimate their potential financial impact.
4. A/B Testing: Designed a simulated experiment to evaluate a proposed customer engagement strategy using statistical hypothesis testing.
   
## Skills:
1. SQL: CTEs, Joins, Case, aggregate functions
2. Power BI: Dax, writing functions, ETL, calculated columns, data visualization, data modeling
3. Python: Pandas, Matplotlib, Numpy, Writing functions, building a product funnel, statistics

## Power BI dashboard:
<img width="1307" height="732" alt="image" src="https://github.com/user-attachments/assets/b29ab71b-df1f-4634-ab43-dad0866b89bc" />


## Results & Business Recommendations:
   The Power BI dashboard provides product and sales stakeholders with visibility into the overall product funnel and individual client performance, enabling self-service analytics and reducing dependency on manual reporting. The analysis revealed that 43.67% of orders drop off before entering the workflow, while 42.78% of bank login attempts do not result in successful connections. According to the Python revenue optimization model, improving both stages by 1 percentage point could generate ₹3.65 lakh in additional annual revenue, while a targeted 3-percentage-point improvement in workflow entry alone could drive 5.33% revenue growth, equivalent to ₹5.46 lakh annually.
<img width="3000" height="1500" alt="revenue_optimization" src="https://github.com/user-attachments/assets/6274c9ad-7c7a-4522-a1d2-9197f5680788" />


Since workflow entry and successful bank connection offer the highest potential revenue gains, I recommend the following product improvements:
## Business Recommendations:
1. Send inactive users reminder emails and texts to encourage them to enter the platform to complete their order.
2. Collaborate with banking clients to educate customers about the verification process and its benefits.
3. Simplify workflow instructions and introduce a progress bar to improve customer engagement.
4. Improve bank login guidance and investigate connection failures to reduce drop-offs.
   These improvements target the major conversion bottlenecks and could increase order completion, improve customer experience and generate additional revenue.
  
## Next Steps:
1. Conduct A/B testing on workflow improvements and customer reminders.
2. Educate clients and customers about the verification process.
3. Monitor email and SMS open and click-through rates.
4. Track conversion rates and measure revenue impact after implementation.
