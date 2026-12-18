# Step 02 - Dataset Expansion 6 to 50 Universities - COMPLETED
Date: 18-Dec-2026
WHERE: GitHub -> data-science-projects / AI-Career-ROI-Tracker / 01-Data-Collection / universities_50.csv
What we did: Expanded from 6 to 50 universities, 10 Countries (Germany, USA, UK, Canada, Australia, Singapore, Switzerland, Netherlands, Sweden, France, Italy, Ireland, Japan, Korea, India). Added columns: tuition, living cost, total 2yr cost, avg salary, scholarship %, visa success %.
Why we did: 6 rows looks like tutorial. 50 rows looks like real project. More data = better statistics + ML.
Tech Used: CSV, GitHub, Excel Logic (Total Cost = (Tuition+Living)*2)

### Interview Questions Covered In This Step:
Q1. Why 50 universities and not 6?
A: 6 is too small for statistics/ML. With 50, correlation and regression become meaningful. Recruiters check dataset size.

Q2. How did you calculate Total Cost 2 Yrs?
A: (Tuition per year + Living per year) * 2 years. For Germany tuition is 0, so only living cost.

Q3. What is Scholarship % and Visa Success %? Why added?
A: Scholarship reduces actual cost. Visa success shows risk. A university with high ROI but low visa success is risky. This adds business thinking.

Q4. What is difference between CSV and MySQL?
A: CSV is flat file, good for sharing. MySQL is database - handles joins, filtering, 100k rows, concurrent access. Next step we will move this CSV into MySQL 3 tables.

Q5. How will you handle missing data?
A: If tuition missing, check official university website. If still missing, use country average. Never delete row without reason. Document it in cleaning log.
