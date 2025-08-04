import pandas as pd

def main():
    df=pd.read_csv("https://raw.githubusercontent.com/datasets/covid-19/main/data/countries-aggregated.csv")
    #convert to datetime
    df['Date'] = pd.to_datetime(df['Date'])

    df_clean=df.dropna(inplace=True)
    #calculate active cases
    df['Active'] = df['Confirmed'] - df['Recovered'] - df['Deaths']

    df = df[['Date','Country', 'Active']]

    #select max from each country

    df= df.loc[df.groupby('Country')['Active'].idxmax()]

    df = df.sort_values(by='Active', ascending=False)

    df.reset_index(drop=True, inplace=True)

    df.to_csv('covid_active_cases.csv', index=False)

    print("Data saved to covid_active_cases.csv")
    print(df)

if __name__ == "__main__":
    main()