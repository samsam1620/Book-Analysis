Data-Analysis-Project
Strategic Data Engineering & Market Intelligence Project

🎯 Executive Overview 
This project transforms years of unstructured publication metadata into a Strategic Investment Roadmap. By engineering custom metrics like "Shelf Life Index" and identifying "Hidden Gems," the analysis provides actionable insights into market retention, author performance, and product lifecycle decay.

🛠️ Technical Stack & Engineering Hurdles 
• Language: Python 3.12 
• Libraries: Pandas, Seaborn, Matplotlib, Regex, textwrap, adjustText • Data Cleaning: Implemented advanced Regular Expressions to extract temporal data from unstructured string lists and utilized Nullable Integers (Int64) to maintain data integrity across sparse datasets.
• Feature Engineering: Developed a Temporal Decay Model to calculate "Shelf Life"—the duration of active market engagement from first publication to the most recent consumer interaction.

📈 Key Visual Insights

Power Author Impact Utilized In-Situ Labeling and Collision Avoidance algorithms to map the top 15 authors. This visualization identifies "Key Account Risks"—the small group of authors driving the majority of portfolio value.
Evergreen vs. Fad Analysis (Shelf Life) Implemented Categorical Bar Charts and Sorted Aggregate Rankings to distinguish between high-volatility "Fad" genres and high-stability "Evergreen" categories.
The "Hidden Gem" Matrix Isolated high-quality assets (Top 5% Ratings) with low market penetration (Bottom 20% Reviews).


💡 Business Conclusions 
• Retention Strategy: Implementing programs to retain ‘Power Authors’ and preventing them from moving to other publishers 
• Marketing Optimization: Shifting 15% of the budget from "High-Volume/Low-Growth" genres to identified "Hidden Gems" can increase total portfolio rating by X.X% without new acquisition costs.
• Lifecycle Management: Genres with a Shelf Life > 10 years should be prioritized to ensure consistent, low-maintenance revenue.