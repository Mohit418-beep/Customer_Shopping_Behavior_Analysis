Project Overview: Customer Shopping Behavior Analysis
This project establishes a complete data pipeline to analyze customer purchasing habits. It transforms raw shopping data into structured insights by moving from initial data processing to deep relational database analysis and final executive reporting.

Data Engineering & Preprocessing
The initial phase focused on refining the raw data to ensure accuracy and analytical readiness:


Data Integrity: Missing review ratings were addressed by applying the median value for each specific product category to maintain a balanced distribution.


Normalization: The dataset was standardized by converting all headers to lowercase and replacing spaces with underscores for better compatibility with database environments.


Redundancy Removal: After verifying that discount application and promo code usage were identical across the entire dataset, redundant columns were eliminated to streamline the model.

Feature Engineering:

Customers were segmented into four distinct age groups: Young Adult, Adult, Middle-aged, and Senior.

Qualitative purchase frequencies (e.g., "Fortnightly" or "Monthly") were converted into quantitative daily values to allow for mathematical modeling.

Key Business Inquiries
The analysis utilized SQL to explore specific performance metrics and customer behaviors:


Revenue Drivers: The study calculated total revenue contributions categorized by gender and age group to identify high-value demographics.


Purchasing Power: Identification of high-spending customers who remained above the average purchase amount even when applying discounts.


Subscription Impact: A comparison was made between subscribers and non-subscribers regarding their average spend and total revenue contribution.


Product Popularity: The analysis ranked the top three most-purchased items within every category and identified products with the highest average ratings.


Customer Loyalty: Users were categorized into three segments—New, Returning, and Loyal—based on their history of previous purchases.


Logistics Performance: Spend patterns were compared across different shipping methods, specifically looking at Standard versus Express shipping.

Strategic Insights

Segment Behavior: The analysis explored whether repeat buyers (those with more than five previous purchases) demonstrated a higher likelihood of subscribing to the service.


Marketing Efficiency: By calculating the "discount rate" for each item, the project identified which products are most frequently associated with promotional incentives.
