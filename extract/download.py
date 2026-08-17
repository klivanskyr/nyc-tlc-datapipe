import requests

vehicle_types = ["yellow", "green", "fhv", "fhvhv"] # yellow & green taxi, for hire vehicle (high volume)
months = range(1, 13) # 1 = Janurary, 12 = December
years = ["2023", "2024"]

urls = []
for year in years:
    for month in months:
        for vehicle in vehicle_types:
            url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/{vehicle}_tripdata_{year}-{month}.parquet"
            urls.append(url)

for url in urls:
    print(f"Starting download for {url}")
    response = requests.get(url, allow_redirects=True)

    if response.status_code == 200:
        with open(url, 'wb') as f:
            f.write(response.content)
        print(f"Url '{url}' downloaded successfully!")
    else:
        print(f"Failed to download file. Status code: {response.status_code}")



