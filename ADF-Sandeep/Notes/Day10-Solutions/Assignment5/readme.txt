Every day new files arrive
Example:
    sales_20260401.csv
    sales_20260402.csv

We don’t create new pipeline daily
One pipeline handles all files automatically

Goal
    Dynamic file name (date-based)
    Process multiple files (ForEach)
    No hardcoding
    Reusable pipeline

sales1.csv
id,name,price

[
  "sales_20260417.csv",
  "sales_20260418.csv"
]

@concat('sales_', formatDateTime(utcNow(),'yyyyMMdd'), '.csv')

@concat(
    replace(item(), '.csv', ''),
    '_',
    formatDateTime(utcNow(),'yyyyMMdd'),
    '.csv'
)