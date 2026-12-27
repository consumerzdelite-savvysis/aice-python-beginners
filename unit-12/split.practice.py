african_countries = "Nigeria,Libya,Kenya,Zambia,Ethiopia,Namibia"

date_today = "27/12/2026"

# Splitting on a comma
african_countries_list = african_countries.split(",")
print(african_countries_list)

# Splitting on a forward slash

date_today_parts = date_today.split("/")
print(date_today_parts)
day = date_today_parts[0]
month = date_today_parts[1]
year = date_today_parts[2]

print(day)
print(month)
print(year)

print(f"Day: {day} Month: {month} Year: {year}")

