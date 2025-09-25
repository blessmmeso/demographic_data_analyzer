import pandas as pd

def calculate_demographic_data(print_data=True):
    column_names = [
        "age", "workclass", "fnlwgt", "education", "education-num", "marital-status",
        "occupation", "relationship", "race", "sex", "capital-gain", "capital-loss",
        "hours-per-week", "native-country", "salary"
    ]

  
    df = pd.read_csv('adult.data', names=column_names, sep=',\s*', engine='python')

    #1. Count of each race
race_count = df['race'].value_counts()

     #2. Average age of men
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

     #3. Percentage with Bachelor's degree
percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    #4 & 5. Percentage with/without advanced education making >50K
advanced_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
higher_education_rich = round((df[advanced_education]['salary'] == '>50K').mean() * 100, 1)
lower_education_rich = round((df[~advanced_education]['salary'] == '>50K').mean() * 100, 1)

     #6. Minimum hours worked per week
min_work_hours = df['hours-per-week'].min()

     #7. Percentage of people working minimum hours earning >50K
num_min_workers = df[df['hours-per-week'] == min_work_hours]
rich_percentage = round((num_min_workers['salary'] == '>50K').mean() * 100, 1)

     #8. Country with highest percentage earning >50K
country_counts = df.groupby('native-country')['salary'].count()
country_rich_counts = df[df['salary'] == '>50K'].groupby('native-country')['salary'].count()
country_rich_percentage = (country_rich_counts / country_counts * 100).fillna(0)
highest_earning_country = country_rich_percentage.idxmax()
highest_earning_country_percentage = round(country_rich_percentage.max(), 1)

    #9. Most popular occupation for >50K in India
top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].mode()[0]

if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with advanced education earning >50K: {higher_education_rich}%")
        print(f"Percentage without advanced education earning >50K: {lower_education_rich}%")
        print("Minimum hours worked per week:", min_work_hours)
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India for those earning >50K:", top_IN_occupation)

    Return all results in a dictionary
return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
